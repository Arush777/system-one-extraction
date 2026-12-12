# Published SOB scores (public SOB set, from github.com/JigsawStack/sob, Dec 2026)

These are on the PUBLIC SOB data (text = HotpotQA Wikipedia QA), not the challenge's email/invoice/call data,
so use them only to compare base models. Format: value accuracy / schema pass rate (weighted).

Models that fit the challenge's 9B limit are marked **≤9B**. Everything else is a reference or a possible *teacher*.

| model | text | image | audio |
|---|---|---|---|
| gemini-3.1-pro-preview | 0.845 / 0.98 | 0.623 / 0.85 | 0.204 / 0.80 |
| z-ai_glm-5.1 | 0.834 / 0.98 | 0.547 / 0.85 | 0.203 / 0.88 |
| gemini-2.5-pro | 0.830 / 0.97 | 0.583 / 0.85 | 0.220 / 0.84 |
| interfaze-beta | 0.830 / 0.97 | 0.589 / 0.87 | 0.230 / 0.88 |
| zai-org-GLM-4.7 | 0.830 / 0.97 | 0.575 / 0.85 | 0.219 / 0.90 |
| Qwen3.5-35B-A3B | 0.828 / 0.97 | 0.550 / 0.85 | 0.215 / 0.97 |
| gemini-3.5-flash | 0.827 / 0.97 | 0.605 / 0.85 | 0.191 / 0.81 |
| openai-gpt-5-4 | 0.825 / 1.00 | 0.546 / 0.92 | 0.180 / 0.87 |
| gpt-5.5 | 0.824 / 0.99 | 0.511 / 0.87 | 0.185 / 0.90 |
| gemini-2.5-flash | 0.822 / 0.98 | 0.559 / 0.79 | 0.237 / 0.86 |
| claude-sonnet-5 | 0.821 / 0.99 | 0.541 / 0.90 | 0.160 / 0.72 |
| deepseek_deepseek-v4-pro | 0.821 / 0.97 | 0.578 / 0.88 | 0.229 / 0.91 |
| moonshotai_kimi-k2.6 | 0.817 / 0.97 | 0.557 / 0.87 | 0.215 / 0.95 |
| claude-opus-4-7 | 0.813 / 1.00 | 0.542 / 0.96 | 0.199 / 0.83 |
| Qwen3-235B-A22B-Instruct-2507 | 0.811 / 0.98 | 0.552 / 0.91 | 0.217 / 0.98 |
| openai-gpt-4.1 | 0.811 / 0.97 | 0.526 / 0.87 | 0.191 / 0.93 |
| claude-sonnet-4-6 | 0.809 / 0.98 | 0.466 / 0.89 | 0.201 / 0.96 |
| x-ai_grok-4.3 | 0.808 / 0.95 | 0.609 / 0.91 | 0.184 / 0.90 |
| claude-opus-4-6 | 0.807 / 0.98 | 0.494 / 0.91 | 0.192 / 0.91 |
| claude-fable-5 | 0.806 / 0.99 | 0.499 / 0.87 | 0.162 / 0.75 |
| gemma-3-27b-it | 0.803 / 0.98 | 0.552 / 0.88 | 0.173 / 0.89 |
| gemini-3-flash | 0.800 / 0.95 | 0.525 / 0.76 | 0.190 / 0.77 |
| gemma-4-31b-it | 0.798 / 0.94 | 0.672 / 1.00 | 0.178 / 0.77 |
| phi-4 | 0.798 / 0.97 | 0.557 / 0.88 | – |
| gpt-5.4-mini | 0.797 / 0.98 | 0.519 / 0.90 | 0.189 / 0.94 |
| datalab-to_lift | 0.796 / 0.97 | 0.552 / 0.84 | 0.181 / 0.92 |
| openai-gpt-5 | 0.795 / 0.99 | 0.526 / 0.93 | 0.188 / 0.91 |
| openai-gpt-5-mini | 0.779 / 0.98 | 0.484 / 0.91 | 0.150 / 0.89 |
| Qwen3-30B-A3B-Instruct-2507 | 0.778 / 0.99 | 0.521 / 0.88 | 0.197 / 0.99 |
| NVIDIA-Nemotron-3-Nano-30B-A3B-BF16 | 0.774 / 0.99 | 0.501 / 0.90 | 0.152 / 0.99 |
| DeepSeek-R1-Distill-Qwen-32B | 0.773 / 0.96 | 0.514 / 0.88 | 0.180 / 0.97 |
| ibm-granite-4.0-h-small | 0.761 / 0.99 | 0.517 / 0.94 | 0.161 / 0.96 |
| inference-net-Schematron-8B **≤9B** | 0.754 / 0.99 | 0.541 / 0.92 | 0.156 / 0.97 |
| Ministral-3-14B-Instruct-2512 | 0.724 / 0.91 | 0.454 / 0.82 | 0.191 / 0.90 |
| gpt-oss | 0.693 / 0.86 | 0.427 / 0.75 | 0.088 / 0.54 |
| Cloudflare_clairic | 0.464 / 0.98 | 0.410 / 0.99 | 0.019 / 0.76 |
| LiquidAI_LFM2-1.2B-Extract-structured-decoding **≤9B** | 0.382 / 0.97 | 0.332 / 0.94 | 0.018 / 0.63 |
| LiquidAI_LFM2-350M-Extract-structured-decoding **≤9B** | 0.255 / 0.95 | 0.241 / 0.89 | 0.010 / 0.39 |
| LiquidAI_LFM2-1.2B-Extract **≤9B** | 0.122 / 0.28 | 0.201 / 0.54 | 0.003 / 0.09 |
| LiquidAI_LFM2-350M-Extract **≤9B** | 0.009 / 0.04 | 0.059 / 0.21 | 0.000 / 0.00 |

## Takeaways for choosing a base model
- `inference-net/Schematron-8B` (≤9B, already extraction-tuned) is ~0.75 text with ~0.99 schema pass: a strong starting point.
- `LiquidAI/LFM2-*-Extract` are tiny and fast but far weaker; only useful if speed mattered much more than 10%.
- Audio (long meetings) is hard for **every** model (best ~0.24), so gains there are cheap relative to the leader but weigh little in SOB's formula.
- Other ≤9B candidates not in this table (check Hugging Face for the newest): Qwen3 4B/8B instruct (Qwen3-4B-Instruct-2507 has a native 256K context), any newer Qwen/Gemma/Granite small models. Measure them on the practice set with `scripts/predict.py` before deciding.

