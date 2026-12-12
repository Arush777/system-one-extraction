"""Build real long-context multi-speaker meeting extraction training data (non-AMI!)
from `huuuyeah/meetingbank` + Gemini teacher with double-answer self-consistency.

Directly attacks the long-context nested-array `audio/meeting` failure mode without
touching the banned SOB dataset or the grey-area raw AMI corpus.

Usage:
  python scripts/gen_meetingbank_sft.py --n 25 --model gemini-3.5-flash-lite --out data/synthetic/meetingbank_v1.jsonl
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import random
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from datasets import load_dataset
from jsonschema import Draft7Validator
from openai import OpenAI
from tqdm import tqdm

from common import build_messages, extract_json, write_jsonl

SCHEMA_PROMPT = """You create structured extraction tasks for long meeting transcripts.

Read the meeting transcript excerpt below and design ONE realistic, strictly verifiable JSON Schema (Draft 7) + one-line question whose answers are EXPLICITLY stated in the transcript (no guessing, no external facts).

Rules for the JSON Schema:
- Root must be {{"type": "object", "properties": {{...}}, "required": [...], "additionalProperties": false}}.
- Include 1-2 nested objects AND at least 1 array (of strings or objects) plus 1 boolean or integer/number field directly grounded in the transcript.
- Every nested object MUST also set "required" (listing all its keys) and "additionalProperties": false.
- Mix key styles ({key_style}). Include clear "description" on every field telling the extractor exact format (ISO dates, exact names/numbers, null if not mentioned). NEVER put actual values from the transcript as "e.g." examples inside descriptions (zero answer leakage!).
- Keep total leaf fields between 8 and 18 so answers are crisp, factual, and strictly grounded.

--- TRANSCRIPT ---
{transcript}
--- END ---

Return ONLY a JSON object: {{"question": "...", "json_schema": {{...}}}}"""


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--n", type=int, default=25)
    ap.add_argument("--model", default="gemini-3.5-flash-lite")
    ap.add_argument("--out", default="data/synthetic/meetingbank_v1.jsonl")
    ap.add_argument("--workers", type=int, default=3)
    ap.add_argument("--seed", type=int, default=42)
    args = ap.parse_args()

    client = OpenAI(
        base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
        api_key=os.environ["GEMINI_API_KEY"],
        timeout=120,
    )
    ds = load_dataset("huuuyeah/meetingbank", split="train", token=os.getenv("HF_TOKEN"))
    rng = random.Random(args.seed)
    # Pick medium-to-long transcripts (4k to 42k chars -> ~1k to 11k tokens, matching AMI range)
    candidates = [i for i in range(len(ds)) if 4000 <= len(ds[i]["transcript"]) <= 42000]
    rng.shuffle(candidates)
    chosen = candidates[: args.n * 2]  # buffer for self-consistency filtering

    def chat(messages, json_mode=False, temperature=0.0):
        kw = dict(model=args.model, messages=messages, temperature=temperature, max_tokens=8192)
        if json_mode:
            kw["response_format"] = {"type": "json_object"}
        for attempt in range(5):
            try:
                return client.chat.completions.create(**kw).choices[0].message.content or ""
            except Exception as e:
                if attempt < 4 and any(c in str(e) for c in ("429", "503", "500", "timeout", "RateLimit")):
                    time.sleep(4.0 * (2 ** min(attempt, 3)))
                    continue
                raise

    def make_one(idx: int):
        row = ds[idx]
        transcript = row["transcript"].strip()
        key_style = rng.choice(["camelCase", "snake_case"])
        try:
            gen = extract_json(chat(
                [{"role": "user", "content": SCHEMA_PROMPT.format(transcript=transcript[:28000], key_style=key_style)}],
                json_mode=True,
                temperature=0.7,
            ))
            if not isinstance(gen, dict) or not {"question", "json_schema"} <= gen.keys():
                return None, "bad_schema_gen"
            schema = gen["json_schema"]
            Draft7Validator.check_schema(schema)
            if not schema.get("properties"):
                return None, "empty_schema"
            rec = {"context": transcript, "question": gen["question"], "json_schema": schema}
            a1 = extract_json(chat(build_messages(rec), temperature=0.0))
            a2 = extract_json(chat(build_messages(rec), temperature=0.2))
            if not isinstance(a1, dict) or a1 != a2:
                return None, "disagree"
            Draft7Validator(schema).validate(a1)
        except Exception as e:
            return None, f"err:{type(e).__name__}"

        rid = hashlib.sha256(("meetingbank:" + str(row["uid"])).encode()).hexdigest()
        return {
            "record_id": rid,
            **rec,
            "ground_truth": a1,
            "schema_complexity": "hard",
            "source_category": "meeting",
            "layout": "meetingbank",
            "teacher": args.model,
        }, "ok"

    kept = []
    stats: dict[str, int] = {}
    with ThreadPoolExecutor(args.workers) as pool:
        for rec, st in tqdm(pool.map(make_one, chosen), total=len(chosen), desc="meetingbank"):
            stats[st] = stats.get(st, 0) + 1
            if rec:
                kept.append(rec)
                if len(kept) >= args.n:
                    break

    write_jsonl(Path(args.out), kept)
    print(f"Wrote {len(kept)} long-context MeetingBank records to {args.out}: {stats}")


if __name__ == "__main__":
    main()
