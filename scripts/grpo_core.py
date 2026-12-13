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


def _token_f1(a: str, b: str) -> float:
    import re
    ta = re.findall(r"[a-z0-9]+", a.lower())
    tb = re.findall(r"[a-z0-9]+", b.lower())
    if not ta and not tb:
        return 1.0
    if not ta or not tb:
        return 0.0
    from collections import Counter
    ca, cb = Counter(ta), Counter(tb)
    overlap = sum((ca & cb).values())
    if overlap == 0:
        return 0.0
    return (2.0 * overlap) / (len(ta) + len(tb))


def score_components(raw_text: str, schema: dict, gt: dict, is_meeting: bool = False) -> tuple[float, float, float]:
    """GDPO-style decoupled reward components: (schema_gate, leaf_score, numeric_proximity).

    Decoupling prevents schema-pass bonus from drowning out fine-grained leaf accuracy
    differences within a group, while `numeric_proximity` gives a smooth gradient hill
    for System-1 arithmetic before exact match is achieved.
    For open-ended meeting transcripts (`is_meeting=True`), string leaves use token-F1
    so concise valid paraphrases receive smooth credit instead of harsh 0.0 penalties.
    """
    import math

    cand = extract_json(raw_text)
    if not isinstance(cand, dict):
        return (-1.0, 0.0, 0.0)

    try:
        Draft7Validator(schema).validate(cand)
        schema_ok = True
    except Exception:
        schema_ok = False

    if not schema_ok:
        req = set(schema.get("required") or [])
        key_recall = (len(req & set(cand.keys())) / len(req)) if req else 0.0
        return (round(-0.80 + 0.30 * key_recall, 4), 0.0, 0.0)

    g_flat = flatten_leaves(gt)
    p_flat = flatten_leaves(cand)
    if not g_flat:
        return (1.0, 1.0, 1.0)

    leaf_sum = 0.0
    num_total = 0
    num_prox_sum = 0.0
    for path, gv in g_flat.items():
        pv = p_flat.get(path, "__MISSING__")
        is_num_gt = isinstance(gv, (int, float)) and not isinstance(gv, bool)
        is_num_pv = isinstance(pv, (int, float)) and not isinstance(pv, bool)
        if is_num_gt:
            num_total += 1
            if is_num_pv:
                if pv == gv:
                    leaf_sum += 1.0
                    num_prox_sum += 1.0
                else:
                    denom = max(abs(float(gv)), 1.0)
                    rel_err = abs(float(pv) - float(gv)) / denom
                    # Smooth dense shaping: 1% err -> 0.82, 5% err -> 0.37, 20% err -> 0.02
                    num_prox_sum += math.exp(-20.0 * min(rel_err, 5.0))
        elif isinstance(gv, bool):
            if isinstance(pv, bool) and pv == gv:
                leaf_sum += 1.0
        elif is_meeting and isinstance(gv, str) and isinstance(pv, str):
            leaf_sum += 1.0 if pv == gv else _token_f1(pv, gv)
        else:
            if pv == gv:
                leaf_sum += 1.0

    leaf_em = leaf_sum / len(g_flat)
    num_prox = (num_prox_sum / num_total) if num_total > 0 else leaf_em

    stripped = raw_text.strip()
    is_clean = stripped.startswith("{") and stripped.endswith("}") and "```" not in stripped
    schema_score = 1.0 if is_clean else 0.85
    return (round(schema_score, 4), round(leaf_em, 4), round(num_prox, 4))


def parse_json_leaf_spans(text: str) -> list[tuple[int, int, str, Any]]:
    """Deterministic recursive-descent JSON parser returning exact (start, end, leaf_path, value)
    character spans for every leaf scalar in `text`. Returns [] if `text` is not valid JSON."""
    n = len(text)
    dec = json.JSONDecoder()
    spans: list[tuple[int, int, str, Any]] = []

    def skip_ws(i: int) -> int:
        while i < n and text[i] in " \t\r\n":
            i += 1
        return i

    def parse_val(i: int, path: str) -> int:
        i = skip_ws(i)
        if i >= n:
            raise ValueError("EOF")
        ch = text[i]
        if ch == "{":
            i = skip_ws(i + 1)
            if i < n and text[i] == "}":
                return i + 1
            while True:
                i = skip_ws(i)
                if i >= n or text[i] != '"':
                    raise ValueError("expected key")
                key, i = dec.raw_decode(text, i)
                i = skip_ws(i)
                if i >= n or text[i] != ":":
                    raise ValueError("expected :")
                child_path = f"{path}.{key}" if path else str(key)
                i = parse_val(i + 1, child_path)
                i = skip_ws(i)
                if i < n and text[i] == ",":
                    i += 1
                    continue
                if i < n and text[i] == "}":
                    return i + 1
                raise ValueError("expected , or }")
        elif ch == "[":
            i = skip_ws(i + 1)
            if i < n and text[i] == "]":
                return i + 1
            idx = 0
            while True:
                i = parse_val(i, f"{path}[{idx}]")
                idx += 1
                i = skip_ws(i)
                if i < n and text[i] == ",":
                    i += 1
                    continue
                if i < n and text[i] == "]":
                    return i + 1
                raise ValueError("expected , or ]")
        else:
            val, end = dec.raw_decode(text, i)
            if path:
                spans.append((i, end, path, val))
            return end

    try:
        start = skip_ws(0)
        if start >= n or text[start] != "{":
            return []
        end = parse_val(start, "")
        if skip_ws(end) != n:
            return []
        return spans
    except Exception:
        return []


def compute_leaf_reward(pv: Any, gv: Any, is_meeting: bool = False) -> float:
    """Exact per-leaf reward in [0, 1] with smooth numeric proximity / meeting token-F1 shaping."""
    import math
    is_num_gt = isinstance(gv, (int, float)) and not isinstance(gv, bool)
    is_num_pv = isinstance(pv, (int, float)) and not isinstance(pv, bool)
    if is_num_gt:
        if is_num_pv:
            if pv == gv:
                return 1.0
            denom = max(abs(float(gv)), 1.0)
            rel_err = abs(float(pv) - float(gv)) / denom
            return 0.30 * math.exp(-20.0 * min(rel_err, 5.0))
        return 0.0
    if isinstance(gv, bool):
        return 1.0 if (isinstance(pv, bool) and pv == gv) else 0.0
    if is_meeting and isinstance(gv, str) and isinstance(pv, str):
        return 1.0 if pv == gv else _token_f1(pv, gv)
    return 1.0 if pv == gv else 0.0


def build_tlca_token_advantages(
    tok: Any,
    completion_ids_list: list[list[int]],
    completion_masks_list: list[list[int]],
    seq_advantages: list[float],
    schemas: list[dict],
    gts: list[dict],
    is_meetings: list[bool],
    num_generations: int,
) -> list[list[float]]:
    """Per-Field Token-Level Credit Assignment (TLCA-GRPO; ARG arXiv:2612.11646 / SLCA-GRPO).

    For each group of `num_generations` rollouts of the same prompt:
      - Schema-failed rollouts receive the sequence-level negative advantage on all completion tokens.
      - Schema-valid rollouts route each leaf field's Dr. GRPO advantage `A_{i,f} = r_{i,f} - mean_j(r_{j,f})`
        STRICTLY to that leaf value's token span, while JSON keys/braces/syntax tokens receive ONLY the
        decoupled schema-gate advantage `0.35 * (r_schema[i] - mean_j(r_schema))`.
    Eliminates cross-field credit leakage (1 wrong number no longer penalizes 11 correct fields or braces!).
    """
    B = len(completion_ids_list)
    T = len(completion_ids_list[0]) if B else 0
    out_adv = [[0.0] * T for _ in range(B)]

    for g_start in range(0, B, num_generations):
        g_end = min(B, g_start + num_generations)
        g_size = g_end - g_start
        if g_size <= 0:
            continue

        sc = schemas[g_start]
        gt = gts[g_start]
        is_m = is_meetings[g_start]
        g_flat = flatten_leaves(gt)

        # Decode each rollout, parse spans, and compute per-field, schema, & strict_json_em rewards
        rollout_meta = []
        schema_rewards = []
        strict_rewards = []
        field_rewards: dict[str, list[float]] = {p: [] for p in g_flat}

        for idx in range(g_start, g_end):
            ids = completion_ids_list[idx]
            mask = completion_masks_list[idx]
            active_len = sum(1 for m in mask if m > 0)
            active_ids = ids[:active_len]

            # Build per-token character spans using incremental decode (BPE/byte-fallback safe)
            tok_spans: list[tuple[int, int]] = []
            full_text = ""
            for t_idx in range(active_len):
                # Decode prefix up to t_idx+1 to get exact boundary without UTF-8 replacement glitches
                next_text = tok.decode(active_ids[: t_idx + 1], skip_special_tokens=True)
                tok_spans.append((len(full_text), len(next_text)))
                full_text = next_text

            s_gate, l_em, _ = score_components(full_text, sc, gt, is_meeting=is_m)
            schema_rewards.append(s_gate)
            is_strict = 1.0 if (s_gate > 0 and l_em >= 0.9999) else 0.0
            strict_rewards.append(is_strict)

            spans = parse_json_leaf_spans(full_text) if s_gate > 0 else []
            span_by_path = {p: (cs, ce, val) for cs, ce, p, val in spans}
            for p, gv in g_flat.items():
                if s_gate > 0 and p in span_by_path:
                    r_f = compute_leaf_reward(span_by_path[p][2], gv, is_meeting=is_m)
                else:
                    r_f = 0.0
                field_rewards[p].append(r_f)

            rollout_meta.append((idx, active_len, tok_spans, s_gate, is_strict, spans))

        mean_schema = sum(schema_rewards) / g_size
        mean_strict = sum(strict_rewards) / g_size
        mean_field = {p: sum(vals) / g_size for p, vals in field_rewards.items()}

        for local_i, (idx, active_len, tok_spans, s_gate, is_strict, spans) in enumerate(rollout_meta):
            if s_gate <= 0 or not spans:
                # Schema-fail rollout: apply sequence-level advantage cleanly across active tokens
                a_seq = float(seq_advantages[idx])
                for t in range(active_len):
                    out_adv[idx][t] = a_seq
                continue

            # Schema-valid rollout: syntax tokens get decoupled schema-gate advantage
            a_syntax = 0.35 * (s_gate - mean_schema)
            # 7th SOB metric bonus (`strict_json_em` = 1/7 of Overall_7 on Interfaze leaderboard!)
            a_strict_bonus = 0.30 * (is_strict - mean_strict)
            row = [0.0] * T
            for t in range(active_len):
                row[t] = a_syntax

            # Route each leaf field's Dr. GRPO advantage + strict_json_em bonus strictly to value tokens
            for cs, ce, path, val in spans:
                if path not in g_flat:
                    continue
                r_f = compute_leaf_reward(val, g_flat[path], is_meeting=is_m)
                a_f = (r_f - mean_field[path]) + a_strict_bonus
                for t in range(active_len):
                    ts, te = tok_spans[t]
                    if te > cs and ts < ce:
                        row[t] = a_f

            out_adv[idx] = row

    return out_adv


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
    use_tlca: bool = False,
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
            "is_meeting": rec.get("source_category") == "meeting" or "meeting" in str(rec.get("layout", "")).lower(),
        })

    print(f"[grpo] {len(ds_rows)} RL prompts ready (from {len(records)} input records)", flush=True)
    ds = Dataset.from_list(ds_rows)

    def _comp_text(comp):
        return comp[0]["content"] if isinstance(comp, list) and comp else str(comp)

    def schema_gate_reward(completions: list[str], schema_json: list[str], gt_json: list[str], is_meeting: list[bool], **kwargs) -> list[float]:
        return [score_components(_comp_text(c), json.loads(sj), json.loads(gj), is_meeting=im)[0] for c, sj, gj, im in zip(completions, schema_json, gt_json, is_meeting)]

    def leaf_em_reward(completions: list[str], schema_json: list[str], gt_json: list[str], is_meeting: list[bool], **kwargs) -> list[float]:
        return [score_components(_comp_text(c), json.loads(sj), json.loads(gj), is_meeting=im)[1] for c, sj, gj, im in zip(completions, schema_json, gt_json, is_meeting)]

    def numeric_prox_reward(completions: list[str], schema_json: list[str], gt_json: list[str], is_meeting: list[bool], **kwargs) -> list[float]:
        return [score_components(_comp_text(c), json.loads(sj), json.loads(gj), is_meeting=im)[2] for c, sj, gj, im in zip(completions, schema_json, gt_json, is_meeting)]

    grpo_kwargs: dict[str, Any] = dict(
        output_dir=out_dir,
        max_steps=max_steps,
        learning_rate=lr,
        lr_scheduler_type="cosine",
        warmup_ratio=0.05,
        per_device_train_batch_size=2,
        generation_batch_size=num_generations,
        gradient_accumulation_steps=max(2, num_generations),
        num_generations=num_generations,
        max_prompt_length=max_prompt_len,
        max_completion_length=max_completion_len,
        temperature=0.8,
        beta=beta,
        epsilon=0.20,
        epsilon_high=0.28,
        loss_type="dr_grpo",
        scale_rewards=False,
        reward_weights=[0.35, 1.0, 0.25],
        mask_truncated_completions=True,
        bf16=True,
        tf32=True,
        optim="adamw_torch_fused",
        gradient_checkpointing=True,
        gradient_checkpointing_kwargs={"use_reentrant": False},
        use_vllm=use_vllm,
        vllm_mode="colocate",
        vllm_gpu_memory_utilization=0.35,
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
    has_vision = any("visual" in n or "vision" in n for n, _ in model.named_modules())
    if has_vision and "exclude_modules" in inspect.signature(LoraConfig.__init__).parameters:
        peft_kwargs["exclude_modules"] = r".*(visual|vision_tower|vision_model|multi_modal_projector).*"
    peft_cfg = LoraConfig(**peft_kwargs)
    trainer_cls = GRPOTrainer
    if use_tlca:
        class TokenCreditGRPOTrainer(GRPOTrainer):
            """Exact Per-Field Token-Level Credit Assignment GRPO (TLCA-GRPO).

            Leverages TRL 1.20's native `(B, T)` advantages tensor inside `_compute_loss`
            to assign each leaf field's Dr. GRPO advantage strictly to its value token span
            while keeping JSON syntax/key tokens gated purely by `schema_gate`.
            """
            def __init__(self, *args, **kwargs):
                super().__init__(*args, **kwargs)
                self._printed_tlca_diag = False

            def _generate_and_score_completions(self, inputs):
                out = super()._generate_and_score_completions(inputs)
                comp_ids = out["completion_ids"]
                comp_mask = out["completion_mask"]
                seq_adv = out["advantages"]
                if seq_adv.dim() == 1 and comp_ids.size(0) == len(inputs):
                    schemas = [json.loads(x["schema_json"]) for x in inputs]
                    gts = [json.loads(x["gt_json"]) for x in inputs]
                    is_ms = [bool(x.get("is_meeting", False)) for x in inputs]
                    tok_adv = build_tlca_token_advantages(
                        tok=self.processing_class,
                        completion_ids_list=comp_ids.detach().cpu().tolist(),
                        completion_masks_list=comp_mask.detach().cpu().tolist(),
                        seq_advantages=seq_adv.detach().float().cpu().tolist(),
                        schemas=schemas,
                        gts=gts,
                        is_meetings=is_ms,
                        num_generations=self.num_generations,
                    )
                    tok_adv_t = torch.tensor(tok_adv, device=seq_adv.device, dtype=seq_adv.dtype)
                    out["advantages"] = tok_adv_t
                    if not self._printed_tlca_diag:
                        nz = int((tok_adv_t.abs() > 1e-4).sum().item())
                        tot = int(comp_mask.sum().item())
                        print(
                            f"[TLCA-GRPO diag] active_token_adv_shape={tuple(tok_adv_t.shape)} "
                            f"nonzero_tok={nz}/{tot} min={tok_adv_t.min().item():.3f} max={tok_adv_t.max().item():.3f}",
                            flush=True,
                        )
                        self._printed_tlca_diag = True
                return out

            def _compute_loss(self, model, inputs):
                # When TRL splits a generation batch into smaller micro-batches, it trims
                # `completion_ids` to each micro-batch's max completion length; slice (B, T)
                # per-token advantages to match `completion_ids.size(1)` cleanly!
                adv = inputs.get("advantages")
                comp_ids = inputs.get("completion_ids")
                if adv is not None and comp_ids is not None and adv.dim() == 2 and adv.size(1) != comp_ids.size(1):
                    inputs = dict(inputs)
                    inputs["advantages"] = adv[:, : comp_ids.size(1)]
                return super()._compute_loss(model, inputs)

        trainer_cls = TokenCreditGRPOTrainer
        print("[grpo] TokenCreditGRPOTrainer (TLCA-GRPO) ENABLED!", flush=True)

    trainer = trainer_cls(
        model=model,
        reward_funcs=[schema_gate_reward, leaf_em_reward, numeric_prox_reward],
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
