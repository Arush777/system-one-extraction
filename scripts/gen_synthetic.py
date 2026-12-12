"""Generate synthetic training records with a teacher model (default: Gemini
through its OpenAI-compatible API, paid by your Google AI Studio credits).

How one record is made:
  1. Pick a practice record of the requested modality as a STYLE seed.
  2. Teacher writes a NEW document in that style (new names, items, numbers,
     twists like cancellations / revised prices / relative dates) plus a new
     schema in the same style and a question.
  3. Teacher answers it TWICE independently with the exact eval prompt.
     Keep the record only if both answers are identical and match the schema
     (self-consistency filter, cuts wrong labels a lot).

Rules: never feed SOB (interfaze-ai/sob) data in here; that is banned.

Usage:
  export GEMINI_API_KEY=...  TEACHER_MODEL=<a strong Gemini model id>
  python scripts/gen_synthetic.py --modality text --n 50 --out data/synthetic/text_v1.jsonl
  python scripts/gen_synthetic.py --modality audio --layout order_call --n 30 --out data/synthetic/audio_calls_v1.jsonl
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import random
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from jsonschema import Draft7Validator
from openai import OpenAI
from tqdm import tqdm

from common import DATA, build_messages, extract_json, parse_maybe_json, read_jsonl

GEN_PROMPT = """You create training data for a document-extraction model.

Here is an EXAMPLE record (style reference only):
--- CONTEXT ---
{context}
--- QUESTION ---
{question}
--- JSON SCHEMA ---
{schema}

Write ONE NEW record of the same kind ({category} / layout "{layout}"):
- A brand-new context of similar length and realism: different company and person names, cities, items, quantities,
  prices, dates and reference numbers. Keep the same messy real-world texture (abbreviations, revisions, typos, OCR noise,
  speaker labels, timestamps) as the example. Include tricky twists the schema must resolve, e.g. cancelled or replaced
  items/PO numbers, renegotiated prices, partial deliveries, dates given relatively ("next Friday"), totals that must be computed.
- A new JSON schema in the SAME style: "type": "object", every property listed in "required",
  "additionalProperties": false (also on nested objects), nullable types like ["string","null"], and a precise
  "description" for every field saying exactly what to extract or how to compute it (sums, counts, differences, ISO dates,
  "Give a JSON number without currency symbols", "Use null if the document does not state it"). Use different field names
  and a different mix of fields than the example ({key_style} keys). Include 3-6 computed fields.
- A one-line question like the example.

Return ONLY a JSON object: {{"context": "...", "question": "...", "json_schema": {{...}}}}"""


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--modality", choices=["text", "image", "audio"], required=True)
    ap.add_argument("--layout", default=None, help="only use seeds of this layout (see data/practice)")
    ap.add_argument("--n", type=int, default=20)
    ap.add_argument("--out", required=True)
    ap.add_argument("--workers", type=int, default=8)
    ap.add_argument("--base-url", default="https://generativelanguage.googleapis.com/v1beta/openai/")
    ap.add_argument("--api-key-env", default="GEMINI_API_KEY")
    ap.add_argument("--model", default=os.getenv("TEACHER_MODEL"))
    ap.add_argument("--seed", type=int, default=0)
    args = ap.parse_args()
    if not args.model:
        raise SystemExit("set TEACHER_MODEL (e.g. the strongest Gemini model your AI Studio key can use) or pass --model")

    client = OpenAI(base_url=args.base_url, api_key=os.environ[args.api_key_env], timeout=600)
    seeds = read_jsonl(DATA / "practice" / f"{args.modality}.jsonl")
    if args.layout:
        seeds = [s for s in seeds if s["layout"] == args.layout]
    rng = random.Random(args.seed)

    def chat(messages, json_mode=False, temperature=0.0):
        import time
        kw = dict(model=args.model, messages=messages, temperature=temperature, max_tokens=16384)
        if json_mode:
            kw["response_format"] = {"type": "json_object"}
        for attempt in range(6):
            try:
                return client.chat.completions.create(**kw).choices[0].message.content or ""
            except Exception as e:
                if attempt < 5 and any(c in str(e) for c in ("429", "503", "500", "timeout", "RateLimit")):
                    time.sleep(5.0 * (2 ** min(attempt, 3)))
                    continue
                raise

    def make_one(i: int):
        seed = rng.choice(seeds)
        prompt = GEN_PROMPT.format(
            context=seed["context"][:20000], question=seed["question"],
            schema=json.dumps(parse_maybe_json(seed["json_schema"]), indent=1),
            category=seed["source_category"], layout=seed["layout"],
            key_style=rng.choice(["snake_case", "camelCase", "snake_case with prefixes like analysis_"]),
        )
        try:
            gen = extract_json(chat([{"role": "user", "content": prompt}], json_mode=True, temperature=1.0))
            if not isinstance(gen, dict) or not {"context", "question", "json_schema"} <= gen.keys():
                return None, "bad_generation"
            Draft7Validator.check_schema(gen["json_schema"])
            rec = {"context": gen["context"], "question": gen["question"], "json_schema": gen["json_schema"]}
            a1 = extract_json(chat(build_messages(rec)))
            a2 = extract_json(chat(build_messages(rec)))
            if not isinstance(a1, dict) or a1 != a2:
                return None, "answers_disagree"
            Draft7Validator(gen["json_schema"]).validate(a1)
        except Exception as e:
            return None, f"error:{type(e).__name__}"
        rid = hashlib.sha256(rec["context"].encode()).hexdigest()
        return {
            "record_id": rid, **rec, "ground_truth": a1, "schema_complexity": seed["schema_complexity"],
            "source_category": seed["source_category"], "layout": seed["layout"], "synthetic_from": seed["record_id"],
            "teacher": args.model,
        }, "ok"

    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    stats: dict[str, int] = {}
    with ThreadPoolExecutor(args.workers) as pool, open(out, "a", encoding="utf-8") as f:
        for rec, status in tqdm(pool.map(make_one, range(args.n)), total=args.n):
            stats[status.split(":")[0]] = stats.get(status.split(":")[0], 0) + 1
            if rec:
                f.write(json.dumps(rec, ensure_ascii=False) + "\n")
                f.flush()
    print(f"appended to {out}: {stats}")


if __name__ == "__main__":
    main()
