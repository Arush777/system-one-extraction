# System One Extraction Challenge workspace

Fine-tune a ≤9B model to turn long documents into schema-perfect JSON. Event: Sun 13 Dec 2026, Lossfunk Bengaluru; submissions close 18:00 IST.

## Who does what
- **Gemini (Antigravity)** = strategist: thinks it through with you and writes the plan into `NEXT.md` → `GEMINI.md`
- **Claude (Claude Code in terminal)** = engineer: runs the approved plan and writes reports → `CLAUDE.md`
- **You** = decide, approve, handle accounts and submissions
- Full detail: [AGENTS.md](AGENTS.md) (roles + file protocol) and [SKILL.md](SKILL.md) (procedures W1–W9, scoring, timeline)

## Start here
```bash
cd ~/Conscious_Engines/system_one_extraction
source .venv/bin/activate          # already created; or: python3 -m venv .venv && pip install -r requirements.txt
python scripts/selftest.py         # must print 1.0 for the oracle
pip install modal && modal setup   # after adding a payment method on modal.com
```
1. Open this folder in **Antigravity** and say: *"Read GEMINI.md and give me the briefing."*
2. Discuss options with Gemini; when you agree, Gemini writes `NEXT.md`; change its first line to `Status: APPROVED`.
3. In a terminal here run `./loop.sh execute` (one experiment) or `./loop.sh watch` (keeps going until 17:15).
4. Read `runs/<id>/REPORT.md` with Gemini, repeat.
5. When a run beats the best: tell Claude "submit it": it will ask you to confirm the repo URL first.

## Running the Gemini + Claude loop (two apps, one folder)
The agents can't message each other; **this folder is the shared memory**. Everything a new Claude or Gemini needs is in
AGENTS.md, SKILL.md, context/ (incl. context/handoff.md), STATUS.md, LOG.md and runs/.

1. **Gemini:** open this folder in the Antigravity app → *"Read GEMINI.md and give me the briefing."*
2. **Claude:** open a terminal *in this folder* (Antigravity's built-in terminal panel is fine) and run `claude`.
   It loads CLAUDE.md automatically → AGENTS.md, SKILL.md, context/handoff.md. Say *"status"*.
3. Discuss with Gemini → Gemini writes NEXT.md → you set `Status: APPROVED`.
4. Tell the terminal Claude *"execute NEXT.md"*, or leave `./loop.sh watch` running in a second terminal: it starts Claude
   automatically each time NEXT.md becomes APPROVED.
5. When Claude finishes, tell Gemini *"read the new report"* → repeat.

## Layout
```
AGENTS.md  SKILL.md  GEMINI.md  CLAUDE.md   rules, roles, procedures
NEXT.md  STATUS.md  LOG.md                  how the agents hand work to each other
context/        challenge rules, scoring rules (tested), accounts, published SOB baselines
data/practice/  dev set (30 text, 70 image, 30 audio) — do not train on it until the final run
scripts/        fetch_data, predict, score, selftest, gen_synthetic, build_sft
modal_jobs/     Modal: hello_gpu, serve_vllm, train_sft
jarvislabs/     Jarvislabs: jl_helper (status/check/serve/stop), train.sh — same recipe (scripts/sft_core.py)
third_party/sob official SOB scorer (evaluate.py) — the same code the organisers use
runs/<id>/      responses, official eval, score.json, REPORT.md, NOTES.md
loop.sh         status | brief | execute | watch
```

## Not tested yet
The Modal jobs, the Jarvislabs scripts and `gen_synthetic.py` need Modal credits and a Gemini key, so they have not
been run. Run the smoke tests in SKILL.md §5 W7 before any long job.
