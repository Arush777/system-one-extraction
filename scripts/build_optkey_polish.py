"""Build Shot-B Surgical Optional-Key & Null-Discipline Micro-Polish Datasets (`r010`):
  1. `data/train/sft_r010_optkey_zeroleak.jsonl` (~600 rows, 0.00% overlap with `dev_hard_296`, ~6 min on H100):
     - All valid Draft-7 optional-key rows (`required != all properties`) from `practice_train95`,
       `sob_olmocr_clean`, `sob_ami_clean`, and untouched `interfaze-ai/sob` validation (0% overlap with `dev_hard_296`!)
     - 220 synthesized Optional-Key Omission Drills: converts `null`-valued fields in `r009a` train records from
       `{"type": ["number", "null"]}` + required -> `{"type": "number"}` (non-nullable!) + OPTIONAL (removed from
       `required`) and OMITS the absent key in `ground_truth` — directly curing `None is not of type 'number'/'string'`!
     - 280 high-value strict replay rows (`practice_train95`, `payslips`, `sob_ami_clean`, `neon` invoices/statements)
       so 100% of strict-schema & financial arithmetic gains are preserved.
  2. `data/train/sft_r010_full130_final.jsonl` (~700 rows):
     - Same dataset PLUS the remaining 35 held-out `data/practice/*.jsonl` rows (2x) for final Slot #3/#4 training
       once zero-leakage `dev_hard_296` has validated the recipe!
"""
from __future__ import annotations

import copy
import hashlib
import json
import random
from pathlib import Path

from datasets import load_dataset
from jsonschema import Draft7Validator

from build_rl_r009 import base_record_id
from build_sft import order_json
from build_surgical_r009 import norm_ctx, strict_sob_schema_ok
from common import build_messages, parse_maybe_json, read_jsonl, write_jsonl

ROOT = Path(__file__).resolve().parent.parent


def to_valid_sft_row(rec: dict, key_mode: str = "schema", tag: str = "") -> dict | None:
    sc = parse_maybe_json(rec.get("json_schema"))
    gt = parse_maybe_json(rec.get("ground_truth"))
    ctx = rec.get("context", "")
    if not ctx or len(ctx) > 75000 or not isinstance(sc, dict) or not isinstance(gt, dict):
        return None
    try:
        Draft7Validator.check_schema(sc)
        Draft7Validator(sc).validate(gt)
        ordered = order_json(gt, sc, key_mode)
        Draft7Validator(sc).validate(ordered)
    except Exception:
        return None
    ans = json.dumps(ordered, ensure_ascii=False, separators=(",", ":"))
    r_clean = {"context": ctx, "question": rec.get("question", "Extract the structured information matching the JSON schema."), "json_schema": sc}
    return {
        "record_id": str(rec.get("record_id", "")) + tag,
        "layout": f"{rec.get('source_category','?')}/{rec.get('layout','optkey')}",
        "messages": [*build_messages(r_clean), {"role": "assistant", "content": ans}],
    }


def make_optional_omission_drill(rec: dict) -> dict | None:
    """Convert >=1 null leaf at top-level or nested object into a non-nullable OPTIONAL omitted key."""
    sc = copy.deepcopy(parse_maybe_json(rec.get("json_schema")))
    gt = copy.deepcopy(parse_maybe_json(rec.get("ground_truth")))
    if not isinstance(sc, dict) or not isinstance(gt, dict):
        return None

    converted = 0

    def walk(s_node: dict, g_node: dict):
        nonlocal converted
        if not isinstance(s_node, dict) or not isinstance(g_node, dict):
            return
        props = s_node.get("properties")
        req = list(s_node.get("required") or [])
        if isinstance(props, dict):
            for k in list(g_node.keys()):
                if k not in props:
                    continue
                p_sc = props[k]
                if g_node[k] is None and isinstance(p_sc, dict):
                    t = p_sc.get("type")
                    non_null_t = None
                    if isinstance(t, list) and "null" in t:
                        rem = [x for x in t if x != "null"]
                        if len(rem) == 1 and rem[0] in ("number", "integer", "string", "boolean", "object"):
                            non_null_t = rem[0]
                    if non_null_t is not None:
                        p_sc["type"] = non_null_t
                        if k in req:
                            req.remove(k)
                        del g_node[k]
                        converted += 1
                elif isinstance(g_node.get(k), dict) and isinstance(p_sc, dict):
                    walk(p_sc, g_node[k])
            s_node["required"] = req

    walk(sc, gt)
    if converted == 0:
        return None
    out = dict(rec)
    out["json_schema"] = sc
    out["ground_truth"] = gt
    out["layout"] = f"optkey_omission_drill"
    return out


def main() -> None:
    rng = random.Random(202610)
    eval_ids: set[str] = set()
    eval_hashes: set[str] = set()
    for mod in ("text", "image", "audio"):
        for r in read_jsonl(ROOT / "data" / "dev_hard_296" / f"{mod}.jsonl"):
            eval_ids.add(base_record_id(r.get("record_id", "")))
            eval_hashes.add(hashlib.sha256(norm_ctx(r.get("context", "")).encode()).hexdigest())

    def is_eval(r: dict) -> bool:
        rid = base_record_id(r.get("record_id", ""))
        ch = hashlib.sha256(norm_ctx(r.get("context", "")).encode()).hexdigest()
        return (rid in eval_ids) or (ch in eval_hashes)

    zeroleak_rows: list[dict] = []

    # 1) Real optional-key SOB rows (previously skipped by strict_sob_schema_ok!) with 0% dev_hard_296 overlap
    real_opt_pool = []
    for p in (
        ROOT / "data" / "train" / "splits" / "practice_train95.jsonl",
        ROOT / "data" / "train" / "splits" / "sob_olmocr_clean.jsonl",
        ROOT / "data" / "train" / "splits" / "sob_ami_clean.jsonl",
    ):
        for r in read_jsonl(p):
            if not is_eval(r) and not strict_sob_schema_ok(parse_maybe_json(r.get("json_schema"))):
                real_opt_pool.append(r)

    ds_img = load_dataset("interfaze-ai/sob", data_files="image/train-00000-of-00001.parquet", split="train")
    for r in ds_img:
        rd = dict(r)
        if not is_eval(rd) and not strict_sob_schema_ok(parse_maybe_json(rd.get("json_schema"))):
            real_opt_pool.append(rd)

    ds_val = load_dataset("interfaze-ai/sob", data_files="data/validation-00000-of-00001.parquet", split="train")
    val_opt = [dict(r) for r in ds_val if not is_eval(dict(r)) and not strict_sob_schema_ok(parse_maybe_json(r.get("json_schema")))]
    rng.shuffle(val_opt)
    real_opt_pool.extend(val_opt[:90])

    seen_opt = set()
    n_real_opt = 0
    for r in real_opt_pool:
        rid = base_record_id(r.get("record_id", ""))
        if rid in seen_opt or is_eval(r):
            continue
        row = to_valid_sft_row(r, key_mode="schema", tag="_real_opt")
        if row is not None:
            zeroleak_rows.append(row)
            seen_opt.add(rid)
            n_real_opt += 1

    # 2) Synthesized Optional-Key Non-Nullable Omission Drills (from Neon + Payslips + OCR hard + Practice95)
    drill_sources = (
        read_jsonl(ROOT / "data" / "train" / "splits" / "practice_train95.jsonl")
        + read_jsonl(ROOT / "data" / "synthetic" / "private_dist_neon_v2.jsonl")
        + read_jsonl(ROOT / "data" / "synthetic" / "payslips_prog_v1.jsonl")
        + read_jsonl(ROOT / "data" / "synthetic" / "ocr_hard_v1.jsonl")[:250]
    )
    rng.shuffle(drill_sources)
    n_drills = 0
    for r in drill_sources:
        if n_drills >= 220 or is_eval(r):
            continue
        dr = make_optional_omission_drill(r)
        if dr is not None:
            row = to_valid_sft_row(dr, key_mode="easy-to-hard", tag="_optdrill")
            if row is not None:
                zeroleak_rows.append(row)
                n_drills += 1

    # 3) Balanced Strict Replay Anchor (~280 rows: practice_train95 + payslips + AMI + olmOCR + Neon)
    replay_candidates = (
        read_jsonl(ROOT / "data" / "train" / "splits" / "practice_train95.jsonl")
        + read_jsonl(ROOT / "data" / "train" / "splits" / "sob_olmocr_clean.jsonl")
        + read_jsonl(ROOT / "data" / "train" / "splits" / "sob_ami_clean.jsonl")[:45]
        + read_jsonl(ROOT / "data" / "synthetic" / "payslips_prog_v1.jsonl")[:60]
        + [r for r in read_jsonl(ROOT / "data" / "synthetic" / "private_dist_neon_v2.jsonl") if not is_eval(r)][:70]
    )
    rng.shuffle(replay_candidates)
    n_replay = 0
    for r in replay_candidates:
        if n_replay >= 280 or is_eval(r):
            continue
        if strict_sob_schema_ok(parse_maybe_json(r.get("json_schema"))):
            row = to_valid_sft_row(r, key_mode="easy-to-hard", tag="_strict_replay")
            if row is not None:
                zeroleak_rows.append(row)
                n_replay += 1

    rng.shuffle(zeroleak_rows)
    p_zero = ROOT / "data" / "train" / "sft_r010_optkey_zeroleak.jsonl"
    write_jsonl(p_zero, zeroleak_rows)
    print(f"Saved {len(zeroleak_rows)} zero-leakage polish rows -> {p_zero} (real_opt={n_real_opt}, drills={n_drills}, strict_replay={n_replay})")

    # 4) Full-130 Final Pack (adds the 35 held-out practice rows x2 for final no-holdout Slot #3/#4!)
    full_rows = list(zeroleak_rows)
    n_prac_extra = 0
    for mod in ("text", "image", "audio"):
        for r in read_jsonl(ROOT / "data" / "practice" / f"{mod}.jsonl"):
            if is_eval(r):
                for m_i, km in enumerate(("easy-to-hard", "schema")):
                    row = to_valid_sft_row(r, key_mode=km, tag=f"_prac35_{m_i}")
                    if row is not None:
                        full_rows.append(row)
                        n_prac_extra += 1
    rng.shuffle(full_rows)
    p_full = ROOT / "data" / "train" / "sft_r010_full130_final.jsonl"
    write_jsonl(p_full, full_rows)
    print(f"Saved {len(full_rows)} full-130 final polish rows -> {p_full} (+{n_prac_extra} held-out practice rows)")


if __name__ == "__main__":
    main()
