"""Pull and strictly curate allowed external HF datasets (Pillar 2) into SOB Draft-7 format.

Strictly avoids `interfaze-ai/sob` and raw AMI corpus.
Hard curation gates (added after independent audit caught hallucinated GT fields in raw paraloq):
  1. Non-vacuous Draft-7 root schema (must define root `properties` or `$ref` to a valid `$defs` entry).
  2. Zero broken `$ref` pointers; passes Draft-7 `FormatChecker()` validation.
  3. Non-truncated context (`len >= 350`, no `[Your Name]`/`[Company Name]`/`[Value]` placeholders).
  4. Grounding gate: 100% of UUIDs, emails, phone numbers, and >= 92% of leaf strings/numbers
     in `ground_truth` must be demonstrably grounded in `context` (prevents hallucination poisoning!).

Usage:
  python scripts/build_external.py --out data/external/paraloq_clean_v1.jsonl --seed 42
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import random
import re
from collections import Counter
from pathlib import Path
from typing import Any

from datasets import load_dataset
from jsonschema import Draft7Validator, FormatChecker

from common import write_jsonl

EMAIL_RE = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
UUID_RE = re.compile(r"^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$")
PLACEHOLDER_RE = re.compile(r"\[(Your Name|Company Name|Value|Insert|Placeholder|Name|Email|Phone)\]", re.IGNORECASE)


def enforce_strict_object(schema: dict) -> dict:
    if not isinstance(schema, dict):
        return schema
    out = dict(schema)
    if out.get("type") == "object" or "properties" in out:
        out["additionalProperties"] = False
        if "properties" in out and isinstance(out["properties"], dict):
            out["properties"] = {k: enforce_strict_object(v) for k, v in out["properties"].items()}
    if "items" in out and isinstance(out["items"], dict):
        out["items"] = enforce_strict_object(out["items"])
    for dk in ("$defs", "definitions"):
        if dk in out and isinstance(out[dk], dict):
            out[dk] = {k: enforce_strict_object(v) for k, v in out[dk].items()}
    return out


def has_valid_refs_and_root(schema: dict) -> bool:
    """Reject vacuous root schemas and dangling internal $ref pointers."""
    if not (schema.get("properties") or schema.get("$ref")):
        return False
    defs = schema.get("$defs") or {}
    definitions = schema.get("definitions") or {}

    def walk(node: Any) -> bool:
        if isinstance(node, dict):
            ref = node.get("$ref")
            if isinstance(ref, str):
                if ref.startswith("#/$defs/"):
                    key = ref[len("#/$defs/"):]
                    if key not in defs:
                        return False
                elif ref.startswith("#/definitions/"):
                    key = ref[len("#/definitions/"):]
                    if key not in definitions:
                        return False
                else:
                    return False
            return all(walk(v) for v in node.values())
        if isinstance(node, list):
            return all(walk(v) for v in node)
        return True

    return walk(schema)


def flatten_values(val: Any) -> list[Any]:
    out = []
    if isinstance(val, dict):
        for v in val.values():
            out.extend(flatten_values(v))
    elif isinstance(val, list):
        for v in val:
            out.extend(flatten_values(v))
    else:
        out.append(val)
    return out


def is_grounded(gt: dict, context: str) -> bool:
    ctx_low = context.lower()
    ctx_digits = re.sub(r"\D+", "", context)
    leaves = [v for v in flatten_values(gt) if v is not None and not isinstance(v, bool)]
    if not leaves:
        return False

    grounded = 0
    for v in leaves:
        s = str(v).strip()
        if not s:
            grounded += 1
            continue
        # Strict 100% check on sensitive/hallucination-prone types (UUID, email, phone)
        if UUID_RE.match(s) or re.match(r"^[a-z0-9]{8}-[a-z0-9]{4}-[a-z0-9]{4}-[a-z0-9]{4}-[a-z0-9]{12}$", s, re.I):
            if s.lower() not in ctx_low:
                return False
            grounded += 1
            continue
        if EMAIL_RE.fullmatch(s):
            if s.lower() not in ctx_low:
                return False
            grounded += 1
            continue
        digits = re.sub(r"\D+", "", s)
        if isinstance(v, str) and len(digits) >= 7 and sum(c.isdigit() for c in s) >= len(s) * 0.55:
            # Phone / account / ID number
            if digits not in ctx_digits and s.lower() not in ctx_low:
                return False
            grounded += 1
            continue

        # General string / number grounding check
        if s.lower() in ctx_low:
            grounded += 1
        elif isinstance(v, (int, float)):
            # Allow comma-formatted numbers or rounded representation
            s_clean = s.rstrip("0").rstrip(".") if "." in s else s
            if s_clean in context.replace(",", ""):
                grounded += 1
        else:
            # Check significant tokens for multi-word strings
            toks = [t for t in re.findall(r"[a-z0-9]+", s.lower()) if len(t) >= 3]
            if toks and sum(1 for t in toks if t in ctx_low) / len(toks) >= 0.75:
                grounded += 1

    return (grounded / len(leaves)) >= 0.92


def fetch_paraloq_clean(seed: int) -> list[dict]:
    rng = random.Random(seed)
    ds = load_dataset("paraloq/json_data_extraction", split="train", token=os.getenv("HF_TOKEN"))
    idxs = list(range(len(ds)))
    rng.shuffle(idxs)

    rows = []
    reasons = Counter()
    topics = Counter()
    for i in idxs:
        r = ds[i]
        text = (r.get("text") or "").strip()
        if len(text) < 350 or len(text) > 30000:
            reasons["len"] += 1
            continue
        if PLACEHOLDER_RE.search(text):
            reasons["placeholder"] += 1
            continue
        try:
            raw_schema = json.loads(r["schema"]) if isinstance(r["schema"], str) else r["schema"]
            gt = json.loads(r["item"]) if isinstance(r["item"], str) else r["item"]
            if not isinstance(raw_schema, dict) or not isinstance(gt, dict):
                reasons["not_dict"] += 1
                continue
            if not has_valid_refs_and_root(raw_schema):
                reasons["vacuous_or_bad_ref"] += 1
                continue
            Draft7Validator.check_schema(raw_schema)
            Draft7Validator(raw_schema, format_checker=FormatChecker()).validate(gt)
            strict_schema = enforce_strict_object(raw_schema)
            try:
                Draft7Validator(strict_schema, format_checker=FormatChecker()).validate(gt)
                schema = strict_schema
            except Exception:
                schema = raw_schema
        except Exception:
            reasons["schema_or_format_fail"] += 1
            continue

        if not is_grounded(gt, text):
            reasons["ungrounded_hallucination"] += 1
            continue

        topic = str(r.get("topic") or "general").strip()
        medium = re.sub(r"\s+", " ", str(r.get("medium") or "document").strip())
        title = re.sub(r"\s+", " ", str(r.get("title") or "the requested details").strip())
        q = re.sub(r"\s+", " ", f"Read this {medium} and extract {title} according to the JSON schema.")
        rid = hashlib.sha256(("paraloq:" + text).encode()).hexdigest()
        rows.append({
            "record_id": rid,
            "context": text,
            "question": q,
            "json_schema": schema,
            "ground_truth": gt,
            "schema_complexity": "hard",
            "source_category": f"external_{topic}",
            "layout": f"paraloq_{topic}",
            "teacher": "external_paraloq_curated",
        })
        topics[topic] += 1

    print(f"paraloq curated: kept {len(rows)} / {len(ds)}, dropped={dict(reasons)}, topics={dict(topics)}")
    return rows


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="data/external/paraloq_clean_v1.jsonl")
    ap.add_argument("--seed", type=int, default=42)
    args = ap.parse_args()

    rows = fetch_paraloq_clean(args.seed)
    write_jsonl(Path(args.out), rows)
    print(f"Wrote {len(rows)} strictly curated external records to {args.out}")


if __name__ == "__main__":
    main()
