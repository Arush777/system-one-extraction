"""Offline sanity check of the scoring pipeline (no GPU, no API keys).

Builds two fake runs from the practice set and scores them:
  _selftest_oracle  : answers = ground truth          -> value accuracy must be 1.0
  _selftest_dropkey : one top-level key removed       -> shows how hard SOB punishes a missing key

Usage:  python scripts/selftest.py
"""
from __future__ import annotations

import json
import subprocess
import sys

from common import DATA, ROOT, RUNS, parse_maybe_json, read_jsonl, write_jsonl
from predict import build_eval_record


def make_run(name: str, mutate) -> None:
    for modality in ["text", "image", "audio"]:
        rows = []
        for rec in read_jsonl(DATA / "practice" / f"{modality}.jsonl"):
            gt = parse_maybe_json(rec["ground_truth"])
            cand = mutate(json.loads(json.dumps(gt)))
            rows.append(build_eval_record(rec, cand, name, json.dumps(cand), 0.0, 0, 0))
        suffix = "" if modality == "text" else f"_{modality}"
        write_jsonl(RUNS / name / "responses" / f"response_{name}{suffix}.jsonl", rows)


def drop_first_key(d):
    if isinstance(d, dict) and d:
        d.pop(next(iter(d)))
    return d


if __name__ == "__main__":
    make_run("_selftest_oracle", lambda d: d)
    make_run("_selftest_dropkey", drop_first_key)
    for name in ["_selftest_oracle", "_selftest_dropkey"]:
        subprocess.run([sys.executable, str(ROOT / "scripts" / "score.py"), "--run", name],
                       check=True, stdout=subprocess.DEVNULL)
        s = json.loads((RUNS / name / "score.json").read_text())
        print(name, {m: v["leaf_value_em"] for m, v in s["modalities"].items()})
