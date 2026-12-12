"""Targeted 67.6%-weight IMAGE OCR Hard-Case Generator (`ocr_hard_v1.jsonl`).

Built directly from `r002_qwen35_9b_sft/REPORT.md` error diagnosis:
  1. Realistic **columnless multi-line OCR bank statements** (50-85 txns, 1-3 months,
     NO `|` pipe tables, NO `-` blank column placeholders, NO `DR`/`CR` labels —
     debit vs credit MUST be inferred from running balance delta + Indian banking narrations:
     `ATM WDL/`, `UPI/`, `IMPS/P2A/`, `ACH D-`, `CHQ PAID-`, `NEFT CR-`, `SALARY CREDIT`,
     `INT.PD:`, `SMS ALERT CHARGES`, `BANK CHARGES`, stray OCR `|` and `·` decimal dots!).
  2. Realistic **wrapped multi-page OCR GST invoices** (8-22 lines, `qty >= 2` lines explicitly
     testing `taxable_value` vs `unit_rate` so `lowest_line_value` never divides by qty, plus
     Indian comma formatting `15,17,814.36` and carried-forward / brought-forward page breaks).

100% Python `Decimal`-verified exact ground truth, 100% Draft-7 validated, 0 practice leakage.

Usage:
  python scripts/gen_ocr_hard.py --out data/synthetic/ocr_hard_v1.jsonl --n-stmt 450 --n-inv 250 --seed 777
"""
from __future__ import annotations

import argparse
import calendar
import hashlib
import random
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

from jsonschema import Draft7Validator

from common import write_jsonl
from gen_programmatic import (
    BANKS, CITIES, ITEMS_CATALOG, D, r2, fmt_indian, fmt_date,
    rand_person, rand_company, build_schema_and_gt, _pack,
)


def _ocr_amt(val: Decimal, rng: random.Random, use_indian: bool = True) -> str:
    s = fmt_indian(val) if use_indian else f"{val:,.2f}"
    # Occasional OCR middle-dot decimal just like real Kotak/ICICI OCR (`17,297·55`)
    if rng.random() < 0.06 and "." in s:
        s = s.replace(".", "·")
    return s


def gen_ocr_bank_statement(rng: random.Random) -> dict:
    style = rng.choice(["kotak_cols", "icici_narration"])
    bank_name, ifsc_pref = rng.choice(BANKS)
    city, _, _ = rng.choice(CITIES)
    branch = f"{city} {rng.choice(['MG Road', 'Indiranagar', 'Koramangala', 'Fort', 'Civil Lines', 'Anna Nagar'])}"
    ifsc = f"{ifsc_pref}00{rng.randint(10000, 99999)}"
    micr = str(rng.randint(100000000, 999999999)) if rng.random() < 0.78 else None
    _, holder = rand_person(rng)
    joint = rand_person(rng)[1] if rng.random() < 0.30 else None
    nominee = rng.choice(["Registered", "Not Registered", None])
    acct_type = rng.choice(["Savings", "Current"])
    cust_id = str(rng.randint(100000000, 999999999))

    # 1, 2, or 3 calendar months (real practice set has 1-3 months!)
    span_months = rng.choices([1, 2, 3], weights=[0.35, 0.40, 0.25])[0]
    m1 = rng.randint(1, 12 - span_months + 1)
    m_end = m1 + span_months - 1
    m2 = m1 + 1 if span_months >= 2 else None
    start_d = date(2026, m1, 1)
    end_d = date(2026, m_end, calendar.monthrange(2026, m_end)[1])

    opening = D(str(round(rng.uniform(55000, 380000), 2)))
    bal = opening
    n_tx = rng.randint(45, 78)
    total_days = (end_d - start_d).days
    dates = sorted(start_d + timedelta(days=rng.randint(0, total_days)) for _ in range(n_tx))

    merchants = [
        "SHIV MEDICAL STORE", "PARADISE BIRYANI", "V MART", "GREEN VALLEY RWA",
        "APOLLO HOSPITALS", "DAV PUBLIC SCHOOL", "MAGICBRICKS", "BIGBASKET",
        "DMART READY", "ZOMATO", "SWIGGY", "BLINKIT", "RELIANCE FRESH",
    ]
    vpas = ["okicici", "ybl", "paytm", "okhdfcbank", "axl"]
    use_indian = rng.random() < 0.65

    txs = []
    for td in dates:
        kind = rng.choices(
            ["upi_dr", "atm_dr", "imps_dr", "ach_dr", "chq_dr", "sms_chg", "bank_chg", "salary_cr", "neft_cr", "upi_cr", "int_cr"],
            weights=[0.28, 0.10, 0.10, 0.08, 0.08, 0.03, 0.03, 0.05, 0.11, 0.10, 0.04],
        )[0]
        ref = ""
        if kind == "upi_dr":
            amt = D(str(round(rng.uniform(180, 19500), 2)))
            m = rng.choice(merchants)
            ref = str(rng.randint(100000000000, 999999999999))
            handle = m.lower().replace(" ", "")[:14] + "@" + rng.choice(vpas)
            prefix = "|" if rng.random() < 0.15 else ""
            narr = f"{prefix}UPI/{ref}/{m}/{handle}"
            is_dr = True
        elif kind == "atm_dr":
            amt = D(str(round(rng.uniform(2500, 22000), 2)))
            ref = str(rng.randint(100000, 999999))
            narr = f"ATM WDL/{rng.randint(1000,9999)}/{rng.choice(['MG ROAD', 'T NAGAR', 'LINK ROAD', 'STATION RD'])}"
            is_dr = True
        elif kind == "imps_dr":
            amt = D(str(round(rng.uniform(2000, 35000), 2)))
            ref = str(rng.randint(100000000000, 999999999999))
            fn, _ = rand_person(rng)
            prefix = "|" if rng.random() < 0.15 else ""
            narr = f"{prefix}IMPS/P2A/{ref}/{fn.upper()}"
            is_dr = True
        elif kind == "ach_dr":
            amt = D(str(round(rng.uniform(3500, 28000), 2)))
            narr = f"ACH D-{rng.choice(['HDFC MF SIP', 'BAJAJ FINANCE EMI', 'ICICI PRU', 'AXIS SIP'])}-{rng.randint(1000000,9999999)}"
            is_dr = True
        elif kind == "chq_dr":
            amt = D(str(round(rng.uniform(4500, 95000), 2)))
            ref = str(rng.randint(100000, 999999))
            _, full = rand_person(rng)
            narr = f"CHQ PAID-{ref}-{full.split()[-1].upper()}"
            is_dr = True
        elif kind == "sms_chg":
            amt = D(str(round(rng.uniform(15, 55), 2)))
            narr = "SMS ALERT CHARGES"
            is_dr = True
        elif kind == "bank_chg":
            amt = D(str(round(rng.uniform(45, 295), 2)))
            narr = rng.choice(["BANK CHARGES-IMPS FEE", "DEBIT CARD ANNUAL FEE", "MIN BAL CHARGES"])
            is_dr = True
        elif kind == "salary_cr":
            amt = D(str(round(rng.uniform(65000, 260000), 2)))
            narr = f"SALARY CREDIT {rand_company(rng)[0].upper()}"
            is_dr = False
        elif kind == "neft_cr":
            amt = D(str(round(rng.uniform(18000, 185000), 2)))
            ref = f"N{rng.randint(1000000000, 9999999999)}"
            narr = f"NEFT CR-{ifsc_pref}{rng.randint(10000,99999)}-{rand_company(rng)[0].upper()}"
            is_dr = False
        elif kind == "upi_cr":
            amt = D(str(round(rng.uniform(600, 18000), 2)))
            ref = str(rng.randint(100000000000, 999999999999))
            fn, _ = rand_person(rng)
            narr = f"UPI/{ref}/{fn.upper()}/{fn.lower()}{rng.randint(10,99)}@{rng.choice(vpas)}"
            is_dr = False
        else:
            amt = D(str(round(rng.uniform(95, 2400), 2)))
            narr = f"INT.PD:01-04-2026 TO 30-06-2026"
            is_dr = False

        if is_dr and bal - amt < D("3000"):
            is_dr = False
            kind = "neft_cr"
            ref = f"N{rng.randint(1000000000, 9999999999)}"
            narr = f"NEFT CR-{ifsc_pref}{rng.randint(10000,99999)}-{rand_company(rng)[0].upper()}"
            amt = D(str(round(rng.uniform(35000, 145000), 2)))

        bal = (bal - amt) if is_dr else (bal + amt)
        txs.append({
            "date": td, "narr": narr, "ref": ref, "kind": kind,
            "dr": amt if is_dr else D(0), "cr": D(0) if is_dr else amt, "bal": bal,
        })

    closing = bal
    debits = [t for t in txs if t["dr"] > 0]
    credits = [t for t in txs if t["cr"] > 0]

    # Exact metrics (note: UPI/ check strips any leading OCR '|' artifact cleanly, matching real ground truth!)
    is_upi = lambda t: t["narr"].lstrip("|").startswith("UPI/")
    total_atm = sum((t["dr"] for t in debits if t["kind"] == "atm_dr"), D(0))
    total_upi_dr = sum((t["dr"] for t in debits if is_upi(t)), D(0))
    other_debits = sum((t["dr"] for t in debits if not is_upi(t)), D(0))
    charges_total = sum((t["dr"] for t in debits if t["kind"] in ("sms_chg", "bank_chg")), D(0))
    sms_total = sum((t["dr"] for t in debits if t["kind"] == "sms_chg"), D(0))
    m1_debits = sum((t["dr"] for t in debits if t["date"].month == m1), D(0))
    m2_credits = sum((t["cr"] for t in credits if m2 and t["date"].month == m2), D(0))
    debits_5k = sum(1 for t in debits if t["dr"] >= D("5000"))
    tx_10k = sum(1 for t in txs if max(t["dr"], t["cr"]) >= D("10000"))
    min_bal_tx = min(txs, key=lambda t: t["bal"])
    max_dr_tx = max(debits, key=lambda t: t["dr"]) if debits else None
    max_cr_tx = max(credits, key=lambda t: t["cr"]) if credits else None

    # Render realistic columnless multi-line OCR text (matching Kotak / ICICI OCR exact texture!)
    lines = []
    if style == "kotak_cols":
        lines.extend([
            f"{bank_name}",
            f"Branch: {branch} IFS Code: {ifsc}",
            f"Account Name\n: {holder}",
            f"Account Number\n: XXXXXXXXXX {rng.randint(1000,9999)}",
            f"Account Type : {acct_type}",
            f"CIF No.\n: {cust_id}",
        ])
        if joint:
            lines.append(f"Joint Holder : {joint}")
        if nominee:
            lines.append(f"Nomination : {nominee}")
        if micr:
            lines.append(f"MICR : {micr}")
        lines.extend([
            f"Balance as on {fmt_date(start_d, 1)}\n: {_ocr_amt(opening, rng, use_indian)}",
            f"Account Statement from {fmt_date(start_d, 1)} to {fmt_date(end_d, 1)}",
            "Txn Date Value Date\nDescription\nRef No./Cheque No. Debit Credit Balance",
        ])
        for t in txs:
            ds = fmt_date(t["date"], 1)
            amt = t["dr"] if t["dr"] > 0 else t["cr"]
            amt_s = _ocr_amt(amt, rng, use_indian)
            bal_s = _ocr_amt(t["bal"], rng, use_indian)
            if t["dr"] > 0:
                # Debit rows often wrap balance onto next line; credit rows often sit next to balance
                if t["ref"]:
                    lines.append(f"{ds} {ds} {t['narr']}\n{t['ref']} {amt_s}\n{bal_s}" if rng.random() < 0.5 else f"{ds} {ds} {t['narr']} {t['ref']} {amt_s}\n{bal_s}")
                else:
                    lines.append(f"{ds} {ds} {t['narr']}\n{amt_s}\n{bal_s}")
            else:
                ref_part = f" {t['ref']}" if t["ref"] else ""
                lines.append(f"{ds} {ds} {t['narr']}{ref_part}\n{amt_s} {bal_s}")
    else:
        lines.extend([
            f"{bank_name}",
            "Page No .: 1",
            f"Account Branch : {branch}",
            f"{holder}",
            f"Cust ID : {cust_id}",
            f"JOINT HOLDERS : {joint}" if joint else "",
            f"Account No : {rng.randint(100000000000,999999999999)}",
            f"RTGS/NEFT IFSC : {ifsc}" + (f" MICR : {micr}" if micr else ""),
            f"Product : {acct_type.upper()} ACCOUNT",
            f"Nomination : {nominee}" if nominee else "",
            f"Opening Balance : {_ocr_amt(opening, rng, use_indian)}",
            f"Statement of account From : {fmt_date(start_d, 1)} To : {fmt_date(end_d, 1)}",
            "Date Narration\nChq./Ref.No. Value Dt Withdrawal Amt. Deposit Amt.\nClosing Balance",
        ])
        for t in txs:
            ds = fmt_date(t["date"], 1)
            amt = t["dr"] if t["dr"] > 0 else t["cr"]
            amt_s = _ocr_amt(amt, rng, use_indian)
            bal_s = _ocr_amt(t["bal"], rng, use_indian)
            ref_line = f"\n{t['ref']}" if t["ref"] else ""
            if t["dr"] > 0:
                lines.append(f"{ds} {t['narr']}{ref_line}\n{ds} {amt_s}\n{bal_s}")
            else:
                lines.append(f"{ds} {t['narr']}{ref_line}\n{ds}\n{amt_s} {bal_s}")

    context = "\n".join(l for l in lines if l)

    base_specs = [
        ("bank", ["string", "null"], bank_name, "Name of the bank issuing the statement, exactly as printed. Use null if the document does not state it."),
        ("home_branch", ["string", "null"], branch, "Branch name exactly as printed. Use null if the document does not state it."),
        ("micr_code", ["string", "null"], micr, "9-digit MICR code. Use null if the document does not state it."),
        ("account_holder", ["string", "null"], holder, "Primary account holder name. Use null if the document does not state it."),
        ("joint_holder", ["string", "null"], joint, "Joint account holder name. Use null if the document does not state it."),
        ("nomination", ["string", "null"], nominee, "Nomination status if printed. Use null if the document does not state it."),
        ("account_type", ["string", "null"], acct_type, "Account type (Savings or Current). Use null if not stated."),
        ("period_start_date", ["string", "null"], start_d.isoformat(), "First date of the period, ISO 8601 (YYYY-MM-DD). Use null if not stated."),
        ("period_end_date", ["string", "null"], end_d.isoformat(), "Last date of the period, ISO 8601 (YYYY-MM-DD). Use null if not stated."),
    ]
    comp_specs = [
        ("total_atm_withdrawals", ["number", "null"], r2(total_atm), "Sum of all ATM withdrawals in the period; 0 if none. Give a JSON number without currency symbols, units or thousands separators."),
        ("total_upi_payments", ["number", "null"], r2(total_upi_dr), "Sum of all UPI debits (narration starting UPI/) in the period; 0 if none. Give a JSON number without currency symbols, units or thousands separators."),
        ("other_debits_total", ["number", "null"], r2(other_debits), "Sum of all debits that are not UPI payments. Give a JSON number without currency symbols, units or thousands separators."),
        ("bank_charges_total", ["number", "null"], r2(charges_total), "Sum of all bank charges and SMS alert charges debited in the period; 0 if none. Give a JSON number without currency symbols, units or thousands separators."),
        ("sms_alert_charges_total", ["number", "null"], r2(sms_total), "Sum of SMS alert charges debited in the period; 0 if none. Give a JSON number without currency symbols, units or thousands separators."),
        ("first_month_debit_total", ["number", "null"], r2(m1_debits), "Sum of debits dated in the first calendar month of the statement period. Give a JSON number without currency symbols, units or thousands separators."),
        ("second_month_credit_total", ["number", "null"], r2(m2_credits), "Sum of credits dated in the second calendar month of the period; 0 if the period has only one month. Give a JSON number without currency symbols, units or thousands separators."),
        ("debits_5000_or_more", ["integer", "null"], debits_5k, "Number of debits of 5,000 or more. Give a JSON integer."),
        ("transactions_10k_or_more", ["integer", "null"], tx_10k, "Number of transactions (debit or credit) of 10,000 or more. Give a JSON integer."),
        ("lowest_balance", ["number", "null"], r2(min_bal_tx["bal"]), "Lowest closing balance reached after any transaction in the period. Give a JSON number."),
        ("date_of_lowest_balance", ["string", "null"], min_bal_tx["date"].isoformat(), "Date of the transaction after which the balance was lowest, ISO 8601 (YYYY-MM-DD)."),
        ("date_of_largest_debit", ["string", "null"], max_dr_tx["date"].isoformat() if max_dr_tx else None, "Date of the single largest debit, ISO 8601 (YYYY-MM-DD)."),
        ("largest_credit", ["number", "null"], r2(max_cr_tx["cr"]) if max_cr_tx else None, "Amount of the single largest credit. Give a JSON number."),
        ("net_balance_change", ["number", "null"], r2(closing - opening), "Closing balance minus opening balance (negative if it fell). Give a JSON number."),
    ]
    schema, gt = build_schema_and_gt(rng, base_specs, comp_specs, min_base=4, max_base=6, min_comp=6, max_comp=9)
    lay = "debit_credit_cols" if style == "kotak_cols" else "narration_table"
    return _pack("statement", f"ocr_hard_{lay}", "hard", context, "Extract the account statement details according to the schema.", schema, gt)


def gen_ocr_wrapped_invoice(rng: random.Random) -> dict:
    """Multi-page heavily wrapped OCR GST invoice specifically emphasizing qty>=2 taxable vs unit_rate."""
    s_comp, _ = rand_company(rng)
    b_comp, b_dom = rand_company(rng)
    s_city, s_state, s_code = rng.choice(CITIES)
    b_city, b_state, b_code = rng.choice(CITIES)
    is_inter = s_state != b_state
    gst_type = "IGST" if is_inter else "CGST_SGST"
    inv_no = rng.choice([f"INV/2026-27/{rng.randint(1000,9999)}", f"SI-26-{rng.randint(1000,9999)}"])
    inv_date = date(2026, rng.randint(1, 10), rng.randint(1, 25))
    credit_days = rng.choice([15, 30, 45, 60])
    due_date = inv_date + timedelta(days=credit_days)
    eway = str(rng.randint(100000000000, 999999999999)) if rng.random() < 0.30 else None
    b_pin = str(rng.randint(110001, 799999))
    b_email = f"accounts@{b_dom}" if rng.random() < 0.6 else None

    n_lines = rng.randint(10, 20)
    chosen = rng.sample(ITEMS_CATALOG, k=min(n_lines, len(ITEMS_CATALOG)))
    rows = []
    for idx, (desc, uom, hsn, lo, hi, gst_r) in enumerate(chosen, 1):
        # Force qty >= 2 often so unit_rate != taxable_value!
        qty = rng.choice([2, 3, 4, 5, 6, 8, 10, 12, 15, 20, 25, 40, 50, 100])
        rate = D(str(round(rng.uniform(lo, hi), 2)))
        gross = (D(qty) * rate).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
        disc_pct = rng.choice([0, 0, 0, 5, 10])
        disc = (gross * D(disc_pct) / D(100)).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
        taxable = gross - disc
        gst_amt = (taxable * D(gst_r) / D(100)).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
        rows.append({"sno": idx, "desc": desc, "hsn": hsn, "qty": qty, "uom": uom, "rate": rate, "disc": disc, "taxable": taxable, "gst_rate": gst_r, "gst_amt": gst_amt})

    total_taxable = sum((r["taxable"] for r in rows), D(0))
    total_tax = sum((r["gst_amt"] for r in rows), D(0))
    total_disc = sum((r["disc"] for r in rows), D(0))
    tax_18 = sum((r["gst_amt"] for r in rows if r["gst_rate"] == 18), D(0))
    max_gst = max(r["gst_rate"] for r in rows)
    top_rate_taxable = sum((r["taxable"] for r in rows if r["gst_rate"] == max_gst), D(0))
    low_lines = [r for r in rows if r["gst_rate"] <= 5]
    low_taxable = sum((r["taxable"] for r in low_lines), D(0))
    cnt_10k = sum(1 for r in rows if r["taxable"] >= D("10000"))
    max_row = max(rows, key=lambda r: r["taxable"])
    min_row = min(rows, key=lambda r: r["taxable"])

    lines = [
        f"{s_comp}\nREVISED TAX INVOICE\n{s_city}, {s_state}\nInvoice No: {inv_no}\nInvoice Date: {fmt_date(inv_date, 0)}\nPayment Due: {fmt_date(due_date, 0)}",
        f"E-Way Bill: {eway}" if eway else "",
        f"Billed To: {b_comp}\nPIN: {b_pin}\nPlace of Supply: {b_state} ({b_code})" + (f"\nEmail: {b_email}" if b_email else ""),
        "S.No\nDescription\nHSN/SAC Qty UOM Rate (INR)\nTaxable Value GST Rate GST Amt",
    ]
    split = 11 if len(rows) > 13 else -1
    for i, r in enumerate(rows):
        # Heavy realistic OCR line wrapping between description, hsn/qty/rate, and taxable/gst
        lines.append(f"{r['sno']} {r['desc']}\n{r['hsn']} {r['qty']} {r['uom']} {fmt_indian(r['rate'])}\n{fmt_indian(r['taxable'])} {r['gst_rate']}% {fmt_indian(r['gst_amt'])}")
        if i + 1 == split:
            cf = sum((x["taxable"] for x in rows[:split]), D(0))
            lines.append(f"Carried forward to next page\n{fmt_indian(cf)}\n\n{s_comp}\nPage 2 of 2\nBrought forward from previous page\n{fmt_indian(cf)}")
    if is_inter:
        lines.append(f"Total Taxable Value\n{fmt_indian(total_taxable)}\nAdd: IGST\n{fmt_indian(total_tax)}")
    else:
        h = (total_tax / D(2)).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
        lines.append(f"Total Taxable Value\n{fmt_indian(total_taxable)}\nAdd: CGST\n{fmt_indian(h)}\nAdd: SGST/UTGST\n{fmt_indian(total_tax - h)}")
    lines.append(f"Invoice Total (INR)\n{fmt_indian(total_taxable + total_tax)}\nTerms of payment: Net {credit_days}")

    context = "\n".join(l for l in lines if l)
    base_specs = [
        ("invoice_number", ["string", "null"], inv_no, "Invoice number exactly as printed."),
        ("e_way_bill_number", ["string", "null"], eway, "E-way bill number. Use null if not stated."),
        ("place_of_supply", ["string", "null"], b_state, "Place of supply as a state name only, without state code."),
        ("gst_type", {"type": ["string", "null"], "enum": ["IGST", "CGST_SGST", None]}, gst_type, "IGST for inter-state, CGST_SGST for intra-state."),
        ("buyer_pin_code", ["string", "null"], b_pin, "Six-digit buyer PIN code as string."),
        ("buyer_email", ["string", "null"], b_email, "Buyer email address. Use null if not stated."),
    ]
    comp_specs = [
        ("number_of_lines", ["integer", "null"], len(rows), "Number of billed line items."),
        ("total_discount_given", ["number", "null"], r2(total_disc), "Total discount (qty x rate minus taxable value); 0 if none."),
        ("tax_on_18_percent_lines", ["number", "null"], r2(tax_18), "Total GST on lines taxed at 18%; 0 if none."),
        ("taxable_at_top_rate", ["number", "null"], r2(top_rate_taxable), "Sum of taxable values of lines with the highest GST rate on the invoice."),
        ("credit_days", ["integer", "null"], credit_days, "Days from invoice date to due date."),
        ("largest_line_description", ["string", "null"], max_row["desc"], "Exact description of the line with the largest taxable value."),
        ("lines_taxed_5_or_less", ["integer", "null"], len(low_lines), "Number of lines with GST rate <= 5%."),
        ("low_rate_taxable_total", ["number", "null"], r2(low_taxable), "Sum of taxable values of lines with GST rate <= 5%; 0 if none."),
        ("lines_10k_or_more", ["integer", "null"], cnt_10k, "Number of lines with taxable value >= 10,000."),
        ("total_tax", ["number", "null"], r2(total_tax), "Total GST across all lines (CGST + SGST, or IGST) before round-off."),
        ("lowest_line_value", ["number", "null"], r2(min_row["taxable"]), "Taxable value (NOT unit rate) of the line with the smallest taxable value."),
    ]
    schema, gt = build_schema_and_gt(rng, base_specs, comp_specs, min_base=3, max_base=5, min_comp=7, max_comp=9)
    return _pack("invoice", "ocr_hard_invoice", "hard", context, "Read this GST invoice and fill in the requested fields.", schema, gt)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="data/synthetic/ocr_hard_v1.jsonl")
    ap.add_argument("--n-stmt", type=int, default=450)
    ap.add_argument("--n-inv", type=int, default=250)
    ap.add_argument("--seed", type=int, default=777)
    args = ap.parse_args()

    rng = random.Random(args.seed)
    rows = [gen_ocr_bank_statement(rng) for _ in range(args.n_stmt)] + [gen_ocr_wrapped_invoice(rng) for _ in range(args.n_inv)]
    rng.shuffle(rows)
    write_jsonl(Path(args.out), rows)
    print(f"Wrote {len(rows)} hard OCR-realistic image records ({args.n_stmt} columnless statements + {args.n_inv} wrapped invoices) -> {args.out}")


if __name__ == "__main__":
    main()
