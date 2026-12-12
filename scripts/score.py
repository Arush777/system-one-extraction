"""Score a run with the OFFICIAL SOB evaluate.py, then write a human/agent
readable REPORT.md with the per-field mistakes.

Usage:  python scripts/score.py --run r001_base

Reads   runs/<run>/responses/*.jsonl  (written by predict.py)
Writes  runs/<run>/eval/<modality>/<model>/eval_summary.json   (official numbers)
        runs/<run>/score.json   (headline numbers, machine readable)
        runs/<run>/REPORT.md    (what went wrong, grouped by field) <- Gemini reads this
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
from collections import Counter, defaultdict
from pathlib import Path

from common import ROOT, RUNS, read_jsonl

SOB = ROOT / "third_party" / "sob"
# Public SOB source weights (for reference only)
SOURCE_WEIGHTS = {"text": 13054, "image": 602, "audio": 343}
# Exact private challenge leaderboard weights reverse-engineered (residual <=0.03%) from
# https://interfaze.ai/challenges/system-1-extraction-challenge-blr-2026 live leaderboard (12 Dec 2026)
CHALLENGE_WEIGHTS = {"text": 0.1552, "image": 0.6759, "audio": 0.1700}
LEADERBOARD_METRICS = ["leaf_value_em", "value_token_f1", "schema_compliance",
                       "hier_path_recall", "path_set_f1", "type_precision"]


def flatten(value, prefix=""):
    out = {}
    if isinstance(value, dict):
        for k, v in value.items():
            out.update(flatten(v, f"{prefix}.{k}" if prefix else k))
    elif isinstance(value, list):
        for i, v in enumerate(value):
            out.update(flatten(v, f"{prefix}[{i}]"))
    elif prefix:
        out[prefix] = value
    return out


def generic_path(path: str) -> str:
    import re
    return re.sub(r"\[\d+\]", "[]", path)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", required=True)
    args = ap.parse_args()

    run_dir = RUNS / args.run
    resp_dir = run_dir / "responses"
    files = sorted(resp_dir.glob("response_*.jsonl"))
    if not files:
        sys.exit(f"no response files in {resp_dir}")

    score = {"run": args.run, "modalities": {}}
    report = [f"# Report for run `{args.run}`\n"]
    latency = json.loads((run_dir / "latency.json").read_text()) if (run_dir / "latency.json").exists() else {}

    for f in files:
        modality = "image" if f.stem.endswith("_image") else "audio" if f.stem.endswith("_audio") else "text"
        subprocess.run(
            [sys.executable, str(SOB / "evaluate.py"), str(f), "--modality", modality,
             "--output-root", str(run_dir / "eval"), "--bootstrap-samples", "200"],
            check=True, cwd=SOB, stdout=subprocess.DEVNULL,
        )
        summary_path = next((run_dir / "eval" / modality).glob("*/eval_summary.json"))
        summary = json.loads(summary_path.read_text())
        weighted = summary["summary"]["overall_weighted"]["metrics"]
        m = {k: round(weighted[k]["mean"] if isinstance(weighted[k], dict) else weighted[k], 4)
             for k in LEADERBOARD_METRICS + ["strict_json_em"] if k in weighted}
        m["latency"] = latency.get(modality)
        score["modalities"][modality] = m

        # ---------- error analysis ----------
        rows = read_jsonl(f)
        wrong_fields = Counter()
        examples = defaultdict(list)
        not_json, schema_fail = 0, 0
        from jsonschema import Draft7Validator
        for r in rows:
            cand = r["output"]["candidate_response"]
            gt = r["output"]["ground_truth"]
            if not isinstance(cand, (dict, list)):
                not_json += 1
                continue
            try:
                Draft7Validator(r["input"]["json_schema"]).validate(cand)
            except Exception:
                schema_fail += 1
            g, p = flatten(gt), flatten(cand)
            for path, gv in g.items():
                pv = p.get(path, "<MISSING>")
                if pv != gv:
                    key = generic_path(path)
                    wrong_fields[key] += 1
                    if len(examples[key]) < 3:
                        examples[key].append((r["metadata"].get("layout"), gv, pv))
        report.append(f"\n## {modality}  ({len(rows)} records)\n")
        report.append(f"- value accuracy (leaf_value_em, weighted): **{m.get('leaf_value_em')}**")
        report.append(f"- schema compliance: {m.get('schema_compliance')}  |  not JSON: {not_json}  |  schema failures: {schema_fail}")
        report.append(f"- latency: {m['latency']}")
        report.append("\n| field (wrong count) | layout | expected | got |\n|---|---|---|---|")
        for key, n in wrong_fields.most_common(25):
            for lay, gv, pv in examples[key]:
                report.append(f"| `{key}` ({n}) | {lay} | `{json.dumps(gv)[:60]}` | `{json.dumps(pv)[:60]}` |")

    # SOB-style aggregate over the modalities we ran (no coverage penalty here)
    mods = score["modalities"]
    agg = {}
    for k in LEADERBOARD_METRICS:
        vals = [(mods[mo][k], SOURCE_WEIGHTS[mo]) for mo in mods if k in mods[mo]]
        if vals:
            agg[k] = round(sum(v * w for v, w in vals) / sum(w for _, w in vals), 4)
    # Exact private challenge weighted aggregate (15.5% text, 67.6% image, 17.0% audio)
    chal_agg = {}
    for k in LEADERBOARD_METRICS:
        vals = [(mods[mo][k], CHALLENGE_WEIGHTS[mo]) for mo in mods if k in mods[mo]]
        if vals:
            chal_agg[k] = round(sum(v * w for v, w in vals) / sum(w for _, w in vals), 4)
    score["aggregate_challenge_weighted"] = chal_agg
    score["aggregate_sob_weighted"] = agg
    score["value_accuracy_unweighted_mean"] = round(sum(mods[mo]["leaf_value_em"] for mo in mods) / len(mods), 4)

    (run_dir / "score.json").write_text(json.dumps(score, indent=2))
    report.insert(1, "```json\n" + json.dumps({k: v for k, v in score.items() if k != "run"}, indent=2) + "\n```\n")
    (run_dir / "REPORT.md").write_text("\n".join(report) + "\n")
    print(json.dumps(score, indent=2))
    print(f"\nWrote {run_dir / 'REPORT.md'}")


if __name__ == "__main__":
    main()
