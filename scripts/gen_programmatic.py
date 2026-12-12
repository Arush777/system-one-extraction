"""Programmatic exact-math synthetic data generator (Pillar 1 of the 3-pillar data engine).

Generates realistic, messy, schema-diverse training records across:
  1. text  / order_thread         (Indian B2B RFQ -> quote -> PO -> revisions/cancellations)
  2. text  / saas_proposal        (UNSEEN layout: SaaS quote/contract revision email thread)
  3. image / invoice              (classic_gst, modern, ledger_long, compact_bill OCR GST invoices)
  4. image / statement            (debit_credit_cols, narration_table, running_passbook bank statements)
  5. image / expense_report       (UNSEEN layout: multi-line corporate expense/freight claim OCR)
  6. audio / order_call           (ASR order call with corrections, relative dates, advance %)
  7. audio / support_call         (ASR complaint/refund call with withdrawn items, % refund, day diffs)
  8. audio / vendor_review        (UNSEEN layout: multi-speaker meeting with nested arrays & booleans)

Every single numeric/date/filter ground truth is computed deterministically in Python (Decimal / date)
and validated against Draft-7 JSON Schema. Zero API cost, zero arithmetic label noise.

Usage:
  python scripts/gen_programmatic.py --out data/synthetic/prog_v1.jsonl --n-per-domain 120 --seed 42
"""
from __future__ import annotations

import argparse
import hashlib
import json
import random
from datetime import date, timedelta
import calendar
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path
from typing import Any

from jsonschema import Draft7Validator

from common import write_jsonl

# ---------------------------------------------------------------------------
# Helpers: exact math, Indian currency formatting, key-style randomization
# ---------------------------------------------------------------------------

def D(x: Any) -> Decimal:
    return Decimal(str(x))

def r2(val: Decimal) -> int | float:
    q = val.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
    if q == q.to_integral_value():
        return int(q)
    return float(q)

def fmt_indian(val: Decimal | float | int, decimals: int = 2) -> str:
    d = D(val).quantize(Decimal("1." + "0" * decimals) if decimals else Decimal("1"), rounding=ROUND_HALF_UP)
    neg = d < 0
    s = f"{abs(d):.{decimals}f}"
    whole, *frac = s.split(".")
    if len(whole) > 3:
        last3 = whole[-3:]
        rest = whole[:-3]
        parts = []
        while len(rest) > 2:
            parts.append(rest[-2:])
            rest = rest[:-2]
        if rest:
            parts.append(rest)
        whole = ",".join(reversed(parts)) + "," + last3
    out = f"{whole}.{frac[0]}" if frac else whole
    return f"-{out}" if neg else out

def fmt_intl(val: Decimal | float | int, decimals: int = 2) -> str:
    d = D(val).quantize(Decimal("1." + "0" * decimals) if decimals else Decimal("1"), rounding=ROUND_HALF_UP)
    return f"{d:,.{decimals}f}"

def to_camel(snake: str) -> str:
    parts = snake.split("_")
    return parts[0] + "".join(p.capitalize() for p in parts[1:])

def fmt_date(d: date, style: int) -> str:
    if style == 0:
        return d.strftime("%d %B %Y")
    if style == 1:
        return d.strftime("%d %b %Y")
    if style == 2:
        return d.strftime("%b %d, %Y")
    if style == 3:
        return d.strftime("%d/%m/%Y")
    return d.strftime("%d-%m-%Y")

def ocr_noise(text: str, rng: random.Random, prob: float = 0.08) -> str:
    """Light realistic OCR line breaks / extra spacing without corrupting key values."""
    lines = text.splitlines()
    out = []
    for line in lines:
        if rng.random() < prob and " " in line and len(line) > 35:
            idx = line.find(" ", len(line) // 2)
            if idx != -1:
                out.append(line[:idx])
                out.append(line[idx + 1:])
                continue
        out.append(line)
    return "\n".join(out)

# ---------------------------------------------------------------------------
# Synthetic pools (diverse Indian + global B2B entities, items, states)
# ---------------------------------------------------------------------------

FIRST_NAMES = [
    "Aarav", "Ananya", "Rohan", "Meera", "Vikram", "Priya", "Siddharth", "Kavita",
    "Nikhil", "Divya", "Arjun", "Sneha", "Karan", "Neha", "Rajesh", "Pooja",
    "Varun", "Shreya", "Manish", "Tanvi", "Harsh", "Ritu", "Deepak", "Aditi",
    "Daniel", "Rachel", "Marcus", "Hannah", "Omar", "Elena", "Samir", "Nisha",
]
LAST_NAMES = [
    "Sharma", "Patel", "Iyer", "Nair", "Mehta", "Desai", "Kulkarni", "Reddy",
    "Verma", "Gupta", "Joshi", "Malhotra", "Rao", "Bhatia", "Kapoor", "Menon",
    "Chatterjee", "Banerjee", "Singh", "Kaur", "Agarwal", "Choudhary", "Bansal", "Khanna",
]
COMPANY_PREFIX = [
    "Apex", "Shakti", "Vanguard", "Deccan", "Bharat", "Horizon", "Zenith", "Kaveri",
    "Indus", "Navkar", "Pragati", "Crest", "Meridian", "Surya", "Trident", "Pinnacle",
    "Malabar", "Sahyadri", "Narmada", "Vindhya", "Aravalli", "Coromandel", "Nilgiri", "Satpura",
]
COMPANY_SECTOR = [
    "Engineering", "Infra", "Logistics", "Chemicals", "Textiles", "Polymers", "Systems",
    "Tech", "Industries", "Traders", "Supplies", "Enterprises", "Solutions", "Distributors",
    "Components", "Healthcare", "Foods", "Motors", "Energy", "Materials",
]
COMPANY_SUFFIX = ["Pvt Ltd", "LLP", "Industries", "Traders", "Enterprises", "Corp"]

CITIES = [
    ("Bengaluru", "Karnataka", "29"), ("Mumbai", "Maharashtra", "27"), ("Pune", "Maharashtra", "27"),
    ("Hyderabad", "Telangana", "36"), ("Chennai", "Tamil Nadu", "33"), ("Ahmedabad", "Gujarat", "24"),
    ("Vadodara", "Gujarat", "24"), ("Surat", "Gujarat", "24"), ("Jaipur", "Rajasthan", "08"),
    ("Udaipur", "Rajasthan", "08"), ("Kolkata", "West Bengal", "19"), ("Kochi", "Kerala", "32"),
    ("Coimbatore", "Tamil Nadu", "33"), ("Gurugram", "Haryana", "06"), ("Faridabad", "Haryana", "06"),
    ("Noida", "Uttar Pradesh", "09"), ("Lucknow", "Uttar Pradesh", "09"), ("Amritsar", "Punjab", "03"),
    ("Chandigarh", "Chandigarh", "04"), ("Indore", "Madhya Pradesh", "23"),
]

ITEMS_CATALOG = [
    ("PPC Cement IS 1489 50kg Bag", "Bag", "2523", 320, 460, 28),
    ("TMT Steel Bar Fe 550D 12mm", "Kg", "7214", 54, 78, 18),
    ("MS Channel ISMC 100x50mm", "Kg", "7216", 58, 82, 18),
    ("SS 316 Bright Round Bar 25mm dia", "Kg", "7222", 340, 520, 18),
    ("PVC SWR Pipe 110mm Type B 3m Length", "Mtr", "3917", 180, 290, 18),
    ("LED Flood Light 100W IP66", "Nos", "9405", 2400, 3900, 18),
    ("LED Batten 20W 4 ft", "Nos", "9405", 145, 260, 18),
    ("MCB 63A Triple Pole C-Curve", "Nos", "8536", 1450, 2300, 18),
    ("A4 Copier Paper 75 GSM 500 Sheets", "Ream", "4802", 220, 310, 12),
    ("Thermal Paper Roll 79mm x 50m", "Roll", "4811", 52, 95, 18),
    ("3-Ply Corrugated Box 12x10x8 inch", "Nos", "4819", 14, 28, 18),
    ("Packaged Drinking Water 1L (Case of 12)", "Box", "2201", 120, 195, 18),
    ("Compatible Toner Cartridge 88A", "Nos", "8443", 850, 1450, 18),
    ("Visiting Card Printing 350 GSM Matt Lamination (Box of 100)", "Box", "4911", 160, 420, 12),
    ("Ceramic Wall Tiles 300x450mm Glossy (Box of 6)", "Box", "6907", 420, 680, 18),
    ("White Cement Based Wall Putty 40kg", "Bag", "3214", 720, 960, 18),
    ("Turmeric Powder Curcumin 3%", "Kg", "0910", 210, 340, 5),
    ("Green Cardamom 7mm Bold", "Kg", "0908", 1850, 2800, 5),
    ("Refined Sunflower Oil 15L Tin", "Tin", "1512", 1650, 2250, 5),
    ("Spray Dried Instant Coffee", "Kg", "2101", 880, 1350, 18),
    ("Sterile Latex Surgical Gloves Size 7.5", "Pair", "4015", 24, 48, 5),
    ("IV Cannula 20G with Injection Port", "Nos", "9018", 22, 45, 12),
    ("Pneumatic Cylinder Bore 50mm x 100mm Stroke", "Nos", "8412", 2800, 4600, 18),
    ("Induction Motor Rewinding 10HP", "Job", "998717", 6500, 11500, 18),
    ("NABL Calibration of Pressure Gauge", "Nos", "998346", 750, 1350, 18),
    ("Legal Consultation & Agreement Drafting", "Hrs", "998211", 3200, 5800, 18),
    ("GST Return Filing & Compliance (Monthly)", "Month", "998231", 2800, 5200, 18),
    ("UI/UX Design Services with Figma Prototypes", "Hrs", "998391", 1500, 2900, 18),
    ("VAPT Security Audit - Web Application", "Job", "998319", 85000, 240000, 18),
    ("Electrical Wiring Installation Work for Office Premises", "Job", "995461", 95000, 220000, 18),
    ("Silent Diesel Generator Set 62.5kVA CPCB IV+", "Nos", "8502", 520000, 880000, 28),
    ("ERP Implementation and Customization", "Job", "998314", 180000, 450000, 18),
    ("Distribution Transformer 100kVA Oil Cooled", "Nos", "8504", 160000, 280000, 18),
    ("Jute Shopping Bag with Handle 14x16 inch", "Nos", "4202", 65, 125, 5),
    ("Fresh Wheat Flour Chakki Atta 50kg", "Bag", "1101", 1450, 1950, 0),
]

BANKS = [
    ("HDFC BANK", "HDFC"), ("ICICI Bank", "ICIC"), ("KOTAK MAHINDRA BANK", "KKBK"),
    ("AXIS BANK", "UTIB"), ("STATE BANK OF INDIA", "SBIN"), ("INDUSIND BANK", "INDB"),
]

# ---------------------------------------------------------------------------
# Schema builder: randomizes naming style, nesting, and field subset
# ---------------------------------------------------------------------------

def build_schema_and_gt(
    rng: random.Random,
    base_specs: list[tuple[str, Any, Any, str]],
    computed_specs: list[tuple[str, Any, Any, str]],
    *,
    min_base: int = 3,
    max_base: int = 5,
    min_comp: int = 5,
    max_comp: int = 8,
) -> tuple[dict, dict]:
    """
    Each spec is (snake_name, json_type_or_schema_dict, value, description).
    Randomly chooses:
      - subset of base + computed fields
      - key style: snake_case | camelCase | prefixed flat (analysis_*) | nested (analysis / computed_figures / computedFigures)
    """
    chosen_base = rng.sample(base_specs, k=min(len(base_specs), rng.randint(min_base, max_base)))
    chosen_comp = rng.sample(computed_specs, k=min(len(computed_specs), rng.randint(min_comp, max_comp)))

    style = rng.choice(["snake_nested", "camel_nested", "snake_prefix", "camel_prefix", "snake_flat"])
    use_camel = style in ("camel_nested", "camel_prefix")

    def field_schema(t_spec, desc):
        if isinstance(t_spec, dict):
            s = dict(t_spec)
            s["description"] = desc
            return s
        return {"type": t_spec, "description": desc}

    props: dict[str, Any] = {}
    gt: dict[str, Any] = {}

    for name, t_spec, val, desc in chosen_base:
        k = to_camel(name) if use_camel else name
        props[k] = field_schema(t_spec, desc)
        gt[k] = val

    if style in ("snake_nested", "camel_nested"):
        nest_key = rng.choice(["analysis", "computed_figures", "summary"]) if not use_camel else rng.choice(["analysis", "computedFigures", "summary"])
        sub_props: dict[str, Any] = {}
        sub_gt: dict[str, Any] = {}
        for name, t_spec, val, desc in chosen_comp:
            k = to_camel(name) if use_camel else name
            sub_props[k] = field_schema(t_spec, desc)
            sub_gt[k] = val
        props[nest_key] = {
            "type": "object",
            "description": "Figures worked out from the whole document.",
            "properties": sub_props,
            "required": list(sub_props.keys()),
            "additionalProperties": False,
        }
        gt[nest_key] = sub_gt
    elif style in ("snake_prefix", "camel_prefix"):
        pref = rng.choice(["analysis", "computed_figures"])
        for name, t_spec, val, desc in chosen_comp:
            full = f"{pref}_{name}"
            k = to_camel(full) if use_camel else full
            props[k] = field_schema(t_spec, desc)
            gt[k] = val
    else:
        for name, t_spec, val, desc in chosen_comp:
            props[name] = field_schema(t_spec, desc)
            gt[name] = val

    schema = {
        "type": "object",
        "properties": props,
        "required": list(props.keys()),
        "additionalProperties": False,
    }
    Draft7Validator(schema).validate(gt)
    return schema, gt

def rand_person(rng: random.Random) -> tuple[str, str]:
    fn, ln = rng.choice(FIRST_NAMES), rng.choice(LAST_NAMES)
    return fn, f"{fn} {ln}"

def rand_company(rng: random.Random) -> tuple[str, str]:
    p = rng.choice(COMPANY_PREFIX)
    s = rng.choice(COMPANY_SECTOR)
    suf = rng.choice([x for x in COMPANY_SUFFIX if x.lower() != s.lower()])
    domain = p.lower() + rng.choice([".in", ".co.in", ".com"])
    return f"{p} {s} {suf}", domain

def price_str(rate: Decimal, rng: random.Random) -> str:
    """Occasionally render large Indian prices as 'Rs. X.XX lakh' just like real threads."""
    if rate >= Decimal("100000") and rng.random() < 0.45:
        lakhs = (rate / Decimal("100000")).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
        # Ensure exact correspondence!
        return f"Rs. {lakhs} lakh"
    return f"Rs. {fmt_indian(rate)}"

def make_rate(lo: int, hi: int, rng: random.Random) -> tuple[Decimal, str]:
    if lo >= 100000 and rng.random() < 0.45:
        lakhs = Decimal(str(round(rng.uniform(lo / 100000, hi / 100000), 2)))
        rate = (lakhs * Decimal("100000")).quantize(Decimal("0.01"))
        return rate, f"Rs. {lakhs} lakh"
    rate = Decimal(str(round(rng.uniform(lo, hi), 2)))
    return rate, f"Rs. {fmt_indian(rate)}"

# ---------------------------------------------------------------------------
# 1. TEXT: Indian B2B email order_thread
# ---------------------------------------------------------------------------

def gen_order_thread(rng: random.Random) -> dict:
    b_fn, b_full = rand_person(rng)
    s_fn, s_full = rand_person(rng)
    b_comp, b_dom = rand_company(rng)
    s_comp, s_dom = rand_company(rng)
    b_email = f"{b_full.lower().replace(' ', '.')}@{b_dom}"
    s_email = f"{s_full.lower().replace(' ', '.')}@{s_dom}"
    city, _, _ = rng.choice(CITIES)
    dstyle = rng.choice([0, 1, 2])

    start_d = date(2026, rng.randint(1, 10), rng.randint(1, 25))
    d_quote = start_d + timedelta(days=rng.randint(1, 2))
    d_po = d_quote + timedelta(days=rng.randint(1, 3))
    orig_deliv = d_po + timedelta(days=rng.randint(10, 35))
    final_deliv = orig_deliv

    has_quote_ref = rng.random() < 0.85
    quote_ref = f"QT-{rng.randint(1000, 9999)}" if has_quote_ref else None
    po_orig = f"PO/2026/{rng.randint(1000, 9999)}"
    po_final = po_orig
    po_cancelled = None

    adv_pct = rng.choice([None, None, 10, 15, 20, 25, 30, 40, 50])
    net_days = rng.choice([15, 30, 45, 60])
    pay_str = f"{adv_pct}% advance, balance Net {net_days}" if adv_pct else f"Net {net_days}"

    n_items = rng.randint(3, 7)
    chosen = rng.sample(ITEMS_CATALOG, k=n_items)
    items = []
    for desc, uom, _, lo, hi, _ in chosen:
        qty = rng.choice([1, 2, 3, 5, 8, 10, 12, 15, 20, 25, 30, 40, 50, 100, 200])
        rate, r_txt = make_rate(lo, hi, rng)
        items.append({
            "desc": desc, "uom": uom,
            "q_qty": qty, "f_qty": qty,
            "q_rate": rate, "q_rtxt": r_txt,
            "f_rate": rate, "f_rtxt": r_txt,
            "cancelled": False, "changed": False,
        })

    # Twists: cancellations, qty change, price renegotiation, delivery revision, PO replacement
    n_cancel = rng.choices([0, 1, 2], weights=[0.25, 0.55, 0.20])[0]
    n_cancel = min(n_cancel, n_items - 2)
    cancel_idxs = set(rng.sample(range(n_items), k=n_cancel))
    active_idxs = [i for i in range(n_items) if i not in cancel_idxs]

    qty_change_idxs = rng.sample(active_idxs, k=min(len(active_idxs), rng.choices([0, 1, 2], weights=[0.4, 0.45, 0.15])[0]))
    price_change_idxs = rng.sample(active_idxs, k=min(len(active_idxs), rng.choices([0, 1, 2], weights=[0.35, 0.45, 0.20])[0]))

    for idx in cancel_idxs:
        items[idx]["cancelled"] = True
    for idx in qty_change_idxs:
        delta = rng.choice([-3, -2, -1, 2, 3, 5, 10])
        new_q = max(1, items[idx]["q_qty"] + delta)
        if new_q != items[idx]["q_qty"]:
            items[idx]["f_qty"] = new_q
            items[idx]["changed"] = True
    for idx in price_change_idxs:
        disc_frac = Decimal(str(rng.choice([0.05, 0.08, 0.10, 0.12, 0.15])))
        new_r = (items[idx]["q_rate"] * (Decimal("1") - disc_frac)).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
        items[idx]["f_rate"] = new_r
        items[idx]["f_rtxt"] = f"Rs. {fmt_indian(new_r)}"
        items[idx]["changed"] = True

    deliv_revised = rng.random() < 0.55
    if deliv_revised:
        final_deliv = orig_deliv + timedelta(days=rng.randint(4, 18))

    po_replaced = (bool(cancel_idxs) or bool(qty_change_idxs) or bool(price_change_idxs)) and rng.random() < 0.55
    if po_replaced:
        po_cancelled = po_orig
        po_final = f"PO/2026/{rng.randint(1000, 9999)}"
        while po_final == po_cancelled:
            po_final = f"PO/2026/{rng.randint(1000, 9999)}"

    sep = "\n\n---\n\n" if rng.random() < 0.6 else "\n\n"
    subj = f"RFQ - Procurement for {city} site"
    emails = []

    # Email 1: RFQ
    rfq_lines = "\n".join(f"{i+1}. {it['desc']} - {it['q_qty']} {it['uom']}" for i, it in enumerate(items))
    emails.append(
        f"From: {b_full} <{b_email}>\nTo: {s_full} <{s_email}>\nDate: {fmt_date(start_d, dstyle)}\nSubject: {subj}\n\n"
        f"Dear {s_fn} ji,\n\nPls share your best quote for below items, delivery {city}:\n\n{rfq_lines}\n\n"
        f"Pls confirm unit rates, delivery date and payment terms.\n\nRgds,\n{b_full}\n{b_comp}"
    )

    # Email 2: Quote
    q_lines = "\n".join(f"{i+1}. {it['desc']} - {it['q_rtxt']} per {it['uom']} - qty {it['q_qty']}" for i, it in enumerate(items))
    q_mention = f"PFA our quote no. {quote_ref}." if quote_ref else "PFA our commercial quotation."
    emails.append(
        f"From: {s_full} <{s_email}>\nTo: {b_full} <{b_email}>\nDate: {fmt_date(d_quote, dstyle)}\nSubject: RE: {subj}\n\n"
        f"Dear {b_fn} ji,\n\nThanks for the enquiry. {q_mention} Unit rates below:\n\n{q_lines}\n\n"
        f"Delivery to {city} by {fmt_date(orig_deliv, dstyle)}. Payment terms: {pay_str}.\n\nRgds,\n{s_full}\n{s_comp}"
    )

    # Email 3: Initial PO
    q_ref_clause = f" against {quote_ref}" if quote_ref else ""
    emails.append(
        f"From: {b_full} <{b_email}>\nTo: {s_full} <{s_email}>\nDate: {fmt_date(d_po, dstyle)}\nSubject: {po_orig}{q_ref_clause}\n\n"
        f"Dear {s_fn},\n\nPFA PO no. {po_orig} dated {fmt_date(d_po, dstyle)}{q_ref_clause}. "
        f"All items, qty and rates as quoted. Delivery {city} by {fmt_date(orig_deliv, dstyle)}. Payment: {pay_str}.\n\n"
        f"Pls acknowledge.\n\nRgds,\n{b_full}\n{b_comp}"
    )

    # Email 4+: Changes
    d_chg = d_po + timedelta(days=rng.randint(1, 5))
    if cancel_idxs or qty_change_idxs or price_change_idxs:
        chg_bullets = []
        for idx in sorted(cancel_idxs):
            it = items[idx]
            chg_bullets.append(f"- Cancel item: {it['desc']} ({it['q_qty']} {it['uom']} @ {it['q_rtxt']})")
        for idx in sorted(qty_change_idxs):
            it = items[idx]
            if it["f_qty"] != it["q_qty"]:
                chg_bullets.append(f"- Change qty for {it['desc']} from {it['q_qty']} to {it['f_qty']} {it['uom']}")
        for idx in sorted(price_change_idxs):
            it = items[idx]
            chg_bullets.append(f"- Pls revise rate for {it['desc']}, currently {it['q_rtxt']} per {it['uom']} is on the higher side")
        emails.append(
            f"From: {b_full} <{b_email}>\nTo: {s_full} <{s_email}>\nDate: {fmt_date(d_chg, dstyle)}\nSubject: RE: {po_orig} - revisions\n\n"
            f"Hi {s_fn},\n\nFew changes needed on {po_orig}:\n" + "\n".join(chg_bullets) + "\n\nPls confirm asap.\n\nRgds,\n" + b_fn
        )
        d_rep = d_chg + timedelta(days=1)
        rep_parts = ["Noted your changes."]
        if price_change_idxs:
            for idx in sorted(price_change_idxs):
                it = items[idx]
                rep_parts.append(f"For {it['desc']}, we can revise unit rate to {it['f_rtxt']} per {it['uom']}.")
        if deliv_revised:
            rep_parts.append(f"Due to stock schedule, delivery on {fmt_date(orig_deliv, dstyle)} is not possible; revised delivery date is {fmt_date(final_deliv, dstyle)}.")
        emails.append(
            f"From: {s_full} <{s_email}>\nTo: {b_full} <{b_email}>\nDate: {fmt_date(d_rep, dstyle)}\nSubject: RE: {po_orig} - revisions\n\n"
            f"Dear {b_fn} ji,\n\n" + " ".join(rep_parts) + f"\n\nPayment remains {pay_str}.\n\nRgds,\n{s_fn}"
        )
        d_fin = d_rep + timedelta(days=1)
        bal_lines = "\n".join(
            f"{k+1}. {it['desc']} - {it['f_qty']} {it['uom']} @ {it['f_rtxt']}"
            for k, it in enumerate(it for it in items if not it["cancelled"])
        )
        if po_replaced:
            emails.append(
                f"From: {b_full} <{b_email}>\nTo: {s_full} <{s_email}>\nDate: {fmt_date(d_fin, dstyle)}\n"
                f"Subject: {po_final} - replaces cancelled {po_cancelled}\n\n"
                f"Dear {s_fn},\n\nAccepted. Please treat {po_cancelled} as cancelled/void. PFA replacement PO {po_final} dated {fmt_date(d_fin, dstyle)}:\n\n"
                f"{bal_lines}\n\nDelivery: {city}, {fmt_date(final_deliv, dstyle)}. Payment: {pay_str}.\n\nRgds,\n{b_full}\n{b_comp}"
            )
            order_date_for_days = d_po  # note: keep unambiguous by mentioning original PO date vs final
        else:
            emails.append(
                f"From: {b_full} <{b_email}>\nTo: {s_full} <{s_email}>\nDate: {fmt_date(d_fin, dstyle)}\nSubject: RE: {po_orig} - confirmed\n\n"
                f"Hi {s_fn},\n\nConfirmed under {po_final}. Final items:\n\n{bal_lines}\n\nDelivery {city} by {fmt_date(final_deliv, dstyle)}.\n\nRgds,\n{b_fn}"
            )
            order_date_for_days = d_po
    else:
        if deliv_revised:
            d_del = d_po + timedelta(days=2)
            emails.append(
                f"From: {s_full} <{s_email}>\nTo: {b_full} <{b_email}>\nDate: {fmt_date(d_del, dstyle)}\nSubject: RE: {po_orig} - delivery update\n\n"
                f"Dear {b_fn} ji,\n\nPO {po_orig} recd. Can we shift delivery from {fmt_date(orig_deliv, dstyle)} to {fmt_date(final_deliv, dstyle)}?\n\nRgds,\n{s_fn}"
            )
            emails.append(
                f"From: {b_full} <{b_email}>\nTo: {s_full} <{s_email}>\nDate: {fmt_date(d_del + timedelta(days=1), dstyle)}\nSubject: RE: {po_orig} - delivery update\n\n"
                f"OK, {fmt_date(final_deliv, dstyle)} accepted for {po_orig}.\n\nRgds,\n{b_fn}"
            )
        order_date_for_days = d_po

    # Exact computations
    active = [it for it in items if not it["cancelled"]]
    cancelled = [it for it in items if it["cancelled"]]
    final_order_val = sum((D(it["f_qty"]) * it["f_rate"] for it in active), D(0))
    cancelled_val = sum((D(it["q_qty"]) * it["q_rate"] for it in cancelled), D(0))
    discount_won = sum(((it["q_rate"] - it["f_rate"]) * D(it["f_qty"]) for it in active), D(0))
    total_units = sum(it["f_qty"] for it in active)
    changed_count = sum(1 for it in active if it["changed"])
    most_exp = max(active, key=lambda x: x["f_rate"])["desc"]

    base_specs = [
        ("quotation_ref", ["string", "null"], quote_ref, "The supplier's quotation number. Use null if the document does not state it."),
        ("po_number", ["string", "null"], po_final, "The buyer's purchase order number in force at the end of the thread (not a cancelled one). Use null if the document does not state it."),
        ("cancelled_po_number", ["string", "null"], po_cancelled, "An earlier purchase order number that was cancelled and replaced, if any. Use null if the document does not state it."),
        ("final_delivery_date", ["string", "null"], final_deliv.isoformat(), "Delivery date as finally agreed (after any revision), ISO 8601 (YYYY-MM-DD). Use null if the document does not state it."),
        ("original_delivery_date", ["string", "null"], orig_deliv.isoformat() if deliv_revised else None, "The earlier delivery date, only if it was later revised; ISO 8601 (YYYY-MM-DD). Use null if the document does not state it."),
        ("advance_percent", ["number", "null"], adv_pct, "Advance payment as a percentage (e.g. 20 for 20%). Give a JSON number without currency symbols, units or thousands separators. Use null if the document does not state it."),
        ("delivery_city", ["string", "null"], city, "City where goods are to be delivered. Use null if the document does not state it."),
    ]
    comp_specs = [
        ("final_order_value", ["number", "null"], r2(final_order_val), "Value of the final order in INR: sum of final quantity x final unit price over items not cancelled. Give a JSON number without currency symbols, units or thousands separators. Use null if the document does not state it."),
        ("items_cancelled", ["integer", "null"], len(cancelled), "Number of items cancelled during the thread. Give a JSON integer. Use null if the document does not state it."),
        ("total_units", ["number", "null"], total_units, "Sum of the final quantities of items not cancelled. Give a JSON number without currency symbols, units or thousands separators. Use null if the document does not state it."),
        ("cancelled_items_value", ["number", "null"], r2(cancelled_val), "Value in INR of the items that were cancelled, at the quantity and price agreed before cancellation; 0 if none. Give a JSON number without currency symbols, units or thousands separators. Use null if the document does not state it."),
        ("discount_won", ["number", "null"], r2(discount_won), "Total saving from renegotiated unit prices: (quoted price - final price) x final quantity, summed; 0 if none. Give a JSON number without currency symbols, units or thousands separators. Use null if the document does not state it."),
        ("most_expensive_item", ["string", "null"], most_exp, "Description, exactly as written, of the item not cancelled with the highest final unit price. Use null if the document does not state it."),
        ("changed_item_count", ["integer", "null"], changed_count, "Number of items (not cancelled) whose quantity or unit price changed during the thread. Give a JSON integer. Use null if the document does not state it."),
    ]
    if not po_replaced:
        comp_specs.append(("days_order_to_delivery", ["integer", "null"], (final_deliv - order_date_for_days).days, "Days from the order date to the final delivery date. Give a JSON integer. Use null if the document does not state it."))

    schema, gt = build_schema_and_gt(rng, base_specs, comp_specs, min_base=3, max_base=5, min_comp=5, max_comp=7)
    context = sep.join(emails)
    q = rng.choice([
        "Read the email exchange and fill in the final order information.",
        "Extract the order details from this email thread.",
        "Summarize the final agreed commercial order using the schema.",
    ])
    return _pack("email", "order_thread", "hard", context, q, schema, gt)

# ---------------------------------------------------------------------------
# 2. TEXT (UNSEEN LAYOUT): SaaS enterprise quote / contract negotiation thread
# ---------------------------------------------------------------------------

def gen_saas_proposal(rng: random.Random) -> dict:
    b_fn, b_full = rand_person(rng)
    s_fn, s_full = rand_person(rng)
    b_comp, b_dom = rand_company(rng)
    s_comp, s_dom = rand_company(rng)
    start_d = date(2026, rng.randint(1, 9), rng.randint(1, 25))
    go_live = start_d + timedelta(days=rng.randint(14, 60))
    term_months = rng.choice([12, 24, 36])
    quote_id = f"SQ-2026-{rng.randint(100, 999)}"
    has_msa = rng.random() < 0.65
    msa_ref = f"MSA-{rng.randint(4000, 9999)}" if has_msa else None

    modules = [
        ("Core Analytics Seats", rng.choice([25, 50, 75, 100, 150]), D(rng.choice([40, 55, 65, 80]))),
        ("SSO & Audit Compliance Pack", 1, D(rng.choice([450, 600, 900, 1200]))),
        ("API High-Throughput Tier", 1, D(rng.choice([300, 500, 750]))),
        ("Dedicated Sandbox Environments", rng.choice([2, 3, 4, 5]), D(rng.choice([150, 200, 250]))),
        ("Priority 24x7 SLA Add-on", 1, D(rng.choice([400, 650, 850]))),
    ]
    picked = rng.sample(modules, k=rng.randint(3, 5))
    lines = [{"name": n, "q_qty": q, "f_qty": q, "q_price": p, "f_price": p, "dropped": False} for n, q, p in picked]

    drop_idx = rng.randrange(len(lines)) if rng.random() < 0.6 else -1
    if drop_idx >= 0:
        lines[drop_idx]["dropped"] = True
    disc_idx = next((i for i in range(len(lines)) if i != drop_idx), 0)
    disc_pct = D(str(rng.choice([0.05, 0.08, 0.10, 0.12, 0.15, 0.20])))
    lines[disc_idx]["f_price"] = (lines[disc_idx]["q_price"] * (D("1") - disc_pct)).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)

    # Guarantee unique highest monthly line total (zero ambiguity on highest_cost_module)
    active_tmp = [l for l in lines if not l["dropped"]]
    totals = [D(l["f_qty"]) * l["f_price"] for l in active_tmp]
    max_t = max(totals)
    if totals.count(max_t) > 1:
        top_line = next(l for l in active_tmp if D(l["f_qty"]) * l["f_price"] == max_t)
        top_line["q_price"] += D("25")
        top_line["f_price"] += D("25")

    impl_fee = D(rng.choice([0, 2500, 5000, 7500]))
    impl_waived = impl_fee > 0 and rng.random() < 0.5
    final_impl = D(0) if impl_waived else impl_fee

    q_block = "\n".join(f"- {l['name']}: {l['q_qty']} x ${l['q_price']}/month" for l in lines)
    active = [l for l in lines if not l["dropped"]]
    monthly_total = sum((D(l["f_qty"]) * l["f_price"] for l in active), D(0))
    arr = monthly_total * D(12)
    tcv = monthly_total * D(term_months) + final_impl
    monthly_saving = sum(((l["q_price"] - l["f_price"]) * D(l["f_qty"]) for l in active), D(0))

    d2 = start_d + timedelta(days=2)
    d3 = d2 + timedelta(days=2)
    chg_txt = []
    if drop_idx >= 0:
        chg_txt.append(f"Please drop {lines[drop_idx]['name']} completely.")
    if lines[disc_idx]["f_price"] != lines[disc_idx]["q_price"]:
        chg_txt.append(f"Can you reduce {lines[disc_idx]['name']} from ${lines[disc_idx]['q_price']}/month to ${lines[disc_idx]['f_price']}/month?")
    if impl_waived:
        chg_txt.append(f"Also requesting waiver of the ${impl_fee} one-time onboarding fee.")

    context = (
        f"From: {s_full} <sales@{s_dom}>\nTo: {b_full} <procurement@{b_dom}>\nDate: {fmt_date(start_d, 2)}\n"
        f"Subject: SaaS Proposal {quote_id} for {b_comp}\n\n"
        f"Hi {b_fn},\n\nAttached is proposal {quote_id}" + (f" under {msa_ref}" if msa_ref else "") + f" for a {term_months}-month subscription starting {fmt_date(go_live, 2)}:\n{q_block}\n"
        + (f"One-time onboarding fee: ${impl_fee}.\n" if impl_fee > 0 else "No onboarding fee.\n")
        + f"\nBest,\n{s_full}\n{s_comp}\n\n---\n\n"
        f"From: {b_full} <procurement@{b_dom}>\nTo: {s_full} <sales@{s_dom}>\nDate: {fmt_date(d2, 2)}\nSubject: RE: SaaS Proposal {quote_id}\n\n"
        f"Hi {s_fn},\n\nFinance reviewed {quote_id}. " + " ".join(chg_txt) + f"\n\nThanks,\n{b_fn}\n\n---\n\n"
        f"From: {s_full} <sales@{s_dom}>\nTo: {b_full} <procurement@{b_dom}>\nDate: {fmt_date(d3, 2)}\nSubject: RE: SaaS Proposal {quote_id} - Approved\n\n"
        f"Hi {b_fn},\n\nAll requested adjustments are approved! Go-live remains {fmt_date(go_live, 2)} for {term_months} months. Sending DocuSign now.\n\nBest,\n{s_fn}"
    )

    base_specs = [
        ("proposal_id", ["string", "null"], quote_id, "Proposal or quote identifier. Use null if not stated."),
        ("msa_reference", ["string", "null"], msa_ref, "Master Services Agreement reference code. Use null if not stated."),
        ("go_live_date", ["string", "null"], go_live.isoformat(), "Subscription start/go-live date in ISO 8601 (YYYY-MM-DD). Use null if not stated."),
        ("term_months", ["integer", "null"], term_months, "Contract duration in months. Give a JSON integer."),
        ("onboarding_waived", ["boolean", "null"], impl_waived if impl_fee > 0 else False, "Whether a one-time onboarding fee was waived during negotiation."),
    ]
    comp_specs = [
        ("active_line_count", ["integer", "null"], len(active), "Number of subscription modules remaining after any dropped."),
        ("monthly_recurring_revenue", ["number", "null"], r2(monthly_total), "Final monthly recurring cost in USD across active modules. Give a JSON number without currency symbols."),
        ("annual_recurring_revenue", ["number", "null"], r2(arr), "Annualized recurring cost (12 x final monthly recurring cost) in USD. Give a JSON number."),
        ("total_contract_value", ["number", "null"], r2(tcv), "Total contract value in USD over the full term including any unwaived onboarding fee. Give a JSON number."),
        ("monthly_discount_saved", ["number", "null"], r2(monthly_saving), "Monthly saving in USD from unit price reductions on active items; 0 if none. Give a JSON number."),
        ("days_to_go_live", ["integer", "null"], (go_live - start_d).days, "Days from the initial proposal date to the go-live date. Give a JSON integer."),
        ("highest_cost_module", ["string", "null"], max(active, key=lambda l: D(l["f_qty"]) * l["f_price"])["name"], "Exact name of the active module with the highest monthly line total."),
    ]
    schema, gt = build_schema_and_gt(rng, base_specs, comp_specs, min_base=3, max_base=5, min_comp=5, max_comp=7)
    return _pack("email", "saas_proposal", "hard", context, "Extract the final approved SaaS contract details according to the schema.", schema, gt)

# ---------------------------------------------------------------------------
# 3. IMAGE (OCR): Indian GST Invoices (classic_gst, modern, ledger_long, compact_bill)
# ---------------------------------------------------------------------------

def gen_invoice(rng: random.Random) -> dict:
    layout = rng.choice(["classic_gst", "modern", "ledger_long", "compact_bill"])
    s_comp, s_dom = rand_company(rng)
    b_comp, b_dom = rand_company(rng)
    s_city, s_state, s_code = rng.choice(CITIES)
    b_city, b_state, b_code = rng.choice(CITIES)
    is_inter = s_state != b_state
    gst_type = "IGST" if is_inter else "CGST_SGST"

    inv_no = rng.choice([f"INV/2026-27/{rng.randint(1000,9999)}", f"SI-26-{rng.randint(1000,9999)}", f"GST/{rng.randint(100,999)}/26"])
    inv_date = date(2026, rng.randint(1, 10), rng.randint(1, 25))
    credit_days = rng.choice([7, 15, 30, 45, 60])
    due_date = inv_date + timedelta(days=credit_days)
    dstyle = rng.choice([0, 1, 3])

    eway = str(rng.randint(100000000000, 999999999999)) if rng.random() < 0.35 else None
    b_pin = str(rng.randint(110001, 799999))
    b_email = f"accounts@{b_dom}" if rng.random() < 0.65 else None
    pay_terms = f"Net {credit_days}"

    n_lines = rng.randint(12, 20) if layout == "ledger_long" else rng.randint(5, 11)
    chosen = rng.sample(ITEMS_CATALOG, k=min(n_lines, len(ITEMS_CATALOG)))
    rows = []
    for idx, (desc, uom, hsn, lo, hi, gst_r) in enumerate(chosen, 1):
        qty = rng.choice([1, 2, 3, 4, 5, 6, 8, 10, 12, 15, 20, 25, 40, 50, 100])
        rate = D(str(round(rng.uniform(lo, hi), 2)))
        gross = (D(qty) * rate).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
        disc_pct = rng.choice([0, 0, 0, 0, 5, 10])
        disc = (gross * D(disc_pct) / D(100)).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
        taxable = gross - disc
        gst_amt = (taxable * D(gst_r) / D(100)).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
        rows.append({
            "sno": idx, "desc": desc, "hsn": hsn, "qty": qty, "uom": uom,
            "rate": rate, "gross": gross, "disc": disc, "taxable": taxable,
            "gst_rate": gst_r, "gst_amt": gst_amt,
        })

    total_taxable = sum((r["taxable"] for r in rows), D(0))
    total_tax = sum((r["gst_amt"] for r in rows), D(0))
    total_disc = sum((r["disc"] for r in rows), D(0))
    raw_total = total_taxable + total_tax
    rounded_total = raw_total.quantize(Decimal("1"), rounding=ROUND_HALF_UP)
    round_off = rounded_total - raw_total

    tax_18 = sum((r["gst_amt"] for r in rows if r["gst_rate"] == 18), D(0))
    max_gst_rate = max(r["gst_rate"] for r in rows)
    high_rate_taxable = sum((r["taxable"] for r in rows if r["gst_rate"] == max_gst_rate), D(0))
    low_rate_lines = [r for r in rows if r["gst_rate"] <= 5]
    low_rate_taxable = sum((r["taxable"] for r in low_rate_lines), D(0))
    lines_10k = sum(1 for r in rows if r["taxable"] >= D("10000"))
    largest_row = max(rows, key=lambda r: r["taxable"])
    smallest_row = min(rows, key=lambda r: r["taxable"])

    # Format document text with genuinely distinct OCR layouts per sub-layout
    if layout == "modern":
        header = (
            f"{s_comp}\nInvoice # {inv_no}\n{s_city}, {s_state}\nGSTIN {s_code}AAACA{rng.randint(1000,9999)}A1Z5\n"
            f"ISSUE DATE: {fmt_date(inv_date, dstyle)} | PAYMENT DUE: {fmt_date(due_date, dstyle)}\n"
            + (f"EWAY: {eway}\n" if eway else "")
            + f"BILLED TO\n{b_comp}\n{b_city}, {b_state} {b_pin}\nPlace of Supply: {b_state} ({b_code})\n"
            + (f"Contact: {b_email}\n" if b_email else "")
        )
        table_lines = ["# | Item & Description | HSN | Qty | Unit Rate | Taxable | Tax% | Tax Amt"]
        row_fmt = lambda r, dn: f"{r['sno']} | {r['desc']}{dn} | {r['hsn']} | {r['qty']} {r['uom']} | {fmt_indian(r['rate'])} | {fmt_indian(r['taxable'])} | {r['gst_rate']}% | {fmt_indian(r['gst_amt'])}"
    elif layout == "compact_bill":
        header = (
            f"GST BILL OF SUPPLY / TAX INVOICE\nSupplier: {s_comp} ({s_city}, {s_state})\n"
            f"Bill No: {inv_no}   Date: {fmt_date(inv_date, dstyle)}   Due: {fmt_date(due_date, dstyle)}\n"
            + (f"E-Way Bill: {eway}\n" if eway else "")
            + f"Customer: {b_comp} | PIN: {b_pin} | Place of Supply: {b_state} ({b_code})\n"
            + (f"Buyer Email: {b_email}\n" if b_email else "")
        )
        table_lines = ["Line  Item  Code  Quantity  Rate(INR)  NetTaxable  GST%  GST(INR)"]
        row_fmt = lambda r, dn: f"({r['sno']}) {r['desc']}{dn} [{r['hsn']}] {r['qty']} {r['uom']} x {fmt_indian(r['rate'])} => {fmt_indian(r['taxable'])} @ {r['gst_rate']}% = {fmt_indian(r['gst_amt'])}"
    else:
        header = (
            f"{s_comp}\nTAX INVOICE\n{rng.randint(10,900)}, Industrial Area, {s_city}, {s_state} - {rng.randint(110001,799999)}\n"
            f"Invoice No: {inv_no}\nGSTIN: {s_code}AAACA{rng.randint(1000,9999)}A1Z5\n"
            f"Invoice Date: {fmt_date(inv_date, dstyle)}\nDue Date: {fmt_date(due_date, dstyle)}\n"
            + (f"E-Way Bill No: {eway}\n" if eway else "")
            + f"Billed To:\nName: {b_comp}\nAddress: {rng.randint(10,900)}, Main Road, {b_city} - {b_pin}\n"
            f"State: {b_state} State Code: {b_code}\nPlace of Supply: {b_state} ({b_code})\n"
            + (f"Email: {b_email}\n" if b_email else "")
        )
        table_lines = ["S.No Description HSN/SAC Qty UOM Rate (INR) Taxable Value GST Rate GST Amt"]
        row_fmt = lambda r, dn: (
            f"{r['sno']} {r['desc']}{dn} {r['hsn']} {r['qty']} {r['uom']} "
            f"{fmt_indian(r['rate'])} {fmt_indian(r['taxable'])} {r['gst_rate']}% {fmt_indian(r['gst_amt'])}"
        )
    split_at = 10 if layout == "ledger_long" and len(rows) > 12 else -1
    for i, r in enumerate(rows):
        disc_note = f" (Disc {fmt_indian(r['disc'])})" if r["disc"] > 0 else ""
        table_lines.append(row_fmt(r, disc_note))
        if i + 1 == split_at:
            cf = sum((x["taxable"] for x in rows[:split_at]), D(0))
            table_lines.append(f"Carried forward to next page {fmt_indian(cf)}\n\n{s_comp}\nPage 2 of 2\nBrought forward from previous page {fmt_indian(cf)}")

    if is_inter:
        tax_summary = f"Total Taxable Value\n{fmt_indian(total_taxable)}\nAdd: IGST\n{fmt_indian(total_tax)}"
    else:
        half = (total_tax / D(2)).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
        tax_summary = f"Total Taxable Value\n{fmt_indian(total_taxable)}\nAdd: CGST\n{fmt_indian(half)}\nAdd: SGST/UTGST\n{fmt_indian(total_tax - half)}"

    footer = f"\n{tax_summary}\nRound Off\n{round_off}\nInvoice Total (INR)\n{fmt_indian(rounded_total)}\nTerms of payment: {pay_terms}\nFor {s_comp}\nAuthorised Signatory"
    context = ocr_noise(header + "\n" + "\n".join(table_lines) + footer, rng, prob=0.15)

    base_specs = [
        ("invoice_number", ["string", "null"], inv_no, "The number of this invoice exactly as printed. Use null if the document does not state it."),
        ("invoice_date", ["string", "null"], inv_date.isoformat(), "Invoice date in ISO 8601 format (YYYY-MM-DD). Use null if the document does not state it."),
        ("e_way_bill_number", ["string", "null"], eway, "E-way bill number. Use null if the document does not state it."),
        ("place_of_supply", ["string", "null"], b_state, "Place of supply as a state name only, without the state code. Use null if the document does not state it."),
        ("gst_type", {"type": ["string", "null"], "enum": ["IGST", "CGST_SGST", None]}, gst_type, "Which GST applies: IGST for inter-state supply, CGST_SGST for intra-state supply. Use null if the document does not state it."),
        ("buyer_pin_code", ["string", "null"], b_pin, "Buyer's six-digit PIN code as a string. Use null if the document does not state it."),
        ("buyer_email", ["string", "null"], b_email, "Buyer's email address. Use null if the document does not state it."),
        ("payment_terms", ["string", "null"], pay_terms, "Payment terms exactly as printed. Use null if the document does not state it."),
    ]
    comp_specs = [
        ("number_of_lines", ["integer", "null"], len(rows), "Number of billed line items. Give a JSON integer. Use null if the document does not state it."),
        ("total_discount_given", ["number", "null"], r2(total_disc), "Total discount given across all lines (quantity x rate minus taxable value); 0 if none. Give a JSON number without currency symbols, units or thousands separators. Use null if the document does not state it."),
        ("tax_on_18_percent_lines", ["number", "null"], r2(tax_18), "Total GST on lines taxed at 18%; 0 if none. Give a JSON number without currency symbols, units or thousands separators. Use null if the document does not state it."),
        ("highest_rate_taxable_value", ["number", "null"], r2(high_rate_taxable), "Sum of the taxable values of the lines with the highest GST rate on the invoice. Give a JSON number without currency symbols, units or thousands separators. Use null if the document does not state it."),
        ("credit_days", ["integer", "null"], credit_days, "Days from the invoice date to the due date. Give a JSON integer. Use null if the document does not state it."),
        ("largest_line_description", ["string", "null"], largest_row["desc"], "Description, exactly as printed, of the line with the largest taxable value. Use null if the document does not state it."),
        ("lines_taxed_5_or_less", ["integer", "null"], len(low_rate_lines), "Number of lines with a GST rate of 5% or less. Give a JSON integer. Use null if the document does not state it."),
        ("low_rate_taxable_total", ["number", "null"], r2(low_rate_taxable), "Sum of the taxable values of lines with a GST rate of 5% or less; 0 if none. Give a JSON number without currency symbols, units or thousands separators. Use null if the document does not state it."),
        ("lines_10k_or_more", ["integer", "null"], lines_10k, "Number of lines with a taxable value of 10,000 or more. Give a JSON integer. Use null if the document does not state it."),
        ("total_tax", ["number", "null"], r2(total_tax), "Total GST across all lines (CGST + SGST, or IGST), before any round-off. Give a JSON number without currency symbols, units or thousands separators. Use null if the document does not state it."),
        ("smallest_line_taxable_value", ["number", "null"], r2(smallest_row["taxable"]), "Taxable value of the smallest line. Give a JSON number without currency symbols, units or thousands separators. Use null if the document does not state it."),
    ]
    schema, gt = build_schema_and_gt(rng, base_specs, comp_specs, min_base=3, max_base=5, min_comp=6, max_comp=8)
    q = rng.choice(["Read this GST invoice and fill in the requested fields.", "What are the key details of this invoice? Return them using the schema."])
    return _pack("invoice", layout, "hard" if len(rows) > 10 else "medium", context, q, schema, gt)

# ---------------------------------------------------------------------------
# 4. IMAGE (OCR): Indian Bank Statements (debit_credit_cols, narration_table, running_passbook)
# ---------------------------------------------------------------------------

def gen_statement(rng: random.Random) -> dict:
    layout = rng.choice(["debit_credit_cols", "narration_table", "running_passbook"])
    bank_name, ifsc_pref = rng.choice(BANKS)
    city, _, _ = rng.choice(CITIES)
    branch = f"{city} {rng.choice(['MG Road', 'Indiranagar', 'Fort', 'Main', 'Station Road', 'Civil Lines'])}"
    ifsc = f"{ifsc_pref}00{rng.randint(10000, 99999)}"
    micr = str(rng.randint(100000000, 999999999)) if rng.random() < 0.8 else None
    _, holder = rand_person(rng)
    joint = rand_person(rng)[1] if rng.random() < 0.3 else None
    nominee = rng.choice(["Registered", "Not Registered", None])
    acct_type = rng.choice(["Savings", "Current"])
    cust_id = str(rng.randint(100000000, 999999999))

    m1 = rng.randint(1, 10)
    span_two_months = rng.random() < 0.55
    start_d = date(2026, m1, 1)
    if span_two_months:
        m2 = m1 + 1
        end_d = date(2026, m2, calendar.monthrange(2026, m2)[1])
    else:
        m2 = None
        end_d = date(2026, m1, calendar.monthrange(2026, m1)[1])

    opening = D(str(round(rng.uniform(45000, 280000), 2)))
    bal = opening
    n_tx = rng.randint(24, 52)
    txs = []
    total_days = (end_d - start_d).days
    dates = sorted(start_d + timedelta(days=rng.randint(0, total_days)) for _ in range(n_tx))

    merchants = ["SWIGGY", "AMAZON", "ZOMATO", "AIRTEL", "BIGBASKET", "UBER", "DMART", "BLINKIT", "RELIANCE", "FLIPKART"]
    sms_used = False
    for i, td in enumerate(dates):
        kind = rng.choices(
            ["upi_dr", "atm_dr", "neft_dr", "sms_chg", "bank_chg", "neft_cr", "upi_cr"],
            weights=[0.30, 0.12, 0.23, 0.05, 0.05, 0.15, 0.10],
        )[0]
        if kind == "sms_chg" and sms_used:
            kind = "upi_dr"
        if kind == "sms_chg":
            sms_used = True
        if kind == "upi_dr":
            amt = D(str(round(rng.uniform(150, 18000), 2)))
            narr = f"UPI/{rng.randint(100000,999999)}/{rng.choice(merchants)}/PAYMENT"
            is_dr = True
        elif kind == "atm_dr":
            amt = D(str(rng.choice([2000, 4000, 5000, 8000, 10000, 15000, 20000])))
            narr = f"ATM WDL {city} TXN {rng.randint(1000,9999)}"
            is_dr = True
        elif kind == "neft_dr":
            amt = D(str(round(rng.uniform(3500, 48000), 2)))
            narr = f"NEFT DR/{rng.randint(10000,99999)}/{rand_company(rng)[0][:18].upper()}"
            is_dr = True
        elif kind == "sms_chg":
            amt = D(str(rng.choice([17.70, 23.60, 29.50, 35.40])))
            narr = "SMS ALERT CHARGES QTR"
            is_dr = True
        elif kind == "bank_chg":
            amt = D(str(rng.choice([59.00, 118.00, 177.00, 236.00])))
            narr = "BANK CHARGES / IMPS FEE"
            is_dr = True
        elif kind == "neft_cr":
            amt = D(str(round(rng.uniform(12000, 95000), 2)))
            narr = f"NEFT CR/{rng.randint(10000,99999)}/CLIENT SETTLEMENT"
            is_dr = False
        else:
            amt = D(str(round(rng.uniform(500, 15000), 2)))
            narr = f"UPI/{rng.randint(100000,999999)}/REFUND OR TRANSFER"
            is_dr = False

        if is_dr and bal - amt < D("2000"):
            # Flip to credit so balance stays realistic and positive
            is_dr = False
            kind = "neft_cr"
            narr = f"NEFT CR/{rng.randint(10000,99999)}/INWARD REMITTANCE"
            amt = D(str(round(rng.uniform(25000, 85000), 2)))

        bal = (bal - amt) if is_dr else (bal + amt)
        txs.append({"date": td, "narr": narr, "kind": kind, "dr": amt if is_dr else D(0), "cr": D(0) if is_dr else amt, "bal": bal})

    closing = bal
    debits = [t for t in txs if t["dr"] > 0]
    credits = [t for t in txs if t["cr"] > 0]

    total_atm = sum((t["dr"] for t in debits if t["kind"] == "atm_dr"), D(0))
    total_upi = sum((t["dr"] for t in debits if t["narr"].startswith("UPI/")), D(0))
    other_debits = sum((t["dr"] for t in debits if not t["narr"].startswith("UPI/")), D(0))
    sms_total = sum((t["dr"] for t in debits if t["kind"] == "sms_chg"), D(0))
    m1_debits = sum((t["dr"] for t in debits if t["date"].month == m1), D(0))
    m2_credits = sum((t["cr"] for t in credits if m2 and t["date"].month == m2), D(0))
    debits_5k = sum(1 for t in debits if t["dr"] >= D("5000"))
    tx_10k = sum(1 for t in txs if max(t["dr"], t["cr"]) >= D("10000"))
    min_bal_tx = min(txs, key=lambda t: t["bal"])
    max_dr_tx = max(debits, key=lambda t: t["dr"]) if debits else None
    max_cr_tx = max(credits, key=lambda t: t["cr"]) if credits else None

    dstyle = rng.choice([1, 3, 4])
    lines = [
        f"{bank_name}\nBranch: {branch}  IFSC: {ifsc}",
        f"Account Holder: {holder}\nCust ID: {cust_id}\nAccount Type: {acct_type}",
        f"Joint Holder: {joint}" if joint else "",
        f"Nomination: {nominee}" if nominee else "",
        f"MICR Code: {micr}" if micr else "",
        f"Statement Period: {fmt_date(start_d, dstyle)} to {fmt_date(end_d, dstyle)}",
        f"Opening Balance: {fmt_indian(opening)}",
        (
            "Date | Description | Amount | Type | Closing Balance" if layout == "narration_table"
            else "Txn Date   Particulars   Debit(INR)   Credit(INR)   Running Bal" if layout == "running_passbook"
            else "Date | Narration | Withdrawal (Dr) | Deposit (Cr) | Balance"
        ),
    ]
    for t in txs:
        if layout == "narration_table":
            amt_s = fmt_indian(t["dr"]) if t["dr"] > 0 else fmt_indian(t["cr"])
            tp = "DR" if t["dr"] > 0 else "CR"
            lines.append(f"{fmt_date(t['date'], dstyle)} | {t['narr']} | {amt_s} | {tp} | {fmt_indian(t['bal'])}")
        elif layout == "running_passbook":
            dr_s = fmt_indian(t["dr"]) if t["dr"] > 0 else "0.00"
            cr_s = fmt_indian(t["cr"]) if t["cr"] > 0 else "0.00"
            lines.append(f"{fmt_date(t['date'], dstyle)}   {t['narr']}   Dr:{dr_s}   Cr:{cr_s}   Bal:{fmt_indian(t['bal'])}")
        else:
            dr_s = fmt_indian(t["dr"]) if t["dr"] > 0 else "-"
            cr_s = fmt_indian(t["cr"]) if t["cr"] > 0 else "-"
            lines.append(f"{fmt_date(t['date'], dstyle)} | {t['narr']} | {dr_s} | {cr_s} | {fmt_indian(t['bal'])}")
    lines.append(f"Closing Balance: {fmt_indian(closing)}")
    context = "\n".join(l for l in lines if l)

    base_specs = [
        ("bank", ["string", "null"], bank_name, "Name of the bank issuing the statement, exactly as printed. Use null if the document does not state it."),
        ("branch", ["string", "null"], branch, "Branch name exactly as printed. Use null if the document does not state it."),
        ("micr_code", ["string", "null"], micr, "9-digit MICR code. Use null if the document does not state it."),
        ("account_holder", ["string", "null"], holder, "Primary account holder name. Use null if the document does not state it."),
        ("joint_holder", ["string", "null"], joint, "Joint account holder name. Use null if the document does not state it."),
        ("account_type", ["string", "null"], acct_type, "Type of bank account (e.g. Savings or Current). Use null if the document does not state it."),
        ("period_start_date", ["string", "null"], start_d.isoformat(), "First date of the period, ISO 8601 (YYYY-MM-DD). Use null if the document does not state it."),
        ("period_end_date", ["string", "null"], end_d.isoformat(), "Last date of the period, ISO 8601 (YYYY-MM-DD). Use null if the document does not state it."),
    ]
    comp_specs = [
        ("total_atm_withdrawals", ["number", "null"], r2(total_atm), "Sum of all ATM withdrawals in the period; 0 if none. Give a JSON number without currency symbols, units or thousands separators. Use null if the document does not state it."),
        ("total_upi_payments", ["number", "null"], r2(total_upi), "Sum of all UPI debits (narration starting UPI/) in the period; 0 if none. Give a JSON number without currency symbols, units or thousands separators. Use null if the document does not state it."),
        ("other_debits_total", ["number", "null"], r2(other_debits), "Sum of all debits that are not UPI payments. Give a JSON number without currency symbols, units or thousands separators. Use null if the document does not state it."),
        ("sms_alert_charges_total", ["number", "null"], r2(sms_total), "Sum of SMS alert charges debited in the period; 0 if none. Give a JSON number without currency symbols, units or thousands separators. Use null if the document does not state it."),
        ("first_month_debit_total", ["number", "null"], r2(m1_debits), "Sum of debits dated in the first calendar month of the statement period. Give a JSON number without currency symbols, units or thousands separators. Use null if the document does not state it."),
        ("second_month_credit_total", ["number", "null"], r2(m2_credits), "Sum of credits dated in the second calendar month of the period; 0 if the period has only one month. Give a JSON number without currency symbols, units or thousands separators. Use null if the document does not state it."),
        ("debits_5k_or_more", ["integer", "null"], debits_5k, "Number of debits of 5,000 or more. Give a JSON integer. Use null if the document does not state it."),
        ("transactions_10k_or_more", ["integer", "null"], tx_10k, "Number of transactions (debit or credit) of 10,000 or more. Give a JSON integer. Use null if the document does not state it."),
        ("lowest_balance", ["number", "null"], r2(min_bal_tx["bal"]), "Lowest closing balance reached after any transaction in the period. Give a JSON number without currency symbols, units or thousands separators."),
        ("date_of_lowest_balance", ["string", "null"], min_bal_tx["date"].isoformat(), "Date of the transaction after which the balance was lowest, ISO 8601 (YYYY-MM-DD). Use null if the document does not state it."),
        ("date_of_largest_debit", ["string", "null"], max_dr_tx["date"].isoformat() if max_dr_tx else None, "Date of the single largest debit, ISO 8601 (YYYY-MM-DD). Use null if the document does not state it."),
        ("largest_credit", ["number", "null"], r2(max_cr_tx["cr"]) if max_cr_tx else None, "Amount of the single largest credit. Give a JSON number without currency symbols, units or thousands separators."),
        ("net_balance_change", ["number", "null"], r2(closing - opening), "Closing balance minus opening balance (negative if it fell). Give a JSON number without currency symbols, units or thousands separators."),
    ]
    schema, gt = build_schema_and_gt(rng, base_specs, comp_specs, min_base=4, max_base=6, min_comp=6, max_comp=8)
    return _pack("statement", layout, "hard", context, "Extract the account statement details according to the schema.", schema, gt)

# ---------------------------------------------------------------------------
# 5. IMAGE (UNSEEN LAYOUT): Corporate Expense / Travel Claim OCR
# ---------------------------------------------------------------------------

def gen_expense_report(rng: random.Random) -> dict:
    _, emp = rand_person(rng)
    emp_id = f"EMP-{rng.randint(1000,9999)}"
    claim_id = f"EXP/2026/{rng.randint(1000,9999)}"
    city, _, _ = rng.choice(CITIES)
    trip_start = date(2026, rng.randint(1, 10), rng.randint(1, 20))
    trip_days = rng.randint(2, 9)
    trip_end = trip_start + timedelta(days=trip_days)
    cost_center = f"CC-{rng.randint(100,999)}" if rng.random() < 0.7 else None

    cats = ["Flight", "Hotel", "Meals", "Local Transit", "Client Entertainment"]
    n_rows = rng.randint(6, 14)
    rows = []
    for i in range(1, n_rows + 1):
        cat = rng.choice(cats)
        amt = D(str(round(rng.uniform(350, 14500), 2)))
        approved = rng.random() < 0.82
        has_rcpt = rng.random() < 0.85
        ed = trip_start + timedelta(days=rng.randint(0, trip_days))
        desc = f"{cat} - {city} ({rng.choice(['Booking', 'Receipt', 'Bill', 'Voucher'])} #{rng.randint(100,999)})"
        rows.append({"no": i, "date": ed, "cat": cat, "desc": desc, "amt": amt, "approved": approved, "receipt": has_rcpt})

    approved_rows = [r for r in rows if r["approved"]]
    rejected_rows = [r for r in rows if not r["approved"]]
    total_claimed = sum((r["amt"] for r in rows), D(0))
    total_approved = sum((r["amt"] for r in approved_rows), D(0))
    total_rejected = sum((r["amt"] for r in rejected_rows), D(0))
    hotel_total = sum((r["amt"] for r in approved_rows if r["cat"] == "Hotel"), D(0))
    meals_total = sum((r["amt"] for r in approved_rows if r["cat"] == "Meals"), D(0))
    missing_rcpt = sum(1 for r in rows if not r["receipt"])
    max_app = max(approved_rows, key=lambda r: r["amt"]) if approved_rows else None

    header = (
        f"TRAVEL & EXPENSE REIMBURSEMENT CLAIM\nClaim ID: {claim_id}\nEmployee: {emp} ({emp_id})\n"
        f"Destination: {city}\nTrip Dates: {fmt_date(trip_start, 1)} to {fmt_date(trip_end, 1)}\n"
        + (f"Cost Center: {cost_center}\n" if cost_center else "")
        + "No | Date | Category | Description | Receipt | Status | Amount (INR)"
    )
    body = [
        f"{r['no']} | {fmt_date(r['date'], 3)} | {r['cat']} | {r['desc']} | {'Yes' if r['receipt'] else 'Missing'} | {'Approved' if r['approved'] else 'Rejected'} | {fmt_indian(r['amt'])}"
        for r in rows
    ]
    context = ocr_noise(header + "\n" + "\n".join(body), rng, prob=0.12)

    base_specs = [
        ("claim_id", ["string", "null"], claim_id, "Expense claim reference ID. Use null if not stated."),
        ("employee_name", ["string", "null"], emp, "Full name of the employee submitting the claim."),
        ("cost_center", ["string", "null"], cost_center, "Cost center code. Use null if not stated."),
        ("trip_start_date", ["string", "null"], trip_start.isoformat(), "Trip start date in ISO 8601 (YYYY-MM-DD)."),
        ("trip_end_date", ["string", "null"], trip_end.isoformat(), "Trip end date in ISO 8601 (YYYY-MM-DD)."),
    ]
    comp_specs = [
        ("trip_duration_days", ["integer", "null"], trip_days, "Number of days from trip start date to trip end date. Give a JSON integer."),
        ("total_claimed_inr", ["number", "null"], r2(total_claimed), "Total amount claimed across all rows (approved + rejected) in INR. Give a JSON number."),
        ("total_reimbursable_inr", ["number", "null"], r2(total_approved), "Sum of Approved expense rows in INR; 0 if none. Give a JSON number."),
        ("total_rejected_inr", ["number", "null"], r2(total_rejected), "Sum of Rejected expense rows in INR; 0 if none. Give a JSON number."),
        ("approved_hotel_total", ["number", "null"], r2(hotel_total), "Sum of Approved Hotel expenses in INR; 0 if none. Give a JSON number."),
        ("approved_meals_total", ["number", "null"], r2(meals_total), "Sum of Approved Meals expenses in INR; 0 if none. Give a JSON number."),
        ("missing_receipt_count", ["integer", "null"], missing_rcpt, "Number of rows marked with Receipt = Missing. Give a JSON integer."),
        ("largest_approved_description", ["string", "null"], max_app["desc"] if max_app else None, "Exact description of the single largest Approved expense row."),
    ]
    schema, gt = build_schema_and_gt(rng, base_specs, comp_specs, min_base=3, max_base=5, min_comp=5, max_comp=7)
    return _pack("expense_report", "expense_claim", "hard", context, "Extract and compute the travel expense claim details using the schema.", schema, gt)

# ---------------------------------------------------------------------------
# 6. AUDIO (ASR): Order Call & Support Call
# ---------------------------------------------------------------------------

def gen_order_call(rng: random.Random) -> dict:
    a_fn, _ = rand_person(rng)
    c_fn, c_full = rand_person(rng)
    s_comp, _ = rand_company(rng)
    b_comp, _ = rand_company(rng)
    city, _, _ = rng.choice(CITIES)
    call_d = date(2026, rng.randint(1, 10), rng.randint(1, 24))
    asked_days = rng.randint(5, 14)
    asked_d = call_d + timedelta(days=asked_days)
    date_met = rng.random() < 0.28
    if date_met:
        final_days = asked_days
        final_d = asked_d
        rel_phrase = None
    else:
        valid_rels = [(p, d) for p, d in [("ten days from today", 10), ("two weeks from today", 14), ("three weeks from today", 21), ("four weeks from today", 28)] if d > asked_days]
        rel_phrase, final_days = rng.choice(valid_rels)
        final_d = call_d + timedelta(days=final_days)

    wrong_oid = str(rng.randint(10000, 99999))
    true_oid = str(rng.randint(10000, 99999))
    while true_oid == wrong_oid:
        true_oid = str(rng.randint(10000, 99999))

    adv_pct = rng.choice([10, 15, 20, 25, 30])
    chosen = rng.sample(ITEMS_CATALOG[:22], k=rng.randint(3, 5))
    items = []
    for desc, uom, _, lo, hi, _ in chosen:
        q_qty = rng.choice([2, 3, 4, 5, 8, 10, 15, 20, 30, 40])
        q_rate = D(str(rng.randint(lo, hi)))
        items.append({"desc": desc, "uom": uom, "q_qty": q_qty, "f_qty": q_qty, "q_rate": q_rate, "f_rate": q_rate, "dropped": False})

    # Mid-call twists
    chg_idx = rng.randrange(len(items))
    items[chg_idx]["f_qty"] = max(1, items[chg_idx]["q_qty"] - rng.choice([1, 2]))
    disc_idx = (chg_idx + 1) % len(items)
    if rng.random() < 0.65:
        disc_per_unit = D(str(max(10, int(items[disc_idx]["q_rate"] * D("0.10")))))
        items[disc_idx]["f_rate"] = items[disc_idx]["q_rate"] - disc_per_unit
    drop_idx = (chg_idx + 2) % len(items) if len(items) >= 4 and rng.random() < 0.5 else -1
    if drop_idx >= 0:
        items[drop_idx]["dropped"] = True

    t = 0
    turns = []
    def add(spk, txt):
        nonlocal t
        turns.append(f"[{t//60}:{t%60:02d}] {spk}: {txt}")
        t += rng.randint(5, 14)

    add("SPEAKER_00", f"Good morning, {s_comp}, {a_fn} speaking.")
    add("SPEAKER_01", f"Hi {a_fn}, this is {c_full} calling from {b_comp}. Need to place an order.")
    add("SPEAKER_00", f"Sure, opening a fresh order. Today is {fmt_date(call_d, 0)}. Go ahead.")
    for i, it in enumerate(items):
        add("SPEAKER_01", f"Item {i+1}: {it['desc']}, {it['q_qty']} {it['uom']}.")
        add("SPEAKER_00", f"Got it, {it['desc']} is RS. {it['q_rate']} per {it['uom']}. Quantity {it['q_qty']}.")
        if i == chg_idx and it["f_qty"] != it["q_qty"]:
            add("SPEAKER_01", f"Wait, hold on, make that {it['f_qty']} {it['uom']} instead of {it['q_qty']}.")
            add("SPEAKER_00", f"No problem, updated to {it['f_qty']} {it['uom']}.")
        if i == disc_idx and it["f_rate"] != it["q_rate"]:
            add("SPEAKER_01", f"Can you sharpen the rate on {it['desc']}?")
            add("SPEAKER_00", f"Special price for you: RS. {it['f_rate']} per {it['uom']}.")
        if i == drop_idx:
            add("SPEAKER_01", f"Actually drop {it['desc']} completely, stores just confirmed stock.")
            add("SPEAKER_00", f"Removed {it['desc']} from the order.")
    add("SPEAKER_01", f"Deliver to {city} by {fmt_date(asked_d, 0)} latest.")
    if date_met:
        add("SPEAKER_00", f"Yes, {fmt_date(asked_d, 0)} is doable. We will dispatch on time.")
    else:
        add("SPEAKER_00", f"That date is tight. Realistically {rel_phrase} is what I can commit.")
        add("SPEAKER_01", f"Okay fine, {rel_phrase} works.")
    add("SPEAKER_00", f"We will need {adv_pct}% advance. Your order number is {wrong_oid}.")
    add("SPEAKER_00", f"Sorry, I misread the screen — it's not {wrong_oid}, it's {true_oid}. {true_oid}.")
    add("SPEAKER_01", f"Got it, {true_oid}. Thanks {a_fn}, bye.")

    active = [it for it in items if not it["dropped"]]
    order_total = sum((D(it["f_qty"]) * it["f_rate"] for it in active), D(0))
    saving = sum(((it["q_rate"] - it["f_rate"]) * D(it["f_qty"]) for it in active), D(0))
    adv_amt = (order_total * D(adv_pct) / D(100)).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)

    base_specs = [
        ("order_id", ["string", "null"], true_oid, "Order number the agent gave, digits only. Use null if the document does not state it."),
        ("agent_name", ["string", "null"], a_fn, "First name of the supplier's agent. Use null if the document does not state it."),
        ("ship_to_city", ["string", "null"], city, "City the goods are to be delivered to. Use null if the document does not state it."),
        ("call_date", ["string", "null"], call_d.isoformat(), "Date of the call, ISO 8601 (YYYY-MM-DD). Use null if the document does not state it."),
        ("delivery_date", ["string", "null"], final_d.isoformat(), "Delivery date finally agreed, ISO 8601 (YYYY-MM-DD). Use null if the document does not state it."),
        ("requested_delivery_date", ["string", "null"], None if date_met else asked_d.isoformat(), "The date the customer first asked for, only if it could not be met; ISO 8601 (YYYY-MM-DD). Use null if not stated."),
        ("order_total", ["number", "null"], r2(order_total), "Value of the final order in INR: sum of final quantity x final unit price over items not dropped. Give a JSON number without currency symbols, units or thousands separators."),
    ]
    comp_specs = [
        ("items_ordered", ["integer", "null"], len(active), "Number of items in the final order (after any dropped). Give a JSON integer."),
        ("total_units", ["number", "null"], sum(it["f_qty"] for it in active), "Sum of the final quantities of the items ordered. Give a JSON number without currency symbols, units or thousands separators."),
        ("saving_from_discount", ["number", "null"], r2(saving), "Saving from discounts agreed on the call: (quoted price - final price) x final quantity, summed; 0 if none. Give a JSON number."),
        ("advance_amount", ["number", "null"], r2(adv_amt), "Advance payable in INR: the advance percentage of the order value. Give a JSON number without currency symbols, units or thousands separators."),
        ("days_until_delivery", ["integer", "null"], final_days, "Days from the call date to the agreed delivery date. Give a JSON integer."),
    ]
    schema, gt = build_schema_and_gt(rng, base_specs, comp_specs, min_base=3, max_base=5, min_comp=5, max_comp=5)
    return _pack("call", "order_call", "hard", "\n".join(turns), "What was finally agreed on this call? Use the schema.", schema, gt)

def gen_support_call(rng: random.Random) -> dict:
    a_fn, _ = rand_person(rng)
    c_fn, c_full = rand_person(rng)
    s_comp, _ = rand_company(rng)
    b_comp, _ = rand_company(rng)
    inv_d = date(2026, rng.randint(1, 9), rng.randint(1, 20))
    age_days = rng.randint(5, 25)
    call_d = inv_d + timedelta(days=age_days)
    res_days = rng.randint(3, 14)
    res_d = call_d + timedelta(days=res_days)
    cust_id = str(rng.randint(100000, 999999))
    inv_amt = D(str(rng.choice([24000, 36000, 45000, 49500, 62500, 80000, 120000])))
    refund_amt = D(str(rng.choice([4500, 6000, 9000, 12375, 15000, 18000, 20000])))
    if refund_amt >= inv_amt:
        refund_amt = (inv_amt * D("0.20")).quantize(Decimal("0.01"))
    refund_pct = (refund_amt * D(100) / inv_amt).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)

    chosen = rng.sample(ITEMS_CATALOG[:20], k=rng.randint(2, 4))
    items = [{"desc": d, "qty": rng.choice([5, 10, 15, 20, 25, 30]), "withdrawn": False} for d, *_ in chosen]
    if len(items) >= 3 and rng.random() < 0.55:
        items[-1]["withdrawn"] = True
    issue = rng.choice(["damaged goods", "short delivery", "wrong batch supplied", "billing overcharge"])

    active = [it for it in items if not it["withdrawn"]]
    units_aff = sum(it["qty"] for it in active)
    t = 0
    turns = []
    def add(spk, txt):
        nonlocal t
        turns.append(f"[{t//60}:{t%60:02d}] {spk}: {txt}")
        t += rng.randint(5, 12)

    add("SPEAKER_00", f"Good morning, {s_comp} Customer Support. {a_fn} speaking. Today is {fmt_date(call_d, 0)}.")
    add("SPEAKER_01", f"Hi {a_fn}, {c_full} from {b_comp}, customer ID {cust_id}. Calling about {issue} on our invoice dated {fmt_date(inv_d, 0)} for RS. {fmt_indian(inv_amt, 0)}.")
    for it in items:
        add("SPEAKER_01", f"Affected item: {it['desc']}, {it['qty']} units.")
        if it["withdrawn"]:
            add("SPEAKER_01", f"Wait, warehouse just pinged — {it['desc']} is actually fine, withdraw that item from the complaint.")
            add("SPEAKER_00", f"Noted, removed {it['desc']}.")
    add("SPEAKER_00", f"We can issue a credit note / refund of RS. {fmt_indian(refund_amt, 0)}, resolved by {fmt_date(res_d, 0)}.")
    add("SPEAKER_01", f"Alright, {fmt_date(res_d, 0)} and RS. {fmt_indian(refund_amt, 0)} works. Bye.")

    base_specs = [
        ("representative", ["string", "null"], a_fn, "First name of the supplier's agent. Use null if not stated."),
        ("customer_id", ["string", "null"], cust_id, "Customer ID, digits only. Use null if not stated."),
        ("bill_date", ["string", "null"], inv_d.isoformat(), "Date of that invoice, ISO 8601 (YYYY-MM-DD). Use null if not stated."),
        ("resolution_date", ["string", "null"], res_d.isoformat(), "Date the agent finally promised it would be resolved by, ISO 8601 (YYYY-MM-DD)."),
        ("invoice_amount", ["number", "null"], r2(inv_amt), "Amount on the invoice in INR. Give a JSON number without currency symbols, units or thousands separators."),
        ("refund_agreed", ["number", "null"], r2(refund_amt), "Refund or credit agreed in INR. Give a JSON number without currency symbols, units or thousands separators."),
        ("complaint_type", ["string", "null"], issue, "What the complaint is about. Use null if not stated."),
    ]
    comp_specs = [
        ("items_in_complaint", ["integer", "null"], len(active), "Number of items the complaint covers (after any withdrawn). Give a JSON integer."),
        ("units_affected", ["number", "null"], units_aff, "Sum of the quantities of the items the complaint covers. Give a JSON number."),
        ("refund_percent_of_bill", ["number", "null"], r2(refund_pct), "Agreed refund or credit as a percentage of the billed amount, rounded to 2 decimals. Give a JSON number without % symbol."),
        ("resolution_days", ["integer", "null"], res_days, "Days from the call date to the promised resolution date. Give a JSON integer."),
        ("invoice_age_days", ["integer", "null"], age_days, "Days from the invoice date to the call date. Give a JSON integer."),
    ]
    schema, gt = build_schema_and_gt(rng, base_specs, comp_specs, min_base=3, max_base=5, min_comp=5, max_comp=5)
    return _pack("call", "support_call", "hard", "\n".join(turns), "Listen to the call transcript and fill in the schema.", schema, gt)

# ---------------------------------------------------------------------------
# 7. AUDIO (UNSEEN NESTED-ARRAY LAYOUT): Multi-speaker product/vendor review meeting
# ---------------------------------------------------------------------------

def gen_vendor_review(rng: random.Random) -> dict:
    """Reinforces nested objects, arrays of strings, arrays of objects, booleans, and averages (like AMI)."""
    budget_cap = D(str(rng.choice([12.5, 15.0, 20.0, 25.0, 50.0])))
    comp_pool = [
        ("lithium battery", D("2.5")), ("aluminum casing", D("3.2")), ("OLED strip", D("4.1")),
        ("voice mic array", D("1.8")), ("USB-C controller", D("1.4")), ("haptic motor", D("2.1")),
        ("silicone grip", D("0.9")), ("Bluetooth 5.3 SoC", D("3.6")), ("rubberized buttons", D("1.1")),
    ]
    picked = rng.sample(comp_pool, k=rng.randint(4, 6))
    calc_cost = sum((c for _, c in picked), D(0))
    within = calc_cost <= budget_cap

    criteria = rng.sample(["Usability", "Durability", "Cost Efficiency", "Visual Design", "Repairability"], k=3)
    eval_rows = []
    for crit in criteria:
        s1, s2 = rng.randint(1, 7), rng.randint(1, 7)
        avg = r2((D(s1) + D(s2)) / D(2))
        eval_rows.append({"criterion": crit, "s1": s1, "s2": s2, "averageScore": avg})

    risks = rng.sample([
        "Tight supplier lead time", "Battery certification delay", "Mold tooling cost overrun",
        "Firmware memory limit", "Packaging drop-test failure",
    ], k=rng.randint(2, 3))

    t = 0
    turns = []
    def add(spk, txt):
        nonlocal t
        turns.append(f"[{t//60}:{t%60:02d}] {spk}: {txt}")
        t += rng.randint(8, 22)

    add("SPEAKER_00", rng.choice([
        f"Welcome everyone to the final hardware review. Remember our unit production budget cap is {r2(budget_cap)} euros.",
        f"Let's kick off the prototype sign-off call. Target BOM ceiling is {r2(budget_cap)} euros per unit.",
        f"Good afternoon team, final vendor design review. Finance capped unit cost at {r2(budget_cap)} euros.",
    ]))
    for name, cost in picked:
        add("SPEAKER_01", rng.choice([
            f"For the BOM we locked in {name} at {r2(cost)} euros.",
            f"We selected {name}, quoted at {r2(cost)} euros.",
            f"Next part is {name} coming in at {r2(cost)} euros.",
        ]))
    add("SPEAKER_02", "Okay, let's check our evaluation scores from the two reviewers on the 7-point scale.")
    for er in eval_rows:
        add("SPEAKER_02", f"On {er['criterion']}, reviewer one gave {er['s1']} and reviewer two gave {er['s2']}.")
    add("SPEAKER_03", "Before we close, let's log the open project risks: " + "; ".join(risks) + ".")
    add("SPEAKER_00", "Great, everything is recorded. Meeting adjourned.")

    use_snake = rng.random() < 0.5
    k_fin = "financial_assessment" if use_snake else "financialAssessment"
    k_comp = "key_components" if use_snake else "keyComponents"
    k_cap = "budget_cap_euro" if use_snake else "budgetCapEuro"
    k_cost = "calculated_cost_euro" if use_snake else "calculatedCostEuro"
    k_inb = "within_budget" if use_snake else "withinBudget"
    k_eval = "evaluation_scores" if use_snake else "evaluationScores"
    k_avg = "average_score" if use_snake else "averageScore"
    k_risk = "open_risks" if use_snake else "openRisks"

    schema = {
        "type": "object",
        "properties": {
            k_fin: {
                "type": "object",
                "properties": {
                    k_comp: {"type": "array", "items": {"type": "string"}, "description": "Exact component names included in the BOM."},
                    k_cap: {"type": "number", "description": "Budget cap in euros."},
                    k_cost: {"type": "number", "description": "Sum of all BOM component costs in euros."},
                    k_inb: {"type": "boolean", "description": "True if calculated cost <= budget cap, else false."},
                },
                "required": [k_comp, k_cap, k_cost, k_inb],
                "additionalProperties": False,
            },
            k_eval: {
                "type": "array",
                "description": "Evaluation criteria and their exact average score across both reviewers.",
                "items": {
                    "type": "object",
                    "properties": {
                        "criterion": {"type": "string", "description": "Name of the evaluation criterion."},
                        k_avg: {"type": "number", "description": "Mean of the two reviewer scores."},
                    },
                    "required": ["criterion", k_avg],
                    "additionalProperties": False,
                },
            },
            k_risk: {"type": "array", "items": {"type": "string"}, "description": "List of open project risks mentioned."},
        },
        "required": [k_fin, k_eval, k_risk],
        "additionalProperties": False,
    }
    gt = {
        k_fin: {
            k_comp: [n for n, _ in picked],
            k_cap: r2(budget_cap),
            k_cost: r2(calc_cost),
            k_inb: within,
        },
        k_eval: [{"criterion": e["criterion"], k_avg: e["averageScore"]} for e in eval_rows],
        k_risk: risks,
    }
    Draft7Validator(schema).validate(gt)
    q = rng.choice([
        "Summarize the hardware review meeting outcomes using the schema.",
        "Extract the BOM cost check, average scores, and risks from the meeting transcript.",
        "Fill in the meeting evaluation summary according to the JSON schema.",
    ])
    return _pack("meeting", "vendor_review", "hard", "\n".join(turns), q, schema, gt)

def _pack(cat: str, layout: str, complexity: str, context: str, question: str, schema: dict, gt: dict) -> dict:
    rid = hashlib.sha256((layout + context).encode()).hexdigest()
    return {
        "record_id": rid,
        "context": context,
        "question": question,
        "json_schema": schema,
        "ground_truth": gt,
        "schema_complexity": complexity,
        "source_category": cat,
        "layout": layout,
        "teacher": "programmatic_python_exact",
    }

def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="data/synthetic/prog_v1.jsonl")
    ap.add_argument("--n-per-domain", type=int, default=150)
    ap.add_argument("--seed", type=int, default=42)
    args = ap.parse_args()

    rng = random.Random(args.seed)
    generators = [
        ("order_thread", gen_order_thread, int(args.n_per_domain * 2.0)),
        ("saas_proposal", gen_saas_proposal, int(args.n_per_domain * 0.8)),
        ("invoice", gen_invoice, int(args.n_per_domain * 1.5)),
        ("statement", gen_statement, int(args.n_per_domain * 1.5)),
        ("expense_report", gen_expense_report, int(args.n_per_domain * 0.8)),
        ("order_call", gen_order_call, int(args.n_per_domain * 0.8)),
        ("support_call", gen_support_call, int(args.n_per_domain * 0.8)),
        ("vendor_review", gen_vendor_review, int(args.n_per_domain * 0.8)),
    ]

    all_rows = []
    counts = {}
    for name, fn, count in generators:
        for _ in range(count):
            rec = fn(rng)
            Draft7Validator(rec["json_schema"]).validate(rec["ground_truth"])
            all_rows.append(rec)
        counts[name] = count

    rng.shuffle(all_rows)
    out = Path(args.out)
    write_jsonl(out, all_rows)
    print(f"Wrote {len(all_rows)} 100%-verified programmatic records to {out}: {counts}")


if __name__ == "__main__":
    main()
