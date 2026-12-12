"""Stage 2 Critic-Free RLVR: DAPO / Dr. GRPO-Hardened GRPO with Exact SOB Verifiable Reward.

Recipe (from system1_post_training_guide.md & context/gpu_best_practices.md):
  - Starts from our Stage-1 SFT merged checkpoint (NEVER raw base model)
  - Critic-free group advantage with Dr. GRPO fixes (`loss_type="dr_grpo"`, `scale_rewards=False`)
    so low-variance groups don't explode gradients and wrong JSONs don't get length-bloated
  - DAPO Clip-Higher (`epsilon=0.20`, `epsilon_high=0.28`), zero/tiny KL (`beta=0.01`),
    `mask_truncated_completions=True`
  - Fast vLLM colocated rollouts (`use_vllm=True`) on 1x H100 / RTX PRO 6000
  - Lower-rank RL LoRA (`r=16`, `alpha=32`, `all-linear`, `lr=2e-5` per *LoRA Without Regret*)
  - Tiered deterministic Python SOB reward:
      * -1.00 : not valid JSON object
      * -0.80 to -0.50 : Draft-7 schema fail (small partial gradient for required-key recall,
                         still strictly worse than any schema-valid completion)
      * +0.20 + 0.75 * leaf_value_em + 0.05 * null_accuracy + 0.05 * compact_bonus : schema valid!
"""
from __future__ import annotations

import inspect
import json
import os
from typing import Any

from jsonschema import Draft7Validator

from common import build_messages, extract_json, parse_maybe_json


def flatten_leaves(value: Any, prefix: str = "") -> dict[str, Any]:
    out: dict[str, Any] = {}
    if isinstance(value, dict):
        for k, v in value.items():
            out.update(flatten_leaves(v, f"{prefix}.{k}" if prefix else k))
    elif isinstance(value, list):
        for i, v in enumerate(value):
            out.update(flatten_leaves(v, f"{prefix}[{i}]"))
    elif prefix:
        out[prefix] = value
    return out


def score_single_completion(raw_text: str, schema: dict, gt: dict) -> float:
    """Deterministic SOB-aligned verifiable reward in [-1.0, +1.05]."""
    cand = extract_json(raw_text)
    if not isinstance(cand, dict):
        return -1.0

    # Strict Draft-7 hardening gate
    try:
        Draft7Validator(schema).validate(cand)
        schema_ok = True
    except Exception:
        schema_ok = False

    if not schema_ok:
        req = set(schema.get("required") or [])
        key_recall = (len(req & set(cand.keys())) / len(req)) if req else 0.0
        return round(-0.80 + 0.30 * key_recall, 4)

    g_flat = flatten_leaves(gt)
    p_flat = flatten_leaves(cand)
    if not g_flat:
        return 1.0

    exact = 0
    null_total = 0
    null_correct = 0
    for path, gv in g_flat.items():
        pv = p_flat.get(path, "__MISSING__")
        if gv is None:
            null_total += 1
            if pv is None:
                null_correct += 1
        if pv == gv and type(pv) is not bool if isinstance(gv, (int, float)) and not isinstance(gv, bool) else (pv == gv and type(pv) is type(gv) if isinstance(gv, bool) else pv == gv):
            exact += 1

    leaf_em = exact / len(g_flat)
    null_acc = (null_correct / null_total) if null_total > 0 else 1.0

    # Small compactness bonus (no markdown fences, tight JSON -> faster E2E latency)
    stripped = raw_text.strip()
    is_clean = stripped.startswith("{") and stripped.endswith("}") and "```" not in stripped
    gt_len = max(1, len(json.dumps(gt, separators=(",", ":"))))
    compact = 1.0 if (is_clean and len(stripped) <= gt_len * 1.25) else (0.5 if is_clean else 0.0)

    return round(0.20 + 0.75 * leaf_em + 0.05 * null_acc + 0.05 * compact, 4)


def train_grpo(
    records: list[dict],
    base_model: str,
    out_dir: str,
    *,
    max_steps: int = 120,
    lr: float = 2e-5,
    lora_r: int = 16,
    num_generations: int = 8,
    max_prompt_len: int = 4096,
    max_completion_len: int = 768,
    beta: float = 0.01,
    use_vllm: bool = True,
    hub_repo: str = "",
    run_name: str = "grpo",
) -> dict:
    import torch
    from datasets import Dataset
    from peft import LoraConfig
    from transformers import AutoTokenizer
    from trl import GRPOConfig, GRPOTrainer
    from sft_core import _load_model

    torch.backends.cuda.matmul.allow_tf32 = True
    torch.backends.cudnn.allow_tf32 = True

    tok = AutoTokenizer.from_pretrained(base_model, trust_remote_code=True)
    if tok.pad_token is None:
        tok.pad_token = tok.eos_token
    tok.padding_side = "left"

    model, attn_impl = _load_model(base_model, torch)
    print(f"[grpo] loaded {base_model} with attn={attn_impl}", flush=True)

    ds_rows = []
    for rec in records:
        msgs = build_messages(rec)
        try:
            prompt_str = tok.apply_chat_template(
                msgs, tokenize=False, add_generation_prompt=True, enable_thinking=False
            )
        except TypeError:
            prompt_str = tok.apply_chat_template(
                msgs, tokenize=False, add_generation_prompt=True
            )
        # Filter to fast medium-context RL prompts so rollouts fly
        if len(prompt_str) > max_prompt_len * 4:
            continue
        ds_rows.append({
            "prompt": prompt_str,
            "schema_json": json.dumps(parse_maybe_json(rec["json_schema"])),
            "gt_json": json.dumps(parse_maybe_json(rec["ground_truth"])),
        })

    print(f"[grpo] {len(ds_rows)} RL prompts ready (from {len(records)} input records)", flush=True)
    ds = Dataset.from_list(ds_rows)

    def sob_reward_func(completions: list[str], schema_json: list[str], gt_json: list[str], **kwargs) -> list[float]:
        rewards = []
        for comp, sj, gj in zip(completions, schema_json, gt_json):
            text = comp[0]["content"] if isinstance(comp, list) and comp else str(comp)
            rewards.append(score_single_completion(text, json.loads(sj), json.loads(gj)))
        return rewards

    grpo_kwargs: dict[str, Any] = dict(
        output_dir=out_dir,
        max_steps=max_steps,
        learning_rate=lr,
        lr_scheduler_type="cosine",
        warmup_ratio=0.05,
        per_device_train_batch_size=num_generations,
        generation_batch_size=num_generations,
        gradient_accumulation_steps=2,
        num_generations=num_generations,
        max_prompt_length=max_prompt_len,
        max_completion_length=max_completion_len,
        temperature=0.8,
        beta=beta,
        epsilon=0.20,
        epsilon_high=0.28,
        loss_type="dr_grpo",
        scale_rewards=False,
        mask_truncated_completions=True,
        bf16=True,
        tf32=True,
        optim="adamw_torch_fused",
        gradient_checkpointing=True,
        gradient_checkpointing_kwargs={"use_reentrant": False},
        use_vllm=use_vllm,
        vllm_mode="colocate",
        vllm_gpu_memory_utilization=0.40,
        logging_steps=5,
        save_strategy="no",
        report_to=[],
        run_name=run_name,
    )
    sig = inspect.signature(GRPOConfig.__init__).parameters
    filtered = {k: v for k, v in grpo_kwargs.items() if k in sig}
    cfg = GRPOConfig(**filtered)

    peft_kwargs: dict[str, Any] = dict(
        r=lora_r,
        lora_alpha=2 * lora_r,
        lora_dropout=0.0,
        target_modules="all-linear",
        task_type="CAUSAL_LM",
    )
    if "exclude_modules" in inspect.signature(LoraConfig.__init__).parameters:
        peft_kwargs["exclude_modules"] = r".*(visual|vision_tower|vision_model|multi_modal_projector).*"
    peft_cfg = LoraConfig(**peft_kwargs)
    trainer = GRPOTrainer(
        model=model,
        reward_funcs=[sob_reward_func],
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

    return {"merged_dir": merged_dir, "hub_url": url, "last_logs": trainer.state.log_history[-5:]}
