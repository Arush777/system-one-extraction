"""LoRA fine-tune on MODAL using the shared recipe in scripts/sft_core.py,
merge, and push to a PUBLIC Hugging Face repo (that is what you submit).
(Same recipe on Jarvislabs: jarvislabs/train.sh)

One-time setup:
    modal secret create huggingface HF_TOKEN=hf_xxx      # token with WRITE access
Run:
    modal run modal_jobs/train_sft.py --train-file data/train/sft_v1.jsonl \
        --base-model Qwen/Qwen3-4B-Instruct-2507 --hub-repo <hf-user>/s1-extract-r002 --run-name r002 --epochs 2

NOT YET RUN END-TO-END: do a tiny smoke run first (--max-steps 5) before a long run.
"""
import json
import os
from pathlib import Path

import modal

SCRIPTS = Path(__file__).resolve().parent.parent / "scripts"

app = modal.App("s1-train")
image = (
    modal.Image.debian_slim(python_version="3.12")
    .pip_install("torch", "transformers", "trl", "peft", "datasets", "accelerate", "liger-kernel", "pillow", "huggingface_hub[hf_transfer]")
    .env({"HF_HUB_ENABLE_HF_TRANSFER": "1", "PYTORCH_CUDA_ALLOC_CONF": "expandable_segments:True"})
    .add_local_dir(str(SCRIPTS), remote_path="/root/scripts")  # ships sft_core.py
)
hf_cache = modal.Volume.from_name("s1-hf-cache", create_if_missing=True)
ckpts = modal.Volume.from_name("s1-checkpoints", create_if_missing=True)


@app.function(
    image=image,
    gpu=os.environ.get("TRAIN_GPU", "H100"),
    timeout=4 * 60 * 60,
    volumes={"/root/.cache/huggingface": hf_cache, "/ckpt": ckpts},
    secrets=[modal.Secret.from_name("huggingface")],
)
def train(rows: list, base_model: str, hub_repo: str, epochs: float, lr: float,
          lora_r: int, max_len: int, max_steps: int, leaf_weight: float, run_name: str):
    import sys
    sys.path.insert(0, "/root/scripts")
    from sft_core import train_sft

    result = train_sft(rows, base_model, f"/ckpt/{run_name}", epochs=epochs, lr=lr, lora_r=lora_r,
                       max_len=max_len, max_steps=max_steps, leaf_weight=leaf_weight, hub_repo=hub_repo, run_name=run_name)
    ckpts.commit()
    return result


@app.local_entrypoint()
def main(train_file: str, base_model: str = "Qwen/Qwen3-4B-Instruct-2507", hub_repo: str = "",
         epochs: float = 2.0, lr: float = 1e-4, lora_r: int = 32, max_len: int = 16384,
         max_steps: int = 0, leaf_weight: float = 1.0, run_name: str = "sft"):
    with open(train_file) as f:
        rows = [json.loads(line) for line in f if line.strip()]
    print(f"{len(rows)} training rows -> {base_model} (leaf_weight={leaf_weight})")
    result = train.remote(rows, base_model, hub_repo, epochs, lr, lora_r, max_len, max_steps, leaf_weight, run_name)
    print(json.dumps(result, indent=2, default=str))
