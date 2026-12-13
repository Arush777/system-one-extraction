"""Serve a Hugging Face or private Modal /ckpt model with vLLM on Modal (OpenAI-compatible API).

Uses our exact cached vLLM 0.35.0 image (0s build!) and passes
`--default-chat-template-kwargs '{"enable_thinking": false}'` so external
OpenAI-compatible clients (e.g. EvalRouter) run in true System-1 non-thinking mode.

Deploy:
    MODEL_ID=/ckpt/r006c_linear_r4_base10/merged SERVE_GPU=H100 modal deploy modal_jobs/serve_vllm.py
Stop immediately when done (zero idle burn!):
    modal app stop s1-serve
"""
import json
import os
import subprocess

import modal

MODEL_ID = os.environ.get("MODEL_ID", "/ckpt/r006c_linear_r4_base10/merged")
SERVED_NAME = os.environ.get("SERVED_NAME", "r006c-qwen35-9b")
GPU = os.environ.get("SERVE_GPU", "H100")
MAX_MODEL_LEN = int(os.environ.get("MAX_MODEL_LEN", "32768"))
EXTRA_VLLM_ARGS = os.environ.get("EXTRA_VLLM_ARGS", "")

# IDENTICAL image definition to eval_vllm.py / filter_goldilocks.py -> 0s cached build!
image = (
    modal.Image.debian_slim(python_version="3.12")
    .pip_install("vllm", "transformers", "jsonschema", "huggingface_hub[hf_transfer]")
    .env({
        "HF_HUB_ENABLE_HF_TRANSFER": "1",
        "VLLM_WORKER_MULTIPROC_METHOD": "spawn",
        "MODEL_ID": MODEL_ID,
        "SERVED_NAME": SERVED_NAME,
        "MAX_MODEL_LEN": str(MAX_MODEL_LEN),
        "EXTRA_VLLM_ARGS": EXTRA_VLLM_ARGS,
    })
)
hf_cache = modal.Volume.from_name("s1-hf-cache", create_if_missing=True)
ckpts = modal.Volume.from_name("s1-checkpoints", create_if_missing=True)
SERVE_APP_NAME = os.environ.get("SERVE_APP_NAME", "s1-serve")
app = modal.App(SERVE_APP_NAME)


@app.function(
    image=image,
    gpu=GPU,
    volumes={"/root/.cache/huggingface": hf_cache, "/ckpt": ckpts},
    secrets=[modal.Secret.from_name("huggingface")],
    timeout=45 * 60,
    scaledown_window=180,  # shuts down after 3 idle minutes; also stop explicitly with `modal app stop s1-serve`!
)
@modal.concurrent(max_inputs=32)
@modal.web_server(port=8000, startup_timeout=20 * 60)
def serve():
    cmd = [
        "vllm", "serve", os.environ["MODEL_ID"],
        "--served-model-name", os.environ["SERVED_NAME"],
        "--host", "0.0.0.0", "--port", "8000",
        "--max-model-len", os.environ["MAX_MODEL_LEN"],
        "--gpu-memory-utilization", "0.90",
        "--enable-prefix-caching",
        "--enable-chunked-prefill",
        "--max-num-batched-tokens", "16384",
        "--default-chat-template-kwargs", json.dumps({"enable_thinking": False}),
        "--trust-remote-code",
    ]
    extra = os.environ.get("EXTRA_VLLM_ARGS", "").strip()
    if extra:
        import shlex
        cmd.extend(shlex.split(extra))
    subprocess.Popen(cmd)
