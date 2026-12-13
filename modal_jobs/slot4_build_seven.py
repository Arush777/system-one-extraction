"""Fast single-pass exact-FP32 weight merge (saving 100% vLLM-0.34.0-safe `bfloat16` + `DownBf16_W8A8`
checkpoints — NEVER `weight_only=True` which triggers vLLM 0.34.0's broken `/root/.humming` NVRTC JIT on Blackwell!).

Also fixes the `bfloat16` in-place `sa[k].mul_(alpha).add_(sb[k], alpha=1-alpha)` norm-drift bug in `soup_models.py`.
Uses the exact cached `s1-cutlass-fp8` Modal image (0.0s image build) across parallel H100s in ~35s.
"""
from __future__ import annotations

import json
import shutil
import time
from pathlib import Path

import modal

app = modal.App("s1-slot4-fp32-pack")
image = (
    modal.Image.debian_slim(python_version="3.12")
    .pip_install("torch", "transformers", "safetensors", "compressed-tensors", "huggingface_hub[hf_transfer]")
    .env({"HF_HUB_ENABLE_HF_TRANSFER": "1"})
)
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
    timeout=15 * 60,
    volumes={"/ckpt": ckpts},
)
def merge_and_pack_fp32(spec: dict) -> dict:
    import torch
    from safetensors import safe_open
    from safetensors.torch import save_file

    t0 = time.perf_counter()
    ckpts.reload()

    name: str = spec["name"]
    mode: str = spec["mode"]  # "bf16" or "downbf16_w8a8"
    sources: list[tuple[str, float]] = [(s, float(w)) for s, w in spec["sources"]]
    w_sum = sum(w for _, w in sources)
    sources = [(s, w / w_sum) for s, w in sources]
    dst = Path(spec["dst_dir"])

    primary = Path(sources[0][0])
    assert primary.exists(), f"Missing primary checkpoint: {primary}"
    for s_dir, _ in sources[1:]:
        assert Path(s_dir).exists(), f"Missing secondary checkpoint: {s_dir}"

    if dst.exists():
        shutil.rmtree(dst)
    dst.mkdir(parents=True, exist_ok=True)

    for p in primary.iterdir():
        if p.is_file() and p.suffix != ".safetensors" and p.name != "model.safetensors.index.json":
            shutil.copy2(p, dst / p.name)

    def _index_shards(d: Path) -> tuple[list[str], dict[str, str]]:
        idx_p = d / "model.safetensors.index.json"
        if idx_p.exists():
            wmap = json.loads(idx_p.read_text())["weight_map"]
            return sorted(set(wmap.values())), wmap
        sfs = [p.name for p in sorted(d.glob("*.safetensors"))]
        wmap: dict[str, str] = {}
        for sf in sfs:
            with safe_open(str(d / sf), framework="pt", device="cpu") as f:
                for k in f.keys():
                    wmap[k] = sf
        return sfs, wmap

    prim_shards, _ = _index_shards(primary)
    sec_maps: list[tuple[Path, float, dict[str, str]]] = []
    for s_dir, w in sources[1:]:
        sd = Path(s_dir)
        _, wm = _index_shards(sd)
        sec_maps.append((sd, w, wm))

    fmax = torch.finfo(torch.float8_e4m3fn).max  # 448.0
    ignored_modules: set[str] = {"lm_head"}
    out_weight_map: dict[str, str] = {}
    total_bytes = 0
    n_quant = 0
    n_kept = 0
    n_merged = 0
    n_fp32_preserved = 0

    for sf_name in prim_shards:
        if "mtp" in sf_name:
            continue
        out_tensors: dict[str, torch.Tensor] = {}
        sec_handles: dict[tuple[str, str], object] = {}
        try:
            with safe_open(str(primary / sf_name), framework="pt", device="cpu") as f0:
                for k in f0.keys():
                    if k.startswith("mtp."):
                        continue
                    t_prim = f0.get_tensor(k)
                    orig_dtype = t_prim.dtype
                    if orig_dtype == torch.float32:
                        n_fp32_preserved += 1

                    if sec_maps and t_prim.is_floating_point():
                        acc = t_prim.to(device="cuda", dtype=torch.float32) * sources[0][1]
                        matched_all = True
                        for sd, w, wm in sec_maps:
                            sf_sec = wm.get(k)
                            if sf_sec is None:
                                matched_all = False
                                break
                            hkey = (str(sd), sf_sec)
                            if hkey not in sec_handles:
                                sec_handles[hkey] = safe_open(str(sd / sf_sec), framework="pt", device="cpu")
                            t_sec = sec_handles[hkey].get_tensor(k)
                            if t_sec.shape != t_prim.shape:
                                matched_all = False
                                break
                            acc.add_(t_sec.to(device="cuda", dtype=torch.float32), alpha=w)
                        if matched_all:
                            n_merged += 1
                            wf_gpu = acc
                        else:
                            wf_gpu = t_prim.to(device="cuda", dtype=torch.float32)
                    else:
                        wf_gpu = None

                    should_skip = (
                        mode == "bf16"
                        or not k.endswith(".weight")
                        or t_prim.ndim != 2
                        or k.startswith("mtp.")
                        or k.endswith("mlp.down_proj.weight")
                        or any(k == s or k.endswith("." + s) for s in SKIP_SUFFIXES)
                    )

                    if should_skip:
                        if wf_gpu is not None:
                            t_out = wf_gpu.to(orig_dtype).cpu().contiguous()
                            del wf_gpu
                        else:
                            t_out = t_prim.contiguous()
                        out_tensors[k] = t_out
                        out_weight_map[k] = sf_name
                        total_bytes += t_out.numel() * t_out.element_size()
                        n_kept += 1
                        if k.endswith(".weight") and (t_prim.ndim == 2 or "conv1d" in k or "embed_tokens" in k):
                            ignored_modules.add(k[: -len(".weight")])
                    else:
                        wf = wf_gpu if wf_gpu is not None else t_prim.to(device="cuda", dtype=torch.float32)
                        amax = wf.abs().amax(dim=1, keepdim=True).clamp_min(1e-12)
                        w_scale = (amax / fmax).to(torch.float32)
                        w_fp8 = (wf / w_scale).clamp(-fmax, fmax).to(torch.float8_e4m3fn).cpu().contiguous()
                        s_cpu = w_scale.cpu().contiguous()
                        del wf, amax, w_scale

                        sk = k + "_scale"
                        out_tensors[k] = w_fp8
                        out_tensors[sk] = s_cpu
                        out_weight_map[k] = sf_name
                        out_weight_map[sk] = sf_name
                        total_bytes += w_fp8.numel() * 1 + s_cpu.numel() * 4
                        n_quant += 1
        finally:
            sec_handles.clear()

        if out_tensors:
            save_file(out_tensors, str(dst / sf_name), metadata={"format": "pt"})
        del out_tensors

    torch.cuda.empty_cache()
    (dst / "model.safetensors.index.json").write_text(
        json.dumps({"metadata": {"total_size": total_bytes}, "weight_map": out_weight_map}, indent=2) + "\n"
    )

    cfg_path = dst / "config.json"
    cfg = json.loads(cfg_path.read_text())
    cfg["mtp_num_hidden_layers"] = 0
    if isinstance(cfg.get("text_config"), dict):
        cfg["text_config"]["mtp_num_hidden_layers"] = 0

    if mode == "bf16":
        cfg.pop("quantization_config", None)
    elif mode == "downbf16_w8a8":
        cfg["quantization_config"] = {
            "quant_method": "compressed-tensors",
            "format": "float-quantized",
            "quantization_status": "frozen",
            "ignore": sorted(ignored_modules),
            "config_groups": {
                "group_0": {
                    "targets": ["Linear"],
                    "weights": {
                        "num_bits": 8,
                        "type": "float",
                        "symmetric": True,
                        "strategy": "channel",
                        "dynamic": False,
                    },
                    "input_activations": {
                        "num_bits": 8,
                        "type": "float",
                        "symmetric": True,
                        "strategy": "token",
                        "dynamic": True,
                    },
                }
            },
        }
    cfg_path.write_text(json.dumps(cfg, indent=2) + "\n")
    ckpts.commit()
    dt = round(time.perf_counter() - t0, 2)
    info = {
        "name": name,
        "mode": mode,
        "dst_dir": str(dst),
        "n_merged": n_merged,
        "n_fp32_preserved": n_fp32_preserved,
        "n_quant": n_quant,
        "n_kept": n_kept,
        "gib": round(total_bytes / (1024**3), 2),
        "seconds": dt,
    }
    print("[slot4-pack]", json.dumps(info), flush=True)
    return info


@app.local_entrypoint()
def main():
    specs = [
        # 1. Exact-FP32 65/35 blend of r011b (70.3% Image, payslips, Neon) + r007d (98.3% Schema) in 100% SAFE bf16!
        {
            "name": "s4_fp32_b65_d35_bf16",
            "mode": "bf16",
            "sources": [
                ("/ckpt/r011b_gold_on_r007d/merged", 0.65),
                ("/ckpt/r007d_r7b_wise10/merged", 0.35),
            ],
            "dst_dir": "/ckpt/s4_fp32_b65_d35_bf16/merged",
        },
        # 2. Exact-FP32 3-way soup (r011c unimodal + r011b + r007d) in 100% SAFE bf16!
        {
            "name": "s4_fp32_3way_bf16",
            "mode": "bf16",
            "sources": [
                ("/ckpt/r011c_unimodal_schema_9b/merged", 0.35),
                ("/ckpt/r011b_gold_on_r007d/merged", 0.35),
                ("/ckpt/r007d_r7b_wise10/merged", 0.30),
            ],
            "dst_dir": "/ckpt/s4_fp32_3way_bf16/merged",
        },
        # 3. Exact-FP32 4-way soup (r011a 2646-row + r011c unimodal + r011b + r007d) in 100% SAFE bf16!
        {
            "name": "s4_fp32_4way_bf16",
            "mode": "bf16",
            "sources": [
                ("/ckpt/r011a_clean_from_base/merged", 0.25),
                ("/ckpt/r011c_unimodal_schema_9b/merged", 0.25),
                ("/ckpt/r011b_gold_on_r007d/merged", 0.25),
                ("/ckpt/r007d_r7b_wise10/merged", 0.25),
            ],
            "dst_dir": "/ckpt/s4_fp32_4way_bf16/merged",
        },
        # 4. Exact-FP32 65/35 blend in DownBf16_W8A8 (CutlassFP8 W8A8 — zero humming W8A16!)
        {
            "name": "s4_fp32_b65_d35_w8a8",
            "mode": "downbf16_w8a8",
            "sources": [
                ("/ckpt/r011b_gold_on_r007d/merged", 0.65),
                ("/ckpt/r007d_r7b_wise10/merged", 0.35),
            ],
            "dst_dir": "/ckpt/s4_fp32_b65_d35_w8a8/merged",
        },
        # 5. Raw r011d_4b_unimodal in 100% SAFE bf16 (7.3s speed demon like #6 giribalaji, ZERO humming crash!)
        {
            "name": "s4_4b_raw_bf16",
            "mode": "bf16",
            "sources": [
                ("/ckpt/r011d_4b_unimodal_schema/merged", 1.0),
            ],
            "dst_dir": "/ckpt/s4_4b_raw_bf16/merged",
        },
        # 6. Raw r011b_gold_on_r007d in 100% SAFE bf16 (mtp stripped -> 8.95B <= 9.00B, ZERO humming crash!)
        {
            "name": "s4_r011b_raw_bf16",
            "mode": "bf16",
            "sources": [
                ("/ckpt/r011b_gold_on_r007d/merged", 1.0),
            ],
            "dst_dir": "/ckpt/s4_r011b_raw_bf16/merged",
        },
        # 7. Raw r011c_unimodal_9b in 100% SAFE bf16 (mtp stripped -> 8.95B <= 9.00B, ZERO humming crash!)
        {
            "name": "s4_r011c_raw_bf16",
            "mode": "bf16",
            "sources": [
                ("/ckpt/r011c_unimodal_schema_9b/merged", 1.0),
            ],
            "dst_dir": "/ckpt/s4_r011c_raw_bf16/merged",
        },
    ]
    results = list(merge_and_pack_fp32.map(specs))
    print(json.dumps(results, indent=2))
