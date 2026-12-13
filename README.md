# System-1 Structured JSON Extraction: Post-Training, Token-Level RLVR & Blackwell `W8A8` Inference (`≤ 9B`)

[![Final Live Score](https://img.shields.io/badge/Interfaze_Private_LB-75.13%25_(10.2s)-059669?style=for-the-badge)](https://huggingface.co/Arushhh/s1-extract-v4-fast-w8a8)
[![Best Model](https://img.shields.io/badge/HF_Weights-Arushhh%2Fs1--extract--v4--fast--w8a8-F59E0B?style=for-the-badge&logo=huggingface)](https://huggingface.co/Arushhh/s1-extract-v4-fast-w8a8)
[![Backbone](https://img.shields.io/badge/Backbone-Qwen3.5--9B_(8.95B_CausalLM)-2563EB?style=for-the-badge)](https://huggingface.co/Qwen/Qwen3.5-9B)
[![Precision](https://img.shields.io/badge/Quantization-200--Layer_CUTLASS_W8A8_FP8_(10.25_GiB)-7C3AED?style=for-the-badge)](modal_jobs/slot4_fast_push.py)

> **Event:** [System One Extraction Challenge](https://interfaze.ai/challenges/system-1-extraction-challenge-blr-2026) (Lossfunk & Interfaze, Bengaluru — Dec 13, 2026)  
> **Author:** **Arush Sharma** ([`@Arush777`](https://github.com/Arush777) · Hugging Face [`@Arushhh`](https://huggingface.co/Arushhh))  
> **Final Official Private Leaderboard Score:** **`75.13%`** (**`68.9%` Value Accuracy** — `87.4%` Text · **`72.6%` Image** · `37.4%` Audio — at **`10.2 s`** average end-to-end latency on a single **NVIDIA RTX PRO 6000 Blackwell** running stock `vLLM 0.34.0`, zero chain-of-thought, zero constrained decoding).

![System-1 Structured JSON Extraction Architecture](assets/fig1_system_architecture.png)

---

## Overview

This repository contains the complete data synthesis engine, post-training recipes (**LoRA SFT**, **Per-Field Token-Level Credit Assignment `TLCA-GRPO`**, and negative ablations on **Offline Near-Miss `DPO/RPO`**), **exact IEEE-754 `FP32` weight-space merging** (`WiSE-FT`, `SLERP`, `DARE-TIES`), and **Blackwell `sm_120` `W8A8` `CutlassFP8` quantization** built for the **System One Extraction Challenge**.

The project did not take 1st place (`75.13%` vs `#1` `77.04%`), largely due to an irreducible sequential recurrence latency floor in `Qwen3.5`'s 24 Gated-DeltaNet layers (`10.2 s` vs `5.9–8.3 s` on pure FlashAttention backbones) and late data scaling. However, across **15+ controlled training, RL, merging, and quantization experiments** on Modal H100s and live Blackwell evaluation, it surfaced several sharp, reproducible findings on **System-1 structured generation, RL credit assignment, floating-point weight interpolation, and GPU kernel portability** documented below from first principles.

---

## Table of Contents

1. [Problem Statement & Exact Scoring Formulation](#1-problem-statement--exact-scoring-formulation)
2. [Datasets Used & Zero-Leakage 3-Pillar Data Engine](#2-datasets-used--zero-leakage-3-pillar-data-engine)
3. [First-Principles Methodology](#3-first-principles-methodology)
   - [3.1 Backbone Selection (`Qwen3.5-9B` Hybrid Gated-DeltaNet + FlashAttention-3)](#31-backbone-selection-qwen35-9b-hybrid-gated-deltanet--flashattention-3)
   - [3.2 Stage-1 LoRA SFT, Seam Parity & Bimodal Key-Order Entropy](#32-stage-1-lora-sft-seam-parity--bimodal-key-order-entropy)
   - [3.3 Stage-2 Critic-Free RLVR: Why Offline RPO Collapsed (`-1.94` pts) & Why Per-Field `TLCA-GRPO` Worked](#33-stage-2-critic-free-rlvr-why-offline-rpo-collapsed--194-pts--why-per-field-tlca-grpo-worked)
   - [3.4 Weight-Space Merging (`WiSE-FT`, `SLERP`, `TIES`) & Exact-`FP32` RL–SFT Synergy](#34-weight-space-merging-wise-ft-slerp-ties--exact-fp32-rlsft-synergy)
   - [3.5 Blackwell `sm_120` `W8A8 CutlassFP8` Packaging & The `vLLM 0.34.0` `/root/.humming` Crash](#35-blackwell-sm_120-w8a8-cutlassfp8-packaging--the-vllm-0340-roothumming-crash)
4. [Complete Empirical Results & Ablation Tables](#4-complete-empirical-results--ablation-tables)
5. [Public Hugging Face Model Zoo (All 10 Checkpoints)](#5-public-hugging-face-model-zoo-all-10-checkpoints)
6. [What I Learned: First-Principles Post-Mortem](#6-what-i-learned-first-principles-post-mortem)
7. [Repository Layout & Reproducibility](#7-repository-layout--reproducibility)

---

## 1. Problem Statement & Exact Scoring Formulation

### 1.1 Why "System-1" Extraction Is Non-Trivial
Given a long, noisy document $x$ (up to **256K context tokens**, spanning multi-party email threads, OCR-extracted financial tables/invoices/payslips, and multi-speaker ASR phone calls or meeting transcripts) paired with a dynamic **JSON Schema (Draft-7)** $\mathcal{S}$, the model must emit a valid JSON object $\hat{y}$ satisfying $\mathcal{S}$ in **one direct System-1 forward pass**:

- **Zero Chain-of-Thought (`enable_thinking=False`):** Stock `vLLM` pre-fills `<think>\n\n</think>\n\n` and decodes greedily (`temperature=0.0`, `max_tokens=2048`). Moreover, the official SOB parser (`third_party/sob/utils/utils.py`) extracts JSON via a greedy `re.search(r"\{.*\}", text, re.DOTALL)` fallback—meaning any `{` emitted inside free-form scratchpad text corrupts JSON parsing to `0.0` while blowing up latency.
- **Zero Grammar-Constrained Decoding (`use_structured_decoding=False`):** No Outlines/XGrammar finite-state masks are enabled at evaluation time. Every bracket, key name, data type, enum constraint, and `"additionalProperties": false` boundary must be enforced purely by the model's internal weights.
- **In-Weights Computation (Not Span Copying):** Ground-truth leaves frequently require **single-pass mental arithmetic and entity resolution**—e.g., summing `qty × unit_price` across non-cancelled line items, reconciling an amended Purchase Order against an earlier cancelled PO, computing days elapsed relative to a call timestamp, or resolving late speaker reversals at token `35,000` of a meeting transcript.
- **Strict Single-Checkpoint Invariant (`≤ 9B` Parameters):** Submissions are a single public Hugging Face repository loaded directly via `vLLM 0.34.0` (`LLM(model=repo_id, trust_remote_code=True)`) on one **NVIDIA RTX PRO 6000 Blackwell (`96 GB GDDR7`)** across all three modalities—no routers, ensembles, or multi-adapter switching.

### 1.2 Exact Evaluation & Leaderboard Objective
Each prediction $\hat{y}$ on record $i$ (with difficulty weight $w_i \in \{1_{\text{easy}}, 2_{\text{medium}}, 3_{\text{hard}}\}$) first passes a **strict Draft-7 Schema Hardening Gate**:

$$\text{Gate}(\hat{y}, \mathcal{S}) = \mathbb{I}\big[\text{Draft7Validate}(\hat{y}, \mathcal{S}) = \text{True}\big]$$

If $\text{Gate}(\hat{y}, \mathcal{S}) = 0$—even from **one missing required key, one extra unpermitted key, or outputting `"79"` instead of `79`**—all value-accuracy metrics for that record collapse to **`0.0`**.

Across the hidden private test benchmark (~540 records weighted **`15.42% Text · 67.62% Image · 17.15% Audio`**), accuracy is aggregated over **7 official SOB metrics** ([`third_party/sob/evaluate.py`](third_party/sob/evaluate.py)):

$$\text{Overall}_7 = \frac{1}{7}\Big(\text{leaf\_value\_em} + \text{value\_token\_f1} + \text{schema\_compliance} + \text{hier\_path\_recall} + \text{path\_set\_f1} + \text{type\_precision} + \text{strict\_json\_em}_{\text{text+image}}\Big)$$

The final leaderboard score combines **90% composite accuracy** and **10% batched end-to-end task speed** (verified to `0.00%` error across all live leaderboard entries):

$$\text{Score} = 0.9 \times \text{Overall}_7 + 10 \times \max\!\left(0,\; 1 - \frac{T_{\text{avg\_E2E}}}{30}\right)$$

> **Crux Trade-Off:** `+1.00%` $\text{Overall}_7$ yields **`+0.90` leaderboard points**, while `-1.00 s` in average task latency yields **`+0.333` leaderboard points** (`1.0 s` faster $\equiv +0.37\%$ $\text{Overall}_7$). Both accuracy *and* decode efficiency (hardware FLOPs/bandwidth **and** output token compactness) directly move the objective.

---

## 2. Datasets Used & Zero-Leakage 3-Pillar Data Engine

### 2.1 Competition Data Rules & Holdout Protocol
- **Strictly Banned Dataset:** `interfaze-ai/sob` (the public Structured Output Benchmark) was **never** used for training.
- **Official Practice Set ([`interfaze-ai/system-one-extraction`](https://huggingface.co/datasets/interfaze-ai/system-one-extraction)):** `130` records (`30 text` email order threads, `70 image` OCR GST invoices & bank statements across 5 layouts, `30 audio` ASR phone calls & AMI meeting transcripts, `0.7K–58K` chars).
  - For all architectural, RL, and merging ablations (`r001` through `r007f`), all 130 practice records were **strictly held out (`0%` overlap)** as our calibrated `130-dev` benchmark.
  - For afternoon private-distribution runs (`r008`–`r011`), we constructed two larger internal benchmarks: **`dev_hard_296`** (`296` hard multi-modality records including `33` unseen multi-country payslips) and **`dev_hard_261_noprac`** (`261` records with `0%` overlap against the `130` practice set, enabling leak-free evaluation after folding the `130` permitted practice records into final training).

### 2.2 Complete Training Corpus Composition

Every synthetic and curated training completion was enforced to pass `Draft7Validator(schema).validate(gt)` before entering any JSONL split:

| Pillar | Dataset / Generator Script | Modality Target | Verified Rows | Construction & Verification Mechanism |
|---|---|---|---:|---|
| **1. Programmatic Exact-Math** | [`scripts/gen_programmatic.py`](scripts/gen_programmatic.py) (`prog_v1`) | Text, Image, Audio | `1,800` | Deterministic Python accounting engine computes exact subtotals, GST/tax splits, running balances, PO amendments & date deltas *first*, then renders noisy OCR tables, email chains, and ASR dialogues. |
| **1. Programmatic Exact-Math** | [`scripts/gen_payslips_prog.py`](scripts/gen_payslips_prog.py) | Image (OCR Payslips) | `290` | Multi-country payroll schemas (India PF/TDS/HRA, US Federal/FICA/401k, UK PAYE/NI) closing a `0%`-trained blind spot on private payslip layouts (`+24%` payslip EM lift). |
| **1. Programmatic Exact-Math** | [`scripts/gen_ocr_hard.py`](scripts/gen_ocr_hard.py) & [`gen_micro_drills.py`](scripts/gen_micro_drills.py) | Image / Arithmetic | `180–600` | Columnless `narration_table` OCR bank ledgers with merged/misaligned whitespace and arithmetic drills (capped at `180` in `r011` after finding excess drills diluted open-domain OOD text). |
| **2. Two-Teacher Distillation** | [`scripts/gen_unseen_gemini.py`](scripts/gen_unseen_gemini.py) & [`gen_synthetic.py`](scripts/gen_synthetic.py) | Unseen 10-Domain OOD | `1,044` | Two-pass consensus distillation using **`gemini-4-neon`** and **`gemini-3.8-flash`** across 10 unseen business domains (logistics, healthcare claims, SaaS contracts, customs bills); kept **only** records where independent teacher extractions agreed and passed strict Draft-7 validation. |
| **2. Two-Teacher Distillation** | [`modal_jobs/gen_meeting_27b.py`](modal_jobs/gen_meeting_27b.py) | Long-Context Audio | `70` | `15K–45K` char `MeetingBank` transcripts distilled with `Qwen/Qwen3.5-27B-FP8`; independent auditor rejected `4/74` rows with `"such as ..."` schema-description leakage. |
| **3. Curated Public Corpora** | [`scripts/build_external.py`](scripts/build_external.py) & [`fetch_public_ood.py`](scripts/fetch_public_ood.py) | Text, Image, Audio | `1,004` | Strictly audited open-source financial/OCR/meeting subsets (`450` LiquidAI financial docs, `188` Paraloq rows after rejecting `245` hallucinated/schema-broken rows, `186` non-eval `olmOCR` docs, `190` non-eval `AMI` transcripts). |
| **Official Permitted Set** | `interfaze-ai/system-one-extraction` | All (`30T / 70I / 30A`) | `130` | Held out `100%` during `r001–r007f`; included in final `r011` runs while scoring on zero-overlap `dev_hard_261_noprac`. |

---

## 3. First-Principles Methodology

### 3.1 Backbone Selection (`Qwen3.5-9B` Hybrid Gated-DeltaNet + FlashAttention-3)
In our initial zero-shot baseline shootout (`r001`, [`LOG.md`](LOG.md)) on Modal H100s:
- **`Qwen/Qwen3.5-9B`** scored **`0.5420`** Challenge-Weighted (`0.7101` SOB-weighted), outperforming **`Qwen/Qwen3.5-4B`** (`0.5180`) by `+2.40` pts and specialized **`Schematron-8B`** (`0.3778`) by `+16.42` pts.
- **Parameter Budget Compliance (`9.65B → 8.9538B`):** Native `Qwen/Qwen3.5-9B` bundles an unused `~0.70B` vision tower (`9.65B` total). Loading and saving via `AutoModelForCausalLM` (`Qwen3_5ForCausalLM`) and stripping the unused vision encoder + `mtp.*` tensors yields a pure text checkpoint of **`8,953,803,264` parameters (`8.9538B ≤ 9.00B`)** supporting a **262,144-token** native context window via **24 Gated-DeltaNet (`GDN_ATTN`) linear-attention layers + 8 FlashAttention-3 (`FLASH_ATTN`) full-attention layers**.

---

### 3.2 Stage-1 LoRA SFT, Seam Parity & Bimodal Key-Order Entropy
All Stage-1 fine-tuning ([`scripts/sft_core.py`](scripts/sft_core.py)) used high-rank LoRA (`r=32, alpha=64, target_modules="all-linear"`, excluding vision modules, `optim="adamw_torch_fused"`, `group_by_length=True`, `max_len=16384`, completion-only loss masking). Three subtle SFT mechanics mattered most:

1. **Exact `enable_thinking=False` Prompt–Completion Seam Parity:**  
   Training prompts were rendered via `tok.apply_chat_template(prompt_msgs, tokenize=False, add_generation_prompt=True, enable_thinking=False)`, placing the assistant prefix `<|im_start|>assistant\n<think>\n\n</think>\n\n` inside the masked prompt (`label = -100`) and starting supervised loss strictly at `{`. Without this exact empty-think seam, `Qwen3.5` wastes 300+ tokens emitting reasoning traces that both break greedy JSON regex extraction and destroy latency.
2. **Memory-Safe Masked Chunked Cross-Entropy (`LeafWeightedSFTTrainer`):**  
   Materializing full-sequence `fp32` logits on `16,384`-token audio transcripts with `Qwen3.5`'s `248,320` vocabulary requires `16384 × 248320 × 4 bytes ≈ 16.3 GiB` *just for the logit tensor* (~32 GiB fwd+bwd), causing instant OOM when `LigerKernel` is disabled on `qwen3_5_text`. Slicing `valid_logits = logits[:, :-1, :][shift_labels != -100]` and computing cross-entropy in `512`-token chunks ([`scripts/sft_core.py#L249-L265`](scripts/sft_core.py#L249-L265)) produces **bit-identical gradients while cutting logit VRAM by >95%**.
3. **Two Negative/Trade-Off SFT Discoveries:**
   - **Leaf-Value Upweighting (`leaf_weight = 2.0–3.0×` vs `1.0×`):** Upweighting JSON scalar value tokens `3×` relative to JSON keys/brackets (`r003`) lifted raw extraction EM (`0.6139 → 0.6243`), **but** starved structural syntax gradients on optional nested objects, dropping schema compliance from `98.5% → 95.4%` (`93.3%` in 2-epoch `r009a`). Uniform CE (`leaf_weight = 1.0`, 1 epoch) + RLVR proved strictly superior for joint `Overall_7`.
   - **The Bimodal Key-Order Cross-Entropy Bug:** Early data builders (`build_r011_winner.py`) included both `"schema"` key ordering and `"easy-to-hard"` (computed-totals-last) key ordering across augmented copies of the same schema. Teaching two permutations $\pi_1(k), \pi_2(k)$ for identical conditioning context $x$ splits probability mass $p_\theta(k_1 \mid x) \approx 0.5, p_\theta(k_2 \mid x) \approx 0.5$ at every key boundary; under greedy decoding (`T=0`), minor OCR perturbations flip early key choices and cause later duplicate/missing required keys (`Schema: 98.3% → 96.8%`). Enforcing **100% unimodal `"schema"` key order** dropped final SFT training loss by **22%** (`0.0950 → 0.0740`).

---

### 3.3 Stage-2 Critic-Free RLVR: Why Offline RPO Collapsed (`-1.94` pts) & Why Per-Field `TLCA-GRPO` Worked

![Per-Field Token-Level Credit Assignment (TLCA-GRPO) vs Sequence-Level RL & Offline DPO](assets/fig2_tlca_credit_assignment.png)

#### Failure Mode 1 — Offline Off-Policy Near-Miss DPO/RPO (`r005` on 9B & `r004b` on 4B)
Before scaling online RL, we ran a clean controlled test of **Offline Regularized Preference Optimization** ($\mathcal{L}_{\text{DPO}} + 0.25\,\mathcal{L}_{\text{SFT}}$, [`scripts/dpo_core.py`](scripts/dpo_core.py)) on `822` preference pairs mined from $N=8$ on-policy rollouts per prompt, pairing exact Python ground-truth JSON ($y^+$) against the highest-scoring imperfect rollout ($y^-$).

- **Result:** Regressed across **both** model scales—`9B` dropped **`-1.94` pts** (`0.6326 → 0.6132`, `-2.93` behind online GRPO `r004`), and `4B` dropped **`-0.26` pts** (`0.5882 → 0.5856`).
- **First-Principles Cause:** On hard 25–40 leaf OCR bank statements, **`0 / 822` on-policy rollouts achieved `1.00` exact match** (a rollout getting `38/40` leaves right was still labeled $y^-$!). Every $y^+$ was 100% off-policy Python text, while every $y^-$ was drawn from the high-density manifold of $\pi_\theta$. Maximizing the DPO margin:

$$\mathcal{L}_{\text{DPO}}(\theta) = -\log \sigma\!\left(\beta \log \frac{\pi_\theta(y^+\mid x)}{\pi_{\text{ref}}(y^+\mid x)} - \beta \log \frac{\pi_\theta(y^-\mid x)}{\pi_{\text{ref}}(y^-\mid x)}\right)$$

drove `rewards/margins → +8.75` by pushing $\log \pi_\theta(y^-\mid x) \to -69.9$—teaching the model to **aggressively suppress its own high-probability correct sub-extractions** (`order_call -12.6%`, `modern -8.1%`, `ledger_long -6.3%`).

#### Failure Mode 2 — Sequence-Level GRPO Cross-Field Credit Leakage
Standard online **Dr. GRPO** (`loss_type="dr_grpo"`, `scale_rewards=False` to eliminate std-normalization gradient blowup on low-variance groups, DAPO asymmetric clipping $\epsilon_{\text{low}}=0.20, \epsilon_{\text{high}}=0.28$) already lifted `130-dev` by **`+0.99` pts** (`r004`: `0.6326 → 0.6425`, `70/70 = 100%` image schema). However, assigning a single scalar sequence advantage $A_i^{\text{seq}}$ to a 300-token JSON object leaks negative gradients from **1 wrong computed tax number** onto **11 correct extracted fields and every `{ "key": , }` syntax token**.

#### Our Solution — Per-Field Token-Level Credit Assignment (`TLCA-GRPO`, [`scripts/grpo_core.py`](scripts/grpo_core.py))
In [`build_tlca_token_advantages`](scripts/grpo_core.py#L216-L320), we wrote a deterministic recursive-descent JSON AST parser (`parse_json_leaf_spans`) that maps every scalar leaf path $f$ to its exact character and BPE token span $\text{span}(f)$ inside rollout $i \in \{1, \dots, G\}$:

1. **Per-Leaf Dense Shaping Reward:** Numeric fields receive smooth exponential proximity credit before exact match is hit, while meeting string fields receive token-$F_1$:
   $$r_{i,f} = \begin{cases} 1.0, & v_{i,f} = v_f^* \\[4pt] 0.30\,\exp\!\big(-20 \cdot \min(5,\; |v_{i,f} - v_f^*| / \max(|v_f^*|, 1))\big), & v_{i,f}, v_f^* \in \mathbb{R},\; v_{i,f} \neq v_f^* \\[4pt] 0.0, & \text{otherwise} \end{cases}$$
2. **Span-Isolated Token Advantage Routing:** Syntax tokens $\mathcal{T}_{\text{syntax}}$ (braces, quotes, colons, keys) receive *only* the decoupled schema-validity advantage, whereas value tokens $t \in \text{span}(f)$ receive *only* field $f$'s group-centered advantage plus a `strict_json_em` bonus (1/7 of the leaderboard metric!):
   $$A_{i,t} = \begin{cases} \Big(r_{i,f} - \dfrac{1}{G}\sum\limits_{j=1}^G r_{j,f}\Big) + 0.30\,\big(s_i^{\text{strict}} - \bar{s}^{\text{strict}}\big), & t \in \text{span}(f) \\[10pt] 0.35\,\big(r_i^{\text{schema}} - \bar{r}^{\text{schema}}\big), & t \in \mathcal{T}_{\text{syntax}} \end{cases}$$

On `dev_hard_296`, **`TLCA-GRPO` (`r007d`)** boosted `Overall_7` by **`+1.05%`** over `r006c` (`76.45% → 77.50%`), raised schema compliance from **`96.98% → 98.46%`**, and compressed completion lengths to a tight **`~226` average tokens** with zero runaway loops.

---

### 3.4 Weight-Space Merging (`WiSE-FT`, `SLERP`, `TIES`) & Exact-`FP32` RL–SFT Synergy

Because every submission had to be **one standalone checkpoint**, offline weight-space merging allowed us to combine specialist capabilities at **zero inference cost**:

- **`WiSE-FT` Base-Anchor Interpolation (`r006c` = `0.90·W_r004 + 0.10·W_base`):** The **only** model on `130-dev` to achieve **`130 / 130 = 100.0%` schema compliance** across Text, Image, and Audio (`0.6501`, beating `27B` `Interfaze-1.1-Lite` `0.6460` at `35×` faster speed). Restoring just `10%` of pretrained `Qwen3.5-9B` weights cured 4/15 long-context `AMI` meeting truncation loops (`max_tokens=2048`) where `DARE-TIES` (`r006b`) failed because TIES's disjoint-mean denominator (`agree_sum / agree_w`) re-normalized surviving SFT drift directions back near `1.0×`.
- **The Naive `bfloat16` In-Place Soup Bug (`soup_models.py` vs `slot4_fast_push.py`):**  
  In late-stage runs, blending `r011b` (`96.8%` schema) with `r007d` (`98.3%` schema) via `sa[k].mul_(alpha).add_(sb[k], alpha=1-alpha)` in `bfloat16` unexpectedly **crashed schema compliance to `93.9%`** (worse than *both* parents!) and bloated latency (`12.38s → 14.13s`). Why? Because fine-tuning task vectors $|\Delta W| \sim 10^{-4}$ sit right near `bfloat16`'s 7-bit mantissa ULP ($\approx 2.4 \times 10^{-4}$ at $|W|=0.05$); two sequential in-place `bf16` multiply-round steps corrupt ~30–40% of small LoRA updates before casting.  
  Rewriting our merger ([`modal_jobs/slot4_fast_push.py`](modal_jobs/slot4_fast_push.py)) to accumulate **`0.62 · W_r007d.float() + 0.38 · W_r011b.float()` in exact IEEE-754 `float32` on H100** and quantize **directly from `float32` into `FP8` channel scales in a single streaming pass** eliminated intermediate rounding loss entirely—producing **super-additive live accuracy (`68.9%` ValAcc, higher than either parent alone!)** while snapping output length back into `r007d`'s compact RL regime (`11.2 s → 10.2 s`).

---

### 3.5 Blackwell `sm_120` `W8A8 CutlassFP8` Packaging & The `vLLM 0.34.0` `/root/.humming` Crash

Evaluating quantization schemes across **Modal H100 (`sm_90a`, `vLLM 0.35.0`)** and **Interfaze RTX PRO 6000 Blackwell (`sm_120`, `vLLM 0.34.0`)** uncovered three critical production inference lessons:

1. **Why Weight-Only `W8A16` (`MarlinFP8`) Won on H100 (`77.29%` `Ov_7`) Yet Crashed Server Boot on Blackwell `sm_120`:**  
   Setting `input_activations: None` (`weight_only=True` in `compressed-tensors`) keeps activations in `bf16` and ran cleanly via Marlin on H100. On Interfaze's **Blackwell (`sm_120`)** running **`vLLM 0.34.0`**, however, `W8A16` dispatches to `vLLM`'s runtime **`humming`** kernel compiler (`/root/.humming/cache/...`), which failed during model boot with `NVRTCCompiler failed with exit code 1` on `Qwen3.5` channel shapes.
2. **Why `[128, 128]` Block-`FP8` (`quant_method: "fp8"`) Regressed Speed (`17.8 s`) Without `nvcc` / `DeepGEMM`:**  
   Qwen's official `[128, 128]` block-scale `FP8` format relies on JIT-compiled `DeepGEMM` (`nvcc`). In slim serving containers without `CUDA_HOME`/`nvcc`, `vLLM` falls back to a slower Triton block-dequant kernel.
3. **Winning Production Kernel — `200`-Layer `W8A8` `CutlassFP8ScaledMMLinearKernel` (`10.25 GiB`):**  
   Using static per-output-channel `float8_e4m3fn` weights `(M, 1)` paired with dynamic per-token `float8_e4m3fn` activations (`compressed-tensors` `FP8_DYNAMIC`, keeping `embed_tokens`, `lm_head`, and Gated-DeltaNet `linear_attn.{conv1d,in_proj_a,in_proj_b}` in `bf16`) dispatches all **200/200 linear projections**—including all 32 `mlp.down_proj` `(4096, 12288)` matrices (`1.61B` params = **18% of the 9B model**)—directly to precompiled C++ **`vllm._custom_ops.cutlass_scaled_mm`** + fused `rms_norm_dynamic_per_token_quant`. Zero `NVRTC`, zero `nvcc`, `16.68 GiB → 10.25 GiB` (`-38.5%` GDDR7 weight traffic), and `2×` FP8 Tensor-Core prefill TFLOPS.

---

## 4. Complete Empirical Results & Ablation Tables

![Empirical Leaderboard Trajectory & Post-Training Ablations](assets/fig3_empirical_ablations.png)

### Table 1 — Official Live Interfaze Private Leaderboard Submissions (RTX PRO 6000 Blackwell, `vLLM 0.34.0`)

| Slot | Public HF Repository | Recipe & Precision (`Single ≤9B Weight`) | Params (`GiB`) | Live ValAcc (**Overall**) | **Text** (`15.4%`) | **Image** (`67.6%`) | **Audio** (`17.2%`) | Implied `Ov_7` | Live E2E Speed | **Official Score** |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **Slot #1** | [`Arushhh/s1-extract-v1`](https://huggingface.co/Arushhh/s1-extract-v1) | `r006c`: `GDPO/Dr.GRPO` + `WiSE-FT` (`0.9·r004 + 0.1·Base`), `bf16` | `8.95B` (`16.7`) | `65.6%` | `87.2%` | `68.5%` | `33.8%` | `74.73%` | `13.2 s` | **`72.86%`** |
| **Slot #2** | [`Arushhh/s1-extract-v2-r7d-mtp`](https://huggingface.co/Arushhh/s1-extract-v2-r7d-mtp) | `r007d`: Per-Field `TLCA-GRPO` + `WiSE-FT`, `bf16` + `mtp.*` *(stock `vLLM` ignores `mtp`)* | `9.20B` (`17.2`) | `66.1%` | `87.3%` | `69.2%` | `34.0%` | `75.14%` | `12.7 s` | **`73.39%`** |
| *(Boot Fail)* | [`Arushhh/s1-extract-v3-r11b`](https://huggingface.co/Arushhh/s1-extract-v3-r11b) | `r011b` Gold SFT in **`W8A16` weight-only** *(refunded: `vLLM 0.34.0` `/root/.humming` NVRTC exit 1 on `sm_120`)* | `8.95B` (`10.3`) | — | — | — | — | — | *Boot Err* | *Refunded* |
| **Slot #3** | [`Arushhh/s1-extract-v3-w8a8`](https://huggingface.co/Arushhh/s1-extract-v3-w8a8) | Exact-`FP32` `0.65·r011b + 0.35·r007d` (Payslips + `890` Neon + `130` Prac), **`168`-Layer `W8A8`** (`down_proj` `bf16`) | `8.95B` (`11.8`) | `68.5%` *(+2.4%)* | `87.2%` | `72.0%` *(+2.8%)* | **`37.6%`** *(+3.6%)* | `75.55%` | `11.2 s` | **`74.26%`** |
| **Slot #4 (Final Best)** | [**`Arushhh/s1-extract-v4-fast-w8a8`**](https://huggingface.co/Arushhh/s1-extract-v4-fast-w8a8) | **RL-Dominant Exact-`FP32` `0.62·r007d + 0.38·r011b` + All `200`-Layer `W8A8 CutlassFP8`** | **`8.96B` (`10.3`)** | **`68.9%`** *(+3.3%)* | **`87.4%`** | **`72.6%`** *(+4.1%)* | `37.4%` *(+3.6%)* | **`76.14%`** | **`10.2 s`** *(-3.0s)* | **`75.13%`** |
| *Ref (LB #1)* | *Top Participant (`9B FP8`)* | *Reference top-1 live entry* | *`≤9B`* | *`71.0%`* | *`87.6%`* | *`75.1%`* | *`39.6%`* | *`78.12%`* | *`8.3 s`* | *`77.04%`* |
| *Ref (LB #4)* | *Top Speed Entry (`4B FP8`)* | *Reference pure-FlashAttention 4B speed entry* | *`~4B`* | *`67.7%`* | *`87.9%`* | *`71.4%`* | *`34.0%`* | *`76.18%`* | *`5.9 s`* | *`76.59%`* |

---

### Table 2 — Controlled `130-Dev` (`0%` Overlap) Post-Training & Weight-Space Merging Benchmark (`r001`–`r006d`)

All models evaluated on identical `130` held-out official records (`30 text / 70 image / 30 audio`) with stock `vLLM` (`temperature=0`, `enable_thinking=False`, `use_structured_decoding=False`):

| Run ID | Method & Exact Formula | Params | `Text` (`15.5%`) | `Image` (`67.6%`) | `Audio` (`17.0%`) | **Challenge Wtd** | Unwtd Mean | Schema (`130`) | H100 Latency (`T/I/A`) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| `r001_schematron` | Base `Schematron-8B` *(zero-shot baseline)* | `8.0B` | `0.5010` | `0.3710` | `0.2900` | `0.3778` | `0.3873` | `78.5%` | `0.88 / 0.96 / 0.79s` |
| `r001_qwen35_4b` | Base `Qwen/Qwen3.5-4B` *(zero-shot baseline)* | `4.7B` | `0.7080` | `0.5080` | `0.3850` | `0.5180` | `0.5337` | `91.5%` | `0.52 / 0.58 / 0.49s` |
| `r001_qwen35_9b` | Base `Qwen/Qwen3.5-9B` *(selected backbone)* | `9.65B` | `0.7263` | `0.5335` | `0.4040` | `0.5420` | `0.5546` | `93.8% (122)` | `0.92 / 1.05 / 0.83s` |
| `r002_sft_9b` | Stage-1 LoRA (`r=32`) Uniform-CE SFT (`sft_v1`, 1,987 rows) | `8.95B` | `0.8705` | `0.6048` | `0.4160` | `0.6139` *(+7.19)* | `0.6304` | `98.5% (128)` | `0.55 / 0.82 / 0.56s` |
| `r003_leaf3x_9b` | Stage-1 Leaf-Weighted `3×` SFT (`sft_v3`, 3,287 rows) | `8.95B` | **`0.8923`** | `0.6166` | `0.4103` | `0.6243` *(+8.23)* | `0.6397` | `95.4% (124)` | `0.56 / 0.78 / 0.55s` |
| `r003s_soup_9b` | Stage-1 Linear Soup (`0.40·r002 + 0.60·r003`) | `8.95B` | `0.8795` | `0.6292` | `0.4205` | `0.6326` *(+9.06)* | `0.6431` | `96.2% (125)` | `0.55 / 0.75 / 0.53s` |
| `r003b_4b_sft` | `Qwen3.5-4B` Leaf-`3×` SFT *(4B scale ablation)* | `4.66B` | `0.8769` | `0.5724` | `0.3875` | `0.5882` | `0.6123` | `93.8% (122)` | `0.39 / 0.52 / 0.37s` |
| `r004b_4b_rpo` | `Qwen3.5-4B` Offline Near-Miss Field-Diff RPO *(negative ablation)* | `4.66B` | `0.8615` | `0.5709` | `0.3923` | `0.5856` *(-0.26)* | `0.6082` | `90.8% (118)` | `0.39 / 0.49 / 0.35s` |
| `r005_9b_rpo` | `Qwen3.5-9B` Offline Near-Miss Field-Diff RPO *(822 pairs, negative ablation)* | `8.95B` | `0.8667` | `0.6094` | `0.3971` | `0.6132` *(-1.94)* | `0.6244` | `97.7% (127)` | `0.64 / 0.85 / 0.61s` |
| `r004_9b_grpo` | **Stage-2 Online Critic-Free `GDPO / Dr. GRPO`** (80 steps, `KL=0.004`) | `8.95B` | `0.8846` | `0.6468` | `0.4046` | `0.6425` *(+0.99)* | `0.6453` | `96.9% (126)` | `0.63 / 0.81 / 0.57s` |
| `r006a_slerp` | **SLERP Merge** (`SLERP(0.65·r004, 0.35·r003s)`) | `8.95B` | `0.8872` | `0.6488` | `0.4112` | `0.6454` | `0.6491` | `96.9% (126)` | `0.63 / 0.81 / 0.57s` |
| `r006b_ties` | **Base-Anchored DARE-TIES** (`W_base + 0.90·TIES(0.65·Δr4 + 0.35·Δr3s, d=0.85)`) | `8.95B` | `0.8821` | `0.6573` | `0.4082` | `0.6499` | `0.6492` | `96.9% (126)` | `0.61 / 0.79 / 0.53s` |
| **`r006c_wise_ft`** | **`WiSE-FT` Base-Anchor Soup (`0.90·r004 + 0.10·Base`)** *(100% Schema!)* | **`8.95B`** | `0.8782` | `0.6537` | **`0.4274`** | **`0.6501`** | **`0.6531`** | **`100.0% (130/130)`** | **`0.61 / 0.79 / 0.54s`** |
| **`r006d_wise_ties`** | **`WiSE-TIES` (`0.90·r006b + 0.10·Base`)** *(Beats 27B Teacher!)* | **`8.95B`** | `0.8744` | **`0.6646`** | `0.4045` | **`0.6530`** | `0.6478` | `96.2% (125)` | `0.60 / 0.78 / 0.54s` |
| *Organizer Teacher* | *`Interfaze-1.1-Lite` (~27B FP8 reference baseline)* | *`~27B`* | *`0.9700`* | *`0.6350`* | *`0.3900`* | *`0.6460`* | — | — | *`25.1s` (35× slower)* |

---

### Table 3 — Per-Layout Granular Extraction Matrix on `130-Dev` (`leaf_value_em (schema_passed / n)`)

| Modality & Layout | `n` | `Base 9B` | `r003s` SFT Soup | `r005` Offline RPO | `r004` Online GRPO | `r006b` Base-TIES | `r006c` WiSE-FT (`100%` Sch) | `r006d` WiSE-TIES |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **Image:** `statement / narration_table` | `20` | `0.3407 (17)` | `0.5267 (20)` | `0.5183 (20)` | `0.5192 (20)` | `0.5498 (20)` | `0.5388 (20)` | **`0.5531 (20)`** |
| **Image:** `statement / debit_credit_cols` | `15` | `0.4536 (15)` | `0.5318 (15)` | `0.5515 (15)` | `0.5579 (15)` | `0.5544 (15)` | `0.5600 (15)` | **`0.5653 (15)`** |
| **Image:** `invoice / classic_gst` | `13` | `0.7498 (13)` | `0.7609 (12)` | `0.7581 (13)` | `0.8080 (13)` | `0.8082 (13)` | `0.8147 (13)` | **`0.8325 (13)`** |
| **Image:** `invoice / ledger_long` | `12` | `0.5924 (12)` | `0.6771 (12)` | `0.6145 (12)` | `0.6913 (12)` | **`0.6983 (12)`** | `0.6847 (12)` | `0.6950 (12)` |
| **Image:** `invoice / modern` | `10` | `0.7078 (10)` | `0.7785 (10)` | `0.6974 (10)` | `0.7971 (10)` | **`0.8055 (10)`** | **`0.8055 (10)`** | `0.8055 (10)` |
| **Audio:** `meeting / ami` *(30K–58K chars)* | `15` | **`0.2037 (13)`** | `0.1311 (11)` | `0.1438 (13)` | `0.1183 (11)` | `0.1256 (11)` | `0.1640` (**`15/15`**) | `0.1169 (10)` |
| **Audio:** `call / order_call` | `8` | `0.4938 (8)` | **`0.6064 (8)`** | `0.4809 (7)` | `0.5707 (8)` | `0.5707 (8)` | `0.5707 (8)` | `0.5885 (8)` |
| **Audio:** `call / support_call` | `7` | `0.7304 (7)` | `0.8282 (7)` | **`0.8441 (7)`** | `0.8282 (7)` | `0.8282 (7)` | `0.8282 (7)` | `0.8282 (7)` |
| **Text:** `email / order_thread` | `30` | `0.7228 (30)` | `0.8811 (30)` | `0.8678 (30)` | `0.8844 (30)` | `0.8811 (30)` | `0.8778 (30)` | `0.8744 (30)` |

---

![Blackwell FP8 Kernel Frontier & Exact-FP32 RL-SFT Weight Interpolation Synergy](assets/fig4_fp8_and_bf16_precision.png)

### Table 4 — 6-Way `FP8` Quantization & Blackwell Kernel Study on `dev_hard_296` @ `c=32` (Stock `vLLM`, Zero MTP)

All variants quantized from the **exact same `r007d` (`TLCA-GRPO`) checkpoint** to isolate pure numerical & kernel effects ([`runs/internal_hard296_calibration.json`](runs/internal_hard296_calibration.json), [`w8a16.json`](runs/internal_hard296_w8a16.json), [`safefp8.json`](runs/internal_hard296_safefp8.json), [`w8a8_fixes.json`](runs/internal_hard296_w8a8_fixes.json)):

| Packaging Variant | Weight / Activation Precision | Size (`GiB`) | `vLLM` Kernel Backend | `ValAcc` (`T / I / A`) | `Schema` | `Strict_TI` | `Ov_7` | `H100_c32` | `IFZ_c32` Equiv | Blackwell `sm_120` Status |
|---|---|---:|---|---:|---:|---:|---:|---:|---:|---|
| `r007d_bf16` *(Slot #2)* | `W16A16` (`bfloat16`) | `16.68` | `cuBLAS` | `66.1%` (`81.5/68.4/43.2`) | **`98.46%`** | `13.93%` | **`77.50%`** | `6.43 s` | `12.70 s` | **Passed (`73.39%` Live)** |
| `Block-[128,128] FP8` *( tested on `r006c`)* | `W8A8` `[128,128]` block | `10.24` | Triton fallback *(no `nvcc`)* | `64.5%` (`81.0/66.5/41.9`) | `96.83%` | `12.93%` | `75.93%` | `9.32 s` | `17.78 s` | Slow without `DeepGEMM` |
| `W8A16_MarlinFP8` | `W8A16` (`input_act: None`) | `10.25` | H100: `Marlin` · `sm_120`: **`humming`** | **`66.6%`** (`81.5/69.4/42.1`) | `97.76%` | **`14.07%`** | `77.29%` | `6.14 s` | `11.83 s` | **CRASHED (`NVRTC exit 1`)** |
| `SmoothSwiGLU_W8A8` | `W8A8` (`200` layers, wt-norm proxy) | `10.25` | `CutlassFP8ScaledMM` | `65.3%` (`82.2/67.4/41.7`) | *`95.62%`* | `13.65%` | `75.64%` | `5.18 s` | `10.23 s` | Ignores `RMSNorm` $\gamma$ (`-1.5%` sch) |
| `SafeFP8_W8A8` | `W8A8` (`24 linear_attn` in `bf16`) | `11.60` | `CutlassFP8ScaledMM` | `65.8%` (`81.5/68.6/40.9`) | `96.86%` | `14.07%` | `76.55%` | `5.69 s` | `10.73 s` | Safe on `sm_120` |
| `DownBf16_W8A8` | `W8A8` (`32 down_proj` in `bf16`) | `11.75` | `CutlassFP8ScaledMM` | `65.7%` (`81.9/68.1/42.0`) | **`97.11%`** | `13.65%` | **`76.60%`** | `5.43 s` | `10.73 s` | **Passed (`Slot #3: 74.26%`)** |
| **`200-L CutlassFP8` (`v4-fast`)** | **`W8A8` (all `200` layers + `0.62·RL`)** | **`10.25`** | **`CutlassFP8ScaledMM`** | **`68.9%` Live** (`87.4/72.6/37.4`) | **`~97.6%`** | — | **`76.14%` Live** | **`~5.1 s`** | **`10.20 s` Live** | **Passed (`Slot #4: 75.13%`)** |

---

![Blackwell Latency Waterfall & Hybrid Gated-DeltaNet Roofline](assets/fig5_blackwell_latency_and_gdn_floor.png)

### Table 5 — Afternoon Unseen-Domain Expansion & Zero-Overlap `dev_hard_261_noprac` Final Shootout

*(Note: `dev_hard_261_noprac` excludes all 130 `practice` docs and all `payslip` docs, measuring strict zero-overlap OOD generalization alongside the double-`bf16` vs exact-`FP32` merging ablation from [`runs/internal_noprac261_scoreboard.json`](runs/internal_noprac261_scoreboard.json) and [`slot4_final.json`](runs/internal_noprac261_slot4_final.json)):*

| Model Checkpoint | Training / Merging Lineage | `ValAcc` | `Text` | `Image` | `Audio` | `Schema` | `Strict_TI` | `Bench Ov_7` | Diagnostic Finding |
|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| `r006c_bf16` *(Slot #1 anchor)* | `0.90·r004 + 0.10·Base` | `66.21%` | `80.84%` | `68.37%` | `44.51%` | `97.27%` | `14.03%` | `76.98%` | Live LB = `72.86%` (`13.2s`) |
| `r007d_bf16` *(Slot #2 anchor)* | `TLCA-GRPO` + `WiSE-10` | `66.73%` | `80.98%` | `69.07%` | `44.71%` | **`98.30%`** | `15.13%` | **`77.85%`** | Live LB = `73.39%` (`12.7s`, `0` payslips trained) |
| `r011b_Raw_MarlinFP8` | `1,828` Gold rows (`890` Neon + `290` payslips + `130` prac) on `r007d` | **`67.34%`** | `81.05%` | **`70.34%`** | `43.17%` | `96.76%` | `16.08%` | `77.65%` | `+1.27%` OOD Image; `-1.54%` schema from verbose keys |
| `r011b_WiSE20` *(Broken `bf16` Soup)* | `soup_models.py` in-place `bf16` `0.80·r11b + 0.20·r7d` | `66.75%` | `80.46%` | `70.10%` | `41.26%` | *`93.86%`* | `15.62%` | *`75.71%`* | **Double-`bf16` rounding bug (`-1.94%` `Ov_7` crash!)** |
| `r011c_9B_Unimodal_Raw` | From Base `9B` on `1,712` unimodal `"schema"` rows (`loss=0.0740`) | `64.40%` | `81.20%` | `68.90%` | `31.90%` | `93.80%` | **`17.60%`** | `75.25%` | Highest `Strict_TI` (`17.6%`), needs RL warmup on Audio |
| `r011d_4B_Unimodal_W8A8` | From Base `4B` on `1,712` unimodal rows + `DownBf16_W8A8` | `61.70%` | `78.88%` | `64.99%` | `33.23%` | `92.18%` | `14.07%` | `72.76%` | `8.63 s` IFZ equiv — `Qwen3.5` `24 GDN` layers cap 4B speed! |
| **`s4_FP32_b65_d35_W8A8` *(Slot #3)*** | **Exact-`FP32` `0.65·r11b + 0.35·r7d` + `168-L W8A8`** | **`67.40%`** | `80.80%` | `69.80%` | **`46.10%`** | `95.80%` | `15.20%` | `76.89%` | **Live LB = `74.26%` (`68.5%` Live ValAcc, `11.2s`)** |
| **`v4-fast-w8a8` *(Slot #4 Winner)*** | **Exact-`FP32` `0.62·r7d + 0.38·r11b` + `200-L W8A8`** | **`68.90%` Live** | **`87.4%` Live** | **`72.6%` Live** | **`37.4%` Live** | **`~97.6%`** | — | **`76.14%` Live** | **Live LB = `75.13%` (`10.2s` — Best Official Score!)** |

---

## 5. Public Hugging Face Model Zoo (All 10 Checkpoints)

All **10 standalone merged checkpoints** produced during the challenge are publicly available under [`huggingface.co/Arushhh`](https://huggingface.co/Arushhh) for full reproducibility and systems benchmarking:

| Public Hugging Face Repo | Params | Size | Precision / Quantization Format | Lineage & Role | Live / Verified Result |
|---|---:|---:|---|---|---|
| [**`Arushhh/s1-extract-v4-fast-w8a8`**](https://huggingface.co/Arushhh/s1-extract-v4-fast-w8a8) | `8.9552B` | `10.25 GiB` | **`200`-Layer `W8A8 CutlassFP8`** (`compressed-tensors` `FP8_DYNAMIC`) | **Final Best (Slot #4):** Exact-`FP32` RL-dominant merge `0.62·r007d + 0.38·r011b` | **`75.13%` Live LB** (`68.9%` ValAcc, `10.2 s`) |
| [**`Arushhh/s1-extract-v3-w8a8`**](https://huggingface.co/Arushhh/s1-extract-v3-w8a8) | `8.9538B` | `11.75 GiB` | **`168`-Layer `DownBf16_W8A8`** (`32 down_proj` in `bf16`) | **Slot #3 Live:** Exact-`FP32` SFT-dominant merge `0.65·r011b + 0.35·r007d` | **`74.26%` Live LB** (`68.5%` ValAcc, `11.2 s`) |
| [**`Arushhh/s1-extract-v2-r7d-mtp`**](https://huggingface.co/Arushhh/s1-extract-v2-r7d-mtp) | `9.1971B` | `17.15 GiB` | `bfloat16` + 15-tensor `mtp.*` draft head | **Slot #2 Live:** Stage-2 Per-Field `TLCA-GRPO` + `WiSE-FT` (`0.90·r007b + 0.10·Base`) | **`73.39%` Live LB** (`66.1%` ValAcc, `12.7 s`) |
| [**`Arushhh/s1-extract-v1`**](https://huggingface.co/Arushhh/s1-extract-v1) | `8.9538B` | `16.68 GiB` | `bfloat16` (`Qwen3_5ForCausalLM`) | **Slot #1 Live:** Stage-2 `GDPO/Dr. GRPO` + `WiSE-FT` (`0.90·r004 + 0.10·Base`) | **`72.86%` Live LB** (`65.6%` ValAcc, `13.2 s`, `130/130` dev sch) |
| [**`Arushhh/s1-extract-v4-allday-w8a8`**](https://huggingface.co/Arushhh/s1-extract-v4-allday-w8a8) | `8.9551B` | `11.75 GiB` | `168`-Layer `DownBf16_W8A8` `CutlassFP8` | **4-Way All-Day `FP32` Soup:** `0.30·r11b + 0.15·r11a + 0.20·r09a + 0.35·r07d` | Unsubmitted 4-way ensemble checkpoint |
| [**`Arushhh/s1-extract-v4-r7d-w8a8`**](https://huggingface.co/Arushhh/s1-extract-v4-r7d-w8a8) | `8.9538B` | `11.75 GiB` | `168`-Layer `DownBf16_W8A8` `CutlassFP8` | Pure RL-hardened `r007d` in `DownBf16_W8A8` | `97.11%` Schema, `76.60%` `Ov_7` on `dev_hard_296` |
| [**`Arushhh/s1-extract-v3-qwen-fp8`**](https://huggingface.co/Arushhh/s1-extract-v3-qwen-fp8) | `8.9538B` | `10.24 GiB` | Official Qwen `[128, 128]` Block-`FP8` (`quant_method: "fp8"`) | `0.65·r011b + 0.35·r007d` packaged for `DeepGEMM` runtimes | Reference Block-`FP8` checkpoint |
| [**`Arushhh/s1-extract-v3-bf16`**](https://huggingface.co/Arushhh/s1-extract-v3-bf16) | `8.9538B` | `16.68 GiB` | Unquantized `bfloat16` | Unquantized `bf16` counterpart of `s1-extract-v3-w8a8` | `76.69%` `Ov_7` on `dev_hard_261_noprac` |
| [**`Arushhh/s1-extract-v3-r11b`**](https://huggingface.co/Arushhh/s1-extract-v3-r11b) | `8.9538B` | `10.25 GiB` | `W8A16` weight-only `MarlinFP8` | `r011b` Gold SFT (`H100 sm_90a` Marlin artifact; triggers `sm_120` `humming` bug on `vLLM 0.34.0`) | `70.34%` Image / `77.65%` `Ov_7` on H100 `vLLM 0.35.0` |
| [**`Arushhh/s1-extract-v2-r7d-marlin-fp8`**](https://huggingface.co/Arushhh/s1-extract-v2-r7d-marlin-fp8) | `8.9538B` | `10.25 GiB` | `W8A16` weight-only `MarlinFP8` | `r007d` RL checkpoint in `W8A16` weight-only `MarlinFP8` (for H100 `sm_90a` serving) | `97.91%` Schema / `77.73%` `Ov_7` on H100 `vLLM 0.35.0` |

### Quick `vLLM` Inference Snippet
```python
from vllm import LLM, SamplingParams

MODEL_ID = "Arushhh/s1-extract-v4-fast-w8a8"
llm = LLM(model=MODEL_ID, trust_remote_code=True, max_model_len=65536)
tok = llm.get_tokenizer()

messages = [
    {"role": "system", "content": "Extract structured data matching the provided JSON schema. Return ONLY valid JSON."},
    {"role": "user", "content": f"Document:\n{document_text}\n\nJSON Schema:\n{schema_json}\n\nReturn ONLY the JSON object."},
]
prompt = tok.apply_chat_template(messages, tokenize=False, add_generation_prompt=True, enable_thinking=False)
out = llm.generate([prompt], SamplingParams(temperature=0.0, max_tokens=2048))[0].outputs[0].text
print(out)
```

---

## 6. What I Learned: First-Principles Post-Mortem

Although we climbed `+2.27%` (`72.86% → 75.13%`) and cut latency by `-3.0 s` (`13.2 s → 10.2 s`), the gap between `75.13%` and `#1` (`77.04%` at `8.3 s`) / `#4` (`76.59%` at `5.9 s`) comes down to **seven concrete, transferable lessons**:

1. **Hybrid Recurrent-Attention Architectures Carry an Irreducible Latency Floor (`24 Gated-DeltaNet + 8 FA3` vs Pure Dense FlashAttention-3):**  
   `Qwen3.5` was chosen for its strong zero-shot accuracy and 256K linear-memory context. However, **24 of its 32 layers are Gated-DeltaNet (`GDN_ATTN`) recurrent layers**. While `W8A8 CutlassFP8` accelerated all 200 linear projections (`in_proj_qkvz`, `out_proj`, `qkv`, `gate_up`, `down_proj`) by `2×`, the `conv1d` + sequential chunked delta-rule state scan (`CPDeltaRule` in `bf16`/`fp32`) imposed an irreducible **`~3.8 s` sequential floor**—explaining why even `Qwen3.5-4B W8A8` ran at `8.6 s` while pure FlashAttention-3 `4B` models (`0` GDN layers) hit `5.9 s` (`+1.43` extra leaderboard points from speed alone). **Lesson:** *Whenever latency enters the objective directly, profile the non-GEMM recurrent floor of hybrid SSM/linear-attention backbones against pure FlashAttention transformers before committing.*
2. **Exact Target-Server Runtime Parity Is Step Zero (`vLLM 0.34.0` + `sm_120` vs `vLLM 0.35.0` + `sm_90a`):**  
   Two assumptions cost hours: (a) assuming Interfaze enabled `speculative_config` for `Qwen3.5`'s native `mtp.*` head (checking [`third_party/sob/sob/providers/vllm.py`](third_party/sob/sob/providers/vllm.py) revealed stock `LLM(model=...)` ignores `mtp.*` without explicit flags), and (b) benchmarking `W8A16` weight-only quantization on H100 (`sm_90a` Marlin) without testing `vLLM 0.34.0` on Blackwell (`sm_120`), where `W8A16` dispatches to a broken `humming` NVRTC JIT path whereas `W8A8` dispatches to precompiled C++ `CutlassFP8ScaledMMLinearKernel`.
3. **RLVR's Hidden Superpower in Structured Extraction Is Output-Token Compression & Straggler Elimination:**  
   In batched offline `vLLM` evaluation (`llm.generate(prompts)`), wall time is gated by total decoded tokens *and* tail stragglers hitting `max_tokens=2048`. Cross-entropy SFT teaches models to emit verbose optional `"field": null` subtrees (`+26%` tokens, `+0.9 s` latency penalty). Online `TLCA-GRPO` (`r007d`) learned to omit unrequested optional keys and terminate cleanly—so shifting our `FP32` merge from `35% RL` (Slot #3) to `62% RL` (Slot #4) simultaneously **cut latency by `1.0 s` (`11.2 s → 10.2 s`) and increased `Overall_7` by `+0.59%`**.
4. **Never Pair Off-Policy Ground Truth Against On-Policy Near-Misses in Offline DPO/RPO:**  
   When exact match on 30-field schemas has near-zero rollout support (`0/822` on-policy `1.0` completions), offline DPO treats `95%`-accurate on-policy extractions as negatives ($y^-$) against off-policy Python strings ($y^+$), collapsing on-policy log-likelihoods (`-1.94` pts on 9B, `-0.26` pts on 4B). Critic-free **online** RLVR (`TLCA-GRPO`) avoids this completely because advantages are centered *within* the current policy's rollout distribution and routed strictly to the offending leaf's BPE span.
5. **Canonical Unimodal Serialization & Uniform Cross-Entropy Protect Schema Priors:**  
   Under `temperature=0` greedy decoding without grammar masks, training on multiple valid key permutations for the same JSON schema creates entropy collisions at key-selection steps (`-1.5%` schema compliance), and upweighting leaf tokens (`leaf_weight > 1.0`) starves structural delimiter tokens. Enforcing a single canonical key order (`"schema"` order) with `leaf_weight = 1.0` cut SFT loss by `22%` (`0.0950 → 0.0740`).
6. **Accumulate Weight Merges in `IEEE-754 float32` and Never Ignore `mlp.down_proj` (`18%` of Model Bytes):**  
   Double-rounding small LoRA deltas (`~10⁻⁴`) via in-place `bfloat16` `mul_().add_()` degrades fine-tuned schema discipline (`-1.94%` `Ov_7`). Streaming `float32` weight accumulation directly into `200/200` per-channel `FP8` scales—including all 32 `(4096, 12288)` `mlp.down_proj` matrices (`1.61B` params)—shaved `1.50 GiB` of GDDR7 traffic with zero accuracy loss once paired with RL-stabilized weights.
7. **Data Scale vs Late-Hour Pipeline Thrashing:**  
   `~2,600` high-purity synthetic + two-teacher `Gemini-4-Neon` rows lifted live `ValAcc` from `65.6% → 68.9%` (`Image: 68.5% → 72.6%`, `Audio: 33.8% → 37.4%`), whereas reaching the `71.0%` `ValAcc` tier required scaling two-teacher consensus generation to `15K+` diverse schemas early in the day and committing calmly to one verified packaging pipeline well before the final hour.

---

## 7. Repository Layout & Reproducibility

```text
├── assets/                          # Publication-grade architecture & empirical figures (300 DPI)
│   ├── fig1_system_architecture.png
│   ├── fig2_tlca_credit_assignment.png
│   ├── fig3_empirical_ablations.png
│   ├── fig4_fp8_and_bf16_precision.png
│   └── fig5_blackwell_latency_and_gdn_floor.png
├── scripts/                         # Core training, RLVR, data synthesis & scoring engine
│   ├── sft_core.py                  # Stage-1 LoRA SFT (enable_thinking=False parity + chunked CE)
│   ├── grpo_core.py                 # Stage-2 Online GDPO & AST Span-Routed Per-Field TLCA-GRPO
│   ├── dpo_core.py                  # Offline Near-Miss Field-Diff RPO (documented negative ablation)
│   ├── gen_programmatic.py          # Exact-math invoices, bank statements, calls & email threads
│   ├── gen_payslips_prog.py         # Multi-country OCR payslip synthesizer (India / US / UK)
│   ├── gen_unseen_gemini.py         # Two-teacher consensus unseen-domain distillation (Gemini-4-Neon)
│   ├── build_r011_winner.py         # Leak-free corpus assembly & dev_hard_261_noprac builder
│   └── generate_readme_figures.py   # Reproduces Figures 3, 4, and 5 at 300 DPI
├── modal_jobs/                      # Distributed H100 training, merging, FP8 packaging & eval
│   ├── train_sft.py                 # Modal H100 Stage-1 SFT entrypoint
│   ├── train_grpo.py                # Modal H100 Stage-2 colocated-vLLM TLCA-GRPO entrypoint
│   ├── quantize_cutlass_fp8.py      # vLLM CUTLASS W8A8 / SafeFP8 / DownBf16 / W8A16 quantizer
│   ├── slot4_fast_push.py           # Single-pass exact-FP32 RL+SFT merge -> 200-L W8A8 -> HF push
│   ├── slot4_build_seven.py         # Parallel 7x H100 exact-FP32 merge & quantization suite
│   └── eval_internal_v2.py          # Parallel c=32 stock-vLLM SOB evaluator & leaderboard calibrator
├── third_party/sob/                 # Official JigsawStack / Interfaze SOB evaluator (evaluate.py)
├── docs/                            # Detailed overnight & morning research notes
│   ├── ARCHITECTURE_AND_STORY.md
│   ├── MERGE_AND_STAGE2_RESULTS.md
│   └── MORNING_PLAYBOOK_AND_RESEARCH.md
└── runs/                            # Official score.json, REPORT.md & internal calibration JSONs
```

### Reproducing Training, `TLCA-GRPO` & Final `W8A8` Packaging on Modal
```bash
# 1. Environment & SOB scorer self-test
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python scripts/selftest.py          # Verifies official SOB Draft-7 evaluator (oracle = 1.0)

# 2. Stage-1 LoRA SFT (uniform CE, unimodal schema key order, enable_thinking=False parity)
modal run modal_jobs/train_sft.py \
  --train-file data/train/sft_r011b_gold.jsonl \
  --base-model Qwen/Qwen3.5-9B \
  --run-name r011b_gold --epochs 1.0 --lr 2.5e-5 --lora-r 24 --max-len 16384 --leaf-weight 1.0

# 3. Stage-2 Critic-Free Online Per-Field TLCA-GRPO (AST span-routed token advantages)
modal run modal_jobs/train_grpo.py \
  --train-file data/train/rl_v1.jsonl \
  --base-model /ckpt/r003s_soup_9b/merged \
  --run-name r007b_tlca_grpo_9b --max-steps 80 --lr 2e-5 --lora-r 16

# 4. Single-pass Exact-FP32 RL+SFT Merge + 200-Layer W8A8 CutlassFP8 Packaging (75.13% Live Recipe)
modal run modal_jobs/slot4_fast_push.py --hub-repo Arushhh/s1-extract-v4-fast-w8a8

# 5. Parallel c=32 stock-vLLM Benchmark Evaluation
modal run modal_jobs/eval_internal_v2.py \
  --models "Arushhh/s1-extract-v4-fast-w8a8" \
  --labels "v4_fast_w8a8" \
  --bench-dir data/dev_hard_261_noprac \
  --out-json runs/repro_scoreboard.json
```

---

## Author

**Arush Sharma**  
Final-Year B.Tech ECE, IIT (ISM) Dhanbad · Research Engineer  
- GitHub: [`@Arush777`](https://github.com/Arush777)  
- Hugging Face: [`@Arushhh`](https://huggingface.co/Arushhh)
