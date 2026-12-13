# Compute & Evaluation Stack

| Service | Purpose in Project |
|---|---|
| **Interfaze.ai** | Official System One Extraction Challenge evaluation server (`vLLM 0.34.0` on NVIDIA RTX PRO 6000 Blackwell `sm_120`, 96 GB GDDR7). |
| **Modal** | Distributed H100 (80 GB HBM3) training (`sft_core.py`, `grpo_core.py`), parallel `c=32` `vLLM` evaluation (`eval_internal_v2.py`), exact-`FP32` weight merging, and `CutlassFP8` `W8A8` packaging. |
| **Hugging Face Hub** | Public standalone merged checkpoint hosting (`https://huggingface.co/Arushhh`). |
| **Google AI Studio** | Teacher model distillation (`gemini-4-neon`, `gemini-3.8-flash`) for two-teacher consensus synthetic data generation across unseen OCR/ASR/text schemas. |
| **EvalRouter** | Blind out-of-distribution (`sob-text@6`) schema-compliance and faithfulness validation. |

All credentials and API keys live exclusively in `.env` (git-ignored) and Modal encrypted secrets.
