"""Assemble the 100%-strict, zero-leakage Stage-2 RL pool (`data/train/rl_r009_surgical_pool.jsonl`)
for `r009` Per-Field `TLCA-GRPO` (`+strict_json_em` bonus).

Sources combined (all unseen during `r009a` & `r009b` SFT and 0.00% overlap with `dev_private_300` / `dev_private_hard_224`):
  1. `data/train/splits/neon_rl_unseen150.jsonl` (136 fresh Gemini-4-Neon unseen payslips, statements, invoices, ASR calls/meetings, email threads; seed=4444)
  2. `data/train/splits/payslips_rl_unseen120.jsonl` (120 exact-Decimal programmatic OCR payslips across 4 Indian/Tabular/US/UK layouts; seed=5552026)
  3. `data/train/rl_fresh_pool.jsonl` (fresh unseen OCR hard invoices, narration/debit-credit bank statements, micro-drills, calls, emails)
  4. `data/train/splits/liquidai_rl_unseen.jsonl` filtered STRICTLY to the 6 financial layouts (`payslip`, `invoice`, `purchase_order`, `utility_bill`, `bank_transaction_alert`, `store_receipt`)

Hard gates applied to EVERY record:
  - 0.00% ID or normalized-context SHA-256 overlap with:
      * `dev_private_300/{text,image,audio}.jsonl`
      * `dev_private_hard_224/{text,image,audio}.jsonl`
      * `dev_payslips_holdout.jsonl`
      * `practice/{text,image,audio}.jsonl`
      * `sft_r009a_full_surgical.jsonl` and `sft_r009b_surgical_pack.jsonl`
  - Recursive `strict_sob_schema_ok(json_schema)` (`additionalProperties: false` AND `required == all properties` on every object node)
  - `Draft7Validator` valid schema & valid `ground_truth`
  - Full user prompt (`context + question + json_schema`) <= 22,500 chars (~6,300 tokens) so `max_prompt_len=7168` in `train_grpo.py` NEVER truncates the trailing JSON schema.
"""
from __future__ import annotations

import hashlib
import json
import re
from collections import Counter
from pathlib import Path

from jsonschema import Draft7Validator
from build_surgical_r009 import norm_ctx, strict_sob_schema_ok
from common import build_messages, parse_maybe_json, read_jsonl, write_jsonl

ROOT = Path(__file__).resolve().parent.parent

FIN_LIQ = {
    "liquidai_payslip",
    "liquidai_invoice",
    "liquidai_purchase_order",
    "liquidai_utility_bill",
    "liquidai_bank_transaction_alert",
    "liquidai_store_receipt",
}


def extract_ctx_from_sft_user_msg(user_content: str) -> str:
    # build_messages puts context between "Document:\n" (or start) and "\n\nTask:" / "\n\nExtract" / JSON schema
    m = re.search(r"Document:\n(.*?)\n\n(?:Task|Question|Instruction|JSON Schema|Extract)", user_content, flags=re.S)
    if m:
        return m.group(1)
    return user_content


def base_record_id(rid: str) -> str:
    return re.sub(r"_rep\d+_[a-z]+$", "", str(rid or "").strip())


def main() -> None:
    forbidden_ids: set[str] = set()
    forbidden_ctx_hashes: set[str] = set()

    # 1) All eval holdout benchmarks + all 130 practice rows
    eval_files = [
        *(ROOT / "data" / "dev_private_300").glob("*.jsonl"),
        *(ROOT / "data" / "dev_private_hard_224").glob("*.jsonl"),
        *(ROOT / "data" / "practice").glob("*.jsonl"),
        ROOT / "data" / "dev_payslips_holdout.jsonl",
    ]
    for p in eval_files:
        if not p.exists():
            continue
        for r in read_jsonl(p):
            rid = base_record_id(r.get("record_id", ""))
            if rid:
                forbidden_ids.add(rid)
            ctx = r.get("context", "")
            if ctx:
                forbidden_ctx_hashes.add(hashlib.sha256(norm_ctx(ctx).encode()).hexdigest())

    eval_id_count = len(forbidden_ids)
    eval_hash_count = len(forbidden_ctx_hashes)

    # 2) All SFT rows in sft_r009a & sft_r009b (+ raw train splits backing them)
    for sft_p in (
        ROOT / "data" / "train" / "sft_r009a_full_surgical.jsonl",
        ROOT / "data" / "train" / "sft_r009b_surgical_pack.jsonl",
    ):
        for row in read_jsonl(sft_p):
            rid = base_record_id(row.get("record_id", ""))
            if rid:
                forbidden_ids.add(rid)
            msgs = row.get("messages") or []
            for m in msgs:
                if m.get("role") == "user":
                    ctx = extract_ctx_from_sft_user_msg(m.get("content", ""))
                    forbidden_ctx_hashes.add(hashlib.sha256(norm_ctx(ctx).encode()).hexdigest())

    for raw_sft_p in (
        ROOT / "data" / "synthetic" / "private_dist_neon_v1.jsonl",
        ROOT / "data" / "synthetic" / "private_dist_neon_v2.jsonl",
        ROOT / "data" / "synthetic" / "payslips_prog_v1.jsonl",
        ROOT / "data" / "train" / "splits" / "liquidai_sft.jsonl",
        ROOT / "data" / "train" / "splits" / "sob_ami_clean.jsonl",
        ROOT / "data" / "train" / "splits" / "sob_olmocr_clean.jsonl",
        ROOT / "data" / "synthetic" / "meetingbank_27b_clean_v1.jsonl",
    ):
        if not raw_sft_p.exists():
            continue
        for r in read_jsonl(raw_sft_p):
            rid = base_record_id(r.get("record_id", ""))
            if rid:
                forbidden_ids.add(rid)
            ctx = r.get("context", "")
            if ctx:
                forbidden_ctx_hashes.add(hashlib.sha256(norm_ctx(ctx).encode()).hexdigest())

    print(
        f"[gate] Loaded {eval_id_count} eval IDs ({eval_hash_count} eval hashes) and "
        f"{len(forbidden_ids)} total forbidden eval+SFT IDs ({len(forbidden_ctx_hashes)} total hashes)."
    )

    sources = [
        ("neon_rl_unseen150", read_jsonl(ROOT / "data" / "train" / "splits" / "neon_rl_unseen150.jsonl")),
        ("payslips_rl_unseen120", read_jsonl(ROOT / "data" / "train" / "splits" / "payslips_rl_unseen120.jsonl")),
        ("rl_fresh_pool", read_jsonl(ROOT / "data" / "train" / "rl_fresh_pool.jsonl")),
        (
            "liquidai_fin_rl",
            [
                r
                for r in read_jsonl(ROOT / "data" / "train" / "splits" / "liquidai_rl_unseen.jsonl")
                if r.get("layout") in FIN_LIQ
            ],
        ),
    ]

    kept: list[dict] = []
    seen_ids: set[str] = set()
    seen_hashes: set[str] = set()
    stats = Counter()

    for src_name, recs in sources:
        src_kept = 0
        for r in recs:
            rid = base_record_id(r.get("record_id", ""))
            ctx = r.get("context", "")
            ch = hashlib.sha256(norm_ctx(ctx).encode()).hexdigest()
            if not rid or not ctx:
                stats[f"{src_name}:empty"] += 1
                continue
            if rid in forbidden_ids or ch in forbidden_ctx_hashes:
                stats[f"{src_name}:overlap_sft_or_eval"] += 1
                continue
            if rid in seen_ids or ch in seen_hashes:
                stats[f"{src_name}:dup_within_rl"] += 1
                continue

            sc = parse_maybe_json(r.get("json_schema"))
            gt = parse_maybe_json(r.get("ground_truth"))
            if not isinstance(sc, dict) or not isinstance(gt, dict):
                stats[f"{src_name}:bad_json"] += 1
                continue
            if not strict_sob_schema_ok(sc):
                stats[f"{src_name}:non_strict_schema"] += 1
                continue
            try:
                Draft7Validator.check_schema(sc)
                Draft7Validator(sc).validate(gt)
            except Exception:
                stats[f"{src_name}:schema_val_fail"] += 1
                continue

            msgs = build_messages({"context": ctx, "question": r.get("question", ""), "json_schema": sc})
            user_len = sum(len(m.get("content", "")) for m in msgs)
            if user_len > 22500:
                stats[f"{src_name}:too_long_for_7168"] += 1
                continue

            clean_rec = {
                "record_id": rid,
                "context": ctx,
                "question": r.get("question", ""),
                "json_schema": sc,
                "ground_truth": gt,
                "schema_complexity": r.get("schema_complexity", "medium"),
                "source_category": r.get("source_category", "image"),
                "layout": r.get("layout", src_name),
                "rl_source": src_name,
            }
            kept.append(clean_rec)
            seen_ids.add(rid)
            seen_hashes.add(ch)
            src_kept += 1
        print(f"  + {src_name:24s}: kept {src_kept:4d} / {len(recs):4d}")

    out_path = ROOT / "data" / "train" / "rl_r009_surgical_pool.jsonl"
    write_jsonl(out_path, kept)
    print(f"\nSaved {len(kept)} strict zero-leakage RL prompts -> {out_path}")
    print("Reject breakdown:", dict(stats))
    by_layout = Counter((r["rl_source"], r["layout"]) for r in kept)
    print("Top layouts:", by_layout.most_common(20))


if __name__ == "__main__":
    main()
