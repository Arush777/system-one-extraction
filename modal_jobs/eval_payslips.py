"""Evaluate one or more checkpoints on any custom SOB-format holdout JSONL (default:
`data/dev_payslips_holdout.jsonl` — 30 held-out exact-Decimal OCR Payslips across 4 layouts)
using the EXACT same cached vLLM image (0s build!) and official `third_party/sob/evaluate.py`.

Usage:
  modal run modal_jobs/eval_payslips.py \
      --models "/ckpt/r006c_linear_r4_base10/merged,/ckpt/r008_sft_v4_balanced_9b/merged" \
      --labels "r006c,r008_sft"
"""
from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

import modal

ROOT = Path(__file__).resolve().parent.parent
SCRIPTS = ROOT / "scripts"
sys.path.insert(0, str(SCRIPTS))

app = modal.App("s1-eval-holdout")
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
    timeout=30 * 60,
    volumes={"/root/.cache/huggingface": hf_cache, "/ckpt": ckpts},
    secrets=[modal.Secret.from_name("huggingface")],
)
def eval_batch_remote(models: list[str], records: list[dict], max_model_len: int = 32768, max_tokens: int = 2048):
    import gc
    import torch
    sys.path.insert(0, "/root/scripts")
    from vllm import LLM, SamplingParams
    from common import build_messages

    sp = SamplingParams(temperature=0.0, max_tokens=max_tokens)
    all_outs = {}
    for mid in models:
        llm = LLM(
            model=mid,
            tensor_parallel_size=1,
            max_model_len=max_model_len,
            gpu_memory_utilization=0.88,
            enable_prefix_caching=True,
            enable_chunked_prefill=True,
            trust_remote_code=True,
        )
        tok = llm.get_tokenizer()
        prompts = []
        for r in records:
            msgs = build_messages(r)
            try:
                prompts.append(tok.apply_chat_template(msgs, tokenize=False, add_generation_prompt=True, enable_thinking=False))
            except TypeError:
                prompts.append(tok.apply_chat_template(msgs, tokenize=False, add_generation_prompt=True))
        outs = llm.generate(prompts, sampling_params=sp)
        all_outs[mid] = [
            {"raw": o.outputs[0].text, "in_tok": len(o.prompt_token_ids), "out_tok": len(o.outputs[0].token_ids)}
            for o in outs
        ]
        del llm
        gc.collect()
        torch.cuda.empty_cache()
    return all_outs


@app.local_entrypoint()
def main(models: str, labels: str, holdout: str = "data/dev_payslips_holdout.jsonl", modality: str = "image"):
    from common import extract_json, read_jsonl, write_jsonl
    from predict import build_eval_record

    m_list = [x.strip() for x in models.split(",") if x.strip()]
    l_list = [x.strip() for x in labels.split(",") if x.strip()]
    assert len(m_list) == len(l_list), "models and labels count mismatch"
    records = read_jsonl(ROOT / holdout)
    print(f"Evaluating {len(m_list)} models on {len(records)} holdout rows ({holdout})...")
    res = eval_batch_remote.remote(m_list, records)

    eval_script = ROOT / "third_party" / "sob" / "evaluate.py"
    print(f"\n{'Model':22s} | {'Val Acc':8s} | {'Tok F1':8s} | {'Schema':8s} | {'Strict EM':9s} | {'Overall_7':9s}")
    print("-" * 78)
    for mid, lab in zip(m_list, l_list):
        with tempfile.TemporaryDirectory() as td:
            td_p = Path(td)
            resp_p = td_p / f"response_{lab}_{modality}.jsonl"
            out_d = td_p / "out"
            eval_rows = [
                build_eval_record(r, extract_json(p["raw"]), mid, p["raw"], 0.2, p["in_tok"], p["out_tok"])
                for r, p in zip(records, res[mid])
            ]
            write_jsonl(resp_p, eval_rows)
            subprocess.run(
                [sys.executable, str(eval_script), str(resp_p), "--modality", modality, "--output-root", str(out_d), "--bootstrap-samples", "0"],
                check=True,
                stdout=subprocess.DEVNULL,
            )
            summ = json.loads(next(out_d.rglob("eval_summary.json")).read_text())
            m = {k: v["mean"] for k, v in summ["summary"]["overall_weighted"]["metrics"].items()}
            ov7 = sum(
                m.get(k, 0.0)
                for k in ("leaf_value_em", "value_token_f1", "schema_compliance", "hier_path_recall", "path_set_f1", "type_precision", "strict_json_em")
            ) / 7.0
            print(
                f"{lab:22s} | {m.get('leaf_value_em',0)*100:7.2f}% | {m.get('value_token_f1',0)*100:7.2f}% | "
                f"{m.get('schema_compliance',0)*100:7.2f}% | {m.get('strict_json_em',0)*100:8.2f}% | {ov7*100:8.2f}%"
            )
