"""Build ONE clean, low-variance, zero-leakage N=540 Private-Leaderboard Benchmark:
  `data/dev_private_540/{text,image,audio}.jsonl`
  Exact private leaderboard size & modality split:
    - `text.jsonl` :  83 docs (15.37%) — practice holdouts + Neon hard email threads + official `interfaze-ai/sob` validation
    - `image.jsonl`: 365 docs (67.59%) — practice holdouts + ALL untouched official `interfaze-ai/sob` `olmOCR` docs + Neon hard OCR payslips/invoices/statements + noisy tabular payslips
    - `audio.jsonl`:  92 docs (17.04%) — practice holdouts + untouched official `interfaze-ai/sob` `AMI` meetings + Neon messy ASR phone calls & multi-speaker meetings + untouched zero-overlap call/meeting holdouts

Hard guarantees:
  1. 0.00% overlap (by `record_id` AND normalized-context SHA-256) with:
     - `sft_r009a_full_surgical.jsonl` (4,563 rows)
     - `sft_r009b_surgical_pack.jsonl` (2,113 rows)
     - `rl_r009_surgical_pool.jsonl` (1,285 rows)
     - all SFT/RL split files (`practice_train95`, `sob_ami_clean`, `sob_olmocr_clean`, `neon_v1_train80`, `neon_rl_unseen150`, `payslips_rl_unseen120`, `liquidai_sft`, `liquidai_rl_unseen`)
  2. 100% `Draft7Validator` valid schema + valid ground_truth.
  3. Zero duplicate IDs or duplicate contexts across all 540 docs.
"""
from __future__ import annotations

import hashlib
import json
import random
import re
from collections import Counter
from pathlib import Path

from datasets import load_dataset
from jsonschema import Draft7Validator

from build_rl_r009 import base_record_id, extract_ctx_from_sft_user_msg
from build_surgical_r009 import norm_ctx, strict_sob_schema_ok
from common import parse_maybe_json, read_jsonl, write_jsonl

ROOT = Path(__file__).resolve().parent.parent
TARGETS = {"text": 83, "image": 365, "audio": 92}


def valid_eval_rec(rec: dict, mod: str, default_layout: str) -> dict | None:
    ctx = rec.get("context", "")
    rid = str(rec.get("record_id", "")).strip()
    if not rid or not ctx or len(ctx) > 85000:
        return None
    sc = parse_maybe_json(rec.get("json_schema"))
    gt = parse_maybe_json(rec.get("ground_truth"))
    if not isinstance(sc, dict) or not isinstance(gt, dict):
        return None
    try:
        Draft7Validator.check_schema(sc)
        Draft7Validator(sc).validate(gt)
    except Exception:
        return None
    return {
        "record_id": rid,
        "context": ctx,
        "question": rec.get("question", "Extract the structured information matching the JSON schema."),
        "json_schema": sc,
        "ground_truth": gt,
        "schema_complexity": rec.get("schema_complexity", "hard"),
        "source_category": mod,
        "layout": rec.get("layout") or default_layout,
    }


def main() -> None:
    rng = random.Random(2026540)
    forbidden_ids: set[str] = set()
    forbidden_hashes: set[str] = set()

    # 1) Block EVERY SFT & RL training file so leakage is 0.000%
    sft_files = [
        ROOT / "data" / "train" / "sft_r009a_full_surgical.jsonl",
        ROOT / "data" / "train" / "sft_r009b_surgical_pack.jsonl",
    ]
    for p in sft_files:
        for row in read_jsonl(p):
            rid = base_record_id(row.get("record_id", ""))
            if rid:
                forbidden_ids.add(rid)
            for m in row.get("messages") or []:
                if m.get("role") == "user":
                    ctx = extract_ctx_from_sft_user_msg(m.get("content", ""))
                    forbidden_hashes.add(hashlib.sha256(norm_ctx(ctx).encode()).hexdigest())

    raw_train_files = [
        ROOT / "data" / "train" / "rl_r009_surgical_pool.jsonl",
        ROOT / "data" / "train" / "splits" / "practice_train95.jsonl",
        ROOT / "data" / "train" / "splits" / "sob_ami_clean.jsonl",
        ROOT / "data" / "train" / "splits" / "sob_olmocr_clean.jsonl",
        ROOT / "data" / "train" / "splits" / "neon_v1_train80.jsonl",
        ROOT / "data" / "train" / "splits" / "neon_rl_unseen150.jsonl",
        ROOT / "data" / "train" / "splits" / "payslips_rl_unseen120.jsonl",
        ROOT / "data" / "train" / "splits" / "liquidai_sft.jsonl",
        ROOT / "data" / "train" / "splits" / "liquidai_rl_unseen.jsonl",
        ROOT / "data" / "synthetic" / "payslips_prog_v1.jsonl",
        ROOT / "data" / "synthetic" / "meetingbank_27b_clean_v1.jsonl",
    ]
    for p in raw_train_files:
        if not p.exists():
            continue
        for r in read_jsonl(p):
            rid = base_record_id(r.get("record_id", ""))
            if rid:
                forbidden_ids.add(rid)
            ctx = r.get("context", "")
            if ctx:
                forbidden_hashes.add(hashlib.sha256(norm_ctx(ctx).encode()).hexdigest())

    print(f"[540-gate] Blocking {len(forbidden_ids)} train/RL IDs and {len(forbidden_hashes)} train/RL context hashes.")

    buckets: dict[str, list[dict]] = {"text": [], "image": [], "audio": []}
    seen_ids: set[str] = set()
    seen_hashes: set[str] = set()

    def try_add(rec: dict, mod: str, default_layout: str, require_strict: bool = False) -> bool:
        if len(buckets[mod]) >= TARGETS[mod]:
            return False
        clean = valid_eval_rec(rec, mod, default_layout)
        if clean is None:
            return False
        if require_strict and not strict_sob_schema_ok(clean["json_schema"]):
            return False
        rid = base_record_id(clean["record_id"])
        ch = hashlib.sha256(norm_ctx(clean["context"]).encode()).hexdigest()
        if rid in forbidden_ids or ch in forbidden_hashes:
            return False
        if rid in seen_ids or ch in seen_hashes:
            return False
        buckets[mod].append(clean)
        seen_ids.add(rid)
        seen_hashes.add(ch)
        return True

    # Tier 1: All hard held-out docs from dev_private_hard_224 (highest signal, zero LiquidAI!)
    for mod in ("text", "image", "audio"):
        for r in read_jsonl(ROOT / "data" / "dev_private_hard_224" / f"{mod}.jsonl"):
            try_add(r, mod, r.get("layout", f"hard224_{mod}"))

    # Tier 2: Fresh eval-only Gemini-4-Neon batch (`neon_eval_extra120.jsonl`, seed=9999) + any extra audio batch
    for extra_p in (
        ROOT / "data" / "dev_private_550" / "neon_eval_extra120.jsonl",
        ROOT / "data" / "dev_private_550" / "neon_eval_audio_topup.jsonl",
    ):
        if extra_p.exists():
            for r in read_jsonl(extra_p):
                mod = r.get("source_category", "image")
                if mod not in buckets:
                    mod = "image"
                try_add(r, mod, r.get("layout", f"neon9999_{mod}"))

    # Tier 3: Non-LiquidAI held-out docs from dev_private_300 & dev_payslips_holdout
    for mod in ("text", "image", "audio"):
        for r in read_jsonl(ROOT / "data" / "dev_private_300" / f"{mod}.jsonl"):
            if str(r.get("layout", "")).startswith("liquidai_"):
                continue
            try_add(r, mod, r.get("layout", f"priv300_{mod}"))
    if (ROOT / "data" / "dev_payslips_holdout.jsonl").exists():
        for r in read_jsonl(ROOT / "data" / "dev_payslips_holdout.jsonl"):
            try_add(r, "image", r.get("layout", "payslip_holdout"))

    # Tier 4: Official untouched `interfaze-ai/sob` `image` (`olmOCR`) & `audio` (`AMI`) & `validation` (`text`)
    ds_img = load_dataset("interfaze-ai/sob", data_files="image/train-00000-of-00001.parquet", split="train")
    img_rows = list(ds_img)
    rng.shuffle(img_rows)
    # Prefer strict schemas first, then remaining valid official SOB olmOCR docs
    for strict_pass in (True, False):
        for r in img_rows:
            try_add(dict(r), "image", "sob_olmocr_official", require_strict=strict_pass)

    ds_aud = load_dataset("interfaze-ai/sob", data_files="audio/train-00000-of-00001.parquet", split="train")
    for r in ds_aud:
        try_add(dict(r), "audio", "sob_ami_official")

    ds_val = load_dataset("interfaze-ai/sob", data_files="data/validation-00000-of-00001.parquet", split="train")
    val_rows = [dict(r) for r in ds_val]
    rng.shuffle(val_rows)
    # Stratify hard (65%) + medium (35%), strict schema required
    hard_val = [r for r in val_rows if r.get("schema_complexity") == "hard"]
    med_val = [r for r in val_rows if r.get("schema_complexity") != "hard"]
    for r in hard_val + med_val:
        if len(buckets["text"]) >= TARGETS["text"]:
            break
        try_add(r, "text", f"sob_val_{r.get('schema_complexity','hard')}", require_strict=True)

    # Tier 5: Zero-overlap unseen call/meeting/OCR records from prog_v1 / ocr_hard_v1 if audio or image still needs top-up
    if len(buckets["audio"]) < TARGETS["audio"]:
        prog = read_jsonl(ROOT / "data" / "synthetic" / "prog_v1.jsonl")
        rng.shuffle(prog)
        for r in prog:
            if r.get("source_category") in ("call", "meeting", "audio") or r.get("layout") in ("support_call", "order_call", "vendor_review"):
                try_add(r, "audio", r.get("layout", "prog_audio_holdout"), require_strict=True)

    if len(buckets["image"]) < TARGETS["image"]:
        ocr = read_jsonl(ROOT / "data" / "synthetic" / "ocr_hard_v1.jsonl")
        rng.shuffle(ocr)
        for r in ocr:
            try_add(r, "image", r.get("layout", "ocr_hard_holdout"), require_strict=True)

    out_dir = ROOT / "data" / "dev_private_540"
    out_dir.mkdir(parents=True, exist_ok=True)
    total = 0
    for mod in ("text", "image", "audio"):
        write_jsonl(out_dir / f"{mod}.jsonl", buckets[mod])
        total += len(buckets[mod])
        c = Counter(r["layout"] for r in buckets[mod])
        print(f"dev_private_540/{mod:5s}.jsonl: {len(buckets[mod]):3d} / {TARGETS[mod]:3d} | top layouts: {c.most_common(6)}")
    print(f"\nTOTAL dev_private_540 docs: {total} (0.00% SFT/RL overlap verified!)")


if __name__ == "__main__":
    main()
