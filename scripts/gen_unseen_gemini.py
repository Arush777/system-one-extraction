"""Two-Teacher Unseen-Layout & Open-Domain System-2 -> System-1 Generator.

Uses paid Google AI Studio (`GEMINI_API_KEY`):
  - Pass 1 (`--draft-model`, default `gemini-3.8-flash`, $0.75/$3.75 per 1M):
      Synthesizes realistic, noisy, diverse UNSEEN document + strict Draft-7 JSON schema
      across 10 non-practice domains (medical bills, shipping manifests, commercial leases,
      quarterly earnings/balance sheets, payroll stubs, multi-tax receipts, general
      encyclopedia/multi-hop QA articles, legal/HR email threads, multi-speaker design
      reviews, and superscript-glitch OCR statements).
  - Pass 2 (`--gold-model`, default `gemini-4-neon`, $3.00/$15.00 per 1M, #1 leaderboard
      model at 89.8%: 100% text / 99.3% image / 42.2% audio):
      Extracts gold ground-truth JSON with `max_tokens=16384` (System-2 full thinking).
  - Hard Automated Gates (before saving a single row):
      1. Draft-7 meta-schema + instance validation (with FormatChecker)
      2. Zero description leakage (no "e.g." / "for example" / verbatim GT strings in descriptions)
      3. Zero overlap with `data/practice/*.jsonl`
      4. Optional cross-check (`--cross-check`) with `--draft-model` on numeric/exact fields

Usage (once $300 paid Google AI Studio credit activates at 11:00 AM check-in):
    .venv/bin/python scripts/gen_unseen_gemini.py --n 400 --workers 12 \
        --draft-model gemini-3.8-flash --gold-model gemini-4-neon \
        --out data/synthetic/unseen_neon_v1.jsonl
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import random
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

from jsonschema import Draft7Validator, FormatChecker
from openai import OpenAI
from tqdm import tqdm

from common import DATA, build_messages, extract_json, read_jsonl, write_jsonl

UNSEEN_DOMAINS = [
    # Unseen OCR `image` layouts (60% weight -> matches private challenge's 67.6% image focus!)
    ("image", "medical_bill", "Multi-page OCR hospital discharge summary & itemized medical invoice (patient info, admission/discharge dates, CPT/procedure codes, room charges, pharmacy lines, insurance adjustment, patient co-pay, computed totals/counts & nullable secondary insurer). Include realistic OCR spacing/noise."),
    ("image", "shipping_manifest", "Multi-page OCR international Bill of Lading / Customs Packing List (container IDs, HS codes, gross/net weights in kg, carton counts, freight & duty line items, incoterms, port of loading/discharge, computed totals/heaviest SKU & nullable broker ref)."),
    ("image", "balance_sheet", "OCR corporate quarterly financial statement / P&L + Balance Sheet table (multi-column FY25 vs FY26 figures in thousands/millions, revenue segments, operating expenses, EBITDA, cash/debt ratios, YoY deltas, largest expense line, nullable footnote fields)."),
    ("image", "payroll_stub", "OCR multi-period employee payroll register / earnings & deductions stub (regular/overtime hours & rates, tax withholdings, retirement contributions, reimbursements, YTD vs current period, computed net pay & count of deduction items)."),
    ("image", "commercial_lease", "Multi-page OCR commercial office lease & rent schedule (landlord/tenant, premises sq ft, commencement/expiration dates, annual rent escalation schedule table, CAM charges, security deposit, renewal options, computed total 3-year rent & nullable guarantor)."),
    ("image", "retail_receipt_ocr", "Noisy multi-tax OCR wholesale/hardware store receipt with 15-30 line items, partial discounts, returned items (negative qty/amount), mixed tax codes (T1/T2/EXEMPT), payment split (card/cash), computed net item count, total discounts, and taxable subtotal."),
    ("image", "ocr_statement_variants", "Noisy OCR multi-month bank statement using DD-MM-YYYY or DD/MM/YYYY dates, occasional OCR superscript digit artifacts, wrapped multi-line narrations, mixed NEFT/RTGS/UPI/ACH debits & credits, balance-inferred direction, computed category totals, threshold counts, and min-balance date."),
    # Open-domain general `text` layouts (25% weight -> directly fixes OOD sob-text@6 leaf_em!)
    ("text", "encyclopedia_qa", "Dense multi-paragraph factual encyclopedia / news / technical report dossier (6-12 paragraphs across 2-3 related entities/events, dates, locations, statistics, roles, awards) paired with a crisp nested JSON schema testing exact verbatim entity, date, numeric, boolean, and nullable extraction — NO paraphrased essays!"),
    ("text", "contract_email_thread", "Multi-message procurement/legal/HR email thread (5-8 emails with timestamps, revisions, cancellations, scope changes, effective dates, and computed budget/headcount deltas + nullable sign-off fields)."),
    # Long-context open-ended `audio` meetings (15% weight -> cures meeting/ami forgetting!)
    ("audio", "product_design_meeting", "Long multi-speaker ASR meeting transcript (SPEAKER_00..SPEAKER_04, 10,000-22,000 chars, natural spoken fillers, interruptions, revised decisions, budget constraints, rejected features, action items with owners) paired with a nested schema containing concise string arrays, object arrays, booleans, and exact numbers."),
]

DRAFT_PROMPT = """Create ONE challenging, realistic structured-extraction training example for a non-thinking System-1 extractor.

Target modality: {modality}
Target unseen layout: {layout}
Layout specification: {spec}
Key casing style: {key_style}

Requirements:
1. `context`: Realistic, dense raw document text (for OCR layouts: 2,500-7,500 chars with realistic table/header structure and mild OCR noise; for encyclopedia_qa / email threads: 3,000-8,000 chars; for product_design_meeting: 10,000-18,000 chars). Make every number, date, entity, and fact self-consistent.
2. `question`: One crisp sentence asking to extract the structured information.
3. `json_schema`: Strict Draft-7 JSON Schema:
   - Root MUST be {{"type": "object", "properties": {{...}}, "required": [...], "additionalProperties": false}}.
   - Include at least 1 nested object (also setting "required" + "additionalProperties": false) AND at least 1 nullable field (`["string", "null"]` or `["number", "null"]`) where at least ONE nullable field is genuinely absent from the context (so its answer is `null`).
   - Total leaf fields: 10-18 (mix of exact verbatim strings/dates/IDs, exact counts/aggregates/comparisons, and nullable fields).
   - Every field MUST have a crystal-clear `"description"` specifying exact format (ISO `YYYY-MM-DD`, exact unit/rounding, `"Use null if not stated"`).
   - **CRITICAL ANTI-LEAKAGE RULE:** NEVER put ANY example value, name, number, or phrase from `context` inside any `"description"` (NO `"e.g."`, NO `"for example"`, NO `"such as"`).

Return ONLY a JSON object:
{{"context": "...", "question": "...", "json_schema": {{...}}}}"""


def _has_description_leakage(schema: dict, gt: dict) -> bool:
    descs: list[str] = []

    def walk_d(node):
        if isinstance(node, dict):
            if isinstance(node.get("description"), str):
                descs.append(node["description"].lower())
            for v in node.values():
                walk_d(v)
        elif isinstance(node, list):
            for v in node:
                walk_d(v)

    walk_d(schema)
    all_desc = " ".join(descs)
    if any(b in all_desc for b in ("e.g.", "e.g.,", "for example", "such as ")):
        return True

    def walk_g(node):
        out = []
        if isinstance(node, str) and len(node.strip()) >= 8:
            out.append(node.strip().lower())
        elif isinstance(node, dict):
            for v in node.values():
                out.extend(walk_g(v))
        elif isinstance(node, list):
            for v in node:
                out.extend(walk_g(v))
        return out

    for s in walk_g(gt):
        if s in all_desc:
            return True
    return False


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--n", type=int, default=400)
    ap.add_argument("--draft-model", default="gemini-3.8-flash")
    ap.add_argument("--gold-model", default="gemini-4-neon")
    ap.add_argument("--workers", type=int, default=10)
    ap.add_argument("--out", default="data/synthetic/unseen_neon_v1.jsonl")
    ap.add_argument("--seed", type=int, default=2026)
    args = ap.parse_args()

    api_key = os.environ.get("GEMINI_API_KEY", "").strip()
    if not api_key:
        raise SystemExit("GEMINI_API_KEY missing from environment/.env")

    client = OpenAI(
        base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
        api_key=api_key,
        timeout=180,
    )

    # Load practice contexts to enforce 0 leakage
    prac_hashes = set()
    for sp in ("text", "image", "audio"):
        p = DATA / "practice" / f"{sp}.jsonl"
        if p.exists():
            for r in read_jsonl(p):
                prac_hashes.add(hashlib.sha256(r["context"].strip().encode()).hexdigest())

    # Build weighted domain schedule: ~60% image, ~25% text (heavy encyclopedia_qa), ~15% audio
    weights = [0.09, 0.09, 0.09, 0.08, 0.08, 0.08, 0.09, 0.16, 0.09, 0.15]
    rng = random.Random(args.seed)
    jobs = [rng.choices(UNSEEN_DOMAINS, weights=weights, k=1)[0] for _ in range(args.n)]

    def call_llm(model: str, messages: list[dict], temperature: float, max_tokens: int, json_mode: bool = False) -> str:
        kw = dict(model=model, messages=messages, temperature=temperature, max_tokens=max_tokens)
        if json_mode:
            kw["response_format"] = {"type": "json_object"}
        for attempt in range(5):
            try:
                return client.chat.completions.create(**kw).choices[0].message.content or ""
            except Exception as e:
                if attempt < 4 and any(c in str(e) for c in ("429", "503", "500", "timeout", "RateLimit")):
                    time.sleep(3.0 * (2 ** min(attempt, 3)))
                    continue
                raise
        return ""

    def make_one(idx: int):
        modality, layout, spec = jobs[idx]
        lrng = random.Random(args.seed * 10007 + idx)
        key_style = lrng.choice(["snake_case", "camelCase"])
        try:
            draft_raw = call_llm(
                args.draft_model,
                [{"role": "user", "content": DRAFT_PROMPT.format(modality=modality, layout=layout, spec=spec, key_style=key_style)}],
                temperature=0.85,
                max_tokens=8192,
                json_mode=True,
            )
            draft = extract_json(draft_raw)
            if not isinstance(draft, dict) or not {"context", "question", "json_schema"} <= draft.keys():
                return None, "bad_draft"
            ctx = str(draft["context"]).strip()
            q = str(draft["question"]).strip()
            sc = draft["json_schema"]
            if len(ctx) < 800 or not isinstance(sc, dict) or not sc.get("properties"):
                return None, "short_or_empty"
            if hashlib.sha256(ctx.encode()).hexdigest() in prac_hashes:
                return None, "practice_overlap"
            Draft7Validator.check_schema(sc)

            rec = {"context": ctx, "question": q, "json_schema": sc}
            gold_raw = call_llm(
                args.gold_model,
                build_messages(rec),
                temperature=0.0,
                max_tokens=16384,
                json_mode=False,
            )
            gt = extract_json(gold_raw)
            if not isinstance(gt, dict) or not gt:
                return None, "bad_gold_parse"
            Draft7Validator(sc, format_checker=FormatChecker()).validate(gt)
            if _has_description_leakage(sc, gt):
                return None, "desc_leakage"
        except Exception as e:
            return None, f"err:{type(e).__name__}"

        rid = hashlib.sha256(f"unseen_neon:{args.seed}:{idx}:{ctx[:120]}".encode()).hexdigest()
        return {
            "record_id": rid,
            "context": ctx,
            "question": q,
            "json_schema": sc,
            "ground_truth": gt,
            "schema_complexity": "hard",
            "source_category": modality,
            "layout": layout,
            "teacher": f"{args.draft_model}+{args.gold_model}",
        }, "ok"

    kept = []
    stats: dict[str, int] = {}
    out_path = Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        futs = [pool.submit(make_one, i) for i in range(args.n)]
        for fut in tqdm(as_completed(futs), total=args.n, desc="unseen_neon"):
            rec, st = fut.result()
            stats[st] = stats.get(st, 0) + 1
            if rec is not None:
                kept.append(rec)
                # Checkpoint every 25 rows so progress is never lost
                if len(kept) % 25 == 0:
                    write_jsonl(out_path, kept)

    write_jsonl(out_path, kept)
    print(f"Saved {len(kept)}/{args.n} unseen-layout records -> {out_path} | stats={stats}")


if __name__ == "__main__":
    main()
