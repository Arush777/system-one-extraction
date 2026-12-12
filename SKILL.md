---
name: system-one-extraction
description: Playbook for the System One Extraction Challenge (13 Dec 2026). Use for any task in this folder - planning experiments, building training data, fine-tuning a <=9B model on Modal, scoring with SOB, reading reports, or submitting on Interfaze. Contains the scoring rules, the experiment loop, and step-by-step procedures W1-W9 for the Strategist (Gemini) and the Engineer (Claude).
---

# SKILL: winning the System One Extraction Challenge

Roles and file protocol are in `AGENTS.md`. This file is **how** to do each workload, plus the domain knowledge.

## 1. What wins (the scoring in 6 lines)
- Score = **90% value accuracy + 10% speed** (mean seconds per request, capped at 5 s).
- Value accuracy per record = share of leaf fields **exactly** equal to ground truth, **but 0 for the whole record if the JSON
  fails the schema** (missing key, extra key, `"79"` instead of `79`, not JSON at all). Details: `context/scoring.md`.
- Across sources, SOB weights text ≈ 93%, image ≈ 4%, audio ≈ 2% (assumption: confirm with organisers).
- So the priorities are: **(1) never break the schema, (2) get email-thread computations right, (3) stay fast, (4) then invoices/statements, (5) then calls/meetings.**
- Hidden sets include **unseen layouts and document types**: generalise; don't memorise the practice set.
- Base models: see `context/sob_baselines.md`. `inference-net/Schematron-8B` (≤9B, extraction-tuned) and Qwen3 4B/8B instruct are the first things to measure.

## 2. The experiment loop (hill climbing)
```
Gemini W1-W4 (diagnose + plan with Arush) ──► NEXT.md APPROVED
        ▲                                         │
        │                                Claude W7 (execute)
  REPORT.md + NOTES.md ◄── Claude W8 (score + report) ◄┘
```
One change per experiment so you know what helped. Always compare against the current best on the **same** dev data.

Useful levers, roughly in order of expected value:
1. **Base model choice** (measure 2–3 candidates untrained: cheapest big win).
2. **Schema discipline** in training data (every key, right types, nulls) → pushes schema pass toward 100%.
3. **Synthetic data on the computed fields** that the REPORT shows are wrong (cancellations, revised prices, totals, day counts, relative dates, "final" vs "original" values).
4. **Variety of schemas/key styles/layouts** for generalisation (camelCase, snake_case, `analysis_` prefixes, nested objects, arrays of objects).
5. **Long-context examples** (meetings up to ~15k tokens; train `--max-len 16384`+).
6. Training knobs: epochs (1–3), LR (5e-5–2e-4), LoRA rank (16–64). Change one at a time.
7. **Speed:** compact JSON targets (already done in `build_sft.py`), no reasoning text, smaller model if accuracy allows.
8. Final submission: optionally add the practice set to training (it stops being a fair dev set after that).

## 3. Data rules
- **Banned:** `interfaze-ai/sob` (any split). Don't use it as seeds, few-shot examples or for distillation.
- **Practice set** `data/practice/*.jsonl` = **dev set**. Don't train on it until the final submission.
- **Synthetic data** (`scripts/gen_synthetic.py`): teacher writes new documents in practice-set style, answers twice, keeps only agreeing + schema-valid answers. Check 5 random records by eye before training on a new batch.
- Raw AMI corpus: grey area; ask the organisers first.

## 4. Commands (all from this folder, with `source .venv/bin/activate`)
| Step | Command |
|---|---|
| sanity check scoring | `python scripts/selftest.py` (oracle must print 1.0) |
| get practice data | `python scripts/fetch_data.py` |
| serve a model (Modal) | `MODEL_ID=<hf-id> modal deploy modal_jobs/serve_vllm.py` → URL; stop: `modal app stop s1-serve` |
| predict on dev set | `python scripts/predict.py --run r00N_x --model <hf-id> --base-url <URL>/v1` (add `--limit 3` for a smoke test) |
| score + report | `python scripts/score.py --run r00N_x` → `runs/r00N_x/REPORT.md` |
| teacher reference | `python scripts/predict.py --run ref_teacher --model $TEACHER_MODEL --base-url https://generativelanguage.googleapis.com/v1beta/openai/ --api-key-env GEMINI_API_KEY` |
| synthetic data | `python scripts/gen_synthetic.py --modality text --n 100 --out data/synthetic/text_v1.jsonl` |
| build SFT file | `python scripts/build_sft.py --inputs data/synthetic/*.jsonl --out data/train/sft_v1.jsonl` |
| train + push | `modal run modal_jobs/train_sft.py --train-file data/train/sft_v1.jsonl --base-model <hf-id> --hub-repo <hf-user>/s1-extract-r00N --run-name r00N` (smoke: `--max-steps 5`) |
| one full iteration | `./loop.sh` (see README) |

**Two GPU providers, same recipe** (`scripts/sft_core.py`). Choose per experiment in `NEXT.md` (`Provider: modal|jarvislabs`):
| Step | Modal | Jarvislabs (`jarvislabs/README.md`) |
|---|---|---|
| GPU test | `modal run modal_jobs/hello_gpu.py` | `python jarvislabs/jl_helper.py check` |
| train + push | `modal run modal_jobs/train_sft.py ...` | `jarvislabs/train.sh <run> <train-file> <hf-repo> [--epochs ...]` |
| serve | `MODEL_ID=<id> modal deploy modal_jobs/serve_vllm.py` | `python jarvislabs/jl_helper.py serve <id>` (RTX PRO 6000 = eval GPU), then `export VLLM_API_KEY=$(cat jarvislabs/.serve_key)` |
| stop | `modal app stop s1-serve` | `python jarvislabs/jl_helper.py stop` |
| balance | Modal dashboard | `python jarvislabs/jl_helper.py status` |

Use both at once when it saves time: e.g. train on one while the other serves and scores the previous model.
Measure **speed** on the Jarvislabs RTX PRO 6000; it is the GPU the organisers use.

---

## 5. Procedures

### Gemini: Strategist

**W1: Read the situation** (start of every chat, and whenever Arush says "status")
1. Read `STATUS.md`, the last 15 lines of `LOG.md`, the newest `runs/*/REPORT.md`, `NEXT.md`.
2. Note the current time vs the timeline in §6.
3. Tell Arush in ≤ 8 lines: best score (overall/text/image/audio/speed), what the last run changed and whether it helped, what is running now, time left, credit used.

**W2: Diagnose a finished run**
1. Open `runs/<id>/REPORT.md` and `score.json`; compare with the best run in `STATUS.md`.
2. First check **schema compliance** and "not JSON" counts per modality: any record below 100% is the first thing to fix (each one is a 0).
3. In the wrong-fields table, classify each frequent field: *computation* (sum/count/difference/days), *selection* (final vs cancelled/original), *format* (ISO date, case, units, string vs number), *missing info → should be null*, *long context*.
4. Estimate points lost per class (count × modality weight). Write the top 3 causes with evidence (field names + example expected/got).
5. Check latency: mean and `over_5s`. Anything over 5 s is a speed problem.

**W3: Propose options**
1. For each top cause, propose a fix from §2's levers. Give 2–3 options, each: hypothesis · change · expected gain · cost (GPU type × minutes, $) · wall time · risk.
2. Recommend one, and say what you'd do if it fails.
3. Ask Arush to choose. Don't write `NEXT.md` until he does.

**W4: Write `NEXT.md`**
1. Fill every field of the template in `NEXT.md`: id, hypothesis, exact commands, data to build (modality, layout, N), training args, success criterion (e.g. "text value acc ≥ best + 2 pts and schema pass 100%"), budget cap ($ and minutes), latest finish time.
2. Set `Status: PROPOSED`. Tell Arush to change it to `APPROVED` (or approve in chat and ask Claude to start).

**W5: Clock and budget**
1. Each check: time left to 17:15 (last start) and 17:45 (final submit). If the plan won't finish in time, shrink it (fewer samples, 1 epoch, smaller model).
2. Track Modal spend from `STATUS.md`; warn at 50% and 80%.
3. At 16:30: switch to final mode: no new ideas, retrain best recipe (+ practice data if agreed), submit, keep the previous best submitted as a fallback.

**W6: Log decisions**
Append to `LOG.md`: `time | decision | why | approved by`.

### Claude: Engineer / operator

**W7: Execute `NEXT.md`**
1. Only if `Status: APPROVED`. Change it to `IN PROGRESS (Claude, <time>)`.
2. Data: run `gen_synthetic.py` with the given args; print 3 random records' question + ground truth; check they make sense; then `build_sft.py`.
3. Train: smoke run first (`--max-steps 5`) when the recipe or base model is new; then the full run. Respect the budget cap.
4. Serve the result (`MODEL_ID=<hf-repo> modal deploy ...`), run `predict.py` on all three modalities, then `score.py`.
5. `modal app stop s1-serve` when done.
6. If any step fails twice: stop, set `Status: BLOCKED: <reason>`, write details to `runs/<id>/NOTES.md`, tell Arush.

**W8: Report**
1. Make sure `runs/<id>/REPORT.md` exists (from `score.py`).
2. Write `runs/<id>/NOTES.md`: commands run, base model, data files and sizes, training args, GPU and minutes, approximate cost, HF repo URL, anything odd.
3. Update `STATUS.md`: if this run beat the best on the agreed metric, update the "Best model" section and (after Arush agrees) copy it to `<hf-user>/s1-extract-best`.
4. Append the run's row to `LOG.md` and set `NEXT.md` to `DONE → runs/<id>`.

**W9: Browser and accounts**
1. Read-only tasks any time: leaderboard, EvalRouter results, Modal usage/billing, organiser messages. Save facts to `context/` with the date and source URL.
2. Submitting: ask Arush "Submit `<repo URL>` on Interfaze now?" and wait for an explicit yes. Then submit, screenshot or copy the confirmation, record time + repo in `STATUS.md`.
3. Never enter passwords, card numbers or API keys; never accept terms or change account settings without Arush.

## 6. Timeline for Sunday (IST)
| Time | Goal |
|---|---|
| **Sat evening** | Arush: Modal payment method, `modal setup`, `hf auth login`, `modal secret create huggingface ...`, `GEMINI_API_KEY`. Claude: generate a first synthetic batch with the AI Studio key if available; measure the teacher on the dev set. Gemini: agree the first two experiments with Arush. |
| 11:00 | Check in → credits. Ask organisers the open questions in `STATUS.md`. |
| 11:15–12:00 | r001: measure 2–3 untrained base models on the dev set. Push the best untrained one to `s1-extract-best` and **submit it** (safety entry on the board). |
| 12:00–13:30 | r002: first fine-tune on synthetic data → score → submit if better. |
| 13:30–16:30 | r003…: one change per run, driven by REPORT diagnoses. Submit each improvement. |
| 16:30–17:15 | Final recipe (maybe + practice data). Last training start **17:15**. |
| 17:45 | Final submission done. 18:00 submissions close. |
