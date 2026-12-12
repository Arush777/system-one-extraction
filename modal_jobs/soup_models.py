"""Idea 3b: Model Souping (Linear Weight Interpolation between SFT and GRPO checkpoints).

Merges `alpha * model_a + (1 - alpha) * model_b` in bfloat16 (e.g., 0.3 * SFT + 0.7 * GRPO)
and pushes directly to a PUBLIC Hugging Face repo. Zero training cost, ~2 minutes on Modal.

Usage:
  modal run modal_jobs/soup_models.py --model-a Arushhh/s1-extract-r002-9b \
      --model-b Arushhh/s1-extract-r003-9b --alpha 0.3 --hub-repo Arushhh/s1-extract-soup
"""
from __future__ import annotations

import os
import modal

app = modal.App("s1-soup")
image = (
    modal.Image.debian_slim(python_version="3.12")
    .pip_install("torch", "transformers", "safetensors", "pillow", "huggingface_hub[hf_transfer]")
    .env({"HF_HUB_ENABLE_HF_TRANSFER": "1"})
)
hf_cache = modal.Volume.from_name("s1-hf-cache", create_if_missing=True)
ckpts = modal.Volume.from_name("s1-checkpoints", create_if_missing=True)


@app.function(
    image=image,
    cpu=8,
    memory=65536,
    timeout=30 * 60,
    volumes={"/root/.cache/huggingface": hf_cache, "/ckpt": ckpts},
    secrets=[modal.Secret.from_name("huggingface")],
)
def soup_remote(model_a: str, model_b: str, alpha: float, out_name: str, hub_repo: str = ""):
    import os
    import torch
    from huggingface_hub import HfApi
    from transformers import AutoModelForCausalLM, AutoTokenizer

    def load(mid):
        try:
            return AutoModelForCausalLM.from_pretrained(mid, dtype=torch.bfloat16, trust_remote_code=True)
        except Exception:
            from transformers import AutoModelForImageTextToText
            return AutoModelForImageTextToText.from_pretrained(mid, dtype=torch.bfloat16, trust_remote_code=True)

    print(f"Loading A={model_a} (alpha={alpha}) and B={model_b} (1-alpha={1-alpha:.2f})...", flush=True)
    ma = load(model_a)
    mb = load(model_b)
    sa = ma.state_dict()
    sb = mb.state_dict()
    with torch.no_grad():
        for k in sa:
            if sa[k].is_floating_point():
                sa[k].mul_(alpha).add_(sb[k], alpha=(1.0 - alpha))
    ma.load_state_dict(sa)
    del mb, sb

    tok = AutoTokenizer.from_pretrained(model_b, trust_remote_code=True)
    merged_dir = f"/ckpt/{out_name}/merged"
    os.makedirs(merged_dir, exist_ok=True)
    ma.save_pretrained(merged_dir, safe_serialization=True)
    tok.save_pretrained(merged_dir)
    ckpts.commit()
    print(f"Saved souped model privately on Modal Volume -> {merged_dir}", flush=True)

    if hub_repo:
        api = HfApi(token=os.environ["HF_TOKEN"])
        api.create_repo(hub_repo, private=True, exist_ok=True)  # keep PRIVATE until explicit submission!
        api.upload_folder(folder_path=merged_dir, repo_id=hub_repo, commit_message=f"soup {alpha}*{model_a} + {1-alpha:.2f}*{model_b}")
        print(f"Pushed private HF repo -> https://huggingface.co/{hub_repo}", flush=True)
    return merged_dir


@app.local_entrypoint()
def main(model_a: str, model_b: str, out_name: str = "soup", hub_repo: str = "", alpha: float = 0.3):
    print(soup_remote.remote(model_a, model_b, alpha, out_name, hub_repo))
