"""Download the practice set into data/practice/{text,image,audio}.jsonl.

Usage:  python scripts/fetch_data.py
"""
from __future__ import annotations

from datasets import load_dataset

from common import DATA, MODALITIES, write_jsonl

KEEP = [
    "record_id", "context", "question", "json_schema", "ground_truth",
    "schema_complexity", "source_category", "layout",
]


def main() -> None:
    out_dir = DATA / "practice"
    for name, (config, split, _) in MODALITIES.items():
        ds = load_dataset("interfaze-ai/system-one-extraction", config, split=split)
        rows = [{k: r.get(k) for k in KEEP} for r in ds]
        write_jsonl(out_dir / f"{name}.jsonl", rows)
        print(f"{name}: {len(rows)} records -> {out_dir / f'{name}.jsonl'}")


if __name__ == "__main__":
    main()
