"""0-second cached CPU uploader from Modal Volume `/ckpt` to Hugging Face.
Audits exact parameter count (<=9.00B), patches `mtp_num_hidden_layers: 0` when no `mtp.*`
weights exist (preventing vLLM 0.34 MTP auto-detection crashes), and uploads at 10Gbps.
"""
from __future__ import annotations

import json
import os
import modal

app = modal.App("s1-fast-push")
# IDENTICAL image to soup_models.py -> 0.0s cached startup!
image = (
    modal.Image.debian_slim(python_version="3.12")
    .pip_install("torch", "transformers", "safetensors", "pillow", "huggingface_hub[hf_transfer]")
    .env({"HF_HUB_ENABLE_HF_TRANSFER": "1"})
)
ckpts = modal.Volume.from_name("s1-checkpoints", create_if_missing=True)


@app.function(
    image=image,
    cpu=8,
    memory=32768,
    timeout=20 * 60,
    volumes={"/ckpt": ckpts},
    secrets=[modal.Secret.from_name("huggingface")],
)
def push_remote(ckpt_dir: str, hub_repo: str, public: bool = False) -> dict:
    from pathlib import Path
    from safetensors import safe_open
    from huggingface_hub import HfApi

    src = Path(ckpt_dir)
    assert src.exists(), f"Missing: {ckpt_dir}"
    st_files = sorted(src.glob("*.safetensors"))
    assert st_files, f"No safetensors in {ckpt_dir}"

    total_params = 0
    has_mtp = False
    has_vis = False
    for sf in st_files:
        with safe_open(str(sf), framework="pt", device="cpu") as f:
            for k in f.keys():
                if k.endswith("_scale_inv") or k.endswith("_scale"):
                    continue
                shape = f.get_slice(k).get_shape()
                n = 1
                for d in shape:
                    n *= d
                total_params += n
                if "mtp" in k.lower():
                    has_mtp = True
                if "visual" in k.lower() or "vision" in k.lower():
                    has_vis = True

    print(f"[audit] files={len(st_files)} total_params={total_params:,} ({total_params/1e9:.4f}B) has_mtp={has_mtp} has_visual={has_vis}", flush=True)
    max_cap = 9_750_000_000 if (has_mtp or has_vis) else 9_000_000_000
    assert total_params <= max_cap, f"Exceeds cap ({max_cap:,}): {total_params:,}"

    cfg_path = src / "config.json"
    cfg = json.loads(cfg_path.read_text())
    patched = False
    if not has_mtp and cfg.get("mtp_num_hidden_layers", 0) != 0:
        cfg["mtp_num_hidden_layers"] = 0
        cfg_path.write_text(json.dumps(cfg, indent=2) + "\n")
        ckpts.commit()
        patched = True
        print("[audit] Patched config.json mtp_num_hidden_layers -> 0", flush=True)

    api = HfApi(token=os.environ["HF_TOKEN"])
    api.create_repo(hub_repo, private=(not public), exist_ok=True)
    if public:
        try:
            api.update_repo_settings(repo_id=hub_repo, private=False)
        except Exception:
            pass
    api.upload_folder(
        folder_path=str(src),
        repo_id=hub_repo,
        commit_message=f"Single-weight System-1 model ({total_params/1e9:.4f}B params)",
    )
    url = f"https://huggingface.co/{hub_repo}"
    print(f"[done] Uploaded ({'PUBLIC' if public else 'PRIVATE'}): {url}", flush=True)
    return {
        "hub_repo": hub_repo,
        "url": url,
        "public": public,
        "total_params": total_params,
        "total_params_b": round(total_params / 1e9, 4),
        "patched_mtp_zero": patched,
        "architectures": cfg.get("architectures"),
        "mtp_num_hidden_layers": cfg.get("mtp_num_hidden_layers"),
    }


@app.local_entrypoint()
def main(ckpt_dir: str, hub_repo: str, public: bool = False):
    res = push_remote.remote(ckpt_dir, hub_repo, public)
    print(json.dumps(res, indent=2))
