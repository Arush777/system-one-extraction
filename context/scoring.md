# How SOB scores an answer (read from `third_party/sob/evaluate.py`, verified by tests on 12 Dec)

## The prompt your model will receive
Exactly `SYSTEM_PROMPT` + user message from `third_party/sob/sob/providers/vllm.py`, reproduced in `scripts/common.py`
(`build_messages`). Temperature 0, `enable_thinking=False`, `max_tokens=2048`. **Train on this exact prompt.**

The raw text is parsed with `json.loads`, else the first `{...}` span. Anything that is not a JSON object = 0.

## Per record
1. Parse the output → must be a JSON object.
2. Validate against the schema (JSON Schema draft 7). Schemas use `"additionalProperties": false` and list **every key in `required`**.
3. **If validation fails, value accuracy for that record is 0** (the "hardening" gate).
4. Value accuracy (`leaf_value_em`) = fraction of ground-truth leaf paths whose value is **exactly equal** (Python `==`).
5. Text modality also has a coverage gate: structure F1 < 0.95 → 0.

Weighted mean over records with weights medium = 2, hard = 3.

## Measured on the practice set (record `text[0]`, 10 leaf fields)
| model output | schema ok | value accuracy |
|---|---|---|
| perfect | ✅ | 1.0 |
| one value wrong | ✅ | 0.9 |
| `null` instead of the value | ✅ | 0.9 |
| different letter case (`qt-6363`) | ✅ | 0.9 (exact match, case counts) |
| `79.0` instead of `79` | ✅ | 1.0 (numbers compare numerically) |
| **number as a string (`"79"`)** | ❌ | **0.0 for the whole record** |
| **one extra key** | ❌ | **0.0 for the whole record** |
| **one missing key (top-level or nested)** | ❌ | **0.0 for the whole record** |

**Lesson:** a structurally perfect answer with a few wrong values beats a "smart" answer with one schema slip.
Always output every key, the right types, no extra keys, `null` when unsure.

## Across modalities (SOB leaderboard formula, `scripts/build_leaderboard.py`)
Source weights: text 13054, image 602, audio 343. If the challenge uses the same weights, **text email threads are ~93% of the score**.
This is an assumption to confirm with the organisers on Sunday morning. The challenge page shows per-modality columns too.

## Speed (10%)
Mean end-to-end time per request, capped at 5 s. Shorter outputs (compact JSON, no reasoning text) and smaller models are faster.
