"""Idea 2: Direct-Arithmetic & Conditional-Null Micro-Drills (Curriculum SFT for System 1 Math).

Generates 600 compact (~500-900 char), 100%-Python-exact SOB records targeting the exact 5 failure
circuits observed in `r001_qwen35_9b/REPORT.md`:
  1. Indian `lakh`/`crore` * qty + mixed-item order totals
  2. Renegotiated unit-price savings `(quoted - final) * final_qty` + cancellations
  3. Conditional `null` discipline (`original_delivery_date: null` when NOT revised, `cancelled_po_number: null` when not cancelled, `e_way_bill_number: null`)
  4. Filtered Indian-comma GST / bank-ledger sums (`18%` lines, `<=5%` lines, `UPI/` vs non-UPI, `>=10,000` counts)
  5. Exact calendar date offsets (`days_order_to_delivery`, `credit_days`, relative dates like `three weeks from today`)

Because each micro-drill is 5x shorter than a full document, H100 trains all 600 in ~2 minutes
while packing maximum exact-math gradient density onto the internal arithmetic circuits.

Usage:
  python scripts/gen_micro_drills.py --out data/synthetic/micro_drills_v1.jsonl --n 600 --seed 1337
"""
from __future__ import annotations

import argparse
import hashlib
import json
import random
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

from jsonschema import Draft7Validator

from common import write_jsonl
from gen_programmatic import D, r2, fmt_indian, fmt_date, to_camel


def _wrap(layout: str, context: str, question: str, props: dict, gt: dict) -> dict:
    schema = {
        "type": "object",
        "properties": props,
        "required": list(props.keys()),
        "additionalProperties": False,
    }
    Draft7Validator(schema).validate(gt)
    rid = hashlib.sha256((f"drill:{layout}:" + context).encode()).hexdigest()
    return {
        "record_id": rid,
        "context": context,
        "question": question,
        "json_schema": schema,
        "ground_truth": gt,
        "schema_complexity": "hard",
        "source_category": "micro_drill",
        "layout": f"drill_{layout}",
        "teacher": "programmatic_micro_drill",
    }


def drill_lakh_order(rng: random.Random) -> dict:
    """Compact Indian B2B order math with lakh/crore rates, cancellations, and renegotiated prices."""
    camel = rng.random() < 0.5
    k = lambda s: to_camel(s) if camel else s

    names = [
        "Electrical Wiring Work", "Diesel Generator 62.5kVA", "Copper Busbar 100A",
        "Hydraulic Valve Kit", "Industrial Paint 20L", "Steel Flange 4-inch",
        "Server Rack 42U", "Solar Inverter 10kW", "PVC Conduit 25mm",
    ]
    picked = rng.sample(names, k=rng.randint(3, 5))
    items = []
    for i, nm in enumerate(picked):
        qty = rng.choice([2, 3, 4, 5, 6, 8, 10, 12, 15, 20, 25, 40])
        if i == 0 or rng.random() < 0.45:
            lakhs = D(str(round(rng.uniform(1.05, 8.75), 2)))
            q_rate = (lakhs * D("100000")).quantize(Decimal("0.01"))
            r_txt = f"Rs. {lakhs} lakh"
        else:
            q_rate = D(str(round(rng.uniform(45, 4800), 2)))
            r_txt = f"Rs. {fmt_indian(q_rate)}"
        items.append({"name": nm, "q_qty": qty, "f_qty": qty, "q_rate": q_rate, "f_rate": q_rate, "r_txt": r_txt, "cancelled": False})

    c_idx = rng.randrange(len(items)) if rng.random() < 0.65 else -1
    if c_idx >= 0:
        items[c_idx]["cancelled"] = True
    act_idxs = [i for i in range(len(items)) if not items[i]["cancelled"]]
    d_idx = rng.choice(act_idxs)
    if rng.random() < 0.7:
        pct = D(str(rng.choice([0.05, 0.10, 0.12, 0.15])))
        items[d_idx]["f_rate"] = (items[d_idx]["q_rate"] * (D("1") - pct)).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)

    lines = ["ORDER SUMMARY"]
    for i, it in enumerate(items, 1):
        lines.append(f"{i}. {it['name']}: qty {it['q_qty']} @ {it['r_txt']}")
    lines.append("\nREVISIONS:")
    if c_idx >= 0:
        lines.append(f"- CANCELLED: {items[c_idx]['name']}")
    if items[d_idx]["f_rate"] != items[d_idx]["q_rate"]:
        lines.append(f"- REVISED RATE for {items[d_idx]['name']}: Rs. {fmt_indian(items[d_idx]['f_rate'])}")
    if c_idx < 0 and items[d_idx]["f_rate"] == items[d_idx]["q_rate"]:
        lines.append("- None.")

    active = [it for it in items if not it["cancelled"]]
    cancelled = [it for it in items if it["cancelled"]]
    final_val = sum((D(it["f_qty"]) * it["f_rate"] for it in active), D(0))
    canc_val = sum((D(it["q_qty"]) * it["q_rate"] for it in cancelled), D(0))
    disc_won = sum(((it["q_rate"] - it["f_rate"]) * D(it["f_qty"]) for it in active), D(0))
    tot_units = sum(it["f_qty"] for it in active)

    props = {
        k("items_cancelled"): {"type": ["integer", "null"], "description": "Number of cancelled items."},
        k("total_units"): {"type": ["number", "null"], "description": "Sum of final quantities of active (non-cancelled) items."},
        k("cancelled_items_value"): {"type": ["number", "null"], "description": "Value in INR of cancelled items; 0 if none."},
        k("discount_won"): {"type": ["number", "null"], "description": "Total saving (quoted - final) x final qty over active items; 0 if none."},
        k("final_order_value"): {"type": ["number", "null"], "description": "Total INR value of final active order (note: 1 lakh = 100,000)."},
    }
    gt = {
        k("items_cancelled"): len(cancelled),
        k("total_units"): tot_units,
        k("cancelled_items_value"): r2(canc_val),
        k("discount_won"): r2(disc_won),
        k("final_order_value"): r2(final_val),
    }
    return _wrap("lakh_order", "\n".join(lines), "Compute the exact final order figures in INR.", props, gt)


def drill_gst_filter(rng: random.Random) -> dict:
    """Compact Indian-comma GST table filtering (18%, <=5%, >=10k count, total tax, smallest)."""
    camel = rng.random() < 0.5
    k = lambda s: to_camel(s) if camel else s

    n = rng.randint(5, 10)
    rows = []
    for i in range(1, n + 1):
        rate_gst = rng.choice([0, 5, 12, 18, 28])
        taxable = D(str(round(rng.uniform(400, 185000), 2)))
        gst_amt = (taxable * D(rate_gst) / D(100)).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
        rows.append((i, f"Item-{i:02d}", taxable, rate_gst, gst_amt))

    lines = ["S.No | Item | Taxable Value (INR) | GST Rate | GST Amt (INR)"]
    for sno, nm, tax, gr, ga in rows:
        lines.append(f"{sno} | {nm} | {fmt_indian(tax)} | {gr}% | {fmt_indian(ga)}")

    tax_18 = sum((ga for _, _, _, gr, ga in rows if gr == 18), D(0))
    low_cnt = sum(1 for _, _, _, gr, _ in rows if gr <= 5)
    low_taxable = sum((tax for _, _, tax, gr, _ in rows if gr <= 5), D(0))
    cnt_10k = sum(1 for _, _, tax, _, _ in rows if tax >= D("10000"))
    tot_tax = sum((ga for _, _, _, _, ga in rows), D(0))
    min_taxable = min(tax for _, _, tax, _, _ in rows)

    props = {
        k("lines_taxed_5_or_less"): {"type": ["integer", "null"], "description": "Count of lines with GST rate <= 5%."},
        k("lines_10k_or_more"): {"type": ["integer", "null"], "description": "Count of lines with taxable value >= 10,000."},
        k("smallest_line_taxable_value"): {"type": ["number", "null"], "description": "Smallest taxable value among all lines."},
        k("low_rate_taxable_total"): {"type": ["number", "null"], "description": "Sum of taxable values for lines with GST <= 5%; 0 if none."},
        k("tax_on_18_percent_lines"): {"type": ["number", "null"], "description": "Sum of GST Amt for lines taxed at 18%; 0 if none."},
        k("total_tax"): {"type": ["number", "null"], "description": "Sum of GST Amt across all lines."},
    }
    gt = {
        k("lines_taxed_5_or_less"): low_cnt,
        k("lines_10k_or_more"): cnt_10k,
        k("smallest_line_taxable_value"): r2(min_taxable),
        k("low_rate_taxable_total"): r2(low_taxable),
        k("tax_on_18_percent_lines"): r2(tax_18),
        k("total_tax"): r2(tot_tax),
    }
    return _wrap("gst_filter", "\n".join(lines), "Compute the filtered GST summary from this invoice table.", props, gt)


def drill_bank_filter(rng: random.Random) -> dict:
    """Compact 10-16 row bank ledger filtering (UPI/, ATM, non-UPI debits, >=5k count, lowest bal)."""
    camel = rng.random() < 0.5
    k = lambda s: to_camel(s) if camel else s

    bal = D(str(round(rng.uniform(40000, 150000), 2)))
    opening = bal
    start_d = date(2026, rng.randint(1, 10), 1)
    n = rng.randint(10, 16)
    txs = []
    cur = start_d
    for _ in range(n):
        cur = cur + timedelta(days=rng.randint(1, 3))
        kind = rng.choices(["upi", "atm", "neft_dr", "cr"], weights=[0.35, 0.15, 0.25, 0.25])[0]
        amt = D(str(rng.choice([2000, 4000, 5000, 10000]))) if kind == "atm" else D(str(round(rng.uniform(400, 28000), 2)))
        is_dr = kind != "cr"
        if is_dr and bal - amt < D("1000"):
            kind, is_dr = "cr", False
        bal = (bal - amt) if is_dr else (bal + amt)
        narr = {"upi": f"UPI/{rng.randint(1000,9999)}/VENDOR", "atm": f"ATM WDL {rng.randint(100,999)}", "neft_dr": "NEFT DR/SUPPLIER", "cr": "NEFT CR/RECEIPT"}[kind]
        txs.append((cur, narr, kind, amt if is_dr else D(0), D(0) if is_dr else amt, bal))

    lines = [f"Opening Balance: {fmt_indian(opening)}", "Date | Narration | Dr | Cr | Balance"]
    for td, narr, _, dr, cr, b in txs:
        lines.append(f"{td.strftime('%d/%m/%Y')} | {narr} | {fmt_indian(dr) if dr else '-'} | {fmt_indian(cr) if cr else '-'} | {fmt_indian(b)}")

    upi_sum = sum((dr for _, narr, _, dr, _, _ in txs if dr > 0 and narr.startswith("UPI/")), D(0))
    atm_sum = sum((dr for _, _, kind, dr, _, _ in txs if kind == "atm"), D(0))
    other_dr = sum((dr for _, narr, _, dr, _, _ in txs if dr > 0 and not narr.startswith("UPI/")), D(0))
    dr_5k = sum(1 for _, _, _, dr, _, _ in txs if dr >= D("5000"))
    min_tx = min(txs, key=lambda x: x[5])

    props = {
        k("debits_5k_or_more"): {"type": ["integer", "null"], "description": "Number of debits >= 5,000."},
        k("date_of_lowest_balance"): {"type": ["string", "null"], "description": "ISO date (YYYY-MM-DD) after which closing balance was lowest."},
        k("lowest_balance"): {"type": ["number", "null"], "description": "Lowest closing balance reached after any transaction."},
        k("total_upi_payments"): {"type": ["number", "null"], "description": "Sum of debits whose narration starts with UPI/; 0 if none."},
        k("total_atm_withdrawals"): {"type": ["number", "null"], "description": "Sum of ATM withdrawals; 0 if none."},
        k("other_debits_total"): {"type": ["number", "null"], "description": "Sum of all debits not starting with UPI/; 0 if none."},
        k("net_balance_change"): {"type": ["number", "null"], "description": "Final closing balance minus opening balance."},
    }
    gt = {
        k("debits_5k_or_more"): dr_5k,
        k("date_of_lowest_balance"): min_tx[0].isoformat(),
        k("lowest_balance"): r2(min_tx[5]),
        k("total_upi_payments"): r2(upi_sum),
        k("total_atm_withdrawals"): r2(atm_sum),
        k("other_debits_total"): r2(other_dr),
        k("net_balance_change"): r2(bal - opening),
    }
    return _wrap("bank_filter", "\n".join(lines), "Compute the bank ledger summary figures.", props, gt)


def drill_dates_and_nulls(rng: random.Random) -> dict:
    """Explicitly drills conditional null discipline + exact calendar day differences + relative dates."""
    camel = rng.random() < 0.5
    k = lambda s: to_camel(s) if camel else s

    d_order = date(2026, rng.randint(1, 10), rng.randint(1, 25))
    orig_days = rng.randint(8, 30)
    orig_deliv = d_order + timedelta(days=orig_days)
    revised = rng.random() < 0.45
    if revised:
        rel_choice = rng.choice([("five days later", 5), ("one week later", 7), ("ten days later", 10), ("two weeks later", 14)])
        final_deliv = orig_deliv + timedelta(days=rel_choice[1])
        rev_line = f"Update: Supplier requested pushing delivery {rel_choice[0]} to {fmt_date(final_deliv, 0)}, accepted by buyer."
    else:
        final_deliv = orig_deliv
        rev_line = f"Update: Delivery date {fmt_date(orig_deliv, 0)} confirmed with no changes."

    po_1 = f"PO/2026/{rng.randint(1000,9999)}"
    po_replaced = rng.random() < 0.40
    if po_replaced:
        po_2 = f"PO/2026/{rng.randint(1000,9999)}"
        while po_2 == po_1:
            po_2 = f"PO/2026/{rng.randint(1000,9999)}"
        po_line = f"PO Status: {po_1} was cancelled and replaced by {po_2}."
        active_po, canc_po = po_2, po_1
    else:
        po_line = f"PO Status: {po_1} remains active."
        active_po, canc_po = po_1, None

    adv = rng.choice([None, None, 15, 20, 30])
    pay_line = f"Payment: {adv}% advance, balance Net 30." if adv is not None else "Payment: Net 30."
    dstyle = rng.choice([0, 1, 2, 3])

    ctx = (
        f"Order Date: {fmt_date(d_order, dstyle)}\n"
        f"Initial Delivery Date: {fmt_date(orig_deliv, dstyle)}\n"
        f"{rev_line}\n{po_line}\n{pay_line}"
    )
    props = {
        k("po_number"): {"type": ["string", "null"], "description": "Active purchase order number (not a cancelled one)."},
        k("cancelled_po_number"): {"type": ["string", "null"], "description": "Earlier PO number that was cancelled and replaced, if any; use null if none."},
        k("original_delivery_date"): {"type": ["string", "null"], "description": "The earlier delivery date, ONLY if it was later revised; ISO 8601 (YYYY-MM-DD). Use null if not revised."},
        k("final_delivery_date"): {"type": ["string", "null"], "description": "Final agreed delivery date, ISO 8601 (YYYY-MM-DD)."},
        k("advance_percent"): {"type": ["number", "null"], "description": "Advance payment percentage (e.g. 20 for 20%); use null if no advance is stated."},
        k("days_order_to_delivery"): {"type": ["integer", "null"], "description": "Exact number of days from order date to final delivery date."},
    }
    gt = {
        k("po_number"): active_po,
        k("cancelled_po_number"): canc_po,
        k("original_delivery_date"): orig_deliv.isoformat() if revised else None,
        k("final_delivery_date"): final_deliv.isoformat(),
        k("advance_percent"): adv,
        k("days_order_to_delivery"): (final_deliv - d_order).days,
    }
    return _wrap("dates_nulls", ctx, "Extract the dates, PO status, and exact day difference.", props, gt)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="data/synthetic/micro_drills_v1.jsonl")
    ap.add_argument("--n", type=int, default=600)
    ap.add_argument("--seed", type=int, default=1337)
    args = ap.parse_args()

    rng = random.Random(args.seed)
    fns = [drill_lakh_order, drill_gst_filter, drill_bank_filter, drill_dates_and_nulls]
    rows = []
    for i in range(args.n):
        rows.append(fns[i % len(fns)](rng))
    rng.shuffle(rows)
    write_jsonl(Path(args.out), rows)
    print(f"Wrote {len(rows)} 100%-verified exact-math micro-drills -> {args.out}")


if __name__ == "__main__":
    main()
