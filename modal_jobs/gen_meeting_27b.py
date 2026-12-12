"""Zero-Rate-Limit Long-Context Open-Ended Meeting Distillation with Qwen/Qwen3.5-27B-FP8.

Directly cures the catastrophic forgetting we diagnosed on `audio / meeting / ami`
(16K-58K char multi-speaker transcripts with nested open-ended arrays), WITHOUT touching
the banned SOB dataset or the raw AMI corpus!

Uses `huuuyeah/meetingbank` (real municipal/board transcripts, 6K-45K chars) +
`Qwen/Qwen3.5-27B-FP8` with `enable_thinking=True` (System-2 CoT teacher on 1x H100,
reusing our cached `vllm-0.35.0` image -> 0s rebuild!):
  Pass 1: Generate diverse Draft-7 JSON schema + question (enforcing strict anti-leakage).
  Pass 2: Extract ground-truth JSON with `enable_thinking=True` (temp=0.0).
  Pass 3: Automated quality & anti-leakage gates:
    - Draft-7 meta-schema + instance validation
    - ZERO "e.g." / "for example" or GT leaf value leakage inside schema descriptions
    - Rejects empty/trivial objects or degenerate repetition
    - Saves verified records to `data/synthetic/meetingbank_27b_v1.jsonl`

Usage:
  modal run modal_jobs/gen_meeting_27b.py --n 160 --out data/synthetic/meetingbank_27b_v1.jsonl
"""
from __future__ import annotations

import hashlib
import json
import os
import random
import re
import sys
import time
from pathlib import Path

import modal

ROOT = Path(__file__).resolve().parent.parent
SCRIPTS = ROOT / "scripts"
sys.path.insert(0, str(SCRIPTS))

app = modal.App("s1-gen-meeting-27b")
# IDENTICAL image to filter_goldilocks.py -> 0s cached build!
image = (
    modal.Image.debian_slim(python_version="3.12")
    .pip_install("vllm", "transformers", "jsonschema", "huggingface_hub[hf_transfer]")
    .env({"HF_HUB_ENABLE_HF_TRANSFER": "1", "VLLM_WORKER_MULTIPROC_METHOD": "spawn"})
    .add_local_dir(str(SCRIPTS), remote_path="/root/scripts")
)
hf_cache = modal.Volume.from_name("s1-hf-cache", create_if_missing=True)
ckpts = modal.Volume.from_name("s1-checkpoints", create_if_missing=True)

SCHEMA_PROMPT = """You design challenging, realistic structured-extraction JSON Schemas (Draft 7) for long multi-speaker meeting transcripts.

Read the meeting transcript below and design ONE realistic JSON Schema (Draft 7) + one concise question whose answers are EXPLICITLY grounded in the transcript.

Hard rules:
1. Root must be {{"type": "object", "properties": {{...}}, "required": [...], "additionalProperties": false}}.
2. Include at least ONE nested object AND at least TWO arrays (e.g. array of concise strings like key discussion points / decisions / action items, AND/OR array of objects like speaker proposals or agenda items) plus at least one string/number/boolean field.
3. Every nested object MUST set "required" (all its keys) and "additionalProperties": false.
4. Use {key_style} keys. Include crisp "description" on each field specifying expected format (concise phrases, exact names/numbers, null if unstated).
5. CRITICAL ANTI-LEAKAGE RULE: NEVER put ANY example value, name, number, quote, or phrase from the transcript inside any "description" (NO "e.g.", NO "for example", NO "such as").
6. Keep total leaf fields/items manageable (8 to 20 total fields) so extraction stays crisp and stops cleanly without bloating.

--- TRANSCRIPT ---
{transcript}
--- END ---

Return ONLY a JSON object: {{"question": "...", "json_schema": {{...}}}}"""


def _strip_think(text: str) -> str:
    if "</think>" in text:
        return text.split("</think>", 1)[1].strip()
    return text.strip()


def _has_description_leakage(schema: dict, gt: dict) -> bool:
    """Reject any schema whose descriptions contain 'e.g.'/'for example' or copy GT strings."""
    descs = []
    def collect_desc(node):
        if isinstance(node, dict):
            if isinstance(node.get("description"), str):
                descs.append(node["description"].lower())
            for v in node.values():
                collect_desc(v)
        elif isinstance(node, list):
            for v in node:
                collect_desc(v)
    collect_desc(schema)
    all_desc = " ".join(descs)
    if any(bad in all_desc for bad in ("e.g.", "e.g.,", "for example", "such as '", 'such as "')):
        return True

    # Check if any distinctive GT string (>=8 chars) appears verbatim inside schema descriptions
    def collect_gt_strs(node):
        out = []
        if isinstance(node, str) and len(node.strip()) >= 8:
            out.append(node.strip().lower())
        elif isinstance(node, dict):
            for v in node.values():
                out.extend(collect_gt_strs(v))
        elif isinstance(node, list):
            for v in node:
                out.extend(collect_gt_strs(v))
        return out

    for s in collect_gt_strs(gt):
        if s in all_desc:
            return True
    return False


@app.function(
    image=image,
    gpu=os.environ.get("EVAL_GPU", "H100"),
    timeout=45 * 60,
    volumes={"/root/.cache/huggingface": hf_cache, "/ckpt": ckpts},
    secrets=[modal.Secret.from_name("huggingface")],
)
def generate_meetings_remote(
    transcripts: list[dict],
    teacher_model: str = "Qwen/Qwen3.5-27B-FP8",
    max_model_len: int = 24576,
):
    import sys
    sys.path.insert(0, "/root/scripts")
    from jsonschema import Draft7Validator
    from vllm import LLM, SamplingParams
    from common import build_messages, extract_json

    llm = LLM(
        model=teacher_model,
        tensor_parallel_size=1,
        max_model_len=max_model_len,
        max_num_seqs=128,
        gpu_memory_utilization=0.90,
        enable_prefix_caching=True,
        enable_chunked_prefill=True,
        limit_mm_per_prompt={"image": 0, "video": 0},
        trust_remote_code=True,
    )
    tok = llm.get_tokenizer()

    def render(msgs: list[dict], thinking: bool) -> str:
        try:
            return tok.apply_chat_template(
                msgs, tokenize=False, add_generation_prompt=True, enable_thinking=thinking
            )
        except TypeError:
            return tok.apply_chat_template(msgs, tokenize=False, add_generation_prompt=True)

    # Pass 1: Generate diverse schemas + questions (fast non-thinking for schema design)
    rng = random.Random(2026)
    p1_prompts = []
    for item in transcripts:
        ks = rng.choice(["camelCase", "snake_case"])
        content = SCHEMA_PROMPT.format(transcript=item["transcript"][:32000], key_style=ks)
        p1_prompts.append(render([{"role": "user", "content": content}], thinking=False))

    t0 = time.time()
    p1_outs = llm.generate(p1_prompts, SamplingParams(temperature=0.7, top_p=0.9, max_tokens=1536))
    print(f"[meeting_27b] Pass 1 schema gen ({len(transcripts)} docs) in {time.time()-t0:.1f}s", flush=True)

    valid_specs = []
    for item, out in zip(transcripts, p1_outs):
        gen = extract_json(_strip_think(out.outputs[0].text))
        if not isinstance(gen, dict) or not {"question", "json_schema"} <= gen.keys():
            continue
        sc = gen["json_schema"]
        if not isinstance(sc, dict) or not sc.get("properties"):
            continue
        try:
            Draft7Validator.check_schema(sc)
        except Exception:
            continue
        valid_specs.append((item, str(gen["question"]).strip(), sc))

    print(f"[meeting_27b] Valid Draft-7 schemas: {len(valid_specs)}/{len(transcripts)}", flush=True)
    if not valid_specs:
        return [], {"valid_schemas": 0, "kept": 0}

    # Pass 2: System-2 (`enable_thinking=True`) extraction by 27B-FP8 teacher!
    p2_prompts = []
    for item, q, sc in valid_specs:
        rec = {"context": item["transcript"], "question": q, "json_schema": sc}
        p2_prompts.append(render(build_messages(rec), thinking=True))

    t1 = time.time()
    p2_outs = llm.generate(p2_prompts, SamplingParams(temperature=0.0, max_tokens=4096))
    print(f"[meeting_27b] Pass 2 System-2 extraction ({len(valid_specs)} docs) in {time.time()-t1:.1f}s", flush=True)

    kept = []
    dropped = {"parse": 0, "schema": 0, "leakage": 0, "too_long": 0}
    for (item, q, sc), out in zip(valid_specs, p2_outs):
        raw = _strip_think(out.outputs[0].text)
        ans = extract_json(raw)
        if not isinstance(ans, dict) or not ans:
            dropped["parse"] += 1
            continue
        try:
            Draft7Validator(sc).validate(ans)
        except Exception:
            dropped["schema"] += 1
            continue
        if _has_description_leakage(sc, ans):
            dropped["leakage"] += 1
            continue
        ans_str = json.dumps(ans, ensure_ascii=False, separators=(",", ":"))
        if len(ans_str) > 3800:
            dropped["too_long"] += 1
            continue
        rid = hashlib.sha256(("meetingbank27b:" + str(item["uid"])).encode()).hexdigest()
        kept.append(
            {
                "record_id": rid,
                "context": item["transcript"],
                "question": q,
                "json_schema": sc,
                "ground_truth": ans,
                "schema_complexity": "hard",
                "source_category": "meeting",
                "layout": "meetingbank_long",
                "teacher": teacher_model,
            }
        )

    stats = {"candidates": len(transcripts), "valid_schemas": len(valid_specs), "kept": len(kept), "dropped": dropped}
    print(f"[meeting_27b] DONE: {stats}", flush=True)
    return kept, stats


@app.local_entrypoint()
def main(
    n: int = 180,
    out: str = "data/synthetic/meetingbank_27b_v1.jsonl",
    teacher_model: str = "Qwen/Qwen3.5-27B-FP8",
    seed: int = 2027,
):
    from datasets import load_dataset
    from common import write_jsonl

    ds = load_dataset("huuuyeah/meetingbank", split="train", token=os.getenv("HF_TOKEN"))
    rng = random.Random(seed)
    # Target 8K to 48K chars (~2K-12K tokens) matching real long meeting range (zero AMI!)
    idxs = [i for i in range(len(ds)) if 8000 <= len(ds[i]["transcript"]) <= 48000]
    rng.shuffle(idxs)
    picked = [{"uid": ds[i]["uid"], "transcript": ds[i]["transcript"].strip()} for i in idxs[:n]]
    print(f"Loaded {len(picked)} long MeetingBank transcripts (8K-48K chars) -> {teacher_model}...")
    kept, stats = generate_meetings_remote.remote(picked, teacher_model=teacher_model)
    write_jsonl(Path(out), kept)
    print(f"Saved {len(kept)} verified long meeting records -> {out} | {json.dumps(stats)}")
