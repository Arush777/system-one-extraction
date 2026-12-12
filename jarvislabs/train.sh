#!/usr/bin/env bash
# Train on a FRESH Jarvislabs GPU with the shared recipe, push to HF, then PAUSE the instance.
#   jarvislabs/train.sh <run-name> <train-file> <hub-repo> [extra train_jl.py args...]
# e.g.
#   jarvislabs/train.sh r002 data/train/sft_v1.jsonl arush/s1-extract-r002 --base-model Qwen/Qwen3-4B-Instruct-2507 --epochs 2
#   jarvislabs/train.sh r002smoke data/train/sft_v1.jsonl "" --max-steps 5          # smoke test, no push
# GPU defaults to H100 (region IN2). Override: GPU=A100-80GB jarvislabs/train.sh ...
set -euo pipefail
cd "$(dirname "$0")/.."
RUN="$1"; TRAIN_FILE="$2"; HUB="${3:-}"; shift 3 || true
GPU="${GPU:-H100}"
JL="${JL:-$(command -v jl || echo .venv/bin/jl)}"
[ -f "$TRAIN_FILE" ] || { echo "no such train file: $TRAIN_FILE"; exit 1; }

# Uploads this whole folder (minus .venv/.git), installs deps, runs, streams logs, pauses when done.
"$JL" run . --script jarvislabs/train_jl.py --gpu "$GPU" --storage 100 --name "s1-train-$RUN" \
  --requirements jarvislabs/requirements-train.txt --pause --yes \
  -- --train-file "$TRAIN_FILE" --hub-repo "$HUB" --run-name "$RUN" "$@"
echo "Done. The instance is paused (small storage cost). Destroy it when the weights are safely on HF:"
echo "  python jarvislabs/jl_helper.py cleanup"
