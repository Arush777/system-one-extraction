"""Turn SOB-format records ({context, question, json_schema, ground_truth})
into chat SFT rows with the EXACT evaluation prompt.

Upgrades over v0:
  - Easy-to-Hard JSON key ordering (--key-order easy-to-hard, default):
    emits direct extracted fields (strings/dates/IDs/booleans) BEFORE derived
    computed aggregates (sums/totals/discounts/counts/days) so the System 1 model
    gets free autoregressive conditioning with zero extra tokens and 100% Draft-7 validity.
  - Leakage guard: automatically skips any record_id present in data/practice/*.jsonl
    unless --allow-practice is explicitly passed (for the final 16:30 submission only).
  - Deduplication by record_id + composition summary stats.

Usage:
  python scripts/build_sft.py --inputs data/synthetic/*.jsonl data/external/*.jsonl --out data/train/sft_v1.jsonl
"""
from __future__ import annotations

import argparse
import json
import re
from collections import Counter
from pathlib import Path

from jsonschema import Draft7Validator

from common import DATA, build_messages, parse_maybe_json, read_jsonl, write_jsonl

DERIVED_PAT = re.compile(
    r"(total|sum|value|discount|saving|tax|gst|amount|count|num|number|days|age|"
    r"change|diff|percent|pct|avg|average|mean|net|balance|lowest|highest|"
    r"largest|smallest|most_expensive|biggest|min_|max_|calculated|within_budget|reimbursable|rejected)",
    re.IGNORECASE,
)


def _key_difficulty(k: str, v, prop_schema: dict) -> tuple[int, int]:
    """0 = simple extracted scalar, 1 = nested/array or medium, 2 = derived/computed aggregate."""
    if isinstance(v, dict):
        # Nested containers like `analysis` / `computed_figures` go after top-level extracted fields
        return (2 if DERIVED_PAT.search(k) or k.lower() in ("analysis", "computed_figures", "computedfigures", "summary") else 1, 0)
    if isinstance(v, list):
        return (1, 1)
    if DERIVED_PAT.search(k):
        return (2, 1 if isinstance(v, (int, float)) else 0)
    if isinstance(v, (int, float)) and not isinstance(v, bool):
        desc = (prop_schema.get("description") or "").lower()
        if any(w in desc for w in ("sum", "total", "count", "number of", "days from", "minus", "saving", "average", "lowest", "highest")):
            return (2, 1)
        return (1, 0)
    return (0, 0)


def order_json(value, schema, mode: str = "easy-to-hard"):
    """Order object keys either by schema order or easy-to-hard (extracted -> derived)."""
    if isinstance(value, dict) and isinstance(schema, dict) and "properties" in schema:
        props = schema["properties"]
        keys = [k for k in [*props, *[k for k in value if k not in props]] if k in value]
        if mode == "easy-to-hard":
            keys = sorted(keys, key=lambda k: _key_difficulty(k, value[k], props.get(k, {})))
        return {k: order_json(value[k], props.get(k, {}), mode) for k in keys}
    if isinstance(value, list) and isinstance(schema, dict) and isinstance(schema.get("items"), dict):
        return [order_json(v, schema["items"], mode) for v in value]
    return value


def load_practice_ids() -> set[str]:
    ids: set[str] = set()
    pdir = DATA / "practice"
    if pdir.exists():
        for p in pdir.glob("*.jsonl"):
            for r in read_jsonl(p):
                if r.get("record_id"):
                    ids.add(r["record_id"])
    return ids


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--inputs", nargs="+", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--key-order", choices=["easy-to-hard", "schema"], default="easy-to-hard")
    ap.add_argument("--allow-practice", action="store_true", help="Allow practice-set records (FINAL submission only)")
    ap.add_argument("--max-context-chars", type=int, default=75000, help="Skip pathological ultra-long outliers")
    args = ap.parse_args()

    practice_ids = set() if args.allow_practice else load_practice_ids()
    seen_ids: set[str] = set()
    rows = []
    skipped_schema = 0
    skipped_dup = 0
    skipped_leak = 0
    skipped_len = 0
    by_layout = Counter()
    ctx_lens = []
    out_lens = []

    for path_str in args.inputs:
        for rec in read_jsonl(Path(path_str)):
            rid = rec.get("record_id")
            if rid and rid in practice_ids:
                skipped_leak += 1
                continue
            if rid and rid in seen_ids:
                skipped_dup += 1
                continue
            if len(rec.get("context", "")) > args.max_context_chars:
                skipped_len += 1
                continue
            schema = parse_maybe_json(rec["json_schema"])
            gt = parse_maybe_json(rec["ground_truth"])
            try:
                Draft7Validator(schema).validate(gt)
            except Exception:
                skipped_schema += 1
                continue
            ordered = order_json(gt, schema, args.key_order)
            # Double-check ordered object still passes Draft-7
            Draft7Validator(schema).validate(ordered)
            answer = json.dumps(ordered, ensure_ascii=False, separators=(",", ":"))
            rows.append({
                "messages": build_messages(rec) + [{"role": "assistant", "content": answer}],
                "meta": {
                    "record_id": rid,
                    "source_category": rec.get("source_category"),
                    "layout": rec.get("layout"),
                    "teacher": rec.get("teacher"),
                },
            })
            if rid:
                seen_ids.add(rid)
            by_layout[f"{rec.get('source_category', '?')}/{rec.get('layout', '?')}"] += 1
            ctx_lens.append(len(rec.get("context", "")))
            out_lens.append(len(answer))

    write_jsonl(Path(args.out), rows)
    ctx_lens.sort()
    out_lens.sort()
    print(f"Wrote {len(rows)} SFT rows -> {args.out} (key_order={args.key_order})")
    print(f"  skipped: schema={skipped_schema} dup={skipped_dup} practice_leak={skipped_leak} too_long={skipped_len}")
    if ctx_lens:
        print(f"  ctx chars: med={ctx_lens[len(ctx_lens)//2]} p95={ctx_lens[int(0.95*(len(ctx_lens)-1))]} max={ctx_lens[-1]}")
        print(f"  out chars: med={out_lens[len(out_lens)//2]} p95={out_lens[int(0.95*(len(out_lens)-1))]} max={out_lens[-1]}")
    print("  by layout:", dict(by_layout.most_common()))


if __name__ == "__main__":
    main()
