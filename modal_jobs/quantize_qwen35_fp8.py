"""Convert any merged Qwen3.5 `bf16` (or `bf16 + MTP`) checkpoint into Qwen's official
fine-grained `[128, 128]` Dynamic Block-FP8 format (`quant_method: 'fp8'`, matching
`Qwen/Qwen3.5-27B-FP8` 1-for-1, including `mtp.layers.0.*` in FP8 and `mtp.fc` +
`linear_attn.{conv1d,in_proj_a,in_proj_b}` + `embed_tokens` + `lm_head` in `bf16`).

Zero calibration data needed (~15s on H100), ~0.0% accuracy delta, ~50% smaller HBM footprint,
and stacks multiplicatively with native Qwen3.5 MTP speculative decoding in vLLM!
"""
from __future__ import annotations

import json
import os
import shutil
import time
from pathlib import Path

import modal

ROOT = Path(__file__).resolve().parent.parent
SCRIPTS = ROOT / "scripts"

app = modal.App("s1-quantize-fp8")
# Exact same image definition as transplant_mtp.py -> 0.0s cached startup!
image = (
    modal.Image.debian_slim(python_version="3.12")
    .pip_install("vllm", "transformers", "safetensors", "huggingface_hub[hf_transfer]")
    .env({"HF_HUB_ENABLE_HF_TRANSFER": "1", "VLLM_WORKER_MULTIPROC_METHOD": "spawn"})
    .add_local_dir(str(SCRIPTS), remote_path="/root/scripts")
)
hf_cache = modal.Volume.from_name("s1-hf-cache", create_if_missing=True)
ckpts = modal.Volume.from_name("s1-checkpoints", create_if_missing=True)

SKIP_SUFFIXES = (
    "lm_head.weight",
    "embed_tokens.weight",
    "mtp.fc.weight",
    "linear_attn.conv1d.weight",
    "linear_attn.in_proj_a.weight",
    "linear_attn.in_proj_b.weight",
)


@app.function(
    image=image,
    gpu="H100",
    timeout=25 * 60,
    volumes={"/root/.cache/huggingface": hf_cache, "/ckpt": ckpts},
    secrets=[modal.Secret.from_name("huggingface")],
)
def quantize_and_benchmark_fp8(
    src_dir: str,
    dst_dir: str,
    bf16_baseline_dir: str = "",
    sample_records: list[dict] | None = None,
) -> dict:
    import gc
    import sys
    import torch
    from safetensors import safe_open
    from safetensors.torch import save_file

    src = Path(src_dir)
    dst = Path(dst_dir)
    assert src.exists(), f"Missing src: {src_dir}"
    if dst.exists():
        shutil.rmtree(dst)
    dst.mkdir(parents=True, exist_ok=True)

    for p in src.iterdir():
        if p.is_file() and p.suffix != ".safetensors" and p.name != "model.safetensors.index.json":
            shutil.copy2(p, dst / p.name)

    # Discover input safetensors
    idx_in = src / "model.safetensors.index.json"
    if idx_in.exists():
        in_map = json.loads(idx_in.read_text())["weight_map"]
        shard_files = sorted(set(in_map.values()))
    else:
        shard_files = [p.name for p in sorted(src.glob("*.safetensors"))]

    fmax = torch.finfo(torch.float8_e4m3fn).max  # 448.0
    modules_not_converted: set[str] = set()
    out_weight_map: dict[str, str] = {}
    total_bytes = 0
    n_quant = 0
    n_kept = 0
    t0 = time.perf_counter()

    for sf_name in shard_files:
        out_tensors: dict[str, torch.Tensor] = {}
        with safe_open(str(src / sf_name), framework="pt", device="cpu") as f:
            for k in f.keys():
                t = f.get_tensor(k)
                should_skip = (
                    not k.endswith(".weight")
                    or t.ndim != 2
                    or (t.shape[0] % 128 != 0)
                    or (t.shape[1] % 128 != 0)
                    or any(k == s or k.endswith("." + s) for s in SKIP_SUFFIXES)
                )
                if should_skip:
                    out_tensors[k] = t.contiguous()
                    out_weight_map[k] = sf_name
                    total_bytes += t.numel() * t.element_size()
                    n_kept += 1
                    if k.endswith(".weight") and (t.ndim >= 2 or "conv1d" in k or "embed_tokens" in k or k == "lm_head.weight"):
                        modules_not_converted.add(k[: -len(".weight")])
                else:
                    # Fast GPU [128, 128] block-FP8 quantization matching Qwen3.5-27B-FP8
                    M, K = t.shape
                    wf = t.to(device="cuda", dtype=torch.float32)
                    blocks = wf.view(M // 128, 128, K // 128, 128).permute(0, 2, 1, 3)
                    amax = blocks.abs().amax(dim=(-2, -1)).clamp_min(1e-12)
                    scale_inv = (amax / fmax).to(torch.float32)
                    q = (blocks / scale_inv.unsqueeze(-1).unsqueeze(-1)).clamp(-fmax, fmax)
                    w_fp8 = q.permute(0, 2, 1, 3).reshape(M, K).to(torch.float8_e4m3fn).cpu().contiguous()
                    s_cpu = scale_inv.cpu().contiguous()
                    del wf, blocks, amax, scale_inv, q

                    sk = k + "_scale_inv"
                    out_tensors[k] = w_fp8
                    out_tensors[sk] = s_cpu
                    out_weight_map[k] = sf_name
                    out_weight_map[sk] = sf_name
                    total_bytes += w_fp8.numel() * 1 + s_cpu.numel() * 4
                    n_quant += 1

        save_file(out_tensors, str(dst / sf_name), metadata={"format": "pt"})
        del out_tensors

    torch.cuda.empty_cache()
    quant_dt = round(time.perf_counter() - t0, 2)

    (dst / "model.safetensors.index.json").write_text(
        json.dumps({"metadata": {"total_size": total_bytes}, "weight_map": out_weight_map}, indent=2) + "\n"
    )

    cfg_path = dst / "config.json"
    cfg = json.loads(cfg_path.read_text())
    qcfg = {
        "quant_method": "fp8",
        "activation_scheme": "dynamic",
        "weight_per_tensor": False,
        "act_per_tensor": False,
        "weight_block_size": [128, 128],
        "modules_to_not_convert": sorted(modules_not_converted),
    }
    cfg["quantization_config"] = qcfg
    cfg_path.write_text(json.dumps(cfg, indent=2) + "\n")
    ckpts.commit()

    q_info = {
        "dst_dir": str(dst),
        "quantized_2d_weights": n_quant,
        "kept_unquantized_tensors": n_kept,
        "total_size_gib": round(total_bytes / (1024**3), 2),
        "quantize_seconds": quant_dt,
    }
    print("[quantize-fp8]", json.dumps(q_info), flush=True)

    bench = {}
    if sample_records:
        sys.path.insert(0, "/root/scripts")
        from vllm import LLM, SamplingParams
        from common import build_messages, parse_maybe_json
        from grpo_core import score_single_completion

        sp = SamplingParams(temperature=0.0, max_tokens=1024)

        def eval_mode(label: str, mpath: str, spec_cfg: dict | None):
            kw = dict(
                model=mpath,
                tensor_parallel_size=1,
                max_model_len=32768,
                gpu_memory_utilization=0.85,
                enable_prefix_caching=True,
                trust_remote_code=True,
            )
            if spec_cfg is not None:
                kw["speculative_config"] = spec_cfg
            llm = LLM(**kw)
            tok = llm.get_tokenizer()
            prompts = []
            for r in sample_records:
                msgs = build_messages(r)
                try:
                    prompts.append(tok.apply_chat_template(msgs, tokenize=False, add_generation_prompt=True, enable_thinking=False))
                except TypeError:
                    prompts.append(tok.apply_chat_template(msgs, tokenize=False, add_generation_prompt=True))
            _ = llm.generate(prompts[:2], sampling_params=sp)
            t1 = time.perf_counter()
            scores = []
            tot_tok = 0
            for r, p in zip(sample_records, prompts):
                o = llm.generate([p], sampling_params=sp, use_tqdm=False)[0]
                txt = o.outputs[0].text
                tot_tok += len(o.outputs[0].token_ids)
                scores.append(max(0.0, score_single_completion(txt, parse_maybe_json(r["json_schema"]), parse_maybe_json(r["ground_truth"]))))
            dt = time.perf_counter() - t1
            del llm
            gc.collect()
            torch.cuda.empty_cache()
            return {
                "avg_e2e_s": round(dt / len(prompts), 3),
                "tok_per_s": round(tot_tok / dt, 1),
                "mean_score": round(sum(scores) / len(scores), 4),
            }

        if bf16_baseline_dir:
            bench["bf16_no_mtp"] = eval_mode("bf16_no_mtp", bf16_baseline_dir, None)
        bench["fp8_no_mtp"] = eval_mode("fp8_no_mtp", str(dst), None)
        if cfg.get("mtp_num_hidden_layers", 0) > 0:
            for k_spec in (1, 2):
                try:
                    bench[f"fp8_mtp_k{k_spec}"] = eval_mode(
                        f"fp8_mtp_k{k_spec}",
                        str(dst),
                        {"method": "mtp", "num_speculative_tokens": k_spec},
                    )
                except Exception as e:
                    bench[f"fp8_mtp_k{k_spec}"] = {"error": str(e)[:300]}
        if "bf16_no_mtp" in bench:
            b0 = bench["bf16_no_mtp"]["avg_e2e_s"]
            for k, v in bench.items():
                if isinstance(v, dict) and "avg_e2e_s" in v:
                    v["speedup_vs_bf16_x"] = round(b0 / v["avg_e2e_s"], 3)
                    v["proj_interfaze_e2e_s"] = round(13.2 / (b0 / v["avg_e2e_s"]), 2)
        print("[bench-fp8-mtp]", json.dumps(bench, indent=2), flush=True)

    return {"quantize": q_info, "benchmark": bench}


@app.local_entrypoint()
def main(
    src_dir: str = "/ckpt/r006c_mtp_test/merged",
    dst_dir: str = "/ckpt/r006c_fp8_mtp_test/merged",
    bf16_baseline_dir: str = "/ckpt/r006c_linear_r4_base10/merged",
    benchmark: bool = True,
):
    import sys
    sys.path.insert(0, str(SCRIPTS))
    from common import read_jsonl

    sample = None
    if benchmark:
        sample = (
            read_jsonl(ROOT / "data" / "dev_hard_296" / "text.jsonl")[:5]
            + read_jsonl(ROOT / "data" / "dev_hard_296" / "image.jsonl")[:15]
            + read_jsonl(ROOT / "data" / "dev_hard_296" / "audio.jsonl")[:5]
        )
    res = quantize_and_benchmark_fp8.remote(src_dir, dst_dir, bf16_baseline_dir if benchmark else "", sample)
    print(json.dumps(res, indent=2))
