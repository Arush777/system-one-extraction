"""Runs ON a Jarvislabs GPU instance (started by jarvislabs/train.sh).
Same recipe as Modal: scripts/sft_core.py. Pushes merged weights to a PUBLIC HF repo
immediately, because Jarvislabs deletes all data if the wallet ever hits zero.
"""
import argparse
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

from dotenv import load_dotenv  # noqa: E402

load_dotenv(ROOT / ".env")  # HF_TOKEN comes from your .env (synced to YOUR instance only)
os.environ.setdefault("HF_HUB_ENABLE_HF_TRANSFER", "1")

from sft_core import train_sft  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("--train-file", required=True)
ap.add_argument("--base-model", default="Qwen/Qwen3-4B-Instruct-2507")
ap.add_argument("--hub-repo", default="")
ap.add_argument("--run-name", default="sft")
ap.add_argument("--epochs", type=float, default=2.0)
ap.add_argument("--lr", type=float, default=1e-4)
ap.add_argument("--lora-r", type=int, default=32)
ap.add_argument("--max-len", type=int, default=16384)
ap.add_argument("--max-steps", type=int, default=0)
a = ap.parse_args()

if a.hub_repo and not os.getenv("HF_TOKEN"):
    sys.exit("HF_TOKEN missing: add it to .env before training with --hub-repo")

rows = [json.loads(line) for line in open(ROOT / a.train_file) if line.strip()]
print(f"{len(rows)} training rows -> {a.base_model}", flush=True)
result = train_sft(rows, a.base_model, f"/home/ckpt/{a.run_name}", epochs=a.epochs, lr=a.lr, lora_r=a.lora_r,
                   max_len=a.max_len, max_steps=a.max_steps, hub_repo=a.hub_repo, run_name=a.run_name)
print(json.dumps(result, indent=2, default=str))
