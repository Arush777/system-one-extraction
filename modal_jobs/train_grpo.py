"""Stage 2 Critic-Free RLVR on MODAL (DAPO / Dr. GRPO-Hardened GRPO with Exact SOB Verifier).

Starts from your Stage-1 SFT merged checkpoint on HF, runs fast colocated vLLM rollouts
on 1x H100, scores with the deterministic SOB verifier (scripts/grpo_core.py), merges LoRA,
and pushes to a PUBLIC Hugging Face repo.

Run (smoke test first with --max-steps 5):
    modal run modal_jobs/train_grpo.py --records-file data/train/rl_v1.jsonl \
        --base-model Arushhh/s1-extract-r002 --hub-repo Arushhh/s1-extract-r003 --run-name r003 --max-steps 100
"""
import json
import os
from pathlib import Path

import modal

SCRIPTS = Path(__file__).resolve().parent.parent / "scripts"

app = modal.App("s1-grpo")
image = (
    modal.Image.debian_slim(python_version="3.12")
    .pip_install("vllm>=0.34.0,<0.36.0", "transformers", "trl", "peft", "datasets", "accelerate", "pillow", "jsonschema", "huggingface_hub[hf_transfer]")
    .env({"HF_HUB_ENABLE_HF_TRANSFER": "1"})
    .add_local_dir(str(SCRIPTS), remote_path="/root/scripts")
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
def run_grpo(
    records: list,
    base_model: str,
    hub_repo: str,
    max_steps: int,
    lr: float,
    lora_r: int,
    num_generations: int,
    max_prompt_len: int,
    beta: float,
    run_name: str,
    use_tlca: bool = False,
):
    import sys
    sys.path.insert(0, "/root/scripts")
    from grpo_core import train_grpo

    result = train_grpo(
        records,
        base_model,
        f"/ckpt/{run_name}",
        max_steps=max_steps,
        lr=lr,
        lora_r=lora_r,
        num_generations=num_generations,
        max_prompt_len=max_prompt_len,
        beta=beta,
        use_tlca=use_tlca,
        hub_repo=hub_repo,
        run_name=run_name,
    )
    ckpts.commit()
    return result


@app.local_entrypoint()
def main(
    records_file: str,
    base_model: str,
    hub_repo: str = "",
    max_steps: int = 100,
    lr: float = 2e-5,
    lora_r: int = 16,
    num_generations: int = 8,
    max_prompt_len: int = 4096,
    beta: float = 0.01,
    run_name: str = "grpo",
    use_tlca: bool = False,
):
    with open(records_file) as f:
        records = [json.loads(line) for line in f if line.strip()]
    print(f"{len(records)} RL records -> {base_model} (steps={max_steps}, K={num_generations}, use_tlca={use_tlca})")
    res = run_grpo.remote(records, base_model, hub_repo, max_steps, lr, lora_r, num_generations, max_prompt_len, beta, run_name, use_tlca)
    print(json.dumps(res, indent=2, default=str))
