"""On-Policy Best-of-N Rollout + Near-Miss Field-Diff Preference Pair Miner.

Uses the exact cached vLLM Modal image from filter_goldilocks.py (0s rebuild!).
Runs N=8 rollouts at temperature=0.7 from our strongest checkpoint (e.g. r003s_soup_9b)
on 100%-fresh unseen records, scores every rollout with our exact deterministic Draft-7
+ SOB leaf-EM verifier, and mines:
  1. Near-Miss Leaf-Diff Pairs (chosen = exact GT or 1.00 rollout; rejected = highest-EM
     imperfect schema-valid rollout, so ~85% of tokens match and DPO cancels shared syntax
     and focuses 100% of gradient onto the exact wrong numbers/counts/nulls/dates!).
  2. Schema-Fail Contrast Pairs (when any rollout breaks JSON/Draft-7 schema, e.g. extra
     closing brace `}}}` or repetition loop), directly hardening schema compliance!
  3. Schema-Key-Order Perturbation on 25% of prompts so the model is invariant to key order.
"""
from __future__ import annotations

import copy
import json
import os
import random
import sys
import time
from pathlib import Path

import modal

ROOT = Path(__file__).resolve().parent.parent
SCRIPTS = ROOT / "scripts"
sys.path.insert(0, str(SCRIPTS))

app = modal.App("s1-rollout-dpo")
# IDENTICAL image definition to modal_jobs/filter_goldilocks.py -> instant cached warm start!
image = (
    modal.Image.debian_slim(python_version="3.12")
    .pip_install("vllm", "transformers", "jsonschema", "huggingface_hub[hf_transfer]")
    .env({"HF_HUB_ENABLE_HF_TRANSFER": "1", "VLLM_WORKER_MULTIPROC_METHOD": "spawn"})
    .add_local_dir(str(SCRIPTS), remote_path="/root/scripts")
)
hf_cache = modal.Volume.from_name("s1-hf-cache", create_if_missing=True)
ckpts = modal.Volume.from_name("s1-checkpoints", create_if_missing=True)


def _shuffle_schema_and_gt(schema: dict, gt: dict, rng: random.Random) -> tuple[dict, dict]:
    """Recursively shuffle object property order in both schema and GT."""
    sc = copy.deepcopy(schema)
    def _shuf_obj(s_node, g_node):
        if isinstance(s_node, dict) and isinstance(s_node.get("properties"), dict):
            keys = list(s_node["properties"].keys())
            rng.shuffle(keys)
            s_node["properties"] = {k: s_node["properties"][k] for k in keys}
            if isinstance(g_node, dict):
                new_g = {}
                for k in keys:
                    if k in g_node:
                        new_g[k] = _shuf_obj(s_node["properties"][k], g_node[k])
                for k in g_node:
                    if k not in new_g:
                        new_g[k] = g_node[k]
                return new_g
        return g_node
    new_gt = _shuf_obj(sc, copy.deepcopy(gt))
    return sc, new_gt


@app.function(
    image=image,
    gpu=os.environ.get("EVAL_GPU", "H100"),
    timeout=45 * 60,
    volumes={"/root/.cache/huggingface": hf_cache, "/ckpt": ckpts},
    secrets=[modal.Secret.from_name("huggingface")],
)
def mine_pairs_remote(
    model_id: str,
    records: list[dict],
    n_rollouts: int = 8,
    temperature: float = 0.7,
    max_tokens: int = 1024,
    max_model_len: int = 16384,
):
    import sys
    sys.path.insert(0, "/root/scripts")
    from vllm import LLM, SamplingParams
    from common import build_messages, parse_maybe_json
    from grpo_core import score_single_completion

    llm = LLM(
        model=model_id,
        tensor_parallel_size=1,
        max_model_len=max_model_len,
        gpu_memory_utilization=0.90,
        enable_prefix_caching=True,
        enable_chunked_prefill=True,
        trust_remote_code=True,
    )
    tok = llm.get_tokenizer()

    prompts = []
    msgs_list = []
    for rec in records:
        msgs = build_messages(rec)
        msgs_list.append(msgs)
        try:
            p = tok.apply_chat_template(msgs, tokenize=False, add_generation_prompt=True, enable_thinking=False)
        except TypeError:
            p = tok.apply_chat_template(msgs, tokenize=False, add_generation_prompt=True)
        prompts.append(p)

    sp = SamplingParams(temperature=temperature, top_p=0.95, max_tokens=max_tokens, n=n_rollouts)
    t0 = time.time()
    outs = llm.generate(prompts, sampling_params=sp)
    print(f"[rollout_dpo] generated {len(records)}x{n_rollouts} rollouts in {time.time()-t0:.1f}s", flush=True)

    pairs = []
    stats = {"total": len(records), "all_perfect": 0, "near_miss_pairs": 0, "schema_fail_pairs": 0, "on_policy_chosen": 0}

    for rec, msgs, prompt_str, out in zip(records, msgs_list, prompts, outs):
        sc = parse_maybe_json(rec["json_schema"])
        gt = parse_maybe_json(rec["ground_truth"])
        gt_str = json.dumps(gt, ensure_ascii=False, separators=(",", ":"))

        scored = []
        seen_texts = set()
        for o in out.outputs:
            txt = o.text.strip()
            if not txt or txt in seen_texts:
                continue
            seen_texts.add(txt)
            s = score_single_completion(txt, sc, gt)
            scored.append((s, txt))

        if not scored:
            continue

        perfects = [(s, t) for s, t in scored if s >= 1.04]
        near_misses = [(s, t) for s, t in scored if 0.20 <= s < 1.03]
        schema_fails = [(s, t) for s, t in scored if s < 0.0]

        if len(perfects) == len(scored):
            stats["all_perfect"] += 1
            continue

        # Prefer on-policy exact 1.00 rollout if available, else exact Python GT
        if perfects:
            chosen_score, chosen_txt = perfects[0]
            stats["on_policy_chosen"] += 1
        else:
            chosen_score, chosen_txt = 1.05, gt_str

        # Pair 1: Closest near-miss (maximizes shared tokens -> surgical leaf-diff gradient!)
        if near_misses:
            near_misses.sort(key=lambda x: -x[0])  # highest-scoring imperfect rollout
            rej_score, rej_txt = near_misses[0]
            if rej_txt != chosen_txt:
                pairs.append(
                    {
                        "record_id": rec.get("record_id", ""),
                        "layout": rec.get("layout", ""),
                        "source_category": rec.get("source_category", ""),
                        "pair_type": "near_miss",
                        "prompt": prompt_str,
                        "prompt_messages": msgs,
                        "chosen": chosen_txt,
                        "rejected": rej_txt,
                        "chosen_score": round(chosen_score, 4),
                        "rejected_score": round(rej_score, 4),
                    }
                )
                stats["near_miss_pairs"] += 1

        # Pair 2: Schema failure contrast (kills extra `}}}` braces & truncation loops!)
        if schema_fails:
            schema_fails.sort(key=lambda x: x[0])  # worst schema violation
            rej_score, rej_txt = schema_fails[0]
            if rej_txt != chosen_txt:
                pairs.append(
                    {
                        "record_id": rec.get("record_id", ""),
                        "layout": rec.get("layout", ""),
                        "source_category": rec.get("source_category", ""),
                        "pair_type": "schema_fail",
                        "prompt": prompt_str,
                        "prompt_messages": msgs,
                        "chosen": chosen_txt,
                        "rejected": rej_txt,
                        "chosen_score": round(chosen_score, 4),
                        "rejected_score": round(rej_score, 4),
                    }
                )
                stats["schema_fail_pairs"] += 1

    print(f"[rollout_dpo] mined {len(pairs)} pairs | stats={stats}", flush=True)
    return pairs, stats


@app.local_entrypoint()
def main(
    model: str = "/ckpt/r003s_soup_9b/merged",
    in_file: str = "data/train/rl_fresh_pool.jsonl",
    out_file: str = "data/train/dpo_pairs_9b.jsonl",
    n_rollouts: int = 8,
    temperature: float = 0.7,
    shuffle_ratio: float = 0.25,
    max_candidates: int = 970,
    max_context_chars: int = 16000,
    seed: int = 2026,
):
    from common import parse_maybe_json, read_jsonl, write_jsonl

    rows = [r for r in read_jsonl(Path(in_file)) if len(r.get("context", "")) <= max_context_chars]
    rng = random.Random(seed)
    rng.shuffle(rows)
    pool = rows[:max_candidates]

    # Apply schema-key-order perturbation on 25% of prompts for key-order invariance
    prepared = []
    n_shuf = 0
    for rec in pool:
        r_copy = dict(rec)
        if rng.random() < shuffle_ratio:
            sc = parse_maybe_json(r_copy["json_schema"])
            gt = parse_maybe_json(r_copy["ground_truth"])
            sc2, gt2 = _shuffle_schema_and_gt(sc, gt, rng)
            r_copy["json_schema"] = sc2
            r_copy["ground_truth"] = gt2
            n_shuf += 1
        prepared.append(r_copy)

    print(f"Mining Near-Miss Field-Diff DPO pairs from {model} on {len(prepared)} fresh records ({n_shuf} key-order shuffled, N={n_rollouts})...")
    pairs, stats = mine_pairs_remote.remote(model, prepared, n_rollouts=n_rollouts, temperature=temperature)
    write_jsonl(Path(out_file), pairs)
    print(f"Saved {len(pairs)} pairs -> {out_file} | {json.dumps(stats)}")
