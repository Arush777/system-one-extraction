"""Run a model over the practice set (or any SOB-format JSONL) through an
OpenAI-compatible endpoint, and write SOB-format response files.

Works with:
  * your vLLM server on Modal   (modal_jobs/serve_vllm.py prints the URL)
  * Gemini's OpenAI-compatible API (as a "teacher" reference score)
  * any other OpenAI-compatible endpoint

Usage:
  python scripts/predict.py --run r001_base --model Qwen/Qwen3-4B-Instruct-2507 \
      --base-url https://<you>--s1-serve-serve.modal.run/v1 --modalities text image audio

  # teacher reference with Gemini:
  python scripts/predict.py --run ref_gemini --model $TEACHER_MODEL \
      --base-url https://generativelanguage.googleapis.com/v1beta/openai/ --api-key-env GEMINI_API_KEY

Output: runs/<run>/responses/response_<run>[_image|_audio].jsonl  (SOB format)
        runs/<run>/latency.json
"""
from __future__ import annotations

import argparse
import json
import os
import statistics
import time
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor

from openai import OpenAI
from tqdm import tqdm

from common import DATA, MODALITIES, RUNS, build_messages, extract_json, parse_maybe_json, read_jsonl, write_jsonl


def build_eval_record(record: dict, candidate, model_id: str, raw: str, seconds: float, in_tok: int, out_tok: int) -> dict:
    """Same nested shape as third_party/sob/sob/common/serialization.py."""
    meta = {k: v for k, v in record.items() if k not in {"context", "question", "json_schema", "ground_truth"}}
    meta["model_id"] = model_id
    meta["difficulty"] = record.get("schema_complexity") or "unknown"
    return {
        "metadata": meta,
        "input": {
            "context": record["context"],
            "question": record["question"],
            "json_schema": parse_maybe_json(record["json_schema"]),
        },
        "output": {
            "candidate_response": candidate,
            "ground_truth": parse_maybe_json(record["ground_truth"]),
            "raw_text": raw,
        },
        "eval_info": {"input_tokens": in_tok, "output_tokens": out_tok, "seconds": seconds},
    }


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", required=True, help="run name, e.g. r003_lora_v2")
    ap.add_argument("--model", required=True, help="model name the endpoint expects")
    ap.add_argument("--base-url", required=True)
    ap.add_argument("--api-key-env", default="VLLM_API_KEY", help="env var holding the key (vLLM accepts any)")
    ap.add_argument("--modalities", nargs="+", default=["text", "image", "audio"])
    ap.add_argument("--data-dir", default=str(DATA / "practice"))
    ap.add_argument("--limit", type=int, default=None, help="only first N records per modality (smoke test)")
    ap.add_argument("--workers", type=int, default=8)
    ap.add_argument("--max-tokens", type=int, default=2048)
    ap.add_argument("--no-thinking-flag", action="store_true",
                    help="don't send chat_template_kwargs.enable_thinking=false (needed for non-vLLM APIs)")
    args = ap.parse_args()

    client = OpenAI(base_url=args.base_url, api_key=os.getenv(args.api_key_env, "EMPTY"), timeout=600)
    is_vllm = "generativelanguage" not in args.base_url and not args.no_thinking_flag

    out_dir = RUNS / args.run / "responses"
    latency = {}
    for modality in args.modalities:
        records = read_jsonl(Path(args.data_dir) / f"{modality}.jsonl")
        if args.limit:
            records = records[: args.limit]

        def call(rec: dict):
            kwargs = dict(model=args.model, messages=build_messages(rec), temperature=0.0, max_tokens=args.max_tokens)
            if is_vllm:
                # SOB runs vLLM with enable_thinking=False; do the same.
                kwargs["extra_body"] = {"chat_template_kwargs": {"enable_thinking": False}}
            t0 = time.time()
            raw, in_tok, out_tok = "", 0, 0
            for attempt in range(4):
                try:
                    resp = client.chat.completions.create(**kwargs)
                    raw = resp.choices[0].message.content or ""
                    usage = resp.usage
                    in_tok, out_tok = (usage.prompt_tokens, usage.completion_tokens) if usage else (0, 0)
                    break
                except Exception as e:  # retry transient 429/503; otherwise score 0 like real eval
                    if attempt < 3 and any(code in str(e) for code in ("429", "503", "500", "timeout")):
                        time.sleep(2.5 * (2 ** attempt))
                        continue
                    raw, in_tok, out_tok = f"__ERROR__ {e}", 0, 0
                    break
            dt = time.time() - t0
            return build_eval_record(rec, extract_json(raw), args.model, raw, round(dt, 3), in_tok, out_tok)

        with ThreadPoolExecutor(args.workers) as pool:
            rows = list(tqdm(pool.map(call, records), total=len(records), desc=modality))

        suffix = "" if modality == "text" else f"_{modality}"
        write_jsonl(out_dir / f"response_{args.run}{suffix}.jsonl", rows)
        secs = [r["eval_info"]["seconds"] for r in rows]
        errors = sum(1 for r in rows if r["output"]["raw_text"].startswith("__ERROR__"))
        latency[modality] = {
            "n": len(rows), "api_errors": errors,
            "mean_s": round(statistics.mean(secs), 3), "p95_s": round(sorted(secs)[int(0.95 * (len(secs) - 1))], 3),
            "max_s": round(max(secs), 3), "over_5s": sum(s > 5 for s in secs),
        }
        print(modality, latency[modality])

    (RUNS / args.run).mkdir(parents=True, exist_ok=True)
    (RUNS / args.run / "latency.json").write_text(json.dumps(latency, indent=2))


if __name__ == "__main__":
    main()
