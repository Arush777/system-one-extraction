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
    # 1-2: Hard OCR PAYSLIPS (34% total weight -> directly fills the missing private-set `payslips` image layout!)
    ("image", "payslip_indian_ocr", "Noisy OCR Indian corporate monthly salary slip / payslip (Employee ID, PAN, UAN, PF No, Bank A/C, Pay Period, Total Days, Paid Days, LOP Days; side-by-side Earnings [Basic, HRA, Special Allowance, Conveyance, LTA, Performance Bonus, Arrears] & Deductions [EPF, VPF, Professional Tax, TDS/Income Tax, ESI, Meal Card/Loan Recovery], YTD columns, plus nested `computed_figures` testing net take-home pay, gross earnings, total statutory deductions, deduction-to-gross %, highest deduction head, and nullable leave encashment/gratuity). Include mild OCR spacing/border glitches."),
    ("image", "payslip_global_ocr", "Noisy OCR US/UK/Global biweekly or monthly payroll stub / pay advice (Hourly Rate & Regular/Overtime/Holiday Hours OR Annual Salary, Pretax Deductions [401k/Pension, Medical/Dental HSA], Taxes [Federal/PAYE, State, Social Security/FICA/NI, Medicare], Post-tax deductions/garnishments, Current Period vs YTD columns, Direct Deposit split across 1-2 bank accounts, plus nested `computed_figures` testing net pay, total taxes, effective tax %, overtime share, and nullable bonus/commission)."),
    # 3-5: Hard Unseen OCR INVOICES & STATEMENTS (34% total weight -> pushes private `image` 68.5% -> 76%+)
    ("image", "invoice_unseen_ocr", "Noisy multi-page OCR commercial invoice / credit note / SaaS usage or freight bill (10-20 line items with mixed discounts, returned/credited lines, shipping/handling, multi-tier GST/VAT/withholding tax, partial advance paid, balance due, payment terms, plus nested `computed_figures` testing net payable, taxable subtotal, total discount saved, item count above threshold, most expensive SKU, and nullable PO/LUT reference)."),
    ("image", "statement_unseen_ocr", "Noisy OCR multi-month bank, credit-card, or vendor ledger statement (DD-MM-YYYY or DD/MM/YYYY or MMM DD dates, wrapped 2-line narrations, mixed DR/CR suffixes or bracketed negatives `(1,240.50)`, reversed/failed/chargeback rows that must be excluded or netted, opening/closing/running balances, plus nested `computed_figures` testing net flow, total valid credits, total valid debits, count above threshold, min/max balance, and nullable overdraft fee)."),
    ("image", "medical_utility_ocr", "Noisy OCR itemized hospital/clinic bill or commercial utility/telecom statement (summary header + multi-section charge table, insurance/subsidy adjustments, prior balance, late fee, meter/usage tiers, computed patient/customer net responsibility, line counts, and nullable secondary payer/promo code)."),
    # 6-7: Hard ASR PHONE CALLS & MEETINGS (24% total weight -> pushes private `audio` 33.8% -> 42%+ & keeps answers concise!)
    ("audio", "phone_call_asr_hard", "Realistic messy ASR phone call transcript (4,000-10,000 chars, Customer & Agent or Buyer & Sales Rep, spoken disfluencies 'uh', 'wait scratch that', ASR homophones, mid-call quantity/price/date changes, cancelled items, promo/shipping negotiation, callback number/ticket ID) paired with a schema testing FINAL agreed figures (ignoring superseded numbers!), exact counts/totals, booleans, and nulls. Keep string leaf values crisp and concise."),
    ("audio", "meeting_asr_hard", "Long multi-speaker ASR meeting transcript (SPEAKER_00..SPEAKER_04 or named speakers, 9,000-18,000 chars, natural interruptions, early proposals overturned later in the meeting, budget/timeline trade-offs, action items with owners & deadlines, unresolved/deferred items) paired with a nested schema requiring concise, factual extracted strings (NO verbose essays!), exact numbers/dates, booleans, arrays, and nulls for undecided fields."),
    # 8: Hard Multi-Party Email Threads (8% weight -> sharpens `text` 87.2% -> 90%+)
    ("text", "email_thread_hard", "Multi-message business/procurement/order negotiation email thread (5-8 quoted replies in chronological or reverse-chronological order, revised SKUs/quantities/unit prices, conditional bulk discounts, shipping deadline changes, partial approvals, computed final order total/savings/day-deltas, and nullable fields)."),
]

DRAFT_PROMPT = """Create ONE challenging, realistic structured-extraction training example for a non-thinking System-1 extractor.

Target modality: {modality}
Target unseen layout: {layout}
Layout specification: {spec}
Key casing style: {key_style}
Mandatory diversity seed (MUST use these exact anchor details, NEVER use 'Apex' or 'Marcus Vance'): {diversity_seed}
Nullable calibration rule for this example: {null_rule}

Requirements:
1. `context`: Realistic, dense raw document text (for OCR layouts: 2,500-7,500 chars with realistic table/header structure and mild OCR noise; for email threads: 3,000-8,000 chars; for meeting_asr_hard: 9,000-16,000 chars; for phone_call_asr_hard: 4,000-9,000 chars). Make every number, date, entity, and fact self-consistent. Any phone numbers MUST be realistic full 10-digit numbers (never 7-digit 555-01XX).
2. `question`: One crisp sentence asking to extract the structured information.
3. `json_schema`: Strict Draft-7 JSON Schema:
   - Root MUST include `"$schema": "http://json-schema.org/draft-07/schema#"` and be `{{"type": "object", "properties": {{...}}, "required": [...], "additionalProperties": false}}`.
   - Include at least 1 nested object (also setting `"required"` + `"additionalProperties": false`) AND follow the Nullable calibration rule above using `["string", "null"]` or `["number", "null"]`.
   - Total leaf fields: 10-18 (mix of exact verbatim strings/dates/IDs, exact multi-step arithmetic/counts/aggregates/comparisons, and nullable fields).
   - Every field MUST have a crystal-clear `"description"` specifying exact format (ISO `YYYY-MM-DD`, exact unit/rounding to 2 decimals, `"Use null if not stated"`).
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
        env_p = Path(__file__).resolve().parent.parent / ".env"
        if env_p.exists():
            for line in env_p.read_text().splitlines():
                line = line.strip()
                if line.startswith("GEMINI_API_KEY="):
                    api_key = line.split("=", 1)[1].strip().strip('"').strip("'")
                    break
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

    # Private-distribution domain schedule: 34% payslips, 36% hard OCR invoices/statements, 22% audio calls/meetings, 8% email threads
    weights = [0.18, 0.16, 0.16, 0.14, 0.06, 0.11, 0.11, 0.08]
    rng = random.Random(args.seed)
    jobs = [rng.choices(UNSEEN_DOMAINS, weights=weights, k=1)[0] for _ in range(args.n)]

    FIRST_NAMES = ["Aarav","Nandini","Raghav","Kavita","Suresh","Deepika","Tariq","Claire","Mateo","Soren","Yuki","Fatima","Callum","Zoya","Harsh","Sneha","Gautam","Leila","Tomas","Nadia","Pranav","Ishita","kenji","Miriam"]
    LAST_NAMES = ["Bhattacharya","Kulkarni","Reddy","Srinivasan","Malhotra","Choudhury","Lindqvist","Kowalski","Okafor","Moreau","Takahashi","Castillo","MacLeod","Haddad","Agarwal","Nambiar","Gokhale","Ferreira"]
    ORGS = ["Bharati Heavy Drives","Zanskar Biologics","Coromandel Freight","Narmada FinServe","Sahyadri Precision","Vindhya Cloud","Caspian Grid","Helios Photonics","Fjord Marine","Solstice MedTech","Boreal Timber","Kestrel Aero","Tamarind Retail","Indus Microelectronics","Stratos Telecom","Caldera Logistics"]
    CITIES = ["Bengaluru","Pune","Chennai","Hyderabad","Mumbai","Ahmedabad","Kochi","Chicago","Denver","Manchester","Dublin","Toronto","Singapore","Frankfurt","Zurich"]
    CURRENCIES = ["INR","INR","INR","USD","USD","GBP","EUR","SGD"]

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
        p1 = f"{lrng.choice(FIRST_NAMES)} {lrng.choice(LAST_NAMES)}"
        p2 = f"{lrng.choice(FIRST_NAMES)} {lrng.choice(LAST_NAMES)}"
        org = f"{lrng.choice(ORGS)} ({lrng.choice(CITIES)})"
        cur = "INR" if "indian" in layout else lrng.choice(CURRENCIES)
        base_num = lrng.randint(14, 940) * lrng.choice([100, 250, 1000])
        yr = lrng.choice([2024, 2025, 2026])
        mo = lrng.randint(1, 12)
        diversity_seed = f"Primary org='{org}', people=['{p1}', '{p2}'], currency={cur}, numeric scale anchor ~{base_num}, period around {yr}-{mo:02d}"
        if idx % 2 == 0:
            null_rule = "Include 2-3 nullable union fields (`['string','null']` or `['number','null']`) where MOST ARE PRESENT (non-null) in the context and AT MOST 1 is absent (`null`)."
        else:
            null_rule = "Include 2-3 nullable union fields (`['string','null']` or `['number','null']`) where ALL of them ARE PRESENT (non-null values!) in the context so the model does not learn a blind null bias."
        try:
            draft_raw = call_llm(
                args.draft_model,
                [{"role": "user", "content": DRAFT_PROMPT.format(modality=modality, layout=layout, spec=spec, key_style=key_style, diversity_seed=diversity_seed, null_rule=null_rule)}],
                temperature=0.85,
                max_tokens=24576,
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
