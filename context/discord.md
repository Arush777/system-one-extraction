# Interfaze Discord: what's there (read 12 Dec 2026, ~23:00 IST)

Source: Interfaze Discord server (Arush joined 12 Dec 17:18). Channels read in full: #announcements, #about (empty),
#intros, #general, #showcase, #ai-research, #welcome. There is **no challenge-specific channel** and, as of reading,
**no organiser has answered any challenge question**.

## Challenge questions attendees asked in #general (all UNANSWERED so far)
| Time (12 Dec) | Who | Question |
|---|---|---|
| 16:03 | Mohi | Does the 9B limit count the vision weights too, or just the language model? Is thinking text stripped before scoring, or must the whole response be clean JSON? |
| 16:10 | Aditya Kulshrestha | Only the provided dataset, or any data? Any model, or must it be open-licensed? Are MoE models with <9B *active* params allowed? |
| 18:58 | hewhocooks | (opinion, not an answer) "I think it isn't strict 9B, e.g. qwen3.5-9B is just over 9B." |
| 22:54 | **Arush** | How do specific vLLM flags / a quantized checkpoint work when submitting (custom inference note in the FAQ)? Is 9B nominal size or strict safetensors count? |

Already known from the challenge page (context/challenge.md): any data except SOB is allowed.

**Why the 9B question matters for us:** r001 found `Qwen/Qwen3.5-9B` is our best base, but its safetensors total is
**9,653,104,368** params (vision tower included). `Qwen/Qwen3.5-4B` is 4.66B (safe). Until an organiser answers,
keep a Qwen3.5-4B run as the safe fallback submission. See STATUS.md open question 7.

**Thinking text:** nobody answered, so assume the whole response must be clean JSON (our setup already sends
`enable_thinking=False` and trains on bare JSON).

## Hints from #announcements (Interfaze's own posts)
1. **`interfaze-ai/lev`** (24 Sep 2026): Interfaze's open "System One" model. A LoRA on **Qwen/Qwen3.5-4B**, trained
   on one H100, Apache-2.0. It is a *classifier* (reads answers from logits), not a JSON extractor, so it is not
   a base model for us. But it shows the organisers' own choice of backbone for small System One models is Qwen3.5-4B.
   Author: Abhinav (GitHub `Abhinavexists`), who appears to be one of the organisers.
2. **`interfaze-ai/interfaze-1-lite`** (Oct 2026, "Interfaze 1.1 Lite"): open-weight, scores **81.5 SOB value
   accuracy**. Its reasoning core (`brain/`) is a **Qwen3.5-27B-class dense model in FP8 (~31 GB)**, so it is
   far over 9B and can't be submitted. It *could* serve as a strong teacher for synthetic data on one
   80–96 GB GPU, but its license is a custom "interfaze-open" one (not read yet) and it needs `custom_code`.
   Only worth it if Gemini as a teacher turns out to be weak.
3. 5 Dec post: "Extraction models are becoming a huge part of what we do at Interfaze and now we want to push it to
   its limits". This is the challenge teaser; nothing technical.
4. Interfaze blog "Introducing the Structured Output Benchmark": SOB runs at **temperature 0, max output 2048 tokens,
   no thinking**; image/audio are already turned into text before scoring; hard schemas dominate (61% text, 88% image,
   98% audio) and count 3× vs medium 2×. Same as context/scoring.md; nothing new.

## Not useful
#intros, #showcase, #ai-research and older #general: networking, spam, a game bot. Nothing about the challenge.

## To do
- Re-check #general on Sunday morning for organiser answers (especially the 9B rule and vLLM flags/quantisation).
- Ask in person at the 11:00 check-in if still unanswered.
