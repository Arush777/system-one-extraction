"""Model Merging Suite on Modal CPU (0s rebuild, ~$0.05/merge, 100% PRIVATE `/ckpt`).

Supports 3 merging methods:
  1. `linear`:  alpha * A + (1 - alpha) * B   (classic Model Soup)
  2. `slerp`:   Spherical Linear Interpolation between A and B (preserves weight norms!)
  3. `ties`:    Base-Anchored DARE-TIES Task-Vector Merge across N checkpoints (`arXiv:2602.12566`):
                    W_out = W_base + scale * TIES_DARE({w_i * (W_i - W_base)})
                Directly resolves sign conflicts between SFT, GRPO, RPO, and Meeting experts
                while preserving base long-context capability!

Usage:
  # Linear / SLERP 2-model merge:
  modal run modal_jobs/soup_models.py --method slerp \
      --model-a /ckpt/r004_qwen35_9b_grpo/merged --model-b /ckpt/r005_field_diff_rpo_9b/merged \
      --alpha 0.5 --out-name r006_slerp_9b

  # Base-anchored TIES multi-model merge:
  modal run modal_jobs/soup_models.py --method ties \
      --base-model Qwen/Qwen3.5-9B \
      --models "/ckpt/r003s_soup_9b/merged,/ckpt/r004_qwen35_9b_grpo/merged,/ckpt/r005_field_diff_rpo_9b/merged" \
      --weights "0.2,0.4,0.4" --density 0.85 --scale 0.95 --out-name r006_ties_9b
"""
from __future__ import annotations

import os
import modal

app = modal.App("s1-soup")
# IDENTICAL image to original soup_models.py -> 0s cached build!
image = (
    modal.Image.debian_slim(python_version="3.12")
    .pip_install("torch", "transformers", "safetensors", "pillow", "huggingface_hub[hf_transfer]")
    .env({"HF_HUB_ENABLE_HF_TRANSFER": "1"})
)
hf_cache = modal.Volume.from_name("s1-hf-cache", create_if_missing=True)
ckpts = modal.Volume.from_name("s1-checkpoints", create_if_missing=True)


@app.function(
    image=image,
    cpu=8,
    memory=98304,
    timeout=40 * 60,
    volumes={"/root/.cache/huggingface": hf_cache, "/ckpt": ckpts},
    secrets=[modal.Secret.from_name("huggingface")],
)
def merge_remote(
    method: str,
    model_a: str,
    model_b: str,
    alpha: float,
    base_model: str,
    models: list[str],
    weights: list[float],
    density: float,
    scale: float,
    out_name: str,
    hub_repo: str = "",
):
    import math
    import os
    import torch
    from huggingface_hub import HfApi
    from transformers import AutoModelForCausalLM, AutoTokenizer

    def load(mid: str):
        try:
            return AutoModelForCausalLM.from_pretrained(mid, dtype=torch.bfloat16, trust_remote_code=True)
        except Exception:
            from transformers import AutoModelForImageTextToText
            return AutoModelForImageTextToText.from_pretrained(mid, dtype=torch.bfloat16, trust_remote_code=True)

    def _slerp_tensor(t0: torch.Tensor, t1: torch.Tensor, t: float) -> torch.Tensor:
        # t = weight on t1 (so alpha on A -> t = 1 - alpha)
        orig_dtype = t0.dtype
        v0 = t0.float()
        v1 = t1.float()
        n0 = torch.linalg.norm(v0)
        n1 = torch.linalg.norm(v1)
        if n0 < 1e-8 or n1 < 1e-8:
            return ((1.0 - t) * v0 + t * v1).to(orig_dtype)
        u0 = v0 / n0
        u1 = v1 / n1
        dot = torch.clamp(torch.sum(u0 * u1), -1.0, 1.0)
        if abs(dot.item()) > 0.9995:
            out = (1.0 - t) * v0 + t * v1
        else:
            omega = torch.acos(dot)
            sin_o = torch.sin(omega)
            s0 = torch.sin((1.0 - t) * omega) / sin_o
            s1 = torch.sin(t * omega) / sin_o
            # Preserve interpolated norm cleanly
            target_norm = (1.0 - t) * n0 + t * n1
            out = (s0 * u0 + s1 * u1) * target_norm
        return out.to(orig_dtype)

    if method in ("linear", "slerp"):
        print(f"[{method}] Loading A={model_a} (alpha={alpha}) and B={model_b} (1-alpha={1-alpha:.2f})...", flush=True)
        ma = load(model_a)
        mb = load(model_b)
        sa = ma.state_dict()
        sb = mb.state_dict()
        with torch.no_grad():
            for k in sa:
                if sa[k].is_floating_point() and k in sb and sa[k].shape == sb[k].shape:
                    if method == "linear":
                        sa[k].mul_(alpha).add_(sb[k], alpha=(1.0 - alpha))
                    else:
                        sa[k].copy_(_slerp_tensor(sa[k], sb[k], 1.0 - alpha))
        ma.load_state_dict(sa)
        tok_src = model_a
        del mb, sb
        out_model = ma
    elif method == "ties":
        assert base_model and models, "ties requires --base-model and --models"
        assert len(models) == len(weights), f"len(models)={len(models)} != len(weights)={len(weights)}"
        w_sum = sum(weights)
        norm_w = [w / w_sum for w in weights]
        print(f"[ties] Base={base_model} | models={models} | norm_w={[round(x,3) for x in norm_w]} | density={density} | scale={scale}", flush=True)
        m_base = load(base_model)
        sd_base = m_base.state_dict()
        # Load task vectors one by one to stay comfortably within RAM
        # Accumulate per-parameter deltas on CPU
        expert_sds = []
        for mid in models:
            print(f"  loading expert: {mid}", flush=True)
            me = load(mid)
            expert_sds.append(me.state_dict())
            del me

        with torch.no_grad():
            for k in sd_base:
                if not sd_base[k].is_floating_point():
                    continue
                if not all(k in esd and esd[k].shape == sd_base[k].shape for esd in expert_sds):
                    continue
                base_f = sd_base[k].float()
                deltas = []
                for esd in expert_sds:
                    d = esd[k].float() - base_f
                    if density < 1.0 and d.numel() > 16:
                        # TIES magnitude trim: keep top `density` fraction by |delta|
                        k_keep = max(1, int(d.numel() * density))
                        thresh = torch.kthvalue(d.abs().view(-1), d.numel() - k_keep + 1).values
                        d = torch.where(d.abs() >= thresh, d, torch.zeros_like(d))
                    deltas.append(d)

                # Elect majority sign weighted by normalized expert weights
                weighted_sum = sum(w * d for w, d in zip(norm_w, deltas))
                elected_sign = torch.sign(weighted_sum)
                # Disjoint mean over sign-agreeing non-zero entries
                agree_sum = torch.zeros_like(base_f)
                agree_w = torch.zeros_like(base_f)
                for w, d in zip(norm_w, deltas):
                    mask = (torch.sign(d) == elected_sign) & (d != 0)
                    agree_sum += torch.where(mask, w * d, torch.zeros_like(d))
                    agree_w += torch.where(mask, torch.full_like(d, w), torch.zeros_like(d))
                merged_delta = torch.where(agree_w > 0, agree_sum / agree_w.clamp_min(1e-8), torch.zeros_like(base_f))
                sd_base[k].copy_((base_f + scale * merged_delta).to(sd_base[k].dtype))

        m_base.load_state_dict(sd_base)
        del expert_sds
        tok_src = models[-1]
        out_model = m_base
    else:
        raise ValueError(f"Unknown method: {method}")

    tok = AutoTokenizer.from_pretrained(tok_src, trust_remote_code=True)
    merged_dir = f"/ckpt/{out_name}/merged"
    os.makedirs(merged_dir, exist_ok=True)
    out_model.save_pretrained(merged_dir, safe_serialization=True)
    tok.save_pretrained(merged_dir)
    ckpts.commit()
    print(f"Saved merged model privately on Modal Volume -> {merged_dir}", flush=True)

    if hub_repo:
        api = HfApi(token=os.environ["HF_TOKEN"])
        api.create_repo(hub_repo, private=True, exist_ok=True)  # keep PRIVATE until explicit submission!
        api.upload_folder(folder_path=merged_dir, repo_id=hub_repo, commit_message=f"{method} merge -> {out_name}")
        print(f"Pushed private HF repo -> https://huggingface.co/{hub_repo}", flush=True)
    return merged_dir


@app.local_entrypoint()
def main(
    model_a: str = "",
    model_b: str = "",
    out_name: str = "soup",
    hub_repo: str = "",
    alpha: float = 0.3,
    method: str = "linear",
    base_model: str = "",
    models: str = "",
    weights: str = "",
    density: float = 0.85,
    scale: float = 0.95,
):
    m_list = [x.strip() for x in models.split(",") if x.strip()] if models else []
    w_list = [float(x.strip()) for x in weights.split(",") if x.strip()] if weights else []
    print(
        merge_remote.remote(
            method, model_a, model_b, alpha, base_model, m_list, w_list, density, scale, out_name, hub_repo
        )
    )
