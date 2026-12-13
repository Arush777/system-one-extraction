# STATUS.md (maintained by Claude; everyone reads it)

> [!IMPORTANT]
> **3:30 PM IST SUNDAY (13 DEC) REMINDER:** Mix the 130 held-out practice records (`data/practice/*.jsonl`, `--allow-practice`) into our proven winning recipe (Leaf-Weighted SFT + Online GDPO/Dr. GRPO + WiSE-FT Base Anchor) for the final submission run — while keeping our previous best model on the leaderboard as backup!
>
> **HARD INVARIANT (SINGLE-WEIGHT ONLY):** Every reported score MUST come from **ONE single merged standalone ≤9.00B checkpoint** (`model.safetensors` loaded natively by stock vLLM across all 3 modalities — zero runtime ensembling, zero routing, zero multi-adapter switching, zero cherry-picking modality scores across different models).

_Last updated: 13 Dec 2026, 10:46 IST._

## Right now (13 Dec, 10:46 IST — Pre-Check-In Steps 1 & 2 Complete, 0 Active GPUs)
- **Step 1 (`r006d_wise_ties_9b`) & Step 2 (`meetingbank_27b_clean_v1.jsonl` audit: 70/74 clean)** finished cleanly. Ready for Arush's go-ahead on Step 3 (`r007_tlca_grpo_9b`) + 11:00 AM check-in Q&A / paid AI Studio unlock.

## Best model so far
- **`r006d_wise_ties_9b`** (Single `8.954B` weight: `0.90·r006b_ties + 0.10·Base`, Modal `/ckpt/r006d_wise_ties_9b/merged`, PRIVATE):
  - **TRUE Challenge Weighted (15.5/67.6/17.0): `0.6530`** *(+0.29 over `r006c`, **+0.70 pts ABOVE 27B `Interfaze-1.1-Lite` `0.646`** at 35× faster speed!)*
  - `image`: **`0.6646`** (**+2.96 pts ABOVE `Interfaze-1.1-Lite` 63.5%**, 70/70 schema, `strict_json_em 8.46%`, new bests on `narration_table 0.5531`, `debit_credit_cols 0.5653`, `classic_gst 0.8325`!) · `text`: `0.8744` (30/30 schema) · `audio`: `0.4045` (**caveat:** `meeting/ami` dropped to `10/15` schema, `0.1169` — TIES pruning clipped long-context stop weights; `order_call` recovered `+1.78%` to `0.5885`).
- **Safest `130/130` Schema Champion (`#2` by only 0.29 pts):** **`r006c_linear_r4_base10`** (`0.90·r004 + 0.10·Base`, **8.954B**, PRIVATE): **Challenge Weighted `0.6501`**, **Unweighted Mean `0.6531`**, **`130/130 = 100.0%` schema** (`image 0.6537`, `audio 0.4274` 30/30 schema / 0 infinite loops, `text 0.8782`, `0.54–0.79s`).
- #3: **`r006b_ties_r4_r3s_anchor`** (`0.6499`, `image 0.6573`) · #4: **`r006a_slerp_r4_r3s`** (`0.6454`) · Stage-2 RL: **`r004_qwen35_9b_grpo`** (`0.6425`).
- Negative ablations (offline off-policy RPO): `r005` (9B) `0.6132` (-1.94), `r004b` (4B) `0.5856` (-0.26).
- Backup 4B SFT: `r003b_qwen35_4b_leaf3x_img` (4.66B, PRIVATE): `0.5882` (-6.19 behind 9B best, 0.37–0.52s).
- Base baselines (`r001`): `Qwen3.5-9B` `0.5420` · `Qwen3.5-4B` `0.5180` · `Schematron-8B` `0.3778`.

## Submissions on Interfaze (**STRICT MAX 4 SUBMISSIONS TOTAL** — 0/4 used, waiting for submission link)
Planned 4-slot budget:
- **Slot 1 (~12:30 IST):** Post-`r007`/`r007b` + WiSE-FT champion (safety score + proves `vLLM 0.34` + `8.954B` pipeline works end-to-end).
- **Slot 2 (~15:00 IST):** Midday `r008` with `gemini-4-neon` unseen layouts + `MeetingBank-27B` + winning RL + WiSE-FT (only if it strictly beats Slot 1 on 130-dev AND EvalRouter `sob-text@6`).
- **Slot 3 (~16:45 IST):** Final `r009` with 130 practice records mixed in (`--allow-practice`) + winning RL + WiSE-FT.
- **Slot 4 (~17:30 IST):** Reserve slot (FP8 speed upgrade if confirmed/lossless, or final WiSE-FT/TIES polish from live leaderboard feedback).

| # | time | HF repo | dev scores (text/image/audio, speed) | leaderboard result |
|---|---|---|---|---|

## Credits used (Verified 13 Dec 01:50 IST — 0 Active GPUs / 0 Running Containers!)
| service | used (est. upper bound) | of | notes |
|---|---|---|---|
| **Modal** (`arushsharma536`) | **~$20.65** *(~$17.15 last 24 apps + ~$3.50 earlier r001/r002)* | **$251.00** *(~$230.35 left + $250 event credit at check-in)* | Verified via `modal app list` + `modal container list`: **0 active apps, 0 running containers**. Breakdown of last 24 apps (4.25 H100-hrs @ $3.95/hr): `s1-train` (2 runs, 96.6m, ~$6.36), `s1-dpo` (2 runs, 54.6m, ~$3.59), `s1-grpo` (2 runs, 34.4m, ~$2.26), `s1-eval` (9 runs, 27.5m, ~$1.81), `s1-gen-meeting-27b` (2 runs, 24.0m, ~$1.58), `s1-rollout-dpo` (2 runs, 10.3m, ~$0.68), `s1-goldilocks` (1 run, 7.7m, ~$0.51), `s1-soup` CPU (4 runs, 17.8m, ~$0.36). *(True bill is slightly lower since image-build minutes don't bill H100.)* |
| Jarvislabs | $0.00 | $300 expected (attendee credit) | Not used tonight; unlocks at 11:00 AM check-in |
| Google AI Studio | $0.00 | $300 event credit (Tier 3 key in `.env` since 13 Dec) | Event key verified 13 Dec: gemini-3.5-flash / 3.8-flash / 4-neon all OK. No spend cap available — watch request counts |
| EvalRouter | $0.30 | **$104.70** (redeemed $100 coupon 13 Dec 11:46 IST!) | Can now run `--sample 500` on `sob-text@6` (~$0.50/run) for statistically solid blind OOD validation across all 3 modalities before spending any of our 4 Interfaze submission slots! |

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
5. **ANSWERED (13 Dec 11:25 IST):** Exact vLLM version is **`vLLM 0.34`**, and **speculative decoding is enabled from Interfaze's side** (verify our merged `Qwen3_5ForCausalLM` checkpoint loads cleanly on `vllm==0.34.*` AND check whether Qwen3.5-9B has MTP heads we accidentally stripped or if they use n-gram/suffix speculative decoding!).
6. How do attendees receive the $300 Jarvislabs credit (code? grant to the Luma email?)
7. Does `Qwen/Qwen3.5-9B` (~8.95B LM + ~0.7B vision tower = 9.65B total) qualify under ≤9B, or must total safetensors params be strictly ≤9.0B (e.g. text-only stripped or `Qwen/Qwen3.5-4B`)?
8. **ANSWERED (13 Dec 12:31 IST):** **ONLY `bf16` and `fp16` uploads allowed — `FP8` FAILS SUBMISSION!** All our checkpoints are pure `bfloat16` (`8.9538B`).
