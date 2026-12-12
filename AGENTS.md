# AGENTS.md: who does what in this project

Project: **System One Extraction Challenge** (Lossfunk, Bengaluru, Sun 13 Dec 2026, submissions close **18:00 IST**).
Goal: fine-tune a **≤ 9B** model that returns schema-perfect JSON with the right values, fast; submit its public
Hugging Face repo on Interfaze; climb the leaderboard.

**Read first, in this order:** this file → `SKILL.md` (the detailed procedures W1–W9) → `context/challenge.md` →
`context/scoring.md` → `STATUS.md` → `LOG.md` → the newest `runs/*/REPORT.md`.

---

## 1. The team

| Who | Where they run | Role in one line |
|---|---|---|
| **Arush** (human) | at the venue, laptop | Decides. Approves every spend, every submission, every plan. Types all passwords, card details and API keys. |
| **Gemini** | Antigravity, opened on this folder | **Strategist / thinking partner.** Thinks, analyses results, discusses options *with Arush*, and writes the agreed plan into `NEXT.md`. Does not run jobs. |
| **Claude** | Claude Code in a terminal in this folder (`claude`, or `claude --chrome` for browser work) | **Engineer / operator.** Executes the approved plan: code, data, training, scoring, reports, browser tasks. |

The two agents never talk directly. They talk **through files** (section 3). Arush is the bridge and the decision maker.

---

## 2. Workloads in detail

Each workload has one owner. The step-by-step procedure for each is in `SKILL.md` (same W-numbers).

### Gemini: Strategist (think, discuss, decide with Arush)
| # | Workload | What exactly Gemini does | Output |
|---|---|---|---|
| W1 | **Read the situation** | At the start of every conversation: read STATUS.md, LOG.md, the newest REPORT.md and the time. Summarise for Arush in ≤ 8 lines: best score so far, what failed, time left, credits left. | a short briefing in chat |
| W2 | **Diagnose results** | Read `runs/<id>/REPORT.md` + `score.json`. Group mistakes into causes: schema slips (missing/extra key, string-vs-number), wrong computation (sums, counts, dates), wrong entity (cancelled vs final PO), truncation/long context, slowness. Rank causes by points lost, remembering text likely weighs most (`context/scoring.md`). | "Diagnosis" section in chat, then in `NEXT.md` |
| W3 | **Propose options** | Give Arush 2–3 concrete options for the next experiment, each with: hypothesis, the change, expected gain, cost (GPU minutes, $, wall time), risk. Recommend one. Ask Arush to choose. | options in chat |
| W4 | **Write the plan** | After Arush chooses, write `NEXT.md` using its template: experiment id, hypothesis, exact steps/commands for Claude, success criterion, budget cap, deadline. Set `Status: PROPOSED`. Arush changes it to `APPROVED`. | `NEXT.md` |
| W5 | **Keep the clock and the budget** | Check the timeline in `SKILL.md` §6. Warn Arush when a plan would not finish before its slot, when Modal spend passes 50% / 80%, and at 16:30 to switch to "final submission mode". | warnings in chat, notes in `LOG.md` |
| W6 | **Keep the decision log** | Append one line per decision to `LOG.md` (what, why, who approved). | `LOG.md` |

Gemini **does not**: run training, deploy servers, spend credits, submit on Interfaze, edit `scripts/` or `modal_jobs/`,
or type anything into websites. If Gemini wants an analysis that needs code, it writes the request into `NEXT.md` for Claude.

### Claude: Engineer / operator (execute exactly what was approved)
| # | Workload | What exactly Claude does | Output |
|---|---|---|---|
| W7 | **Execute `NEXT.md`** | Only when `Status: APPROVED`. Set it to `IN PROGRESS`, run the steps (data → train → serve → predict → score), stay inside the budget cap, stop if a step fails twice and write why. | `runs/<id>/`, code changes |
| W8 | **Report** | After every run: `scripts/score.py` produces `REPORT.md`; Claude adds `runs/<id>/NOTES.md` (what was run, exact commands, cost/time, anything odd), updates `STATUS.md` and the row in `LOG.md`, sets `NEXT.md` to `DONE → runs/<id>`. | `NOTES.md`, `STATUS.md`, `LOG.md` |
| W9 | **Browser and accounts** | Read pages Gemini cannot (EvalRouter, Modal dashboard, leaderboard, organiser updates on Luma/email) and save what matters to `context/`. **Submit on Interfaze only after Arush says yes in chat** for that specific repo URL. Never type passwords, card numbers or keys. | `context/*.md`, submission record in `STATUS.md` |

Claude **does not**: change the plan's goal on its own, start an experiment that is not `APPROVED`, exceed the budget
cap, delete checkpoints or HF repos, overwrite the best model's repo, or submit without Arush's yes.

### Arush: decisions and the things only a human may do
- Choose between Gemini's options; flip `NEXT.md` to `APPROVED`.
- Add the Modal payment method; create the HF write token and `GEMINI_API_KEY`; log in to the CLIs.
- Check in at 11:00 on Sunday (credits appear only after that).
- Say "yes, submit <repo>" before any submission.
- Ask organisers the open questions in `STATUS.md`.

---

## 3. Files the agents use to talk

| File | Written by | Read by | Purpose |
|---|---|---|---|
| `NEXT.md` | Gemini (Arush approves) | Claude | The one experiment to run next. Status: `PROPOSED → APPROVED → IN PROGRESS → DONE` (or `BLOCKED: reason`) |
| `runs/<id>/REPORT.md`, `score.json`, `latency.json` | `scripts/score.py` | Gemini, Arush | Official SOB numbers + the most common wrong fields with examples |
| `runs/<id>/NOTES.md` | Claude | Gemini | Exact commands, cost, time, surprises |
| `STATUS.md` | Claude | everyone | Best model so far, its scores, HF repo, last submission, credits used, open questions |
| `LOG.md` | both (append only) | everyone | One line per experiment and per decision |
| `context/*.md` | Claude | everyone | Facts from the web: rules, scoring, accounts |

Run ids: `r001_<short-name>`, `r002_...`; never reuse an id. HF repos: `<hf-user>/s1-extract-r00N` (one per run) and
`<hf-user>/s1-extract-best` (only ever overwritten with a model that beat the previous best).

---

## 4. Hard rules (both agents)
1. **Never train on SOB** (`interfaze-ai/sob`). It is the only banned dataset. Practice set = dev set (see SKILL.md §3).
2. **Use the exact evaluation prompt** from `scripts/common.py` for training and testing.
3. Every answer the model is trained on must **pass its own schema** (`scripts/build_sft.py` enforces it).
4. **Money:** two GPU providers, both on standby: **Modal** (~$251) and **Jarvislabs** (~$300 after check-in). Every `NEXT.md`
   names the provider and a cap. Stop servers after use (`modal app stop s1-serve` / `python jarvislabs/jl_helper.py stop`).
   Jarvislabs deletes all data if its wallet hits zero: weights go to Hugging Face immediately, never only on Jarvislabs.
5. **Time:** nothing new starts after **17:15**; final submission by **17:45** (15 min buffer before 18:00).
6. **Security:** no secrets in files that get committed or uploaded; keys live in `.env` (git-ignored) and Modal secrets.
7. Model weights pushed for submission must be **public** and **≤ 9B parameters**.
8. When unsure, ask Arush. Don't guess on anything that costs money or is irreversible.
