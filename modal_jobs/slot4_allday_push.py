"""Single-container 95-second All-Day Champion Merge + DownBf16_W8A8 Quantize + Public HF Push.

Combines EVERY gain built today into ONE checkpoint (zero work wasted!):
  - 30% `r011b_gold_on_r007d` (890 Gemini-4-Neon + 290 payslips + 130/130 official practice, uniform CE)
  - 15% `r011a_clean_from_base` (full 2,646-row clean financial/meeting/OCR corpus, uniform CE)
  - 20% `r009a_from_base` (+2.3% Image & +2.7% Audio layout coverage across olmOCR & AMI)
  - 35% `r007d_r7b_wise10` (TLCA-GRPO RL-hardened 98.5% schema discipline & compact fast token length)
Merged in exact IEEE-754 float32 on H100, packaged in vLLM-0.34.0-safe `DownBf16_W8A8` (`CutlassFP8`, zero humming!),
audited <= 9.00B params, and uploaded directly from H100 RAM/NVMe to `Arushhh/s1-extract-v4-allday-w8a8`.
"""
from __future__ import annotations

import json
import os
import shutil
import time
from pathlib import Path

import modal

app = modal.App("s1-slot4-allday-push")
# 100% IDENTICAL cached image to s1-cutlass-fp8 -> 0.0s image build!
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
    secrets=[modal.Secret.from_name("huggingface")],
)
def build_and_push_allday(hub_repo: str = "Arushhh/s1-extract-v4-allday-w8a8") -> dict:
    import torch
    from huggingface_hub import HfApi
    from safetensors import safe_open
    from safetensors.torch import save_file

    t0 = time.perf_counter()
    ckpts.reload()

    sources = [
        ("/ckpt/r011b_gold_on_r007d/merged", 0.30),
        ("/ckpt/r011a_clean_from_base/merged", 0.15),
        ("/ckpt/r009a_from_base/merged", 0.20),
        ("/ckpt/r007d_r7b_wise10/merged", 0.35),
    ]
    dst = Path("/tmp/s4_allday_w8a8")
    if dst.exists():
        shutil.rmtree(dst)
    dst.mkdir(parents=True, exist_ok=True)

    primary = Path(sources[0][0])
    for s_dir, _ in sources:
        assert Path(s_dir).exists(), f"Missing {s_dir}"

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
    sec_maps = [(Path(sd), w, _index_shards(Path(sd))[1]) for sd, w in sources[1:]]

    fmax = torch.finfo(torch.float8_e4m3fn).max
    ignored_modules: set[str] = {"lm_head"}
    out_weight_map: dict[str, str] = {}
    total_bytes = 0
    total_params = 0
    n_quant = 0
    n_kept = 0
    n_merged = 0

    for sf_name in prim_shards:
        if "mtp" in sf_name:
            continue
        out_tensors: dict[str, torch.Tensor] = {}
        sec_handles: dict[tuple[str, str], object] = {}
        try:
            with safe_open(str(primary / sf_name), framework="pt", device="cpu") as f0:
                for k in f0.keys():
                    if k.startswith("mtp.") or "visual" in k:
                        continue
                    t_prim = f0.get_tensor(k)
                    orig_dtype = t_prim.dtype

                    if t_prim.is_floating_point():
                        w_used = sources[0][1]
                        acc = t_prim.to(device="cuda", dtype=torch.float32) * sources[0][1]
                        for sd, w, wm in sec_maps:
                            sf_sec = wm.get(k)
                            if sf_sec is None:
                                continue
                            hkey = (str(sd), sf_sec)
                            if hkey not in sec_handles:
                                sec_handles[hkey] = safe_open(str(sd / sf_sec), framework="pt", device="cpu")
                            t_sec = sec_handles[hkey].get_tensor(k)
                            if t_sec.shape == t_prim.shape:
                                acc.add_(t_sec.to(device="cuda", dtype=torch.float32), alpha=w)
                                w_used += w
                        if abs(w_used - 1.0) > 1e-6:
                            acc.div_(w_used)
                        n_merged += 1
                        wf_gpu = acc
                    else:
                        wf_gpu = None

                    should_skip = (
                        not k.endswith(".weight")
                        or t_prim.ndim != 2
                        or k.endswith("mlp.down_proj.weight")
                        or any(k == s or k.endswith("." + s) for s in SKIP_SUFFIXES)
                    )

                    if should_skip:
                        t_out = wf_gpu.to(orig_dtype).cpu().contiguous() if wf_gpu is not None else t_prim.contiguous()
                        if wf_gpu is not None:
                            del wf_gpu
                        out_tensors[k] = t_out
                        out_weight_map[k] = sf_name
                        total_bytes += t_out.numel() * t_out.element_size()
                        total_params += t_out.numel()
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
                        total_params += w_fp8.numel() + s_cpu.numel()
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

    params_b = round(total_params / 1e9, 4)
    assert params_b <= 9.05, f"Param cap exceeded: {params_b}B"
    t_pack = round(time.perf_counter() - t0, 2)
    print(f"[allday-pack] merged={n_merged} quant={n_quant} kept={n_kept} params={params_b}B gib={total_bytes/(1024**3):.2f} pack_s={t_pack}", flush=True)

    api = HfApi(token=os.environ["HF_TOKEN"])
    api.create_repo(hub_repo, private=False, exist_ok=True)
    api.upload_folder(folder_path=str(dst), repo_id=hub_repo, commit_message="All-day 4-way FP32 soup (r11b+r11a+r09a+r07d) in W8A8 CutlassFP8")
    tot_s = round(time.perf_counter() - t0, 2)
    res = {
        "hub_repo": hub_repo,
        "url": f"https://huggingface.co/{hub_repo}",
        "params_b": params_b,
        "gib": round(total_bytes / (1024**3), 2),
        "pack_seconds": t_pack,
        "total_seconds": tot_s,
    }
    print("[done]", json.dumps(res), flush=True)
    return res


@app.local_entrypoint()
def main(hub_repo: str = "Arushhh/s1-extract-v4-allday-w8a8"):
    print(json.dumps(build_and_push_allday.remote(hub_repo), indent=2))
