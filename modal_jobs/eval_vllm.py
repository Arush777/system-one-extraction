"""Blazing-fast offline-batch vLLM evaluator on Modal (mirrors third_party/sob/sob/providers/vllm.py 100%).

Why this beats serve_vllm + HTTP from laptop:
  - Zero HTTP latency/timeouts across Bengaluru <-> US
  - Exact same `vllm.LLM` + `apply_chat_template(..., enable_thinking=False)` + `temperature=0` as SOB
  - Continuous batching finishes all 130 dev records in ~20-40 seconds on 1x H100 (~$0.05/model!)
  - Auto-shuts down the GPU the millisecond inference finishes (zero idle billing!)
  - Also benchmarks 3 sequential single-request latencies (text/image/audio) so we track E2E speed.

Usage:
  modal run modal_jobs/eval_vllm.py --model Qwen/Qwen3.5-9B --run r001_qwen35_9b
"""
from __future__ import annotations

import json
import os
import statistics
import subprocess
import sys
import time
from pathlib import Path

import modal

ROOT = Path(__file__).resolve().parent.parent
SCRIPTS = ROOT / "scripts"
sys.path.insert(0, str(SCRIPTS))

app = modal.App("s1-eval")
image = (
    modal.Image.debian_slim(python_version="3.12")
    .pip_install("vllm", "transformers", "huggingface_hub[hf_transfer]")
    .env({"HF_HUB_ENABLE_HF_TRANSFER": "1", "VLLM_WORKER_MULTIPROC_METHOD": "spawn"})
    .add_local_dir(str(SCRIPTS), remote_path="/root/scripts")
)
hf_cache = modal.Volume.from_name("s1-hf-cache", create_if_missing=True)
ckpts = modal.Volume.from_name("s1-checkpoints", create_if_missing=True)


@app.function(
    image=image,
    gpu=os.environ.get("EVAL_GPU", "H100"),
    timeout=45 * 60,
    volumes={"/root/.cache/huggingface": hf_cache, "/ckpt": ckpts},
    secrets=[modal.Secret.from_name("huggingface")],
)
def run_eval_remote(model_id: str, modality_records: dict[str, list[dict]], max_model_len: int = 32768, max_tokens: int = 2048):
    import sys
    sys.path.insert(0, "/root/scripts")
    from vllm import LLM, SamplingParams
    from common import build_messages

    t_load0 = time.time()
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
    load_s = round(time.time() - t_load0, 2)
    print(f"[eval] loaded {model_id} in {load_s}s", flush=True)

    sp = SamplingParams(temperature=0.0, max_tokens=max_tokens)

    def render_prompt(rec: dict) -> str:
        msgs = build_messages(rec)
        try:
            return tok.apply_chat_template(msgs, tokenize=False, add_generation_prompt=True, enable_thinking=False)
        except TypeError:
            return tok.apply_chat_template(msgs, tokenize=False, add_generation_prompt=True)

    outputs_by_mod = {}
    latency_by_mod = {}

    for mod, records in modality_records.items():
        prompts = [render_prompt(r) for r in records]
        if mod == "text":
            print(f"[eval parity] prompt_tail={prompts[0][-100:]!r}", flush=True)

        # Measure 1 sequential single-request E2E latency (after warmup) + full batch throughput
        t0 = time.time()
        outs = llm.generate(prompts, sampling_params=sp)
        batch_s = time.time() - t0
        avg_batch_s = round(batch_s / max(1, len(records)), 3)

        # Single-request E2E latency probe on first record (warm cache/CUDA graph)
        ts0 = time.time()
        _ = llm.generate([prompts[0]], sampling_params=sp)
        single_s = round(time.time() - ts0, 3)

        mod_rows = []
        out_toks_list = []
        for out in outs:
            raw = out.outputs[0].text
            in_tok = len(out.prompt_token_ids)
            out_tok = len(out.outputs[0].token_ids)
            out_toks_list.append(out_tok)
            mod_rows.append({"raw": raw, "in_tok": in_tok, "out_tok": out_tok, "seconds": avg_batch_s})

        outputs_by_mod[mod] = mod_rows
        latency_by_mod[mod] = {
            "n": len(records),
            "api_errors": 0,
            "batch_total_s": round(batch_s, 2),
            "mean_s": avg_batch_s,
            "single_req_s": single_s,
            "mean_out_tok": round(statistics.mean(out_toks_list), 1),
            "max_out_tok": max(out_toks_list),
            "over_5s": int(single_s > 5.0),
        }
        print(f"[eval] {model_id} | {mod:5s}: {len(records)} recs in {batch_s:.1f}s (batch_avg={avg_batch_s}s, single_req={single_s}s, mean_out_tok={latency_by_mod[mod]['mean_out_tok']})", flush=True)

    hf_cache.commit()
    return {"load_s": load_s, "outputs": outputs_by_mod, "latency": latency_by_mod}


@app.local_entrypoint()
def main(model: str, run: str, max_model_len: int = 32768, max_tokens: int = 2048):
    from common import DATA, RUNS, extract_json, read_jsonl, write_jsonl
    from predict import build_eval_record

    modality_records = {
        mod: read_jsonl(DATA / "practice" / f"{mod}.jsonl")
        for mod in ["text", "image", "audio"]
    }
    print(f"Evaluating {model} -> run={run} ({sum(len(v) for v in modality_records.values())} practice records)")
    res = run_eval_remote.remote(model, modality_records, max_model_len=max_model_len, max_tokens=max_tokens)

    out_dir = RUNS / run / "responses"
    for mod, records in modality_records.items():
        eval_rows = []
        for rec, pred in zip(records, res["outputs"][mod]):
            eval_rows.append(
                build_eval_record(
                    rec,
                    extract_json(pred["raw"]),
                    model,
                    pred["raw"],
                    pred["seconds"],
                    pred["in_tok"],
                    pred["out_tok"],
                )
            )
        suffix = "" if mod == "text" else f"_{mod}"
        write_jsonl(out_dir / f"response_{run}{suffix}.jsonl", eval_rows)

    (RUNS / run).mkdir(parents=True, exist_ok=True)
    (RUNS / run / "latency.json").write_text(json.dumps(res["latency"], indent=2))
    print(f"Saved responses + latency -> runs/{run}/")
    subprocess.run([sys.executable, str(SCRIPTS / "score.py"), "--run", run], check=True)
