# STATUS.md (maintained by Claude; everyone reads it)

> [!IMPORTANT]
> **3:30 PM IST SUNDAY (13 DEC) REMINDER:** Mix the 130 held-out practice records (`data/practice/*.jsonl`, `--allow-practice`) into our proven winning recipe (Leaf-Weighted SFT + Micro-Drills + Goldilocks GRPO) for the final submission run — while keeping our previous best model on the leaderboard as backup!

_Last updated: 13 Dec 2026, 00:27 IST._

## Right now (13 Dec, early morning)
- **Modal H100s active (~$8 spent of $251):** `r004_qwen35_9b_grpo` (Goldilocks + 80-step DAPO/Dr. GRPO on 9B) and `r003b_qwen35_4b_leaf3x_img` (`Qwen3.5-4B` Leaf-3x SFT backup) running privately on Modal `/ckpt`. All HF uploads locked `private=True` until Arush approves submission.

## Best model so far
- **`r003s_soup_9b`** (`0.4 * r002 + 0.6 * r003`, `Qwen3_5ForCausalLM`, **8.954B STRICTLY ≤9B!**, Modal `/ckpt/r003s_soup_9b/merged`, PRIVATE):
  - **TRUE Challenge Weighted (15.5/67.6/17.0): `0.6326`** *(+0.83 over `r003` / +1.87 over `r002` / **+9.06 pts over base!** — only 1.34 pts below 27B `Interfaze-1.1-Lite` at 35× faster speed!)*
  - **Unweighted Mean: `0.6431`** · SOB Weighted: `0.8575`
  - `text`: `0.8795` (100% schema, **0.55s**) · `image`: **`0.6292`** (+1.26 over `r003`, schema back to **98.51%**, **0.75s**) · `audio`: **`0.4205`** (+1.02 over `r003`, **0.53s**).
- Runner-up: **`r003_qwen35_9b_leaf3x_img`** (8.954B, Modal `/ckpt/r003_qwen35_9b_leaf3x_img/merged`, PRIVATE): Challenge Weighted `0.6243`, Unweighted `0.6397` (`text` `0.8923` / `image` `0.6166` / `audio` `0.4103`).
- Runner-up: **`r002_qwen35_9b_sft`** (`Arushhh/s1-extract-r002-9b`, **8.954B**, PRIVATE): Challenge Weighted `0.6139`, Unweighted `0.6304`.
- Base baselines (`r001`): `Qwen3.5-9B` `0.5420` chal-weighted · `Qwen3.5-4B` (4.66B) `0.5180` · `Schematron-8B` `0.3778`.

## Submissions on Interfaze
| time | HF repo | dev scores (text/image/audio, speed) | leaderboard result |
|---|---|---|---|

## Credits used
| service | used | of | notes |
|---|---|---|---|
| Modal | $0 | $251 (showing since 12 Dec evening) | payment method not added; banner says it unlocks the $30/mo free tier; check the $251 works with a tiny job |
| Jarvislabs | $0 | $300 expected (attendee credit) | account not set up yet; wallet at zero deletes all data |
| Google AI Studio | – | – | for synthetic data / teacher |
| EvalRouter | – | $5 shown | |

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
