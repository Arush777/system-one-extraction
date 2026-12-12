"""Serve a Hugging Face model with vLLM on Modal (OpenAI-compatible API).
Mirrors how the organisers run your weights (vLLM, single GPU).

Deploy (prints a URL like https://<workspace>--s1-serve-serve.modal.run):
    MODEL_ID=Qwen/Qwen3-4B-Instruct-2507 modal deploy modal_jobs/serve_vllm.py
Then:
    python scripts/predict.py --run r001_base --model $MODEL_ID --base-url <URL>/v1
Stop paying when done:
    modal app stop s1-serve

NOT YET RUN END-TO-END: first deploy is the smoke test. If vLLM fails to start,
read `modal app logs s1-serve`.
"""
import os
import subprocess

import modal

MODEL_ID = os.environ.get("MODEL_ID", "Qwen/Qwen3-4B-Instruct-2507")
GPU = os.environ.get("SERVE_GPU", "L40S")  # evaluation uses an RTX PRO 6000 (96 GB); use it if your Modal plan lists it
MAX_MODEL_LEN = int(os.environ.get("MAX_MODEL_LEN", "32768"))

image = (
    modal.Image.debian_slim(python_version="3.12")
    .pip_install("vllm", "huggingface_hub[hf_transfer]")
    .env({"HF_HUB_ENABLE_HF_TRANSFER": "1", "MODEL_ID": MODEL_ID, "MAX_MODEL_LEN": str(MAX_MODEL_LEN)})
)
hf_cache = modal.Volume.from_name("s1-hf-cache", create_if_missing=True)
app = modal.App("s1-serve")


@app.function(
    image=image,
    gpu=GPU,
    volumes={"/root/.cache/huggingface": hf_cache},
    timeout=60 * 60,
    scaledown_window=5 * 60,  # shuts down after 5 idle minutes so credits aren't burned
)
@modal.concurrent(max_inputs=32)
@modal.web_server(port=8000, startup_timeout=20 * 60)
def serve():
    cmd = [
        "vllm", "serve", os.environ["MODEL_ID"],
        "--served-model-name", os.environ["MODEL_ID"],
        "--host", "0.0.0.0", "--port", "8000",
        "--max-model-len", os.environ["MAX_MODEL_LEN"],
        "--gpu-memory-utilization", "0.92",
        "--enable-prefix-caching",
        "--enable-chunked-prefill",
        "--max-num-batched-tokens", "16384",
        "--trust-remote-code",
    ]
    subprocess.Popen(" ".join(cmd), shell=True)
