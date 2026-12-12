"""Shared helpers. The prompt here is copied from SOB's vLLM provider
(third_party/sob/sob/providers/vllm.py) because that is how the organisers
run your weights. Train and test with EXACTLY this prompt."""
from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
RUNS = ROOT / "runs"

try:
    from dotenv import load_dotenv
    load_dotenv(ROOT / ".env", override=False)
except Exception:
    pass

SYSTEM_PROMPT = (
    "Answer the question using only the provided context. "
    "Return a valid JSON object that strictly follows the given JSON schema. "
    "Do not output anything except the JSON object.\n\n"
    "Rules:\n"
    "- No explanations: Do not include reasoning, analysis, or any sentences outside the JSON.\n"
    "- No markdown: Do not wrap the JSON in code blocks or add formatting like ``` or 'json'.\n"
    "- No extra text: Do not add prefixes or suffixes such as 'Answer:' or 'Output:'.\n"
    "- Follow the schema exactly: Use only the keys defined in the schema and ensure correct data types.\n"
    "- Include all required fields: Every field listed as required in the schema must appear in the JSON.\n"
    "- If unknown, return null: If the context does not contain the answer, set the field value to null instead of guessing."
)

MODALITIES = {
    # name in our files -> (HF config, split, SOB modality)
    "text": ("default", "test", "text"),
    "image": ("image", "train", "image"),
    "audio": ("audio", "train", "audio"),
}


def parse_maybe_json(val: Any) -> Any:
    if isinstance(val, str):
        try:
            return json.loads(val)
        except json.JSONDecodeError:
            return val
    return val


def build_messages(record: dict) -> list[dict]:
    """Exactly the messages SOB's vLLM provider sends."""
    schema = parse_maybe_json(record["json_schema"])
    schema_str = json.dumps(schema, indent=2)
    user_msg = (
        f"Context:\n{record['context']}\n\n"
        f"Question: {record['question']}\n\n"
        f"Respond with JSON matching this schema:\n{schema_str}\n\n"
        f"Return ONLY the JSON object.\n\n"
    )
    return [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": user_msg},
    ]


def extract_json(text: str) -> Any:
    """Same rule SOB uses: whole text, else the first {...} span."""
    try:
        return json.loads(text)
    except Exception:
        pass
    match = re.search(r"\{.*\}", text, re.DOTALL)
    if match:
        try:
            return json.loads(match.group())
        except Exception:
            pass
    return text


def read_jsonl(path: Path) -> list[dict]:
    with open(path, encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]


def write_jsonl(path: Path, rows: list[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
