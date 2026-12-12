# NEXT.md: the one experiment to run next

<!-- Written by Gemini after agreeing with Arush (AGENTS.md W4). Executed by Claude (W7) only when APPROVED. -->

Status: PROPOSED (updated by Gemini 12 Dec evening with 2026 Qwen3.5 candidates)

- **Id:** r001_base_models
- **Hypothesis:** Measuring our top 2026 ≤9B base models (`Qwen/Qwen3.5-9B` if confirmed ≤9B, `Qwen/Qwen3.5-4B`, `inference-net/Schematron-8B`, and `Qwen/Qwen3-8B` fallback) on `data/practice/` picks the strongest starting point and gives an immediate safety submission.
- **Steps:**
  1. For each MODEL in [`Qwen/Qwen3.5-9B` (if allowed), `Qwen/Qwen3.5-4B`, `inference-net/Schematron-8B`]:
     `MODEL_ID=$MODEL modal deploy modal_jobs/serve_vllm.py` (or Jarvislabs `RTX-PRO6000` for real eval-GPU speed) → `python scripts/predict.py --run r001_<short> --model $MODEL --base-url <URL>/v1 --workers 16` → `python scripts/score.py --run r001_<short>` → stop server.
  2. Write comparison table (value acc per modality, schema pass, mean/p95 latency) into `runs/r001_summary.md`.
- **Success criterion:** We know the best base model by value accuracy + schema pass + speed.
- **Provider:** Modal (or Jarvislabs `RTX-PRO6000` in `IN1` for real eval latency).
- **Budget cap:** $15, 60 minutes.
- **Latest finish:** 12:00 IST Sunday.
- **After:** Push the winner unchanged to `Arushhh/s1-extract-best` and submit (safety entry), then immediately launch `r002` SFT on `data/train/sft_v1.jsonl` → `r003` Stage-2 GRPO on `data/train/rl_v1.jsonl`.

---
## Template (copy for the next experiment)
```
Status: PROPOSED
- Id: r00N_<name>
- Provider: modal | jarvislabs
- Hypothesis:
- Diagnosis it addresses (from runs/<id>/REPORT.md):
- Steps for Claude (exact commands / args):
- Data to build (modality, layout, N, teacher):
- Training args (base model, epochs, lr, lora_r, max_len):
- Success criterion:
- Budget cap ($, minutes):
- Latest finish (IST):
- If it fails:
```
