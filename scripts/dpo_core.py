"""Near-Miss Field-Diff DPO/RPO trainer (Stage-2/3 preference optimization).

First-principles rationale:
  When `chosen` (exact GT or perfect rollout) and `rejected` (our model's own
  on-policy near-miss rollout with 0.50-0.95 leaf EM) share ~85% of their JSON
  keys and easy leaf tokens, the DPO log-ratio difference
      log pi(y+|x) - log pi(y-|x)
  algebraically cancels shared tokens and concentrates gradient directly onto
  the exact digits, nulls, dates, and closing braces where the model errs.
  Adding an SFT/RPO anchor term prevents probability drift on y+.
"""
from __future__ import annotations

import inspect
import json
import os
import time
from pathlib import Path

from sft_core import _load_model


def _format_prompt(tok, messages: list[dict]) -> str:
    try:
        return tok.apply_chat_template(
            messages, tokenize=False, add_generation_prompt=True, enable_thinking=False
        )
    except TypeError:
        return tok.apply_chat_template(
            messages, tokenize=False, add_generation_prompt=True
        )


def train_dpo(
    pairs: list[dict],
    base_model: str,
    out_dir: str,
    epochs: float = 1.5,
    lr: float = 2e-5,
    beta: float = 0.1,
    rpo_alpha: float = 0.25,
    lora_r: int = 32,
    max_length: int = 8192,
    max_prompt_length: int = 7168,
    max_steps: int = 0,
    hub_repo: str = "",
    run_name: str = "dpo",
    private: bool = True,
) -> dict:
    import torch
    from datasets import Dataset
    from peft import LoraConfig
    from transformers import AutoTokenizer
    from trl import DPOConfig, DPOTrainer

    torch.backends.cuda.matmul.allow_tf32 = True
    torch.backends.cudnn.allow_tf32 = True

    t0 = time.time()
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)

    tok = AutoTokenizer.from_pretrained(base_model, trust_remote_code=True)
    if tok.pad_token is None:
        tok.pad_token = tok.eos_token
    tok.padding_side = "left"

    # Build pre-templated (prompt, chosen, rejected) dataset so enable_thinking=False
    # matches vLLM inference byte-for-byte.
    ds_rows = []
    eos = tok.eos_token or ""
    for p in pairs:
        prompt_str = p.get("prompt") or _format_prompt(tok, p["prompt_messages"])
        chosen_str = p["chosen"]
        rejected_str = p["rejected"]
        if eos and not chosen_str.endswith(eos):
            chosen_str = chosen_str + eos
        if eos and not rejected_str.endswith(eos):
            rejected_str = rejected_str + eos
        ds_rows.append(
            {
                "prompt": prompt_str,
                "chosen": chosen_str,
                "rejected": rejected_str,
            }
        )

    ds = Dataset.from_list(ds_rows)
    print(f"[dpo] built dataset: {len(ds)} pairs -> {base_model}", flush=True)

    model, attn_impl = _load_model(base_model, torch)
    print(f"[dpo] loaded model with attn={attn_impl}", flush=True)
    model.config.use_cache = False

    # Exclude any vision-tower linear layers if present
    has_vision = any("visual" in n or "vision" in n for n, _ in model.named_modules())
    lora_kwargs = dict(
        r=lora_r,
        lora_alpha=lora_r * 2,
        lora_dropout=0.05,
        bias="none",
        task_type="CAUSAL_LM",
        target_modules="all-linear",
    )
    if has_vision:
        lora_kwargs["exclude_modules"] = [r".*visual.*", r".*vision.*"]
    peft_cfg = LoraConfig(**lora_kwargs)

    # Adapt cleanly across TRL 0.x and TRL 1.x DPOConfig signatures
    sig = inspect.signature(DPOConfig.__init__).parameters
    cfg_kwargs = dict(
        output_dir=str(out / "checkpoints"),
        per_device_train_batch_size=1,
        gradient_accumulation_steps=16,
        num_train_epochs=epochs,
        max_steps=max_steps if max_steps > 0 else -1,
        learning_rate=lr,
        lr_scheduler_type="cosine",
        bf16=True,
        tf32=True,
        optim="adamw_torch_fused",
        gradient_checkpointing=True,
        gradient_checkpointing_kwargs={"use_reentrant": False},
        beta=beta,
        logging_steps=5,
        save_strategy="no",
        report_to="none",
        seed=2026,
        remove_unused_columns=False,
    )
    if "warmup_ratio" in sig:
        cfg_kwargs["warmup_ratio"] = 0.08
    elif "warmup_steps" in sig:
        cfg_kwargs["warmup_steps"] = max(5, int(len(ds) * epochs / 16 * 0.08))
    if "max_length" in sig:
        cfg_kwargs["max_length"] = max_length
    if "max_prompt_length" in sig:
        cfg_kwargs["max_prompt_length"] = max_prompt_length
    if "rpo_alpha" in sig:
        cfg_kwargs["rpo_alpha"] = rpo_alpha
    elif "loss_type" in sig and "loss_weights" in sig:
        cfg_kwargs["loss_type"] = ["sigmoid", "sft"]
        cfg_kwargs["loss_weights"] = [1.0, rpo_alpha]
    if "precompute_ref_log_probs" in sig:
        cfg_kwargs["precompute_ref_log_probs"] = False

    print(f"[dpo] DPOConfig args: {sorted(cfg_kwargs.keys())}", flush=True)
    cfg = DPOConfig(**cfg_kwargs)

    trainer_sig = inspect.signature(DPOTrainer.__init__).parameters
    trainer_kwargs = dict(
        model=model,
        ref_model=None,  # PEFT adapter disable gives exact in-place ref_model at 0 extra VRAM
        args=cfg,
        train_dataset=ds,
        peft_config=peft_cfg,
    )
    if "processing_class" in trainer_sig:
        trainer_kwargs["processing_class"] = tok
    else:
        trainer_kwargs["tokenizer"] = tok

    trainer = DPOTrainer(**trainer_kwargs)
    train_res = trainer.train()
    metrics = getattr(train_res, "metrics", {})

    # Merge LoRA into base weights and save privately to /ckpt/<run>/merged
    merged = trainer.model.merge_and_unload()
    merged_dir = out / "merged"
    merged.save_pretrained(str(merged_dir), safe_serialization=True)
    tok.save_pretrained(str(merged_dir))
    if hub_repo:
        from huggingface_hub import HfApi
        api = HfApi()
        api.create_repo(hub_repo, exist_ok=True, private=private)
        api.upload_folder(folder_path=str(merged_dir), repo_id=hub_repo, commit_message=f"DPO/RPO {run_name}")

    return {
        "run_name": run_name,
        "base_model": base_model,
        "num_pairs": len(ds),
        "merged_dir": str(merged_dir),
        "hub_repo": hub_repo,
        "private": private,
        "train_metrics": metrics,
        "elapsed_s": round(time.time() - t0, 1),
    }
