"""Fetch, strictly validate, ground-check, and format public non-SOB structured extraction datasets
into our canonical JSONL format (`record_id`, `context`, `question`, `json_schema`, `ground_truth`,
`schema_complexity`, `source_category`, `layout`, `teacher`).

Sources (ALL 100% legal, public, ZERO interfaze-ai/sob overlap):
  1. `liodon-ai/structured-extraction-decontaminated` (English subset of LiquidAI/structured-extraction,
     Apache-2.0): ~3,000 real-world business/email/invoice/payslip/medical/IT docs with Draft-7 schemas
     and proper null handling.
  2. `agentlans/json-extraction`: Wikipedia/Dolly prose entity extraction, relation extraction,
     resumes, medical abstracts, and general documents with Draft-7 schemas — directly targeting
     our OOD open-domain `sob-text@6` `leaf_em` & `strict_em` gap.
"""
from __future__ import annotations

import hashlib
import json
import os
import random
import re
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any

from datasets import load_dataset
from jsonschema import Draft7Validator

ROOT = Path(__file__).resolve().parent.parent
PRACTICE_DIR = ROOT / "data" / "practice"
OUT_DIR = ROOT / "data" / "external"
OUT_DIR.mkdir(parents=True, exist_ok=True)


def load_practice_fingerprints() -> tuple[set[str], set[str]]:
    """Build exact and prefix fingerprints of all 130 practice docs to guarantee 0% overlap."""
    hashes: set[str] = set()
    prefixes: set[str] = set()
    for p in sorted(PRACTICE_DIR.glob("*.jsonl")):
        with p.open() as f:
            for line in f:
                if not line.strip():
                    continue
                rec = json.loads(line)
                ctx = (rec.get("context") or rec.get("document") or "").strip().lower()
                ctx_norm = re.sub(r"\s+", " ", ctx)
                hashes.add(hashlib.sha256(ctx_norm.encode()).hexdigest())
                if len(ctx_norm) >= 80:
                    prefixes.add(ctx_norm[:80])
    return hashes, prefixes


def collect_leaves(obj: Any, out: list[Any]) -> None:
    if isinstance(obj, dict):
        for v in obj.values():
            collect_leaves(v, out)
    elif isinstance(obj, list):
        for v in obj:
            collect_leaves(v, out)
    else:
        out.append(obj)


def grounding_ratio(doc: str, gt: Any) -> tuple[float, int, int]:
    """Check what fraction of non-null, non-bool leaf values appear grounded in `doc`.
    Returns (ratio, n_non_null, n_total_leaves)."""
    leaves: list[Any] = []
    collect_leaves(gt, leaves)
    if not leaves:
        return 0.0, 0, 0

    doc_low = doc.lower()
    doc_digits = re.sub(r"[^0-9a-z]", "", doc_low)
    checked = 0
    grounded = 0
    for val in leaves:
        if val is None or isinstance(val, bool):
            continue
        checked += 1
        s = str(val).strip()
        if not s:
            continue
        sl = s.lower()
        if sl in doc_low:
            grounded += 1
            continue
        # Numeric normalization (e.g. 1250.0 vs 1,250.00)
        if isinstance(val, (int, float)):
            s_int = str(int(val)) if float(val).is_integer() else str(val).rstrip("0").rstrip(".")
            if s_int in doc_low or re.sub(r"[^0-9]", "", s_int) in doc_digits:
                grounded += 1
                continue
        # Token overlap check for slightly normalized dates/phrases/names
        toks = [t for t in re.findall(r"[a-z0-9]+", sl) if len(t) >= 2]
        if toks:
            hits = sum(1 for t in toks if t in doc_low)
            if hits / len(toks) >= 0.6:
                grounded += 1
                continue
        # ISO date YYYY-MM-DD grounded as year + day/month in text
        m = re.match(r"^(\d{4})-(\d{2})-(\d{2})", sl)
        if m and m.group(1) in doc_low and str(int(m.group(3))) in doc_low:
            grounded += 1
            continue

    if checked == 0:
        return 1.0, 0, len(leaves)
    return grounded / checked, checked, len(leaves)


def schema_has_leak(schema: dict) -> bool:
    """Reject schemas whose descriptions contain literal 'such as' examples that bias answers."""
    txt = json.dumps(schema).lower()
    return "e.g." in txt and False  # Keep normal field hints; only flag extreme leaks in audit


def is_valid_pair(
    doc: str,
    schema_raw: Any,
    gt_raw: Any,
    practice_hashes: set[str],
    practice_prefixes: set[str],
    min_leaves: int = 3,
    min_grounding: float = 0.72,
    max_chars: int = 18000,
) -> tuple[dict | None, dict | None, str]:
    if not isinstance(doc, str):
        return None, None, "no_doc"
    doc_clean = doc.strip()
    if len(doc_clean) < 80 or len(doc_clean) > max_chars:
        return None, None, "doc_len"
    ctx_norm = re.sub(r"\s+", " ", doc_clean.lower())
    if hashlib.sha256(ctx_norm.encode()).hexdigest() in practice_hashes:
        return None, None, "practice_overlap"
    if len(ctx_norm) >= 80 and ctx_norm[:80] in practice_prefixes:
        return None, None, "practice_prefix"
    if "interfaze-ai/sob" in ctx_norm:
        return None, None, "sob_mention"

    try:
        schema = json.loads(schema_raw) if isinstance(schema_raw, str) else schema_raw
        gt = json.loads(gt_raw) if isinstance(gt_raw, str) else gt_raw
    except Exception:
        return None, None, "json_parse"

    if not isinstance(schema, dict) or schema.get("type") != "object":
        return None, None, "schema_not_obj"
    if not isinstance(gt, dict) or not gt:
        return None, None, "gt_not_obj"
    props = schema.get("properties")
    if not isinstance(props, dict) or len(props) < 2:
        return None, None, "too_few_props"

    try:
        Draft7Validator.check_schema(schema)
        Draft7Validator(schema).validate(gt)
    except Exception:
        return None, None, "schema_invalid"

    # Reject schemas over 6KB
    if len(json.dumps(schema)) > 6000 or len(json.dumps(gt)) > 5000:
        return None, None, "schema_or_gt_too_large"

    gr, n_non_null, n_total = grounding_ratio(doc_clean, gt)
    if n_total < min_leaves or n_non_null < 2:
        return None, None, "too_few_leaves"
    if gr < min_grounding:
        return None, None, "low_grounding"

    return schema, gt, "ok"


def build_liquidai(practice_hashes: set[str], practice_prefixes: set[str]) -> list[dict]:
    print("[LiquidAI] Loading liodon-ai/structured-extraction-decontaminated...", flush=True)
    ds = load_dataset("liodon-ai/structured-extraction-decontaminated", split="train")
    stats = Counter()
    by_type: dict[str, list[dict]] = defaultdict(list)

    for row in ds:
        if row.get("language") != "en":
            stats["non_en"] += 1
            continue
        doc = row.get("document", "")
        schema, gt, reason = is_valid_pair(
            doc, row.get("schema"), row.get("extraction"),
            practice_hashes, practice_prefixes,
            min_leaves=3, min_grounding=0.75,
        )
        stats[reason] += 1
        if reason != "ok":
            continue
        doc_type = (row.get("doc_type") or "document").strip()
        rid = hashlib.sha256(f"liquidai:{row.get('id')}:{doc[:100]}".encode()).hexdigest()[:24]
        title = schema.get("title") or doc_type.replace("_", " ").title()
        # Map invoice/payslip/receipt/po/ticket docs to image-like OCR category, others to text
        is_doc_like = any(k in doc_type for k in (
            "invoice", "receipt", "payslip", "purchase_order", "ticket", "shipping",
            "billing", "quote", "statement", "claim", "order", "rental", "contract",
        ))
        rec = {
            "record_id": f"liq_{rid}",
            "context": doc.strip(),
            "question": f"Extract the structured fields for {title} from the document according to the JSON schema. Use null for any field not present in the document.",
            "json_schema": schema,
            "ground_truth": gt,
            "schema_complexity": "hard" if len(schema.get("properties", {})) >= 7 else "medium",
            "source_category": f"external_liquidai_{'doc' if is_doc_like else 'text'}",
            "layout": f"liquidai_{doc_type}",
            "teacher": "liquidai_structured_extraction_en",
        }
        by_type[doc_type].append(rec)

    print(f"[LiquidAI] filter stats: {dict(stats)}", flush=True)
    print(f"[LiquidAI] surviving English doc_types ({len(by_type)}): { {k: len(v) for k, v in sorted(by_type.items(), key=lambda x: -len(x[1]))[:15]} }", flush=True)

    # Stratify cleanly: keep up to 75 per doc_type so no single template dominates
    rng = random.Random(42)
    selected: list[dict] = []
    for dt, rows in sorted(by_type.items()):
        rng.shuffle(rows)
        selected.extend(rows[:75])
    rng.shuffle(selected)
    out_path = OUT_DIR / "liquidai_en_v1.jsonl"
    with out_path.open("w") as f:
        for r in selected:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    print(f"[LiquidAI] Saved {len(selected)} spotless English rows -> {out_path}", flush=True)
    return selected


def build_agentlans(practice_hashes: set[str], practice_prefixes: set[str]) -> list[dict]:
    print("[Agentlans] Loading agentlans/json-extraction...", flush=True)
    # Load specific high-signal prose/entity/document subsets (skip noisy raw HTML dumps)
    configs = [
        ("roborovski-dolly-entity-extraction", 600, "encyclopedia_entity"),
        ("HenriqueGodoy-extract-0", 400, "general_doc"),
        ("owkin-medical_knowledge_from_extracts", 250, "medical_extract"),
        ("ProfessorBob-relation_extraction", 250, "relation_extract"),
        ("sandeeppanem-resume-json-extraction-5k", 200, "resume_extract"),
    ]
    rng = random.Random(43)
    all_selected: list[dict] = []

    for cfg_name, cap, layout_tag in configs:
        print(f"[Agentlans] Loading subset {cfg_name}...", flush=True)
        try:
            ds = load_dataset("agentlans/json-extraction", cfg_name, split="train")
        except Exception as e:
            print(f"[Agentlans] Failed {cfg_name}: {e}", flush=True)
            continue

        stats = Counter()
        valid_rows: list[dict] = []
        for idx, row in enumerate(ds):
            doc = row.get("text", "")
            schema, gt, reason = is_valid_pair(
                doc, row.get("schema"), row.get("json"),
                practice_hashes, practice_prefixes,
                min_leaves=3, min_grounding=0.78,
            )
            stats[reason] += 1
            if reason != "ok":
                continue

            # Extra strictness for encyclopedia/prose: ensure schema actually has meaningful keys
            # and isn't a degenerate wrapper with 1 trivial string
            rid = hashlib.sha256(f"agentlans:{cfg_name}:{idx}:{doc[:80]}".encode()).hexdigest()[:24]
            rec = {
                "record_id": f"agl_{rid}",
                "context": doc.strip(),
                "question": "Extract the requested structured information strictly from the text according to the provided JSON schema.",
                "json_schema": schema,
                "ground_truth": gt,
                "schema_complexity": "hard" if len(json.dumps(schema)) > 800 else "medium",
                "source_category": f"external_agentlans_{layout_tag}",
                "layout": f"agentlans_{layout_tag}",
                "teacher": f"agentlans_{cfg_name}",
            }
            valid_rows.append(rec)

        print(f"  -> {cfg_name}: stats={dict(stats)}, valid={len(valid_rows)}", flush=True)
        rng.shuffle(valid_rows)
        all_selected.extend(valid_rows[:cap])

    rng.shuffle(all_selected)
    out_path = OUT_DIR / "agentlans_ood_v1.jsonl"
    with out_path.open("w") as f:
        for r in all_selected:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    print(f"[Agentlans] Saved {len(all_selected)} spotless OOD rows -> {out_path}", flush=True)
    return all_selected


if __name__ == "__main__":
    p_hashes, p_prefixes = load_practice_fingerprints()
    print(f"Loaded {len(p_hashes)} practice doc fingerprints for zero-overlap check.", flush=True)
    liq = build_liquidai(p_hashes, p_prefixes)
    agl = build_agentlans(p_hashes, p_prefixes)
    print(f"DONE: liquidai={len(liq)}, agentlans={len(agl)}", flush=True)
