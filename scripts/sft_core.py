"""The ONE SFT training recipe, shared by Modal (modal_jobs/train_sft.py) and
Jarvislabs (jarvislabs/train_jl.py), hardened with context/gpu_best_practices.md.

Key upgrades:
  - Exact `enable_thinking=False` chat-template parity (matches vLLM eval byte-for-byte!)
  - Explicit completion-only loss masking (prompt/completion text format)
  - TF32 + bf16 + Liger Kernel fused cross-entropy (40-60% less peak VRAM on Qwen3/3.5!)
  - `group_by_length=True` to eliminate pad-token FLOP waste across mixed 1K-15K docs
  - `optim="adamw_torch_fused"`, `gradient_checkpointing_kwargs={"use_reentrant": False}`
  - High-rank LoRA (`r=32`, `alpha=64`, `all-linear`, `lr=1e-4` per *LoRA Without Regret*)
  - Supports both pure CausalLM (Qwen3, Llama/Schematron) and multimodal text backbones (Qwen3.5, Gemma-4)
"""
from __future__ import annotations

import inspect
import os
from typing import Any


def format_prompt_completion(tok: Any, messages: list[dict]) -> dict[str, str]:
    """Render prompt with `enable_thinking=False` when supported by the tokenizer,
    mirroring third_party/sob/sob/providers/vllm.py byte-for-byte."""
    prompt_msgs = messages[:-1]
    answer = messages[-1]["content"]
    try:
        prompt_str = tok.apply_chat_template(
            prompt_msgs, tokenize=False, add_generation_prompt=True, enable_thinking=False
        )
    except TypeError:
        prompt_str = tok.apply_chat_template(
            prompt_msgs, tokenize=False, add_generation_prompt=True
        )
    eos = tok.eos_token or ""
    completion_str = answer if (eos and answer.endswith(eos)) else (answer + eos)
    return {"prompt": prompt_str, "completion": completion_str}


def _load_model(base_model: str, torch_mod):
    from transformers import AutoConfig, AutoModelForCausalLM

    cfg = AutoConfig.from_pretrained(base_model, trust_remote_code=True)
    # Prefer FlashAttention-2 if installed, else PyTorch SDPA
    try:
        import flash_attn  # noqa: F401
        attn_impl = "flash_attention_2"
    except Exception:
        attn_impl = "sdpa"

    kwargs = dict(dtype=torch_mod.bfloat16, attn_implementation=attn_impl, trust_remote_code=True)
    try:
        return AutoModelForCausalLM.from_pretrained(base_model, **kwargs), attn_impl
    except Exception:
        # Fallback for natively multimodal VLM architectures (e.g., Qwen3.5 / Gemma-4)
        from transformers import AutoModelForImageTextToText
        return AutoModelForImageTextToText.from_pretrained(base_model, **kwargs), attn_impl


def build_leaf_value_weights(tok: Any, label_ids: list[int], leaf_weight: float = 3.0) -> list[float]:
    """Assign `leaf_weight` to JSON leaf-value tokens and `1.0` to JSON keys & structural syntax.

    Tracks character-level JSON state over decoded completion pieces so every number,
    value-string, boolean, null, and array scalar gets upweighted while copied schema keys
    keep weight 1.0 (preserving 100% schema discipline without drowning out value gradients).
    """
    weights = [0.0] * len(label_ids)
    # Stack holds container context: 'obj_key' (expecting key or '}'), 'obj_val' (after ':'), 'arr'
    stack: list[str] = []
    in_str = False
    esc = False

    for idx, tid in enumerate(label_ids):
        if tid == -100:
            continue
        piece = tok.decode([tid], skip_special_tokens=False)
        is_val_tok = False
        for ch in piece:
            if in_str:
                if esc:
                    esc = False
                    if stack and stack[-1] in ("obj_val", "arr"):
                        is_val_tok = True
                elif ch == "\\":
                    esc = True
                elif ch == '"':
                    in_str = False
                else:
                    if stack and stack[-1] in ("obj_val", "arr"):
                        is_val_tok = True
                continue

            if ch in " \t\r\n":
                continue
            if ch == "{":
                stack.append("obj_key")
            elif ch == "[":
                stack.append("arr")
            elif ch in "}]":
                if stack:
                    stack.pop()
            elif ch == ":":
                if stack and stack[-1] == "obj_key":
                    stack[-1] = "obj_val"
            elif ch == ",":
                if stack and stack[-1] == "obj_val":
                    stack[-1] = "obj_key"
            elif ch == '"':
                in_str = True
            else:
                # Digits, minus, dot, true/false/null outside strings -> leaf value!
                if stack and stack[-1] in ("obj_val", "arr"):
                    is_val_tok = True

        weights[idx] = leaf_weight if is_val_tok else 1.0
    return weights


def train_sft(
    rows: list,
    base_model: str,
    out_dir: str,
    *,
    epochs: float = 2.0,
    lr: float = 1e-4,
    lora_r: int = 32,
    max_len: int = 16384,
    max_steps: int = 0,
    batch_size: int = 2,
    grad_accum: int = 4,
    leaf_weight: float = 1.0,
    hub_repo: str = "",
    run_name: str = "sft",
) -> dict:
    import torch
    from datasets import Dataset
    from peft import LoraConfig
    from transformers import AutoTokenizer
    from trl import SFTConfig, SFTTrainer

    # GPU best practices: TF32 + matmul precision
    torch.backends.cuda.matmul.allow_tf32 = True
    torch.backends.cudnn.allow_tf32 = True

    tok = AutoTokenizer.from_pretrained(base_model, trust_remote_code=True)
    if tok.pad_token is None:
        tok.pad_token = tok.eos_token

    formatted = [format_prompt_completion(tok, r["messages"]) for r in rows]
    # Log the exact prompt -> completion seam so smoke tests verify enable_thinking=False parity
    sample_tail = formatted[0]["prompt"][-120:]
    sample_comp = formatted[0]["completion"][:120]
    print(f"[parity check] prompt_tail={sample_tail!r}\n[parity check] completion_head={sample_comp!r}", flush=True)

    ds = Dataset.from_list(formatted)
    model, attn_impl = _load_model(base_model, torch)
    print(f"[gpu setup] model={base_model} attn={attn_impl} bs={batch_size} accum={grad_accum} eff_bs={batch_size*grad_accum}", flush=True)

    use_liger = False
    try:
        import liger_kernel  # noqa: F401
        model_type = getattr(getattr(model, "config", None), "model_type", "")
        # Only enable Liger on explicitly supported model families so Qwen3.5 VLM never crashes
        if model_type in ("llama", "qwen2", "qwen3", "mistral", "gemma2", "gemma3"):
            use_liger = True
    except Exception:
        pass
    print(f"[gpu setup] model_type={getattr(getattr(model, 'config', None), 'model_type', '?')} use_liger_kernel={use_liger}", flush=True)

    # Keep micro-batch safe on 80GB H100 if Liger isn't active on 16K sequences
    eff_bs = batch_size * grad_accum
    if not use_liger and batch_size > 1:
        batch_size = 1
        grad_accum = max(1, eff_bs)

    sft_kwargs: dict[str, Any] = dict(
        output_dir=out_dir,
        num_train_epochs=epochs,
        max_steps=max_steps if max_steps > 0 else -1,
        per_device_train_batch_size=batch_size,
        gradient_accumulation_steps=grad_accum,
        learning_rate=lr,
        lr_scheduler_type="cosine",
        warmup_ratio=0.05,
        bf16=True,
        tf32=True,
        optim="adamw_torch_fused",
        gradient_checkpointing=True,
        gradient_checkpointing_kwargs={"use_reentrant": False},
        group_by_length=True,
        dataloader_num_workers=0,
        dataloader_pin_memory=True,
        max_length=max_len,
        completion_only_loss=True,
        logging_steps=5,
        save_strategy="steps",
        save_steps=150,
        save_total_limit=2,
        report_to=[],
        run_name=run_name,
    )
    if use_liger:
        sft_kwargs["use_liger_kernel"] = True

    # Filter kwargs for installed TRL version safety
    sig = inspect.signature(SFTConfig.__init__).parameters
    filtered_kwargs = {k: v for k, v in sft_kwargs.items() if k in sig}
    cfg = SFTConfig(**filtered_kwargs)

    # Exclude unused vision tower linear layers on multimodal backbones (e.g. Qwen3.5)
    peft_kwargs: dict[str, Any] = dict(
        r=lora_r,
        lora_alpha=2 * lora_r,
        lora_dropout=0.05,
        target_modules="all-linear",
        task_type="CAUSAL_LM",
    )
    if "exclude_modules" in inspect.signature(LoraConfig.__init__).parameters:
        peft_kwargs["exclude_modules"] = r".*(visual|vision_tower|vision_model|multi_modal_projector).*"
    peft_cfg = LoraConfig(**peft_kwargs)
    trainer_cls = SFTTrainer
    if leaf_weight >= 0.0:
        import torch.nn.functional as F

        class LeafWeightedSFTTrainer(SFTTrainer):
            def __init__(self, *args, **kwargs):
                super().__init__(*args, **kwargs)
                # Tell HF Trainer our custom loss returns a per-micro-batch mean so Trainer applies
                # standard 1/gradient_accumulation_steps scaling cleanly (prevents 8x loss blowup!).
                self.model_accepts_loss_kwargs = False
                self._printed_leaf_diag = False

            def compute_loss(self, model, inputs, return_outputs=False, num_items_in_batch=None):
                labels = inputs.get("labels")
                if labels is None:
                    return super().compute_loss(model, inputs, return_outputs=return_outputs, num_items_in_batch=num_items_in_batch)
                comp_mask = inputs.get("completion_mask")
                model_inputs = {k: v for k, v in inputs.items() if k not in ("labels", "completion_mask")}
                outputs = model(**model_inputs)
                logits = outputs.logits
                shift_labels = labels[:, 1:].clone()
                if comp_mask is not None:
                    shift_labels = shift_labels.masked_fill(comp_mask[:, 1:] == 0, -100)

                bsz, seq_len = shift_labels.shape
                w_rows = [build_leaf_value_weights(tok, shift_labels[b].tolist(), leaf_weight=leaf_weight) for b in range(bsz)]
                w = torch.tensor(w_rows, device=logits.device, dtype=torch.float32)

                # Memory-safe masked & chunked CE: avoids materializing (1, 16384, 248320) fp32 logits (~30 GiB fwd+bwd)
                # for -100 prompt tokens on 16K audio/OCR sequences. Mathematically bit-identical loss & gradients.
                valid = shift_labels != -100
                if valid.any():
                    valid_logits = logits[:, :-1, :][valid]
                    valid_labels = shift_labels[valid]
                    valid_w = w[valid]
                    ce_chunks = [
                        F.cross_entropy(
                            valid_logits[s : s + 512].float(),
                            valid_labels[s : s + 512],
                            reduction="none",
                        )
                        for s in range(0, valid_logits.size(0), 512)
                    ]
                    per_tok_valid = torch.cat(ce_chunks, dim=0)
                    denom = valid_w.sum().clamp_min(1.0)
                    loss = (per_tok_valid * valid_w).sum() / denom
                else:
                    loss = logits[:, -1, :1].sum() * 0.0
                if not self._printed_leaf_diag:
                    n_leaf = int((w > 1.5).sum().item())
                    n_syn = int(((w > 0.5) & (w <= 1.5)).sum().item())
                    print(f"[leaf-weight diag] leaf_tokens({leaf_weight}x)={n_leaf} syntax_tokens(1x)={n_syn} step0_loss={loss.item():.4f}", flush=True)
                    self._printed_leaf_diag = True
                return (loss, outputs) if return_outputs else loss

        trainer_cls = LeafWeightedSFTTrainer
        print(f"[gpu setup] LeafWeightedSFTTrainer ENABLED (leaf_weight={leaf_weight}x vs key/syntax 1.0x)", flush=True)

    trainer = trainer_cls(
        model=model,
        args=cfg,
        train_dataset=ds,
        processing_class=tok,
        peft_config=peft_cfg,
    )
    trainer.train()

    merged_dir = os.path.join(out_dir, "merged")
    merged = trainer.model.merge_and_unload()
    merged.save_pretrained(merged_dir, safe_serialization=True)
    tok.save_pretrained(merged_dir)

    url = None
    if hub_repo:
        from huggingface_hub import HfApi
        api = HfApi(token=os.environ["HF_TOKEN"])
        api.create_repo(hub_repo, private=True, exist_ok=True)  # keep PRIVATE until explicit submission!
        api.upload_folder(folder_path=merged_dir, repo_id=hub_repo, commit_message=run_name)
        url = f"https://huggingface.co/{hub_repo}"
        print(f"pushed {url}", flush=True)

    return {
        "merged_dir": merged_dir,
        "hub_url": url,
        "attn_impl": attn_impl,
        "use_liger": use_liger,
        "last_logs": trainer.state.log_history[-5:],
    }
