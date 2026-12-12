"""Near-Miss Field-Diff DPO/RPO training on Modal H100 (reuses cached train_sft image -> 0s build!).

All checkpoints default to PRIVATE (/ckpt/<run_name>/merged, private=True on HF if uploaded).
"""
import json
import os
from pathlib import Path

import modal

SCRIPTS = Path(__file__).resolve().parent.parent / "scripts"

app = modal.App("s1-dpo")
# IDENTICAL image definition to modal_jobs/train_sft.py -> instant cached warm start!
image = (
    modal.Image.debian_slim(python_version="3.12")
    .pip_install("torch", "transformers", "trl", "peft", "datasets", "accelerate", "liger-kernel", "pillow", "huggingface_hub[hf_transfer]")
    .env({"HF_HUB_ENABLE_HF_TRANSFER": "1"})
    .add_local_dir(str(SCRIPTS), remote_path="/root/scripts")
)
hf_cache = modal.Volume.from_name("s1-hf-cache", create_if_missing=True)
ckpts = modal.Volume.from_name("s1-checkpoints", create_if_missing=True)


@app.function(
    image=image,
    gpu=os.environ.get("TRAIN_GPU", "H100"),
    timeout=3 * 60 * 60,
    volumes={"/root/.cache/huggingface": hf_cache, "/ckpt": ckpts},
    secrets=[modal.Secret.from_name("huggingface")],
)
def train_remote(
    pairs: list,
    base_model: str,
    hub_repo: str,
    epochs: float,
    lr: float,
    beta: float,
    rpo_alpha: float,
    lora_r: int,
    max_length: int,
    max_steps: int,
    run_name: str,
):
    import sys
    sys.path.insert(0, "/root/scripts")
    from dpo_core import train_dpo

    result = train_dpo(
        pairs=pairs,
        base_model=base_model,
        out_dir=f"/ckpt/{run_name}",
        epochs=epochs,
        lr=lr,
        beta=beta,
        rpo_alpha=rpo_alpha,
        lora_r=lora_r,
        max_length=max_length,
        max_steps=max_steps,
        hub_repo=hub_repo,
        run_name=run_name,
        private=True,
    )
    ckpts.commit()
    return result


@app.local_entrypoint()
def main(
    pairs_file: str = "data/train/dpo_pairs_9b.jsonl",
    base_model: str = "/ckpt/r003s_soup_9b/merged",
    hub_repo: str = "",
    epochs: float = 1.5,
    lr: float = 2e-5,
    beta: float = 0.1,
    rpo_alpha: float = 0.25,
    lora_r: int = 32,
    max_length: int = 8192,
    max_steps: int = 0,
    run_name: str = "r005_field_diff_rpo_9b",
):
    with open(pairs_file) as f:
        pairs = [json.loads(line) for line in f if line.strip()]
    print(f"{len(pairs)} preference pairs -> {base_model} (beta={beta}, rpo_alpha={rpo_alpha}, lr={lr})")
    result = train_remote.remote(
        pairs, base_model, hub_repo, epochs, lr, beta, rpo_alpha, lora_r, max_length, max_steps, run_name
    )
    print(json.dumps(result, indent=2, default=str))
