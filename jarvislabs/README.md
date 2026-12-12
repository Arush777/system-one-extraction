# Jarvislabs: the second GPU provider (standby for Modal)

Same training recipe as Modal (`scripts/sft_core.py`), same scoring (`scripts/predict.py` + `scripts/score.py`).
Pick whichever provider has credit / free GPUs at the moment.

| | Modal | Jarvislabs |
|---|---|---|
| Credit | $251 (showing now) | $300 for attendees (expected after check-in) |
| Train | `modal run modal_jobs/train_sft.py ...` | `jarvislabs/train.sh <run> <train-file> <hf-repo> ...` |
| Serve for scoring | `MODEL_ID=... modal deploy modal_jobs/serve_vllm.py` | `python jarvislabs/jl_helper.py serve <hf-model>` |
| GPU test | `modal run modal_jobs/hello_gpu.py` | `python jarvislabs/jl_helper.py check` |
| Stop billing | `modal app stop s1-serve` | `python jarvislabs/jl_helper.py stop` |
| Special | scales to zero by itself | has the **RTX PRO 6000** = the exact evaluation GPU → real speed numbers |

## Facts (docs.jarvislabs.ai, 12 Dec 2026)
- CLI `jl` (package `jarvislabs`, installed in `.venv`). Token from jarvislabs.ai/settings/api-keys, saved by `jl setup`.
- Billing per second; paused instances only pay storage. Cards only (Stripe), no UPI.
- Regions: **IN1 = RTX-PRO6000**, **IN2 = L4, A100, A100-80GB, A30, H100, H200**. `jl gpus` shows live prices and availability.
- ⚠️ **If the wallet reaches zero, every instance and its data is deleted for good.** `train_jl.py` pushes weights to Hugging Face
  right after training, and nothing important should live only on Jarvislabs.
- `jl run . --script ...` uploads this folder **including `.env`** to your own instance (that is how `HF_TOKEN` gets there).

## Commands
```bash
source .venv/bin/activate
python jarvislabs/jl_helper.py status                          # balance + grants + our instances
python jarvislabs/jl_helper.py check                           # ~1 min on an L4, then destroyed
jarvislabs/train.sh r002smoke data/train/sft_v1.jsonl "" --max-steps 5              # smoke test, no push
jarvislabs/train.sh r002 data/train/sft_v1.jsonl <hf-user>/s1-extract-r002 --epochs 2
python jarvislabs/jl_helper.py serve <hf-user>/s1-extract-r002  # prints <URL>
export VLLM_API_KEY=$(cat jarvislabs/.serve_key)
python scripts/predict.py --run r002 --model <hf-user>/s1-extract-r002 --base-url <URL>/v1
python scripts/score.py --run r002
python jarvislabs/jl_helper.py stop                            # ALWAYS when done
```
