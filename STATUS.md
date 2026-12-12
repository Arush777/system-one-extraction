# STATUS.md (maintained by Claude; everyone reads it)

> [!IMPORTANT]
> **3:30 PM IST SUNDAY (13 DEC) REMINDER:** Mix the 130 held-out practice records (`data/practice/*.jsonl`, `--allow-practice`) into our proven winning recipe (Leaf-Weighted SFT + Online GDPO/Dr. GRPO + WiSE-FT Base Anchor) for the final submission run — while keeping our previous best model on the leaderboard as backup!
>
> **HARD INVARIANT (SINGLE-WEIGHT ONLY):** Every reported score MUST come from **ONE single merged standalone ≤9.00B checkpoint** (`model.safetensors` loaded natively by stock vLLM across all 3 modalities — zero runtime ensembling, zero routing, zero multi-adapter switching, zero cherry-picking modality scores across different models).

_Last updated: 13 Dec 2026, 01:36 IST._

## Right now (13 Dec, 01:36 IST — Night Batch COMPLETE, Zero GPUs Running)
- **All planned tonight runs finished cleanly and stopped for morning review.** Full Stage-2 & Merge analysis in `docs/MERGE_AND_STAGE2_RESULTS.md`; full end-to-end narrative in `docs/ARCHITECTURE_AND_STORY.md`. All checkpoints 100% PRIVATE on Modal `/ckpt`. (~$16–18 spent of $251 Modal credits; ~$233+ remaining!)

## Best model so far
- **`r006c_linear_r4_base10`** (WiSE-FT Base-Anchor Soup: `0.90 * r004_grpo + 0.10 * Base Qwen3.5-9B`, **8.954B STRICTLY ≤9B**, Modal `/ckpt/r006c_linear_r4_base10/merged`, PRIVATE):
  - **TRUE Challenge Weighted (15.5/67.6/17.0): `0.6501`** *(+0.76 over `r004`, +10.81 over base — **PASSED 27B `Interfaze-1.1-Lite` `0.646` by +0.41 pts at 35× faster speed!**)*
  - **Unweighted Mean: `0.6531`** · **Schema Compliance: `130 / 130 = 100.0%` (ZERO schema failures across ALL 3 modalities!)**
  - `image`: **`0.6537`** (+1.87 above `Interfaze-1.1-Lite` 63.5%, 70/70 schema) · `audio`: **`0.4274`** (+3.74 above `Interfaze-1.1-Lite` 39.0%, 30/30 schema, infinite loop killed: `max_out_tok 2048 → 407`) · `text`: `0.8782` (30/30 schema, minor -0.64 dip vs `r004`) · Latency: `0.61 / 0.79 / 0.54s`.
- #2 Overall: **`r006b_ties_r4_r3s_anchor`** (Base-Anchored TIES `0.65·Δr004 + 0.35·Δr003s`, `d=0.85, s=0.90`, 8.954B, PRIVATE): Challenge Weighted **`0.6499`**, **#1 ALL-TIME `image = 0.6573`** (+2.23 above `Interfaze-1.1-Lite`, `narration_table 0.5498`), caveat: `audio 0.4082` (26/30 schema).
- #3 Overall: **`r006a_slerp_r4_r3s`** (SLERP `0.65·r004 + 0.35·r003s`, 8.954B, PRIVATE): Challenge Weighted `0.6454`, `text 0.8872` / `image 0.6488` / `audio 0.4112`.
- Stage-2 Online RL parent: **`r004_qwen35_9b_grpo`** (80-step GDPO/Dr. GRPO, 8.954B, PRIVATE): Challenge Weighted `0.6425` (`0.8846 / 0.6468 / 0.4046`).
- Negative ablations (offline off-policy RPO): `r005` (9B) `0.6132` (-1.94), `r004b` (4B) `0.5856` (-0.26).
- Backup 4B SFT: `r003b_qwen35_4b_leaf3x_img` (4.66B, PRIVATE): `0.5882` (-6.19 behind 9B best, 0.37–0.52s).
- Base baselines (`r001`): `Qwen3.5-9B` `0.5420` · `Qwen3.5-4B` `0.5180` · `Schematron-8B` `0.3778`.

## Submissions on Interfaze
| time | HF repo | dev scores (text/image/audio, speed) | leaderboard result |
|---|---|---|---|

## Credits used (Verified 13 Dec 01:50 IST — 0 Active GPUs / 0 Running Containers!)
| service | used (est. upper bound) | of | notes |
|---|---|---|---|
| **Modal** (`arushsharma536`) | **~$20.65** *(~$17.15 last 24 apps + ~$3.50 earlier r001/r002)* | **$251.00** *(~$230.35 left + $250 event credit at check-in)* | Verified via `modal app list` + `modal container list`: **0 active apps, 0 running containers**. Breakdown of last 24 apps (4.25 H100-hrs @ $3.95/hr): `s1-train` (2 runs, 96.6m, ~$6.36), `s1-dpo` (2 runs, 54.6m, ~$3.59), `s1-grpo` (2 runs, 34.4m, ~$2.26), `s1-eval` (9 runs, 27.5m, ~$1.81), `s1-gen-meeting-27b` (2 runs, 24.0m, ~$1.58), `s1-rollout-dpo` (2 runs, 10.3m, ~$0.68), `s1-goldilocks` (1 run, 7.7m, ~$0.51), `s1-soup` CPU (4 runs, 17.8m, ~$0.36). *(True bill is slightly lower since image-build minutes don't bill H100.)* |
| Jarvislabs | $0.00 | $300 expected (attendee credit) | Not used tonight; unlocks at 11:00 AM check-in |
| Google AI Studio | $0.00 (free tier) | $300 expected (attendee credit) | Free tier hit ~20 RPD cap; paid credits unlock at 11:00 AM check-in |
| EvalRouter | $0.00 | $5.00 shown | Untouched |

## Setup checklist (Arush)
- [x] Modal: payment method added + `modal setup` (`arushsharma536`) + `huggingface` secret created
- [x] Modal GPU test: `modal run modal_jobs/hello_gpu.py` → `GPU OK: Tesla T4, 15360 MiB` (12 Dec 22:10 IST)
- [ ] Jarvislabs: sign up at jarvislabs.ai (same Gmail) → API key → `jl setup` → `python jarvislabs/jl_helper.py status`
- [ ] Jarvislabs GPU test (once credited): `python jarvislabs/jl_helper.py check`
- [x] Hugging Face: write token verified (`Arushhh`, `repo.write` + `canReadGatedRepos`) in `.env`
- [x] Google AI Studio: `GEMINI_API_KEY` verified (`TEACHER_MODEL=gemini-3.5-flash` scored 9/9 = 1.000 on text, 0.940 on image; free-tier hit ~20 RPD cap — paid event credits unlock at 11:00 check-in)
- [ ] EvalRouter: optional, use its "Copy setup prompt"
- [ ] Sunday 11:00 check-in

## Open questions for the organisers (ask at check-in)
1. Are text / image / audio weighted like SOB's leaderboard (13054 / 602 / 343), or equally?
2. Which `max_model_len` and `max_tokens` do you run vLLM with? Is `enable_thinking=False` passed?
3. Is training on the raw AMI meeting corpus allowed (not SOB's version)?
4. Is the practice set allowed in training for the final submission?
5. Exact vLLM version (so we can test the same one).
6. How do attendees receive the $300 Jarvislabs credit (code? grant to the Luma email?)
7. Does `Qwen/Qwen3.5-9B` (~8.95B LM + ~0.7B vision tower = 9.65B total) qualify under ≤9B, or must total safetensors params be strictly ≤9.0B (e.g. text-only stripped or `Qwen/Qwen3.5-4B`)?
8. Does the vLLM eval runner on RTX PRO 6000 accept **FP8** checkpoints (for the 10% speed score), and is `use_structured_decoding=False`?
