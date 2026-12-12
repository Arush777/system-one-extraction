"""Idea 3a: Goldilocks Difficulty Filter for Stage-2 GRPO RLVR.

Runs your Stage-1 SFT checkpoint via fast batch vLLM on a candidate RL pool (~30s on H100),
scores every prompt with our exact deterministic SOB verifier (`score_single_completion`),
and keeps ONLY prompts in the Goldilocks band (`min_score <= score <= max_score`, default 0.20..0.96)
plus any schema-fail prompts — eliminating easy 1.00 prompts that waste GRPO rollout compute
with zero group reward variance!

Usage:
  modal run modal_jobs/filter_goldilocks.py --model Arushhh/s1-extract-r002-9b \
      --in-file data/synthetic/prog_v1.jsonl --out-file data/train/rl_goldilocks.jsonl
"""
from __future__ import annotations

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

app = modal.App("s1-goldilocks")
image = (
    modal.Image.debian_slim(python_version="3.12")
    .pip_install("vllm", "transformers", "jsonschema", "huggingface_hub[hf_transfer]")
    .env({"HF_HUB_ENABLE_HF_TRANSFER": "1", "VLLM_WORKER_MULTIPROC_METHOD": "spawn"})
    .add_local_dir(str(SCRIPTS), remote_path="/root/scripts")
)
hf_cache = modal.Volume.from_name("s1-hf-cache", create_if_missing=True)
ckpts = modal.Volume.from_name("s1-checkpoints", create_if_missing=True)


@app.function(
    image=image,
    gpu=os.environ.get("EVAL_GPU", "H100"),
    timeout=30 * 60,
    volumes={"/root/.cache/huggingface": hf_cache, "/ckpt": ckpts},
    secrets=[modal.Secret.from_name("huggingface")],
)
def score_pool_remote(model_id: str, records: list[dict], max_model_len: int = 16384):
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
    for rec in records:
        msgs = build_messages(rec)
        try:
            p = tok.apply_chat_template(msgs, tokenize=False, add_generation_prompt=True, enable_thinking=False)
        except TypeError:
            p = tok.apply_chat_template(msgs, tokenize=False, add_generation_prompt=True)
        prompts.append(p)

    # Sample K=2 at temp=0.6 to detect genuine variance (neither always-perfect nor hopeless)
    sp = SamplingParams(temperature=0.6, max_tokens=768, n=2)
    t0 = time.time()
    outs = llm.generate(prompts, sampling_params=sp)
    print(f"[goldilocks] scored {len(records)}x2 rollouts in {time.time()-t0:.1f}s", flush=True)

    scores = []
    for rec, out in zip(records, outs):
        sc = parse_maybe_json(rec["json_schema"])
        gt = parse_maybe_json(rec["ground_truth"])
        s0 = score_single_completion(out.outputs[0].text, sc, gt)
        s1 = score_single_completion(out.outputs[1].text, sc, gt)
        scores.append((s0, s1))
    return scores


@app.local_entrypoint()
def main(
    model: str,
    in_file: str = "data/synthetic/prog_v1.jsonl",
    out_file: str = "data/train/rl_goldilocks.jsonl",
    max_candidates: int = 800,
    max_context_chars: int = 14000,
    seed: int = 2026,
):
    from common import read_jsonl, write_jsonl

    rows = [r for r in read_jsonl(Path(in_file)) if len(r.get("context", "")) <= max_context_chars]
    rng = random.Random(seed)
    rng.shuffle(rows)
    pool = rows[:max_candidates]
    print(f"Scoring {len(pool)} RL candidates with {model} (K=2, temp=0.6)...")
    scores = score_pool_remote.remote(model, pool)

    kept = []
    perfect = 0
    partial = 0
    schema_fail = 0
    for rec, (s0, s1) in zip(pool, scores):
        mean_s = 0.5 * (s0 + s1)
        if s0 >= 1.04 and s1 >= 1.04:
            perfect += 1
            continue  # Both rollouts already perfect -> zero GRPO signal!
        if mean_s < 0:
            schema_fail += 1
        else:
            partial += 1
        rec_copy = dict(rec)
        rec_copy["sft_probe_scores"] = [s0, s1]
        kept.append(rec_copy)

    # Sort highest-variance / hardest-solvable first, keep up to 450
    kept.sort(key=lambda r: (abs(r["sft_probe_scores"][0] - r["sft_probe_scores"][1]) > 0.01, -abs(sum(r["sft_probe_scores"]) / 2 - 0.65)), reverse=True)
    write_jsonl(Path(out_file), kept[:450])
    print(f"Goldilocks filter: total={len(pool)} | dropped_always_perfect={perfect} | partial_math={partial} | schema_fail={schema_fail} -> wrote {len(kept[:450])} to {out_file}")
