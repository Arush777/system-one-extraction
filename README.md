# System-1 Structured JSON Extraction (`≤ 9B`)

[![Final Live Score](https://img.shields.io/badge/Interfaze_Private_LB-75.13%25_(10.2s)-059669?style=for-the-badge)](https://huggingface.co/Arushhh/s1-extract-v4-fast-w8a8)
[![Best Model](https://img.shields.io/badge/HF_Weights-Arushhh%2Fs1--extract--v4--fast--w8a8-F59E0B?style=for-the-badge&logo=huggingface)](https://huggingface.co/Arushhh/s1-extract-v4-fast-w8a8)
[![Backbone](https://img.shields.io/badge/Backbone-Qwen3.5--9B_(8.95B)-2563EB?style=for-the-badge)](https://huggingface.co/Qwen/Qwen3.5-9B)
[![Precision](https://img.shields.io/badge/FP8-200--Layer_CUTLASS_W8A8_(10.25_GiB)-7C3AED?style=for-the-badge)](modal_jobs/slot4_fast_push.py)

> **Challenge:** [System One Extraction Challenge](https://interfaze.ai/challenges/system-1-extraction-challenge-blr-2026) (Lossfunk & Interfaze, Bengaluru — Dec 13, 2026)  
> **Author:** **Arush Sharma** ([`@Arush777`](https://github.com/Arush777) · HF [`@Arushhh`](https://huggingface.co/Arushhh))  
> **Best Official Live Score:** **`75.13%`** (**`68.9%` Value Accuracy** — `87.4%` Text · **`72.6%` Image** · `37.4%` Audio — at **`10.2 s`** E2E speed on an **NVIDIA RTX PRO 6000 Blackwell** running stock `vLLM 0.34.0`).

![System-1 Extraction Pipeline](assets/fig1_system_architecture.png)

---

## 1. Problem Statement & Datasets

**Task:** Post-train a **single standalone `≤ 9B` checkpoint** that maps long documents (up to 256K tokens: email order threads, OCR GST invoices/bank ledgers/payslips, and ASR phone calls & meeting transcripts) plus a dynamic **JSON Schema (Draft-7)** directly into valid JSON in **one non-thinking forward pass** (`temperature=0`, `enable_thinking=False`, `use_structured_decoding=False` — no `<think>` scratchpad and no grammar-constrained decoding). Many fields require **in-weights arithmetic** (reconciling cancelled POs, summing `qty * rate` + tax splits, relative date deltas, and speaker reversals).

**Scoring Formula** (private benchmark ~540 docs weighted **`15.42% Text · 67.62% Image · 17.15% Audio`**; any Draft-7 schema violation scores **`0.0`** for the entire document):

$$
\text{Overall}_7 = \frac{1}{7}\left(\text{leaf\_em} + \text{token\_f1} + \text{schema\_pass} + \text{path\_recall} + \text{path\_f1} + \text{type\_prec} + \text{strict\_em}_{\text{text+image}}\right)
$$

$$
\text{Score} = 0.9 \times \text{Overall}_7 + 10 \times \max\left(0,\; 1 - \frac{T_{\text{avg\_E2E}}}{30}\right)
$$

**Datasets Engineered (`interfaze-ai/sob` strictly banned & untouched):**
- **Programmatic Exact-Math (`2,270` rows):** Python accounting/payroll engines generating exact GT *before* rendering noisy OCR GST invoices, columnless bank ledgers, and multi-country payslips ([`gen_programmatic.py`](scripts/gen_programmatic.py), [`gen_payslips_prog.py`](scripts/gen_payslips_prog.py)).
- **Two-Teacher Consensus Distillation (`1,114` rows):** `1,044` unseen 10-domain records where independent `gemini-4-neon` / `gemini-3.8-flash` extractions agreed & passed Draft-7 validation ([`gen_unseen_gemini.py`](scripts/gen_unseen_gemini.py)), plus `70` audited long-context `MeetingBank` transcripts from `Qwen3.5-27B-FP8`.
- **Audited Public & Practice Sets (`1,134` rows):** Schema-verified subsets of `LiquidAI` finance (`450`), `Paraloq` (`188`), non-eval `olmOCR` (`186`), `AMI` (`190`), and the `130` official practice set (held out `100%` during `r001–r007f` ablations; scored final runs on leak-free `dev_hard_261_noprac`).

---

## 2. Methodology From First Principles

![Per-Field Token-Level Credit Assignment (TLCA-GRPO)](assets/fig2_tlca_credit_assignment.png)

1. **Backbone & Stage-1 LoRA SFT ([`sft_core.py`](scripts/sft_core.py)):** Stripping the unused vision encoder from `Qwen/Qwen3.5-9B` yields an `8.9538B` causal LM (`24` Gated-DeltaNet + `8` FlashAttention-3 layers). We matched `enable_thinking=False` chat-template seams byte-for-byte, implemented **masked 512-token chunked cross-entropy** (saving ~16 GiB logit VRAM on 16K sequences), and found that **100% unimodal `"schema"` key ordering** with uniform CE (`leaf_weight=1.0`) cut training loss by `22%` (`0.095 → 0.074`) by avoiding greedy key-order collisions.
2. **Stage-2 Critic-Free RLVR — `TLCA-GRPO` vs Offline `RPO` ([`grpo_core.py`](scripts/grpo_core.py)):**  
   Offline Near-Miss `DPO/RPO` regressed `-1.94` pts (`r005`) because `0/822` rollouts achieved `1.0` EM on 30-field OCR tables—pairing off-policy GT against `95%`-accurate on-policy rollouts collapsed on-policy likelihoods. Conversely, our **Per-Field Token-Level Credit Assignment (`TLCA-GRPO`)** parses each rollout's JSON AST to route Dr. GRPO advantages strictly to each scalar leaf's BPE span while isolating JSON syntax tokens:

$$
A_{i,t} = \begin{cases} \left(r_{i,f} - \frac{1}{G}\sum_{j=1}^{G} r_{j,f}\right) + 0.30\left(s_i^{\text{strict}} - \bar{s}^{\text{strict}}\right), & t \in \text{span}(f) \\ 0.35\left(r_i^{\text{schema}} - \bar{r}^{\text{schema}}\right), & t \in \mathcal{T}_{\text{syntax}} \end{cases}
$$

3. **Exact-`FP32` RL–SFT Merging & Blackwell `200`-Layer `W8A8` ([`slot4_fast_push.py`](modal_jobs/slot4_fast_push.py)):**  
   In-place `bfloat16` merging (`mul_().add_()`) double-rounded small LoRA deltas (`-1.94%` `Ov_7` drop), and weight-only `W8A16` crashed `vLLM 0.34.0` on Blackwell (`sm_120`) inside its `/root/.humming` `NVRTCCompiler` JIT. Streaming an **exact IEEE-754 `float32` RL-dominant merge (`0.62 * W_RL + 0.38 * W_SFT`)** directly into **all `200/200` `CutlassFP8ScaledMMLinearKernel` `W8A8` layers (`10.25 GiB`)** compressed output length by ~20%, cut latency from `13.2 s → 10.2 s`, and reached **`75.13%`**.

> Full derivations & per-layout matrices: **[`docs/FIRST_PRINCIPLES_DEEP_DIVE.md`](docs/FIRST_PRINCIPLES_DEEP_DIVE.md)** and **[`docs/MERGE_AND_STAGE2_RESULTS.md`](docs/MERGE_AND_STAGE2_RESULTS.md)**.

---

## 3. Results & Systems Analysis

![Empirical Leaderboard Trajectory & Post-Training Ablations](assets/fig3_empirical_ablations.png)

### Official Live Private Leaderboard Trajectory (RTX PRO 6000 Blackwell, `vLLM 0.34.0`)

| Slot | Public HF Repo | Recipe & Precision (`Single ≤9B Weight`) | ValAcc (`Overall`) | `Text` | `Image` | `Audio` | E2E Speed | **Live Score** |
|---|---|---|---:|---:|---:|---:|---:|---:|
| **Slot #1** | [`Arushhh/s1-extract-v1`](https://huggingface.co/Arushhh/s1-extract-v1) | `r006c`: `GDPO/Dr.GRPO` + `WiSE-FT`, `bf16` (`16.7 GiB`) | `65.6%` | `87.2%` | `68.5%` | `33.8%` | `13.2 s` | **`72.86%`** |
| **Slot #2** | [`Arushhh/s1-extract-v2-r7d-mtp`](https://huggingface.co/Arushhh/s1-extract-v2-r7d-mtp) | `r007d`: `TLCA-GRPO` + `WiSE-FT`, `bf16+MTP` (`17.2 GiB`) | `66.1%` | `87.3%` | `69.2%` | `34.0%` | `12.7 s` | **`73.39%`** |
| **Slot #3** | [`Arushhh/s1-extract-v3-w8a8`](https://huggingface.co/Arushhh/s1-extract-v3-w8a8) | `FP32` `0.65·r011b + 0.35·r007d`, `168-L W8A8` (`11.8 GiB`) | `68.5%` | `87.2%` | `72.0%` | **`37.6%`** | `11.2 s` | **`74.26%`** |
| **Slot #4** | [**`Arushhh/s1-extract-v4-fast-w8a8`**](https://huggingface.co/Arushhh/s1-extract-v4-fast-w8a8) | **`FP32` `0.62·r007d + 0.38·r011b`, `200-L W8A8` (`10.3 GiB`)** | **`68.9%`** | **`87.4%`** | **`72.6%`** | `37.4%` | **`10.2 s`** | **`75.13%`** |

### Controlled `130-Dev` (`0%` Overlap) Method Ablation Summary

| Run | Method | `Text` | `Image` | `Audio` | **Challenge Wtd** | Schema (`130`) | Key Takeaway |
|---|---|---:|---:|---:|---:|---:|---|
| `r001` | Base `Qwen/Qwen3.5-9B` | `72.63%` | `53.35%` | `40.40%` | `54.20%` | `93.8%` | Beats `Qwen3.5-4B` (`51.8%`) & `Schematron-8B` (`37.8%`) |
| `r002` | Stage-1 Uniform LoRA SFT | `87.05%` | `60.48%` | `41.60%` | `61.39%` | `98.5%` | `+7.19` pts from exact-math & seam parity |
| `r003s` | Stage-1 Linear Soup (`r002 + r003`) | `87.95%` | `62.92%` | `42.05%` | `63.26%` | `96.2%` | Combines uniform syntax + leaf-3x value recall |
| `r005` | Offline Near-Miss `DPO/RPO` | `86.67%` | `60.94%` | `39.71%` | `61.32%` | `97.7%` | **Negative ablation (`-1.94` pts):** off-policy GT collapse |
| `r004` | Stage-2 Online `GDPO / Dr. GRPO` | `88.46%` | `64.68%` | `40.46%` | `64.25%` | `96.9%` | **`+0.99` pts**, `70/70` (`100%`) image schema |
| `r006c` | `WiSE-FT` (`0.90·r004 + 0.10·Base`) | `87.82%` | `65.37%` | **`42.74%`** | `65.01%` | **`100.0%`** | **Only `130/130` schema model**; kills long-context loops |
| **`r006d`** | **`WiSE-TIES` (`0.90·r006b + 0.10·Base`)** | `87.44%` | **`66.46%`** | `40.45%` | **`65.30%`** | `96.2%` | **Beats 27B `Interfaze-1.1-Lite` (`64.60%`) at `35x` speed** |

![FP8 Kernel Frontier & Exact-FP32 RL-SFT Synergy](assets/fig4_fp8_and_bf16_precision.png)

![Blackwell Latency Waterfall & Gated-DeltaNet Roofline](assets/fig5_blackwell_latency_and_gdn_floor.png)

---

## 4. Public Hugging Face Model Zoo (All 10 Checkpoints)

| Public Hugging Face Repo | Size | Format | Role & Notes |
|---|---:|---|---|
| [**`Arushhh/s1-extract-v4-fast-w8a8`**](https://huggingface.co/Arushhh/s1-extract-v4-fast-w8a8) | `10.25 GiB` | `200-L W8A8 CutlassFP8` | **Final Best (`75.13%` Live LB, `10.2 s`, `68.9%` ValAcc)** |
| [**`Arushhh/s1-extract-v3-w8a8`**](https://huggingface.co/Arushhh/s1-extract-v3-w8a8) | `11.75 GiB` | `168-L DownBf16 W8A8` | **Slot #3 (`74.26%` Live LB, `11.2 s`, `68.5%` ValAcc)** |
| [**`Arushhh/s1-extract-v2-r7d-mtp`**](https://huggingface.co/Arushhh/s1-extract-v2-r7d-mtp) | `17.15 GiB` | `bf16 + mtp.*` | **Slot #2 (`73.39%` Live LB, `12.7 s`, `TLCA-GRPO`)** |
| [**`Arushhh/s1-extract-v1`**](https://huggingface.co/Arushhh/s1-extract-v1) | `16.68 GiB` | `bf16` | **Slot #1 (`72.86%` Live LB, `13.2 s`, `130/130` dev schema)** |
| [`Arushhh/s1-extract-v4-allday-w8a8`](https://huggingface.co/Arushhh/s1-extract-v4-allday-w8a8) | `11.75 GiB` | `168-L DownBf16 W8A8` | 4-way `FP32` soup (`r011b + r011a + r009a + r007d`) |
| [`Arushhh/s1-extract-v4-r7d-w8a8`](https://huggingface.co/Arushhh/s1-extract-v4-r7d-w8a8) | `11.75 GiB` | `168-L DownBf16 W8A8` | Pure RL `r007d` in `W8A8` (`97.11%` schema on `dev_hard_296`) |
| [`Arushhh/s1-extract-v3-qwen-fp8`](https://huggingface.co/Arushhh/s1-extract-v3-qwen-fp8) | `10.24 GiB` | `[128,128]` Block-`FP8` | Official Qwen `quant_method: "fp8"` variant for `DeepGEMM` |
| [`Arushhh/s1-extract-v3-bf16`](https://huggingface.co/Arushhh/s1-extract-v3-bf16) | `16.68 GiB` | `bf16` | Unquantized `bf16` baseline of `s1-extract-v3-w8a8` |
| [`Arushhh/s1-extract-v3-r11b`](https://huggingface.co/Arushhh/s1-extract-v3-r11b) | `10.25 GiB` | `W8A16 MarlinFP8` | `70.3%` Image on H100 `sm_90a`; reproduces `sm_120` `humming` bug |
| [`Arushhh/s1-extract-v2-r7d-marlin-fp8`](https://huggingface.co/Arushhh/s1-extract-v2-r7d-marlin-fp8) | `10.25 GiB` | `W8A16 MarlinFP8` | `97.9%` schema on H100 `sm_90a` (`vLLM 0.35.0`) |

---

## 5. What I Learned (Honest Post-Mortem)

1. **Hybrid SSM/Linear-Attention Backbones Have a Non-GEMM Latency Floor:** `Qwen3.5`'s 24 Gated-DeltaNet layers gave strong 256K context fidelity, but their sequential `conv1d` + delta-rule state scan imposed a `~3.8 s` floor unaccelerated by `FP8` GEMMs (`8.6 s` even on `Qwen3.5-4B` vs `5.9 s` on pure FlashAttention `4B`).
2. **Verify Exact Serving Engine + GPU Arch Early:** Stock `vLLM` ignored `mtp.*` without explicit `speculative_config`, and `W8A16` worked on H100 (`sm_90a` Marlin) but failed on Blackwell (`sm_120` `vLLM 0.34.0` `humming` NVRTC), whereas `200`-layer `W8A8` `CutlassFP8` ran natively.
3. **RLVR's Hidden Speed Win Is Token Compression:** Online `TLCA-GRPO` suppressed verbose optional-null subtrees and `2048`-token batch stragglers, shaving `1.0 s` while *improving* `Overall_7` (`+0.59%`).
4. **Online Span-Level RL >> Offline Near-Miss DPO:** When exact match has near-zero rollout support, off-policy GT DPO penalizes near-correct on-policy extractions (`-1.94` pts); AST span-routed `TLCA-GRPO` isolates negative credit strictly to wrong fields.
5. **Unimodal Key Order & `FP32` Weight Merging Matter:** Teaching one canonical JSON key order cut SFT loss `22%`, and accumulating merges in `float32` before single-pass `FP8` scaling prevented double-`bf16` rounding loss across `1.61B` `mlp.down_proj` parameters.

---

## 6. Quickstart

```bash
python3 -m venv .venv && source .venv/bin/activate && pip install -r requirements.txt
python scripts/selftest.py                                              # Official SOB Draft-7 scorer check
python3 scripts/generate_readme_figures.py                              # Regenerate 300-DPI plots in assets/
modal run modal_jobs/train_sft.py --train-file data/train/sft_r011b_gold.jsonl --base-model Qwen/Qwen3.5-9B
modal run modal_jobs/train_grpo.py --train-file data/train/rl_v1.jsonl --base-model /ckpt/r003s_soup_9b/merged
modal run modal_jobs/slot4_fast_push.py --hub-repo Arushhh/s1-extract-v4-fast-w8a8
```

**Author:** **Arush Sharma** — B.Tech ECE, IIT (ISM) Dhanbad ([`@Arush777`](https://github.com/Arush777) · [`@Arushhh`](https://huggingface.co/Arushhh))
