# Stage 2 RLVR & Weight-Space Merging — Detailed Results, First-Principles Explanations & Observations

> **Date:** 13 Dec 2026 (01:35 IST)  
> **Hardware:** Modal H100 (80GB) + Modal CPU (96GB RAM for merging)  
> **Evaluation Set:** All **130 held-out official practice records** (`30 text / 70 image / 30 audio`), **0% training overlap**, scored under exact reverse-engineered challenge weights (`15.5% text / 67.6% image / 17.0% audio`) and `enable_thinking=False`, `temperature=0`, `use_structured_decoding=False`.  
> **Privacy:** Every checkpoint lives strictly privately on Modal Volume `/ckpt/<run>/merged` (zero public HF uploads).  
> **Benchmark Target:** `Interfaze-1.1-Lite` (~27B FP8): **`0.646`** Challenge Weighted (`0.970 text / 0.635 image / 0.390 audio`) @ **`25.1s`**.

---

## 1. Executive Scoreboard — All Stage-2 RL & Step-1 Merge Runs

| Run ID | Method & Exact Formula | Params | `text` (15.5%) | `image` (67.6%) | `audio` (17.0%) | **Challenge Wtd** | Unwtd Mean | Schema (130) | Latency (t/i/a) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| `r001_qwen35_9b` | Base `Qwen/Qwen3.5-9B` | 9.65B | 0.7263 | 0.5335 | 0.4040 | 0.5420 | 0.5546 | 93.8% (122) | 0.92 / 1.05 / 0.83s |
| `r003s_soup_9b` | Stage-1 Soup (`0.4·r002 + 0.6·r003`) *(Stage-2 parent)* | 8.954B | 0.8795 | 0.6292 | 0.4205 | 0.6326 | 0.6431 | 96.7% (125) | 0.55 / 0.75 / 0.53s |
| `r004_qwen35_9b_grpo` | **Stage-2A: Online GDPO / Dr. GRPO** (80 steps, `KL=0.004`) | 8.954B | 0.8846 | 0.6468 | 0.4046 | 0.6425 | 0.6453 | 97.7% (126) | 0.63 / 0.81 / 0.57s |
| `r005_field_diff_rpo_9b` | **Stage-2B: Offline Field-Diff RPO** *(negative ablation)* | 8.954B | 0.8667 | 0.6094 | 0.3971 | **0.6132** *(-1.94)* | 0.6244 | 98.3% (127) | 0.64 / 0.85 / 0.61s |
| `r006a_slerp_r4_r3s` | **Merge A: SLERP** (`0.65·r004 + 0.35·r003s`) | 8.954B | **0.8872** | 0.6488 | 0.4112 | 0.6454 | 0.6491 | 97.7% (126) | 0.63 / 0.81 / 0.57s |
| `r006b_ties_r4_r3s_anchor` | **Merge B: Base-Anchored TIES** (`W_base + 0.90·TIES(0.65·Δr004 + 0.35·Δr003s, d=0.85)`) | 8.954B | 0.8821 | **0.6573** | 0.4082 | 0.6499 | 0.6492 | 97.7% (126) | 0.61 / 0.79 / 0.53s |
| **`r006c_linear_r4_base10`** | **Merge C: WiSE-FT Base-Anchor Soup (`0.90·r004 + 0.10·Base`)** | **8.954B** | 0.8782 | 0.6537 | **0.4274** | **0.6501** | **0.6531** | **100.0% (130/130!)** | **0.61 / 0.79 / 0.54s** |
| *4B Backup track:* `r003b` | `Qwen3.5-4B` Leaf-3× SFT | 4.66B | 0.8769 | 0.5724 | 0.3875 | 0.5882 | 0.6123 | 93.7% (122) | 0.39 / 0.52 / 0.37s |
| *4B Backup track:* `r004b` | `Qwen3.5-4B` Offline Field-Diff RPO *(replicated negative ablation)* | 4.66B | 0.8615 | 0.5709 | 0.3923 | **0.5856** *(-0.26)* | 0.6082 | 90.6% (118) | 0.39 / 0.49 / 0.35s |
| *Target:* `Interfaze-1.1-Lite` | Organizer 27B FP8 reference model | ~27B | *0.970* | *0.635* | *0.390* | *0.646* | — | — | *25.1s (35× slower)* |

### Honest Gaps & Caveats First (What Still Needs Work Tomorrow Morning)
1. **Only `+0.41 pts` above `Interfaze-1.1-Lite` on pure val accuracy (`0.6501` vs `0.646`):** We passed it, and we are ~35× faster (`0.54–0.79s` vs `25.1s`), but `+0.41 pts` on 130 dev records is a thin margin — we want **`0.67–0.69+`** tomorrow for a comfortable safety cushion on the hidden private test set.
2. **`meeting / ami` is STILL below base (`0.1640` vs `0.2037`, `-3.97%`):** `r006c` cut the forgetting gap in half (`0.1183 → 0.1640`) and brought schema compliance to **15/15 (100%)**, killing all infinite loops — but base `Qwen3.5-9B` still extracts slightly cleaner open-ended phrases on AMI (`0.2037`). Our 74 freshly distilled `MeetingBank` records (`data/synthetic/meetingbank_27b_v1.jsonl`) are ready to close this tomorrow morning!
3. **`text` dipped slightly (`-0.64%`) on `r006c`** (`0.8846 → 0.8782`), and we remain `-9.2 pts` behind `Interfaze-1.1-Lite`'s `0.970` on `text` (almost entirely one-shot `qty × rate` sums on `order_thread`).
4. **`call / order_call` never fully recovered from `r004`'s `-3.57%` dip** (`0.6064` in `r003s` → `0.5707` in `r004`, `r006a`, `r006b`, `r006c`) — tomorrow's expanded online GRPO should include `order_call` prompts directly.
5. **Unseen private layouts not yet hardened:** All programmatic training data so far covers Indian financial/call layouts; tomorrow morning's paid `gemini-3.5-flash` credits will add ~100–150 brand-new layouts.

---

## 2. Complete 9-Layout Diagnostic Matrix (Exact Leaf EM & Schema Pass Count)

Format: `leaf_value_em(schema_passed)` out of `n`.

### `image` (67.6% of total score — 70 records)
| Layout | `n` | `base` | `r003s` | `r004` GRPO | `r005` RPO | `r006a` SLERP | `r006b` TIES | `r006c` Base10 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `statement / narration_table` | 20 | 0.3407 (17) | 0.5267 (20) | 0.5192 (20) | 0.5183 (20) | 0.5305 (20) | **0.5498 (20)** | 0.5388 (20) |
| `statement / debit_credit_cols` | 15 | 0.4536 (15) | 0.5318 (15) | 0.5579 (15) | 0.5515 (15) | 0.5531 (15) | 0.5544 (15) | **0.5600 (15)** |
| `invoice / classic_gst` | 13 | 0.7498 (13) | 0.7609 (12) | 0.8080 (13) | 0.7581 (13) | 0.8027 (13) | 0.8082 (13) | **0.8147 (13)** |
| `invoice / ledger_long` | 12 | 0.5924 (12) | 0.6771 (12) | 0.6913 (12) | 0.6145 (12) | 0.6913 (12) | **0.6983 (12)** | 0.6847 (12) |
| `invoice / modern` | 10 | 0.7078 (10) | 0.7785 (10) | 0.7971 (10) | 0.6974 (10) | 0.8043 (10) | **0.8055 (10)** | **0.8055 (10)** |

### `audio` (17.0% of total score — 30 records)
| Layout | `n` | `base` | `r003s` | `r004` GRPO | `r005` RPO | `r006a` SLERP | `r006b` TIES | `r006c` Base10 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `meeting / ami` | 15 | **0.2037 (13)** | 0.1311 (11) | 0.1183 (11) | 0.1438 (13) | 0.1315 (11) | 0.1256 (11) | 0.1640 (**15**) |
| `call / order_call` | 8 | 0.4938 (8) | **0.6064 (8)** | 0.5707 (8) | 0.4809 (7) | 0.5707 (8) | 0.5707 (8) | 0.5707 (8) |
| `call / support_call` | 7 | 0.7304 (7) | 0.8282 (7) | 0.8282 (7) | **0.8441 (7)** | 0.8282 (7) | 0.8282 (7) | 0.8282 (7) |

### `text` (15.5% of total score — 30 records)
| Layout | `n` | `base` | `r003s` | `r004` GRPO | `r005` RPO | `r006a` SLERP | `r006b` TIES | `r006c` Base10 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `email / order_thread` | 30 | 0.7228 (30) | 0.8811 (30) | 0.8844 (30) | 0.8678 (30) | **0.8878 (30)** | 0.8811 (30) | 0.8778 (30) |

---

## 3. Method-by-Method First-Principles Explanation & Deep Observations

### Method 1: Online On-Policy GDPO / Dr. GRPO (`r004_qwen35_9b_grpo`) — **WINNING STAGE-2 RL**
- **What it is:** Critic-free online RL (`G=8` rollouts/prompt on colocated `vllm-0.35.0`) using Dr. GRPO (`scale_rewards=False` to prevent std-dev blowup), DAPO Clip-Higher (`0.20 / 0.28`), Goldilocks prompt filtering (450 non-trivial prompts, `frac_reward_zero_std = 0`), and **GDPO decoupled 3-component rewards**:
  $$A_i = 0.35(r^{\text{schema}}_i - \bar{r}^{\text{schema}}) + 1.00(r^{\text{em}}_i - \bar{r}^{\text{em}}) + 0.25(r^{\text{prox}}_i - \bar{r}^{\text{prox}}), \quad r^{\text{prox}} = e^{-20 \cdot \text{rel\_err}}$$
- **Observed effect (`0.6326 → 0.6425`, `+0.99 pts`):**
  - Pushed `image` **`+1.76%`** (`0.6292 → 0.6468`) and achieved **`70/70` (100%) image schema** and **`30/30` (100%) text schema** in only 80 conservative steps (`KL = 0.004`).
  - Biggest single wins: `classic_gst` (`+4.70%`), `debit_credit_cols` (`+2.61%`), `modern` (`+1.86%`), `ledger_long` (`+1.42%`).
- **Observed weakness:** Because `max_prompt_len` was capped at `5120` tokens (~20K chars), long-context `meeting / ami` transcripts got zero RL updates and drifted slightly (`0.1311 → 0.1183`), while `order_call` dipped `-3.57%`.

### Method 2: Offline Near-Miss Field-Diff DPO/RPO (`r005` on 9B & `r004b` on 4B) — **CLEAN NEGATIVE ABLATION**
- **What it is:** Offline preference optimization ($\mathcal{L}_{\text{DPO}} + 0.25\,\mathcal{L}_{\text{SFT}}$) trained on 822 pairs mined from `N=8` rollouts on 970 fresh records, contrasting exact Python GT ($y^+$) against the closest imperfect rollout ($y^-$).
- **Observed effect:** **Regressed at BOTH model scales** — 9B dropped **`-1.94 pts`** (`0.6326 → 0.6132`, `-2.93` behind `r004`) and 4B dropped **`-0.26 pts`** (`0.5882 → 0.5856`).
- **First-principles diagnosis (why it failed even with an RPO anchor):**
  - On 9B, **`0 / 822` positive examples were on-policy** (none of the 8 rollouts scored `1.00` on hard OCR statements/invoices, so every $y^+$ came from off-policy Python GT while every $y^-$ came from $\pi_\theta$).
  - Optimizing the DPO margin drove `rewards/margins` to `+8.75` and `logps/rejected` down to `-69.9` — meaning the model learned to **aggressively suppress its own plausible on-policy extraction outputs** (`order_call -12.6%`, `modern -8.1%`, `ledger_long -6.3%`).
  - **Key Research Takeaway:** For exact-math System-1 extraction where rollouts rarely hit 100% strict EM, **never pair off-policy GT against on-policy near-misses in offline DPO**. Online on-policy RLVR (`r004` GDPO/GRPO) compares rollouts *drawn from the same policy* and gives dense credit without suppressing on-policy fluency.

### Method 3: SLERP Merge (`r006a_slerp_r4_r3s`: `SLERP(0.65·r004, 0.35·r003s)`)
- **What it is:** Spherical Linear Interpolation along the hypersphere connecting two fine-tuned checkpoints:
  $$W_{\text{slerp}} = \left(\frac{\sin((1-t)\Omega)}{\sin\Omega}\hat{W}_A + \frac{\sin(t\Omega)}{\sin\Omega}\hat{W}_B\right)\big((1-t)\|W_A\| + t\|W_B\|\big)$$
  Unlike naive linear averaging (which shrinks weight norms when $\Omega > 0$), SLERP preserves parameter norms cleanly.
- **Observed effect (`0.6425 → 0.6454`, `+0.29 pts`):**
  - Strictly improved **every single modality** over `r004`: `text` hit **`0.8878`** (best of all merges!), `image` climbed to `0.6488` (`narration_table +1.13%`), and `audio` recovered `+0.66%` (`0.4046 → 0.4112`).
- **Limitation:** Because *neither* parent (`r004` nor `r003s`) retained a direct pretrained base anchor, `meeting / ami` remained stuck at `11/15` schema (`0.1315`) with the same 4 long-context failures.

### Method 4: Base-Anchored TIES Task-Vector Merge (`r006b_ties_r4_r3s_anchor`)
- **What it is:** Expressed each checkpoint as a task vector $\Delta W_k = W_k - W_{\text{base}}$ (*TIES-Merging*, Yadav et al. / *To Mix or To Merge*, `arXiv:2602.12566`):
  1. **Trim:** Zero out the bottom 15% smallest-magnitude entries (`density=0.85`) of each $\Delta W_k$ to eliminate gradient noise.
  2. **Elect Sign:** Take the weighted majority sign across experts (`0.65·Δr004 + 0.35·Δr003s`).
  3. **Disjoint Merge:** Average only sign-agreeing non-zero deltas, scaled by `scale=0.90` and added back to $W_{\text{base}}$.
- **Observed effect (`0.6425 → 0.6499`, `+0.74 pts` — passed `Interfaze-1.1-Lite` `0.646`!):**
  - Achieved the **#1 ALL-TIME HIGHEST `image` SCORE (`0.6573`, `+2.23%` ABOVE 27B `Interfaze-1.1-Lite`!)** — `statement / narration_table` jumped **`+3.06%`** (`0.5192 → 0.5498`) and `invoice / ledger_long` hit **`0.6983`**!
  - *Why TIES crushed `image`:* Trimming the bottom 15% noisy delta entries denoised SFT/RL weight interference on noisy columnless OCR bank tables.
- **Observed weakness (and exact mathematical reason):**
  - Unlike `r006c`, `r006b` did **NOT** fix `meeting / ami` schema compliance (`11/15` schema, still hit `max_out_tok=2048` infinite loop!).
  - *Why?* Because TIES's disjoint-mean normalization (`agree_sum / agree_w`) re-scales surviving large deltas back up when one expert was trimmed, so the effective scale on the large SFT drift directions remained close to `~0.95–1.0×` instead of `0.90×` — diluting the base anchor on long-context attention/stop-token weights.

### Method 5: WiSE-FT Base-Anchor Linear Soup (`r006c_linear_r4_base10`: `0.90·r004 + 0.10·Base`) — **#1 OVERALL CHAMPION (`0.6501`, 130/130 SCHEMA!)**
- **What it is:** Direct weight-space interpolation between our Stage-2 online GRPO checkpoint and pretrained `Qwen/Qwen3.5-9B` (*WiSE-FT*, Wortsman et al., CVPR 2022):
  $$W_{\text{wise}} = 0.90\, W_{\text{r004}} + 0.10\, W_{\text{base}} = W_{\text{base}} + 0.90\,\Delta W_{\text{r004}}$$
- **Observed effect (`0.6425 → 0.6501`, `+0.76 pts` — #1 overall, `+0.41 pts` above `Interfaze-1.1-Lite` at 35× faster speed!):**
  - **`130 / 130 = 100.00%` SCHEMA COMPLIANCE ACROSS EVERY SINGLE RECORD IN `text`, `image`, AND `audio`!!**
  - **Cured long-context repetition loops instantly:** On `audio`, `max_out_tok` dropped from `2048` (runaway loop) → **`407`**, cutting audio batch runtime **in half (`20.5s → 9.6s`)** and jumping `meeting / ami` **`+4.57%`** (`0.1183 → 0.1640`, **`15/15` schema — even cleaner than base's `13/15`!**).
  - **Surprisingly ALSO boosted `image` (`+0.69%`, `0.6468 → 0.6537`):** Improved 4 of 5 image layouts (`narration_table +1.96%`, `classic_gst +0.67% → 0.8147`, `modern +0.84% → 0.8055`, `debit_credit_cols +0.21% → 0.5600`) by regularizing slightly over-sharpened SFT/RL logits!
- **Observed trade-off:** Minor `-0.64%` dip on `text` (`0.8846 → 0.8782`), and `meeting / ami` (`0.1640`) still has `+4%` upside left to reach/exceed base (`0.2037`).

---

## 4. Direct Actionable Insights for Tomorrow Morning (Zero Guessing)

1. **Immediate Free Test (~5 min):** Combine the two orthogonal winners — **`r006b` TIES** (best `image`: `0.6573` via 15% delta denoising) + **10% uniform base anchor** (`0.90·r006b + 0.10·Base`, or TIES at `scale=0.82`) — to test getting `0.657+` image AND `15/15` audio simultaneously (`~0.656+` before any new training!).
2. **Audit & Train on Long-Context Meetings + Longer Online GDPO/GRPO:**
   - Subagent-audit the **74 `Qwen3.5-27B-FP8` long-context `MeetingBank` records** (`data/synthetic/meetingbank_27b_v1.jsonl`) already saved on disk.
   - Run **160–200 steps of Online GDPO / Dr. GRPO** (proven `+0.99` in just 80 steps!) on our **970 fresh unseen `rl_fresh_pool.jsonl`** + `order_call` replay + audited long-context meetings (raising `max_prompt_len` to `10240`), then apply **WiSE-FT 10% base anchor / TIES** on top!
3. **11:00 AM Check-In (Paid `gemini-3.5-flash`):** Generate ~100–150 brand-new unseen document layouts for private-test generalization insurance; verify stripped `8.954B` & FP8 rules; submit first safety entry only after Arush confirms.
4. **15:30 IST Final Submission Run:** Mix the 130 practice records (`--allow-practice`) into our proven winning recipe (`Leaf-Weighted SFT + Online GDPO/Dr. GRPO + WiSE-FT Base-Anchored Merge`), keeping our previous best live on the leaderboard as backup.
