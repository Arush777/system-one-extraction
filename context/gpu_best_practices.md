# GPU Best Practices (Mandatory Checklist Before Any GPU Job)

Applies to **Modal** (H100 / L40S / RTX PRO 6000) and **Jarvislabs** (RTX PRO 6000 `IN1`, H100/A100 `IN2`). Read before writing or launching any training, GRPO, or vLLM job.

---

## 1. SFT Training Maximization (H100 / A100 / Blackwell)

1. **Precision & TF32:**
   - Always use `bf16=True` (never fp16 on Ampere/Hopper/Blackwell).
   - Enable TF32 for matmuls/cuDNN (`torch.backends.cuda.matmul.allow_tf32 = True`, `torch.backends.cudnn.allow_tf32 = True`).
2. **Fused Kernels & Attention (Massive VRAM + Speed Win for 16K–32K Context):**
   - **Fused Cross-Entropy (`liger-kernel`):** Qwen3/Qwen3.5 have huge vocabularies (~152K–248K). Standard cross-entropy materializes `[B, L, V]` fp32 logits (~10 GB+ at 16K tokens). Enable `use_liger_kernel=True` in TRL `SFTConfig` (install `liger-kernel`) to cut peak VRAM 40–60% and speed up training ~20–30%.
   - **Attention:** Use `flash_attention_2` (when available on Hopper/Blackwell) or PyTorch `sdpa` (Flash/MemEfficient kernel). Never fall back to eager attention.
3. **Eliminate Pad-Token Waste:**
   - Our contexts range from 750 chars (~200 tok) to 58K chars (~15K tok).
   - Always enable `group_by_length=True` (or `packing=True` with FlashAttention-2 padding-free varlen) so short invoices aren't padded to 16K tokens alongside a long meeting transcript.
4. **Saturate Tensor Cores Without OOM:**
   - Scale `per_device_train_batch_size` up (2–4+ with Liger/packing) and adjust `gradient_accumulation_steps` to keep effective batch size ~8–16, rather than leaving `bs=1` if VRAM is half empty.
   - Use `optim="adamw_torch_fused"`, `dataloader_num_workers=4`, `dataloader_pin_memory=True`.
   - Use `gradient_checkpointing=True` with `gradient_checkpointing_kwargs={"use_reentrant": False}` (faster & LoRA-safe).
5. **Fast I/O & Caching:**
   - Always set `HF_HUB_ENABLE_HF_TRANSFER=1`.
   - Keep Modal persistent volume mounted at `/root/.cache/huggingface` so 18 GB base weights download once across all runs.
6. **Always Smoke-Test First (`--max-steps 5`):**
   - Before any real training run, run 5 steps (~60s, cents) to verify:
     - exact chat-template parity (`enable_thinking=False` matches vLLM eval),
     - completion-only loss masking (non-zero loss only on assistant JSON tokens),
     - peak VRAM & tokens/sec (no OOM, high GPU util).

---

## 2. GRPO / RLVR Maximization

1. **Fast Rollouts via vLLM:** Never use naive Hugging Face `.generate()` for GRPO rollouts on 8B–9B models — use TRL `GRPOTrainer` with `use_vllm=True` (colocated vLLM engine) so generating $K=4\text{–}8$ completions per prompt runs at full Tensor Core speed.
2. **Focus RL Budget on High-Value Medium Contexts:** Run GRPO on hard computed-field prompts (emails, invoices, bank statements, calls: ~1K–4K tokens) where rollouts are blazing fast and exact verifiable rewards (SOB schema gate + `leaf_value_em`) give the biggest accuracy jump per GPU-minute.

---

## 3. vLLM Serving & Evaluation Maximization

1. **Server Flags for High Throughput & Low Latency:**
   - Always enable `--enable-prefix-caching` (every request shares the exact same `SYSTEM_PROMPT`).
   - Set `--gpu-memory-utilization 0.92` and `--enable-chunked-prefill` / `--max-num-batched-tokens 16384`.
   - On **RTX PRO 6000 Blackwell** (native FP8 Tensor Cores), benchmark **FP8 (W8A8)** vs BF16 if organizers accept FP8 checkpoints (~1.5–2× faster decode, <0.3% accuracy drop).
2. **Client Concurrency (`scripts/predict.py`):**
   - Drive vLLM with `--workers 16` to `32` so continuous batching saturates the GPU (running `130` dev examples in ~20–40 seconds instead of minutes of idle GPU time).
   - **Important:** When measuring *single-request E2E latency* (for the 10% speed score), also measure with `--workers 1` or check how organizers batch requests!

---

## 4. Cost & Data Safety Hygiene

- **Stop servers immediately after scoring:** `modal app stop s1-serve` / `python jarvislabs/jl_helper.py stop`.
- **Jarvislabs zero-wallet rule:** Always push merged weights straight to Hugging Face before pausing/destroying — never leave checkpoints only on Jarvislabs disk.
- **Keep weights ≤9B & public** on HF (`Arushhh/s1-extract-r00N` per run; `Arushhh/s1-extract-best` only when beating the best dev score).
