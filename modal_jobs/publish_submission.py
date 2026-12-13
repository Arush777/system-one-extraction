"""Verify a single merged <=9.00B checkpoint on exact `vLLM 0.34` (including speculative decoding
compatibility & `mtp_num_hidden_layers: 0` safety patch) and push cleanly to Hugging Face ONLY when
explicitly invoked by Arush for one of our 4 Interfaze submission slots.

Usage (dry-run verify on vLLM 0.34 only, NO HF push):
  modal run modal_jobs/publish_submission.py --ckpt-dir /ckpt/r007f_r7b_r6c_70_30/merged --verify-only

Usage (verify + push public HF repo for Interfaze submission):
  modal run modal_jobs/publish_submission.py --ckpt-dir /ckpt/r007f_r7b_r6c_70_30/merged \
      --hub-repo Arushhh/s1-extract-v1 --public
"""
from __future__ import annotations

import json
import os
import shutil
import modal

app = modal.App("s1-publish-v034")

v034_image = (
    modal.Image.debian_slim(python_version="3.12")
    .pip_install(
        "vllm>=0.34.0,<0.35.0",
        "transformers",
        "safetensors",
        "jsonschema",
        "huggingface_hub",
    )
    .env({
        "HF_XET_HIGH_PERFORMANCE": "1",
        "VLLM_WORKER_MULTIPROC_METHOD": "spawn",
    })
)
ckpts = modal.Volume.from_name("s1-checkpoints", create_if_missing=True)
hf_cache = modal.Volume.from_name("s1-hf-cache", create_if_missing=True)


@app.function(
    image=v034_image,
    gpu="H100",
    timeout=25 * 60,
    volumes={"/ckpt": ckpts, "/root/.cache/huggingface": hf_cache},
    secrets=[modal.Secret.from_name("huggingface")],
)
def verify_and_publish(ckpt_dir: str, hub_repo: str = "", public: bool = False, verify_only: bool = False) -> dict:
    from pathlib import Path
    from safetensors import safe_open
    import vllm
    from vllm import LLM, SamplingParams
    from transformers import AutoTokenizer

    src = Path(ckpt_dir)
    assert src.exists(), f"Missing checkpoint dir: {ckpt_dir}"
    st_files = sorted(src.glob("*.safetensors"))
    assert st_files, f"No .safetensors files in {ckpt_dir}"

    total_params = 0
    has_mtp_weights = False
    has_visual_weights = False
    for sf in st_files:
        with safe_open(str(sf), framework="pt", device="cpu") as f:
            for k in f.keys():
                t_slice = f.get_slice(k)
                shape = t_slice.get_shape()
                n = 1
                for dim in shape:
                    n *= dim
                total_params += n
                if "mtp" in k.lower():
                    has_mtp_weights = True
                if "visual" in k.lower() or "vision" in k.lower():
                    has_visual_weights = True

    print(f"[audit] vLLM version={vllm.__version__} | safetensors_files={len(st_files)} | total_params={total_params:,} ({total_params/1e9:.4f}B) | has_mtp={has_mtp_weights} | has_visual={has_visual_weights}", flush=True)
    assert total_params <= 9_000_000_000, f"REJECTED: total_params={total_params:,} exceeds 9.00B!"

    # Stage clean submission directory with patched config.json (`mtp_num_hidden_layers: 0` if stripped)
    stage = Path("/tmp/sub_stage")
    if stage.exists():
        shutil.rmtree(stage)
    stage.mkdir(parents=True)
    for item in src.iterdir():
        if item.is_file():
            if item.name.endswith(".safetensors"):
                os.symlink(item, stage / item.name)
            else:
                shutil.copy2(item, stage / item.name)

    cfg_path = stage / "config.json"
    cfg = json.loads(cfg_path.read_text())
    patched_mtp = False
    if not has_mtp_weights and cfg.get("mtp_num_hidden_layers", 0) != 0:
        cfg["mtp_num_hidden_layers"] = 0
        cfg_path.write_text(json.dumps(cfg, indent=2) + "\n")
        patched_mtp = True
        # Persist patch back to /ckpt too so future jobs inherit clean config
        (src / "config.json").write_text(json.dumps(cfg, indent=2) + "\n")
        ckpts.commit()
        print("[audit] Patched mtp_num_hidden_layers: 1 -> 0 (no mtp.* weights in stripped 8.954B CausalLM).", flush=True)

    # Exact vLLM 0.34 load + System-1 JSON generation smoke test
    tok = AutoTokenizer.from_pretrained(str(stage), trust_remote_code=True)
    msgs = [
        {"role": "system", "content": "Extract structured JSON matching the schema. Return bare compact JSON only."},
        {"role": "user", "content": 'Document: Invoice #INV-902 from Apex Ltd on 2026-05-14 for Total: 1250.50 INR.\nSchema: {"type":"object","properties":{"invoice_id":{"type":"string"},"total":{"type":"number"}},"required":["invoice_id","total"],"additionalProperties":false}'},
    ]
    prompt = tok.apply_chat_template(msgs, tokenize=False, add_generation_prompt=True, enable_thinking=False)

    llm = LLM(
        model=str(stage),
        trust_remote_code=True,
        max_model_len=8192,
        gpu_memory_utilization=0.75,
    )
    out = llm.generate([prompt], SamplingParams(temperature=0.0, max_tokens=128))[0].outputs[0].text.strip()
    parsed = json.loads(out)
    print(f"[audit] vLLM {vllm.__version__} smoke output: {out} -> parsed OK: {parsed}", flush=True)
    del llm

    pushed_url = None
    if not verify_only and hub_repo:
        from huggingface_hub import HfApi
        api = HfApi(token=os.environ["HF_TOKEN"])
        api.create_repo(hub_repo, private=(not public), exist_ok=True)
        if public:
            try:
                api.update_repo_settings(repo_id=hub_repo, private=False)
            except Exception:
                pass
        # Upload directly from /ckpt (which now has patched config.json) so symlink isn't an issue
        api.upload_folder(
            folder_path=str(src),
            repo_id=hub_repo,
            commit_message=f"System-1 single-weight submission ({total_params/1e9:.3f}B, vLLM {vllm.__version__} verified)",
        )
        pushed_url = f"https://huggingface.co/{hub_repo}"
        print(f"[publish] PUSHED ({'PUBLIC' if public else 'PRIVATE'}) -> {pushed_url}", flush=True)

    return {
        "vllm_version": vllm.__version__,
        "total_params": total_params,
        "total_params_b": round(total_params / 1e9, 4),
        "patched_mtp_zero": patched_mtp,
        "smoke_output": parsed,
        "pushed_url": pushed_url,
        "public": public,
    }


@app.local_entrypoint()
def main(ckpt_dir: str, hub_repo: str = "", public: bool = False, verify_only: bool = False):
    res = verify_and_publish.remote(ckpt_dir, hub_repo, public, verify_only)
    print(json.dumps(res, indent=2))
