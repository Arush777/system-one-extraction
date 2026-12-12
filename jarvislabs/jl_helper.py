"""Jarvislabs helper for this project (uses the official `jarvislabs` SDK + `jl` CLI).

  python jarvislabs/jl_helper.py status            balance, grants, our instances
  python jarvislabs/jl_helper.py check             1-minute GPU test on an L4, then destroys it (~cents)
  python jarvislabs/jl_helper.py serve <hf-model>  vLLM on an RTX PRO 6000 (the evaluation GPU), prints the URL
  python jarvislabs/jl_helper.py url               print the serving URL again
  python jarvislabs/jl_helper.py stop              pause the serving instance (stops GPU billing)
  python jarvislabs/jl_helper.py cleanup           destroy all PAUSED s1-* instances (asks first)

Then score exactly like with Modal:
  export VLLM_API_KEY=$(cat jarvislabs/.serve_key)
  python scripts/predict.py --run r00N_x --model <hf-model> --base-url <URL>/v1

NOT YET RUN END-TO-END (needs Jarvislabs credit). If the URL never answers, open the instance
in the Jarvislabs dashboard, or: jl run logs <run_id>.
"""
from __future__ import annotations

import os
import secrets
import shutil
import subprocess
import sys
import time
import urllib.request
from pathlib import Path

from jarvislabs import Client

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
SERVE_NAME = "s1-serve"
SERVE_GPU = os.getenv("SERVE_GPU", "RTX-PRO6000")  # region IN1; same GPU the organisers evaluate on
PORT = "8000"
KEY_FILE = HERE / ".serve_key"
JL = shutil.which("jl") or str(ROOT / ".venv" / "bin" / "jl")


def ours(client):
    return [i for i in client.instances.list() if (i.name or "").startswith("s1-")]


def port_url(inst) -> str | None:
    """Same mapping the jl CLI uses: endpoints[0] is port 6006, then one per --http-ports entry."""
    ports = [p.strip() for p in (inst.http_ports or "").split(",") if p.strip()]
    eps = list(inst.endpoints or [])
    for port, ep in zip(ports, eps[1:]):
        if port == PORT:
            return ep.rstrip("/")
    return None


def status(client) -> None:
    b = client.account.balance()
    print(f"balance: {b.balance}   grants (event credits show here): {b.grants}")
    for i in ours(client):
        print(f"  {i.machine_id}  {i.name:20s} {i.status:10s} {i.gpu_type}  cost={i.cost}  url={port_url(i)}")


def check() -> None:
    subprocess.run([JL, "run", "--gpu", "L4", "--destroy", "--yes", "--name", "s1-check", "--", "nvidia-smi"], check=True)


def serve(client, model: str) -> None:
    key = KEY_FILE.read_text().strip() if KEY_FILE.exists() else secrets.token_urlsafe(24)
    KEY_FILE.write_text(key)
    existing = [i for i in ours(client) if i.name == SERVE_NAME]
    if existing and existing[0].status == "Paused":
        inst = client.instances.resume(existing[0].machine_id)
    elif existing:
        inst = existing[0]
    else:
        print(f"creating {SERVE_NAME} on {SERVE_GPU} (takes a minute)...")
        inst = client.instances.create(gpu_type=SERVE_GPU, storage=100, name=SERVE_NAME, http_ports=PORT)
    mid = inst.machine_id
    # vLLM runs as a background managed run on that instance (survives this script exiting).
    cmd = (f"pip install -q vllm && vllm serve {model} --served-model-name {model} --host 0.0.0.0 --port {PORT} "
           f"--api-key {key} --max-model-len {os.getenv('MAX_MODEL_LEN', '32768')} "
           f"--gpu-memory-utilization 0.92 --enable-prefix-caching --enable-chunked-prefill "
           f"--max-num-batched-tokens 16384 --trust-remote-code")
    subprocess.run([JL, "run", "--on", str(mid), "--no-follow", "--", "sh", "-lc", cmd], check=True)
    url = port_url(client.instances.get(mid))
    print(f"instance {mid}; waiting for vLLM at {url} (first start installs vLLM + downloads weights: 5-15 min)")
    for _ in range(120):
        try:
            req = urllib.request.Request(f"{url}/v1/models", headers={"Authorization": f"Bearer {key}"})
            if urllib.request.urlopen(req, timeout=10).status == 200:
                print(f"\nREADY  base URL: {url}/v1   (key in jarvislabs/.serve_key)")
                return
        except Exception:
            pass
        print(".", end="", flush=True)
        time.sleep(15)
    print(f"\nnot ready after 30 min; check `jl list` / `jl run logs`. Instance {mid} is still running (billing!).")


def main() -> None:
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    cmd = sys.argv[1]
    if cmd == "check":
        return check()
    client = Client()
    if cmd == "status":
        status(client)
    elif cmd == "serve":
        if len(sys.argv) < 3:
            sys.exit("usage: jl_helper.py serve <hf-model-id>")
        serve(client, sys.argv[2])
    elif cmd == "url":
        for i in ours(client):
            if i.name == SERVE_NAME:
                print(f"{port_url(i)}/v1  ({i.status})")
    elif cmd == "stop":
        for i in ours(client):
            if i.name == SERVE_NAME and i.status == "Running":
                client.instances.pause(i.machine_id)
                print(f"paused {i.machine_id}")
    elif cmd == "cleanup":
        paused = [i for i in ours(client) if i.status == "Paused"]
        for i in paused:
            print(f"  {i.machine_id} {i.name}")
        if paused and input("Destroy these paused instances and their disks? (yes/no) ").strip() == "yes":
            for i in paused:
                client.instances.destroy(i.machine_id)
                print(f"destroyed {i.machine_id}")
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main()
