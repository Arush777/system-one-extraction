"""Transplant Qwen/Qwen3.5-9B's 15 native Multi-Token Prediction (`mtp.*`, 226.5M bf16 params)
speculative draft tensors into a merged `Qwen3_5ForCausalLM` checkpoint (`8.9538B -> 9.1803B`)
and verify in vLLM:
  1. Loads cleanly WITHOUT speculative_config (0ms overhead if host runs plain decoding).
  2. Loads cleanly WITH native MTP speculative decoding (`speculative_config={'method': 'mtp', 'num_speculative_tokens': 1}`
     and `num_speculative_tokens=2`), measuring real sequential E2E wall-clock speedup and verifying
     bit-for-bit greedy JSON parity!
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

app = modal.App("s1-transplant-mtp")
image = (
    modal.Image.debian_slim(python_version="3.12")
    .pip_install("vllm", "transformers", "safetensors", "huggingface_hub[hf_transfer]")
    .env({"HF_HUB_ENABLE_HF_TRANSFER": "1", "VLLM_WORKER_MULTIPROC_METHOD": "spawn"})
    .add_local_dir(str(SCRIPTS), remote_path="/root/scripts")
)
hf_cache = modal.Volume.from_name("s1-hf-cache", create_if_missing=True)
ckpts = modal.Volume.from_name("s1-checkpoints", create_if_missing=True)


@app.function(
    image=image,
    cpu=8,
    memory=32768,
    timeout=20 * 60,
    volumes={"/root/.cache/huggingface": hf_cache, "/ckpt": ckpts},
    secrets=[modal.Secret.from_name("huggingface")],
)
def transplant_mtp_cpu(src_dir: str, dst_dir: str, donor_repo: str = "Qwen/Qwen3.5-9B") -> dict:
    import torch
    from huggingface_hub import hf_hub_download
    from safetensors import safe_open
    from safetensors.torch import save_file

    src = Path(src_dir)
    dst = Path(dst_dir)
    assert src.exists(), f"Missing src_dir: {src_dir}"
    if dst.exists():
        shutil.rmtree(dst)
    dst.mkdir(parents=True, exist_ok=True)

    # Copy or hardlink existing files (hardlink on same Modal volume = 0.01s and 0 extra disk!)
    for p in src.iterdir():
        if p.is_file():
            target = dst / p.name
            if p.suffix == ".safetensors":
                try:
                    os.link(p, target)
                except OSError:
                    shutil.copy2(p, target)
            else:
                shutil.copy2(p, target)

    # Fetch donor index & extract the 15 `mtp.*` tensors in pure bfloat16
    donor_idx_p = hf_hub_download(donor_repo, "model.safetensors.index.json")
    donor_idx = json.loads(Path(donor_idx_p).read_text())
    mtp_map = {k: v for k, v in donor_idx["weight_map"].items() if k.startswith("mtp.")}
    assert len(mtp_map) == 15, f"Expected 15 mtp.* keys in {donor_repo}, got {len(mtp_map)}"

    mtp_tensors = {}
    mtp_params = 0
    mtp_bytes = 0
    for shard_name in sorted(set(mtp_map.values())):
        shard_p = hf_hub_download(donor_repo, shard_name)
        with safe_open(shard_p, framework="pt", device="cpu") as f:
            for k, sn in mtp_map.items():
                if sn == shard_name:
                    t = f.get_tensor(k).to(torch.bfloat16).contiguous()
                    mtp_tensors[k] = t
                    mtp_params += t.numel()
                    mtp_bytes += t.numel() * 2

    mtp_shard_name = "model-mtp-00001-of-00001.safetensors"
    save_file(mtp_tensors, str(dst / mtp_shard_name), metadata={"format": "pt"})

    # Update or create model.safetensors.index.json
    idx_path = dst / "model.safetensors.index.json"
    if idx_path.exists():
        idx = json.loads(idx_path.read_text())
    else:
        single_st = dst / "model.safetensors"
        assert single_st.exists(), "Neither index.json nor model.safetensors found"
        wmap = {}
        tot_b = 0
        with safe_open(str(single_st), framework="pt", device="cpu") as f:
            for k in f.keys():
                wmap[k] = "model.safetensors"
                shape = f.get_slice(k).get_shape()
                n = 1
                for d in shape:
                    n *= d
                tot_b += n * 2
        idx = {"metadata": {"total_size": tot_b}, "weight_map": wmap}

    for k in sorted(mtp_tensors.keys()):
        idx["weight_map"][k] = mtp_shard_name
    idx.setdefault("metadata", {})["total_size"] = int(idx.get("metadata", {}).get("total_size", 0)) + mtp_bytes
    idx_path.write_text(json.dumps(idx, indent=2) + "\n")

    # Enable mtp_num_hidden_layers: 1 in config.json
    cfg_path = dst / "config.json"
    cfg = json.loads(cfg_path.read_text())
    cfg["mtp_num_hidden_layers"] = 1
    cfg["mtp_use_dedicated_embeddings"] = False
    if isinstance(cfg.get("text_config"), dict):
        cfg["text_config"]["mtp_num_hidden_layers"] = 1
        cfg["text_config"]["mtp_use_dedicated_embeddings"] = False
    cfg_path.write_text(json.dumps(cfg, indent=2) + "\n")

    # Count exact total params
    total_params = 0
    for sf_name in sorted(set(idx["weight_map"].values())):
        with safe_open(str(dst / sf_name), framework="pt", device="cpu") as f:
            for k in f.keys():
                shape = f.get_slice(k).get_shape()
                n = 1
                for d in shape:
                    n *= d
                total_params += n

    ckpts.commit()
    info = {
        "dst_dir": str(dst),
        "mtp_keys": len(mtp_tensors),
        "mtp_params_m": round(mtp_params / 1e6, 2),
        "total_params": total_params,
        "total_params_b": round(total_params / 1e9, 4),
    }
    print("[transplant-mtp]", json.dumps(info), flush=True)
    return info


@app.function(
    image=image,
    gpu="H100",
    timeout=20 * 60,
    volumes={"/root/.cache/huggingface": hf_cache, "/ckpt": ckpts},
    secrets=[modal.Secret.from_name("huggingface")],
)
def benchmark_mtp_vllm(base_ckpt: str, mtp_ckpt: str, sample_records: list[dict]) -> dict:
    import gc
    import sys
    import torch
    sys.path.insert(0, "/root/scripts")
    from vllm import LLM, SamplingParams
    from common import build_messages

    sp = SamplingParams(temperature=0.0, max_tokens=1024)
    report = {}

    def run_mode(label: str, model_path: str, spec_cfg: dict | None):
        kw = dict(
            model=model_path,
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
        # Warmup 2 requests
        _ = llm.generate(prompts[:2], sampling_params=sp)
        # Measure sequential E2E latency (1 request at a time, matching Interfaze's E2E speed metric!)
        t0 = time.perf_counter()
        outs = []
        tot_tok = 0
        for p in prompts:
            o = llm.generate([p], sampling_params=sp, use_tqdm=False)[0]
            outs.append(o.outputs[0].text)
            tot_tok += len(o.outputs[0].token_ids)
        dt = time.perf_counter() - t0
        del llm
        gc.collect()
        torch.cuda.empty_cache()
        return {
            "label": label,
            "avg_e2e_s": round(dt / len(prompts), 3),
            "total_s": round(dt, 2),
            "tok_per_s": round(tot_tok / dt, 1),
            "outs": outs,
        }

    base_res = run_mode("no_mtp_baseline", base_ckpt, None)
    report["no_mtp_baseline"] = {k: v for k, v in base_res.items() if k != "outs"}

    plain_mtp_res = run_mode("mtp_ckpt_no_spec_flag", mtp_ckpt, None)
    exact_plain = sum(a == b for a, b in zip(base_res["outs"], plain_mtp_res["outs"]))
    report["mtp_ckpt_no_spec_flag"] = {
        **{k: v for k, v in plain_mtp_res.items() if k != "outs"},
        "exact_match_vs_base": f"{exact_plain}/{len(sample_records)}",
    }

    for method_name in ("mtp", "qwen3_next_mtp"):
        for k_spec in (1, 2):
            tag = f"{method_name}_k{k_spec}"
            try:
                r_spec = run_mode(tag, mtp_ckpt, {"method": method_name, "num_speculative_tokens": k_spec})
                em = sum(a == b for a, b in zip(base_res["outs"], r_spec["outs"]))
                report[tag] = {
                    **{k: v for k, v in r_spec.items() if k != "outs"},
                    "speedup_x": round(base_res["avg_e2e_s"] / r_spec["avg_e2e_s"], 3),
                    "exact_match_vs_base": f"{em}/{len(sample_records)}",
                }
            except Exception as e:
                report[tag] = {"error": str(e)[:300]}
        if f"{method_name}_k1" in report and "speedup_x" in report[f"{method_name}_k1"]:
            break

    print("[benchmark-mtp]", json.dumps(report, indent=2), flush=True)
    return report


@app.local_entrypoint()
def main(
    src_dir: str = "/ckpt/r006c_linear_r4_base10/merged",
    dst_dir: str = "/ckpt/r006c_mtp_test/merged",
    donor_repo: str = "Qwen/Qwen3.5-9B",
    benchmark: bool = True,
):
    import sys
    sys.path.insert(0, str(SCRIPTS))
    from common import read_jsonl

    info = transplant_mtp_cpu.remote(src_dir, dst_dir, donor_repo)
    if benchmark:
        sample = (
            read_jsonl(ROOT / "data" / "dev_private_540" / "text.jsonl")[:5]
            + read_jsonl(ROOT / "data" / "dev_private_540" / "image.jsonl")[:15]
            + read_jsonl(ROOT / "data" / "dev_private_540" / "audio.jsonl")[:5]
        )
        bench = benchmark_mtp_vllm.remote(src_dir, dst_dir, sample)
        print(json.dumps({"transplant": info, "benchmark": bench}, indent=2))
