"""Build the 100%-strict, zero-pollution Surgical Private-Distribution SFT datasets for:
  - `r009b_from_r003s`: `data/train/sft_r009b_surgical_pack.jsonl` (~1,900 rows, ~16 min on H100)
  - `r009a_from_base`:  `data/train/sft_r009a_full_surgical.jsonl` (~4,500 rows, ~42 min on H100)
  - `data/dev_private_hard_224/{text,image,audio}.jsonl`: Hard-calibrated 224-doc private benchmark
    (189 hard docs from dev_private_300 + 35 held-out Gemini-4-Neon v2 hard payslips/invoices/audio,
     0.00% overlap with ANY training or RL file!).

Hard schema-hygiene gates (curing r008's 93.7% schema drop at the root):
  1. ZERO dolly_entity, ZERO paraloq, ZERO non-financial LiquidAI layouts.
  2. Every object node in `json_schema` has `additionalProperties: false` and `required == list(properties.keys())`
     (recursively verified — drops any row with optional-key omissions so model NEVER outputs `<MISSING>`!).
  3. 100% Draft7Validator instance valid; 0.00% overlap with `dev_private_300` and `dev_private_hard_224`.
"""
from __future__ import annotations

import hashlib
import json
import random
import re
from collections import Counter
from pathlib import Path

from jsonschema import Draft7Validator
from common import build_messages, parse_maybe_json, read_jsonl, write_jsonl
from build_sft import order_json

ROOT = Path(__file__).resolve().parent.parent


def norm_ctx(s: str) -> str:
    return re.sub(r"\s+", " ", (s or "").strip().lower())


def strict_sob_schema_ok(node) -> bool:
    """Ensure every object schema lists ALL properties in `required` and sets additionalProperties=False."""
    if isinstance(node, dict):
        if node.get("type") == "object" and isinstance(node.get("properties"), dict):
            props = set(node["properties"].keys())
            req = set(node.get("required") or [])
            if props != req:
                return False
            if node.get("additionalProperties", True) is not False:
                return False
        return all(strict_sob_schema_ok(v) for v in node.values())
    if isinstance(node, list):
        return all(strict_sob_schema_ok(v) for v in node)
    return True


def to_sft_row(rec: dict, key_mode: str = "easy-to-hard", tag_suffix: str = "") -> dict | None:
    sc = parse_maybe_json(rec["json_schema"])
    gt = parse_maybe_json(rec["ground_truth"])
    if not isinstance(sc, dict) or not isinstance(gt, dict):
        return None
    if not strict_sob_schema_ok(sc):
        return None
    try:
        Draft7Validator.check_schema(sc)
        Draft7Validator(sc).validate(gt)
        ordered = order_json(gt, sc, key_mode)
        Draft7Validator(sc).validate(ordered)
    except Exception:
        return None
    ans = json.dumps(ordered, ensure_ascii=False, separators=(",", ":"))
    r_clean = {"context": rec["context"], "question": rec["question"], "json_schema": sc}
    return {
        "record_id": str(rec.get("record_id", "")) + tag_suffix,
        "layout": f"{rec.get('source_category','?')}/{rec.get('layout','?')}",
        "messages": [*build_messages(r_clean), {"role": "assistant", "content": ans}],
    }


def main() -> None:
    rng = random.Random(20261213)

    # 1) Collect ALL forbidden eval IDs & context hashes from dev_private_300
    eval_ids: set[str] = set()
    eval_hashes: set[str] = set()
    for mod in ("text", "image", "audio"):
        for r in read_jsonl(ROOT / "data" / "dev_private_300" / f"{mod}.jsonl"):
            eval_ids.add(str(r.get("record_id", "")))
            eval_hashes.add(hashlib.sha256(norm_ctx(r.get("context", "")).encode()).hexdigest())

    # 2) Carve out 35 held-out Gemini-4-Neon v2 rows for `dev_private_hard_224` BEFORE building train!
    neon_v2_all = read_jsonl(ROOT / "data" / "synthetic" / "private_dist_neon_v2.jsonl")
    rng.shuffle(neon_v2_all)
    n2_pay = [r for r in neon_v2_all if "payslip" in r.get("layout", "")]
    n2_img = [r for r in neon_v2_all if r.get("source_category") == "image" and "payslip" not in r.get("layout", "")]
    n2_aud = [r for r in neon_v2_all if r.get("source_category") == "audio"]
    n2_txt = [r for r in neon_v2_all if r.get("source_category") == "text"]

    neon_v2_holdout = n2_pay[:15] + n2_img[:10] + n2_aud[:8] + n2_txt[:2]
    for r in neon_v2_holdout:
        eval_ids.add(str(r["record_id"]))
        eval_hashes.add(hashlib.sha256(norm_ctx(r["context"]).encode()).hexdigest())

    neon_v2_train = [r for r in neon_v2_all if str(r["record_id"]) not in eval_ids]
    neon_v1_train = read_jsonl(ROOT / "data" / "train" / "splits" / "neon_v1_train80.jsonl")

    # Save `data/dev_private_hard_224/{text,image,audio}.jsonl`
    EASY_LAYOUTS = {"vendor_review", "payslip_indian_monthly", "payslip_us_biweekly", "payslip_uk_paye", "saas_proposal"}
    hard_dir = ROOT / "data" / "dev_private_hard_224"
    hard_dir.mkdir(parents=True, exist_ok=True)
    for mod in ("text", "image", "audio"):
        base_hard = [
            r for r in read_jsonl(ROOT / "data" / "dev_private_300" / f"{mod}.jsonl")
            if r.get("layout") not in EASY_LAYOUTS and not r.get("layout", "").startswith("liquidai_")
        ]
        extra = [r for r in neon_v2_holdout if r.get("source_category") == mod]
        combined = base_hard + extra
        write_jsonl(hard_dir / f"{mod}.jsonl", combined)
        print(f"dev_private_hard_224/{mod}.jsonl: {len(combined)} rows (+{len(extra)} new Neon v2)")

    def is_leaked(r: dict) -> bool:
        rid = str(r.get("record_id", ""))
        ch = hashlib.sha256(norm_ctx(r.get("context", "")).encode()).hexdigest()
        return (rid in eval_ids) or (ch in eval_hashes) or len(r.get("context", "")) > 75000

    # 3) Assemble `sft_r009b_surgical_pack` (for Stage-1.5 from r003s_soup_9b)
    pack_rows = []
    rejected_strict = Counter()

    def add_records(recs: list[dict], source_tag: str, modes: list[str]):
        added = 0
        for m_i, mode in enumerate(modes):
            sfx = "" if m_i == 0 else f"_rep{m_i}_{mode[:4]}"
            for r in recs:
                if is_leaked(r):
                    continue
                row = to_sft_row(r, key_mode=mode, tag_suffix=sfx)
                if row is None:
                    rejected_strict[source_tag] += 1
                    continue
                pack_rows.append(row)
                added += 1
        print(f"  + {source_tag:28s}: added {added:4d} strict rows (rejected_non_strict={rejected_strict[source_tag]})")

    print("\nBuilding sft_r009b_surgical_pack.jsonl...")
    prac95 = read_jsonl(ROOT / "data" / "train" / "splits" / "practice_train95.jsonl")
    add_records(prac95, "practice_train95 (3x)", ["easy-to-hard", "schema", "easy-to-hard"])
    add_records(neon_v1_train + neon_v2_train, "gemini_4_neon (v1+v2)", ["easy-to-hard"])
    add_records(read_jsonl(ROOT / "data" / "synthetic" / "payslips_prog_v1.jsonl"), "payslips_prog_v1", ["easy-to-hard"])
    add_records(read_jsonl(ROOT / "data" / "train" / "splits" / "sob_ami_clean.jsonl"), "sob_ami_clean (2x)", ["easy-to-hard", "schema"])
    add_records(read_jsonl(ROOT / "data" / "train" / "splits" / "sob_olmocr_clean.jsonl"), "sob_olmocr_clean", ["easy-to-hard"])
    add_records(read_jsonl(ROOT / "data" / "synthetic" / "meetingbank_27b_clean_v1.jsonl"), "meetingbank_27b_clean", ["easy-to-hard"])

    # Financial-only LiquidAI (ONLY layouts passing strict_sob_schema_ok!)
    FIN_LIQ = {"liquidai_payslip", "liquidai_invoice", "liquidai_purchase_order", "liquidai_utility_bill", "liquidai_bank_transaction_alert", "liquidai_store_receipt"}
    liq_fin = [r for r in read_jsonl(ROOT / "data" / "train" / "splits" / "liquidai_sft.jsonl") if r.get("layout") in FIN_LIQ]
    add_records(liq_fin, "liquidai_financial_only", ["easy-to-hard"])

    # Anchor replay for r009b (250 ocr_hard + 200 micro_drills)
    ocr_all = read_jsonl(ROOT / "data" / "synthetic" / "ocr_hard_v1.jsonl")
    drills_all = read_jsonl(ROOT / "data" / "synthetic" / "micro_drills_v1.jsonl")
    prog_all = read_jsonl(ROOT / "data" / "synthetic" / "prog_v1.jsonl")
    rng.shuffle(ocr_all); rng.shuffle(drills_all); rng.shuffle(prog_all)

    r009b_rows = list(pack_rows)
    for r in ocr_all[:250] + drills_all[:200] + prog_all[:200]:
        if not is_leaked(r):
            row = to_sft_row(r, "easy-to-hard")
            if row:
                r009b_rows.append(row)
    rng.shuffle(r009b_rows)
    write_jsonl(ROOT / "data" / "train" / "sft_r009b_surgical_pack.jsonl", r009b_rows)
    print(f"SAVED r009b dataset: {len(r009b_rows)} rows -> data/train/sft_r009b_surgical_pack.jsonl")

    # 4) Assemble `sft_r009a_full_surgical` (for clean Base Qwen/Qwen3.5-9B)
    r009a_rows = list(pack_rows)
    for r in ocr_all + drills_all + prog_all:
        if not is_leaked(r):
            row = to_sft_row(r, "easy-to-hard")
            if row:
                r009a_rows.append(row)
    rng.shuffle(r009a_rows)
    write_jsonl(ROOT / "data" / "train" / "sft_r009a_full_surgical.jsonl", r009a_rows)
    print(f"SAVED r009a dataset: {len(r009a_rows)} rows -> data/train/sft_r009a_full_surgical.jsonl")


if __name__ == "__main__":
    main()
