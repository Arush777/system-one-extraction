# Extended First-Principles Derivations & Granular Ablation Tables

Companion technical note to the main [`README.md`](../README.md) containing the full per-layout matrices, 6-way `FP8` kernel benchmarks, zero-overlap OOD tables, and mathematical derivations.

---

## 1. Offline Off-Policy Near-Miss DPO/RPO Collapse (`r005` & `r004b`)

On 25–40 leaf OCR financial ledgers, `0 / 822` on-policy rollouts (`N = 8` per prompt) achieved `1.00` exact match. Pairing off-policy Python ground truth (`y+`) against the closest on-policy rollout (`y-`) optimizes:

$$
\mathcal{L}_{\text{DPO}}(\theta) = -\log \sigma\left(\beta \log \frac{\pi_\theta(y^+ \mid x)}{\pi_{\text{ref}}(y^+ \mid x)} - \beta \log \frac{\pi_\theta(y^- \mid x)}{\pi_{\text{ref}}(y^- \mid x)}\right)
$$

Because `y-` lies in the high-density region of the current policy (often `95%` accurate except for one arithmetic field), maximizing this margin drove `rewards/margins` to `+8.75` and `log pi_theta(y- | x)` down to `-69.9`, suppressing plausible on-policy generation (`-1.94` pts on `9B`, `-0.26` pts on `4B`).

---

## 2. Per-Field Token-Level Credit Assignment (`TLCA-GRPO`)

Instead of broadcasting one sequence scalar across 300 JSON tokens, [`scripts/grpo_core.py`](../scripts/grpo_core.py) parses each rollout via a recursive-descent JSON AST parser (`parse_json_leaf_spans`) to map every leaf path `f` to its exact BPE token span `span(f)`.

Numeric leaves receive smooth exponential proximity shaping prior to exact match:

$$
r_{i,f} = \mathbf{1}(v_{i,f} = v_f^*) + 0.30\,\mathbf{1}(v_{i,f} \neq v_f^*)\exp\left(-20 \cdot \min\left(5,\; \frac{|v_{i,f} - v_f^*|}{\max(|v_f^*|, 1)}\right)\right)
$$

Token-level Dr. GRPO advantages (`scale_rewards=False`) isolate value credit from structural syntax credit:

$$
A_{i,t} = \begin{cases} \left(r_{i,f} - \frac{1}{G}\sum_{j=1}^{G} r_{j,f}\right) + 0.30\left(s_i^{\text{strict}} - \bar{s}^{\text{strict}}\right), & t \in \text{span}(f) \\ 0.35\left(r_i^{\text{schema}} - \bar{r}^{\text{schema}}\right), & t \in \mathcal{T}_{\text{syntax}} \end{cases}
$$

---

## 3. Batched `vLLM` Latency Physics on Blackwell `sm_120`

Under batched offline evaluation (`llm.generate(prompts)` on an NVIDIA RTX PRO 6000 Blackwell, `96 GB GDDR7`, `~1.8 TB/s`), average end-to-end latency decomposes into Tensor-Core-bound prefill and memory-bandwidth + recurrence-bound decode:

$$
T_{\text{E2E}} = T_{\text{prefill}}(L_{\text{in}}) + L_{\text{out}} \times \left(\frac{\text{Bytes}_{\text{weights}}}{\text{BW}_{\text{GDDR7}}} + T_{\text{GDN\_recurrence}}\right)
$$

Shifting the exact IEEE-754 `float32` merge from `0.35 * W_RL + 0.65 * W_SFT` (Slot #3, `11.2 s`) to `0.62 * W_RL + 0.38 * W_SFT` + `200/200` `CutlassFP8` linear layers (Slot #4, `10.2 s`) simultaneously cut `L_out` by ~20% (eliminating verbose optional nulls and `2048`-token tail stragglers) and shrank `Bytes_weights` from `11.75 GiB` to `10.25 GiB` by quantizing all 32 `(4096, 12288)` `mlp.down_proj` matrices (`1.61B` params = `18%` of the 9B model).

---

## 4. Per-Layout Granular Matrix on `130-Dev` (`0%` Overlap)

Format: `leaf_value_em (schema_passed / n)`.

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

## 5. 6-Way `FP8` Quantization & Blackwell Kernel Study (`dev_hard_296` @ `c=32`, Stock `vLLM`)

| Packaging Variant | Precision | Size (`GiB`) | `vLLM` Kernel Backend | `ValAcc` (`T / I / A`) | `Schema` | `Ov_7` | `H100_c32` | `IFZ_c32` | Blackwell `sm_120` Status |
|---|---|---:|---|---:|---:|---:|---:|---:|---|
| `r007d_bf16` *(Slot #2)* | `W16A16` | `16.68` | `cuBLAS` | `66.1%` (`81.5/68.4/43.2`) | **`98.46%`** | **`77.50%`** | `6.43 s` | `12.70 s` | Passed (`73.39%` Live) |
| `Block-[128,128] FP8` | `W8A8` block | `10.24` | Triton fallback | `64.5%` (`81.0/66.5/41.9`) | `96.83%` | `75.93%` | `9.32 s` | `17.78 s` | Slow without `DeepGEMM` |
| `W8A16_MarlinFP8` | `W8A16` | `10.25` | H100 `Marlin` / `sm_120` `humming` | **`66.6%`** (`81.5/69.4/42.1`) | `97.76%` | `77.29%` | `6.14 s` | `11.83 s` | **Crashed (`NVRTC exit 1`)** |
| `SmoothSwiGLU_W8A8` | `W8A8` (`200-L`) | `10.25` | `CutlassFP8ScaledMM` | `65.3%` (`82.2/67.4/41.7`) | `95.62%` | `75.64%` | `5.18 s` | `10.23 s` | `-1.5%` schema (ignores `RMSNorm` gain) |
| `SafeFP8_W8A8` | `W8A8` (`24 GDN` `bf16`) | `11.60` | `CutlassFP8ScaledMM` | `65.8%` (`81.5/68.6/40.9`) | `96.86%` | `76.55%` | `5.69 s` | `10.73 s` | Safe on `sm_120` |
| `DownBf16_W8A8` | `W8A8` (`168-L`) | `11.75` | `CutlassFP8ScaledMM` | `65.7%` (`81.9/68.1/42.0`) | **`97.11%`** | **`76.60%`** | `5.43 s` | `10.73 s` | Passed (`Slot #3: 74.26%`) |
| **`200-L CutlassFP8` (`v4-fast`)** | **`W8A8` (`200-L` + `0.62·RL`)** | **`10.25`** | **`CutlassFP8ScaledMM`** | **`68.9%` Live** | **`~97.6%`** | **`76.14%` Live** | **`~5.1 s`** | **`10.20 s` Live** | **Passed (`Slot #4: 75.13%`)** |

---

## 6. Zero-Overlap `dev_hard_261_noprac` Final Shootout

| Model Checkpoint | Lineage | `ValAcc` | `Text` | `Image` | `Audio` | `Schema` | `Bench Ov_7` | Finding |
|---|---|---:|---:|---:|---:|---:|---:|---|
| `r006c_bf16` *(Slot #1)* | `0.90·r004 + 0.10·Base` | `66.21%` | `80.84%` | `68.37%` | `44.51%` | `97.27%` | `76.98%` | Live LB = `72.86%` (`13.2s`) |
| `r007d_bf16` *(Slot #2)* | `TLCA-GRPO` + `WiSE-10` | `66.73%` | `80.98%` | `69.07%` | `44.71%` | **`98.30%`** | **`77.85%`** | Live LB = `73.39%` (`12.7s`) |
| `r011b_Raw_MarlinFP8` | `1,828` Gold rows on `r007d` | `67.34%` | `81.05%` | **`70.34%`** | `43.17%` | `96.76%` | `77.65%` | `+1.27%` OOD Image |
| `r011b_WiSE20` *(Broken `bf16`)* | In-place `bf16` `0.80·r11b + 0.20·r7d` | `66.75%` | `80.46%` | `70.10%` | `41.26%` | *`93.86%`* | *`75.71%`* | Double-`bf16` rounding crash (`-1.94%`) |
| `r011d_4B_Unimodal_W8A8` | `Qwen3.5-4B` unimodal + `W8A8` | `61.70%` | `78.88%` | `64.99%` | `33.23%` | `92.18%` | `72.76%` | `8.63 s` — `24 GDN` layers cap 4B speed |
| **`s4_FP32_b65_d35_W8A8` *(Slot #3)*** | Exact-`FP32` `0.65·r11b + 0.35·r7d` | **`67.40%`** | `80.80%` | `69.80%` | **`46.10%`** | `95.80%` | `76.89%` | **Live LB = `74.26%` (`11.2s`)** |
| **`v4-fast-w8a8` *(Slot #4)*** | Exact-`FP32` `0.62·r7d + 0.38·r11b` (`200-L`) | **`68.90%` Live** | **`87.4%`** | **`72.6%`** | **`37.4%`** | **`~97.6%`** | **`76.14%` Live** | **Live LB = `75.13%` (`10.2s`)** |
