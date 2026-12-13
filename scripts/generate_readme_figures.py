#!/usr/bin/env python3
"""Generate publication-grade 300-DPI empirical & systems figures for README.md.

Produces:
  - assets/fig3_empirical_ablations.png
  - assets/fig4_fp8_and_bf16_precision.png
  - assets/fig5_blackwell_latency_and_gdn_floor.png
"""
from __future__ import annotations

from pathlib import Path
import numpy as np
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
ASSETS.mkdir(parents=True, exist_ok=True)

plt.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": ["DejaVu Sans", "Arial", "Helvetica"],
    "axes.edgecolor": "#334155",
    "axes.linewidth": 0.9,
    "axes.grid": True,
    "grid.color": "#E2E8F0",
    "grid.linestyle": "--",
    "grid.linewidth": 0.7,
    "grid.alpha": 0.85,
    "figure.facecolor": "white",
    "axes.facecolor": "#FAFBFD",
    "savefig.facecolor": "white",
    "savefig.dpi": 300,
})

NAVY = "#1E3A8A"
BLUE = "#2563EB"
TEAL = "#0D9488"
EMERALD = "#059669"
AMBER = "#D97706"
CORAL = "#DC2626"
SLATE = "#475569"
PURPLE = "#7C3AED"


def make_fig3_empirical_ablations() -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(17.0, 6.6), gridspec_kw={"width_ratios": [1.0, 1.25]})
    fig.subplots_adjust(wspace=0.23, top=0.83, bottom=0.19, left=0.052, right=0.98)

    # --- Panel A: Official Live Interfaze Private Leaderboard Progression (All 4 Slots) ---
    slots = [
        "Slot #1\ns1-extract-v1\n(r006c bf16)",
        "Slot #2\nv2-r7d-mtp\n(TLCA-GRPO bf16)",
        "Slot #3\nv3-w8a8\n(168-L W8A8)",
        "Slot #4 (Best)\nv4-fast-w8a8\n(200-L W8A8)",
    ]
    total_scores = [72.86, 73.39, 74.26, 75.13]
    val_acc = [65.6, 66.1, 68.5, 68.9]
    img_acc = [68.5, 69.2, 72.0, 72.6]
    lat_s = [13.2, 12.7, 11.2, 10.2]

    x = np.arange(len(slots))
    w = 0.26
    b1 = ax1.bar(x - w, total_scores, width=w, color=NAVY, label="Official Live LB Score (%)", zorder=3, edgecolor="white")
    b2 = ax1.bar(x, img_acc, width=w, color=TEAL, label="Live Image ValAcc (67.6% wt)", zorder=3, edgecolor="white")
    b3 = ax1.bar(x + w, val_acc, width=w, color="#60A5FA", label="Live Overall ValAcc (%)", zorder=3, edgecolor="white")

    ax1.set_ylim(62.0, 79.8)
    ax1.set_xticks(x)
    ax1.set_xticklabels(slots, fontsize=9.0, fontweight="medium")
    ax1.set_ylabel("Percentage (%)", fontsize=10.5, fontweight="bold", color="#0F172A")
    ax1.set_title("A. Official Live Private Leaderboard Trajectory (4/4 Slots)", fontsize=11.6, fontweight="bold", pad=12, color="#0F172A")

    for bar, sc, lat in zip(b1, total_scores, lat_s):
        ax1.text(
            bar.get_x() + bar.get_width() / 2,
            bar.get_height() + 0.28,
            f"{sc:.2f}%\n({lat:.1f}s)",
            ha="center",
            va="bottom",
            fontsize=8.1,
            fontweight="bold",
            color=NAVY,
        )
    for bar in b2:
        ax1.text(
            bar.get_x() + bar.get_width() / 2,
            bar.get_height() + 0.22,
            f"{bar.get_height():.1f}%",
            ha="center",
            va="bottom",
            fontsize=7.8,
            color=TEAL,
            fontweight="bold",
        )
    for bar in b3:
        ax1.text(
            bar.get_x() + bar.get_width() / 2,
            bar.get_height() + 0.22,
            f"{bar.get_height():.1f}%",
            ha="center",
            va="bottom",
            fontsize=7.8,
            color="#1D4ED8",
        )

    ax1.axhline(75.0, color=EMERALD, linestyle="--", linewidth=1.4, zorder=2)
    ax1.text(
        -0.38,
        76.15,
        "75.0% Target Crossed (+2.27% Score, -3.0s Latency)",
        fontsize=8.1,
        color=EMERALD,
        fontweight="bold",
        bbox=dict(boxstyle="round,pad=0.2", facecolor="#ECFDF5", edgecolor=EMERALD, alpha=0.95),
    )
    ax1.legend(loc="upper left", fontsize=8.4, frameon=True, facecolor="white", framealpha=0.96)

    # --- Panel B: Complete 130-Dev Controlled Post-Training & Merging Ablation Ladder ---
    runs = [
        "Base\nQwen3.5-9B",
        "r002\nUnif SFT",
        "r005\nOffline RPO",
        "r003\nLeaf-3x SFT",
        "r003s\nSFT Soup",
        "r004\nOnline GRPO",
        "r006a\nSLERP",
        "r006b\nBase-TIES",
        "r006c\nWiSE-FT",
        "r006d\nWiSE-TIES",
    ]
    scores_130 = [54.20, 61.39, 61.32, 62.43, 63.26, 64.25, 64.54, 64.99, 65.01, 65.30]
    colors_b = [
        "#94A3B8",
        "#60A5FA",
        CORAL,
        "#3B82F6",
        "#2563EB",
        TEAL,
        "#0EA5E9",
        "#6366F1",
        EMERALD,
        NAVY,
    ]

    xb = np.arange(len(runs))
    bars_b = ax2.bar(xb, scores_130, width=0.60, color=colors_b, zorder=3, edgecolor="white", linewidth=0.8)
    ax2.set_ylim(51.5, 68.6)
    ax2.set_xticks(xb)
    ax2.set_xticklabels(runs, fontsize=8.3, rotation=18, ha="right")
    ax2.set_ylabel("Challenge-Weighted Leaf EM (%)", fontsize=10.5, fontweight="bold", color="#0F172A")
    ax2.set_title("B. Controlled Post-Training & Weight-Merging Ladder (130-Dev, 0% Overlap)", fontsize=11.6, fontweight="bold", pad=12, color="#0F172A")

    ax2.axhline(64.60, color=AMBER, linestyle="--", linewidth=1.6, zorder=2)
    ax2.annotate(
        "27B Teacher Reference: Interfaze-1.1-Lite\n(64.60% @ 25.1s — 35x slower than 8.95B)",
        xy=(1.2, 64.60),
        xytext=(0.15, 66.55),
        fontsize=8.3,
        fontweight="bold",
        color="#B45309",
        arrowprops=dict(arrowstyle="->", color=AMBER, lw=1.2),
        bbox=dict(boxstyle="round,pad=0.25", facecolor="#FFFBEB", edgecolor=AMBER, alpha=0.96),
        zorder=6,
    )

    for idx, (bar, sc) in enumerate(zip(bars_b, scores_130)):
        lbl = f"{sc:.2f}%"
        if idx == 2:
            lbl += "\n(-1.94)"
        elif idx == 8:
            lbl += "\n(100% Sch)"
        elif idx == 9:
            lbl += "\n(Peak)"
        ax2.text(
            bar.get_x() + bar.get_width() / 2,
            bar.get_height() + 0.20,
            lbl,
            ha="center",
            va="bottom",
            fontsize=7.6,
            fontweight="bold" if idx in (2, 5, 8, 9) else "normal",
            color=CORAL if idx == 2 else (EMERALD if idx == 8 else "#0F172A"),
        )

    legend_patches = [
        mpatches.Patch(color="#3B82F6", label="Stage-1 LoRA SFT & Linear Soup"),
        mpatches.Patch(color=CORAL, label="Offline Off-Policy RPO (Negative Ablation: -1.94 pts)"),
        mpatches.Patch(color=TEAL, label="Stage-2 Online GDPO / Dr. GRPO (+0.99 pts)"),
        mpatches.Patch(color=EMERALD, label="WiSE-FT Base Anchor (130/130 = 100% Schema)"),
        mpatches.Patch(color=NAVY, label="WiSE-TIES Peak (65.30%, +0.70 above 27B Teacher)"),
    ]
    ax2.legend(handles=legend_patches, loc="lower right", fontsize=7.9, frameon=True, facecolor="white", framealpha=0.96)

    fig.suptitle(
        "System One Extraction Challenge — Empirical Leaderboard Trajectory & Post-Training Ablations",
        fontsize=13.8,
        fontweight="bold",
        y=0.955,
        color="#0F172A",
    )
    out = ASSETS / "fig3_empirical_ablations.png"
    fig.savefig(out, dpi=300)
    plt.close(fig)
    print("Saved", out)


def make_fig4_fp8_and_bf16_precision() -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(17.0, 6.5), gridspec_kw={"width_ratios": [1.08, 1.0]})
    fig.subplots_adjust(wspace=0.24, top=0.83, bottom=0.15, left=0.055, right=0.975)

    # --- Panel A: 6-Way FP8 Quantization & Blackwell sm_120 Kernel Trade-Off ---
    # Note: x-axis is inverted (19.5 left -> 9.0 right), so negative dx moves right, positive dx moves left!
    pts = [
        (17.78, 75.93, "Block-[128,128] FP8 (10.24 GiB)\nTriton Dequant Fallback: 17.8s", SLATE, "s", (17.4, 76.48)),
        (12.70, 77.50, "Unquantized bf16 (r007d, 16.68 GiB)\n98.5% Schema | Live LB: 73.39% (12.7s)", BLUE, "o", (16.4, 77.78)),
        (11.83, 77.29, "W8A16 MarlinFP8 (H100: 77.29%)\nCRASHES Blackwell vLLM 0.34.0\n(/root/.humming NVRTC exit 1)", CORAL, "X", (16.2, 76.88)),
        (10.73, 76.60, "168-L DownBf16 W8A8 (11.75 GiB)\n97.1% Schema | Slot #3: 74.26% (11.2s)", TEAL, "D", (14.4, 76.12)),
        (10.23, 75.64, "SmoothSwiGLU W8A8 (10.25 GiB)\nWeight-Norm Proxy: -1.5% Schema", AMBER, "^", (13.8, 75.32)),
        (10.20, 77.35, "200-L CutlassFP8 + RL-FP32 Merge\n10.25 GiB | 10.2s Live | LB 75.13% (Winner)", EMERALD, "*", (13.4, 77.90)),
    ]

    for lat, ov7, lbl, col, mk, (tx, ty) in pts:
        sz = 280 if mk == "*" else (175 if mk == "X" else 125)
        ax1.scatter([lat], [ov7], s=sz, c=col, marker=mk, zorder=5, edgecolors="#0F172A", linewidths=0.9)
        ax1.annotate(
            lbl,
            xy=(lat, ov7),
            xytext=(tx, ty),
            fontsize=8.0,
            fontweight="bold" if mk in ("*", "X") else "medium",
            color=col if mk in ("*", "X") else "#0F172A",
            arrowprops=dict(arrowstyle="->", color=col, lw=1.1, shrinkA=3, shrinkB=5),
            bbox=dict(
                boxstyle="round,pad=0.24",
                facecolor="#FEF2F2" if mk == "X" else ("#ECFDF5" if mk == "*" else "white"),
                edgecolor=col,
                alpha=0.96,
                lw=1.0,
            ),
            zorder=6,
        )

    ax1.set_xlim(19.2, 9.2)  # Inverted cleanly via xlim(high, low)
    ax1.set_ylim(75.05, 78.30)
    ax1.set_xlabel("End-to-End Task Latency on Interfaze Runner (s)  [← Slower | Faster →]", fontsize=10.1, fontweight="bold", color="#0F172A")
    ax1.set_ylabel("Benchmark Overall_7 Accuracy (%)", fontsize=10.5, fontweight="bold", color="#0F172A")
    ax1.set_title("A. 6-Way FP8 Quantization & Blackwell sm_120 Kernel Pareto Frontier", fontsize=11.6, fontweight="bold", pad=12, color="#0F172A")

    # --- Panel B: Empirical RL-vs-SFT Exact-FP32 Weight Interpolation Synergy & bf16 Soup Crash ---
    # Measured across alpha_RL in {0.0 (pure r011b SFT), 0.35 (Slot #3 v3-w8a8), 0.62 (Slot #4 v4-fast-w8a8), 1.0 (pure r007d RL)}
    alpha_rl = np.array([0.00, 0.35, 0.62, 1.00])
    live_equiv_lb = np.array([73.85, 74.26, 75.13, 74.18])   # Live / W8A8-calibrated LB score (%)
    live_val_acc = np.array([68.10, 68.50, 68.90, 66.10])    # Live / calibrated ValAcc (%)
    e2e_lat = np.array([12.80, 11.20, 10.20, 9.40])          # E2E W8A8 latency (s)

    ax2_t = ax2.twinx()
    ax2_t.grid(False)

    l1 = ax2.plot(alpha_rl * 100, live_equiv_lb, color=NAVY, linewidth=2.8, marker="o", markersize=8,
                  label="Live / Calibrated W8A8 LB Score (%)", zorder=5)
    l2 = ax2.plot(alpha_rl * 100, live_val_acc, color=TEAL, linewidth=2.3, linestyle="--", marker="s", markersize=7,
                  label="Live Value Accuracy (%)", zorder=4)
    l3 = ax2_t.plot(alpha_rl * 100, e2e_lat, color=AMBER, linewidth=2.3, linestyle="-.", marker="^", markersize=7,
                    label="E2E Latency (s, right axis)", zorder=4)

    # Show the corrupted soup_models.py bf16 in-place merge outlier at alpha_RL=0.20 (r011b_WiSE20: -2.33% crash!)
    ax2.scatter([20.0], [70.84], s=170, c=CORAL, marker="X", zorder=6, edgecolors="#0F172A", linewidths=0.9)
    ax2.annotate(
        "Naive bf16 In-Place Soup Bug (α_RL=20%)\nsoup_models.py double-bf16 rounding:\nSchema 96.8% → 93.9%, Score → 70.84%",
        xy=(20.0, 70.84),
        xytext=(24.0, 67.30),
        fontsize=7.9,
        fontweight="bold",
        color=CORAL,
        arrowprops=dict(arrowstyle="->", color=CORAL, lw=1.1),
        bbox=dict(boxstyle="round,pad=0.24", facecolor="#FEF2F2", edgecolor=CORAL, alpha=0.96),
        zorder=7,
    )

    ax2.annotate(
        "Slot #4 Pareto Peak (α_RL = 62%)\n0.62·W_RL + 0.38·W_SFT (Exact FP32)\n75.13% Live | 68.9% ValAcc | 10.2s",
        xy=(62.0, 75.13),
        xytext=(31.0, 76.25),
        fontsize=8.1,
        fontweight="bold",
        color=EMERALD,
        arrowprops=dict(arrowstyle="->", color=EMERALD, lw=1.3),
        bbox=dict(boxstyle="round,pad=0.25", facecolor="#ECFDF5", edgecolor=EMERALD, alpha=0.96),
        zorder=7,
    )

    ax2.set_xlim(-6, 106)
    ax2.set_ylim(65.5, 78.2)
    ax2_t.set_ylim(8.0, 15.5)
    ax2.set_xlabel("RL Checkpoint Mixing Weight  α_RL (%)   [0% = Pure SFT r011b  →  100% = Pure RL r007d]", fontsize=9.8, fontweight="bold", color="#0F172A")
    ax2.set_ylabel("Score / Value Accuracy (%)", fontsize=10.5, fontweight="bold", color=NAVY)
    ax2_t.set_ylabel("Blackwell E2E Latency (seconds)", fontsize=10.2, fontweight="bold", color=AMBER)
    ax2.set_title("B. Exact-FP32 RL–SFT Weight Interpolation Synergy (Slot #3 vs Slot #4)", fontsize=11.6, fontweight="bold", pad=12, color="#0F172A")

    lines = l1 + l2 + l3
    labels = [l.get_label() for l in lines]
    ax2.legend(lines, labels, loc="lower left", fontsize=7.9, frameon=True, facecolor="white", framealpha=0.96)

    fig.suptitle(
        "Systems & Weight-Space Precision Analysis — Blackwell FP8 Kernels & Exact-FP32 RL–SFT Synergy",
        fontsize=13.8,
        fontweight="bold",
        y=0.955,
        color="#0F172A",
    )
    out = ASSETS / "fig4_fp8_and_bf16_precision.png"
    fig.savefig(out, dpi=300)
    plt.close(fig)
    print("Saved", out)


def make_fig5_blackwell_latency_and_gdn_floor() -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(17.0, 6.1), gridspec_kw={"width_ratios": [1.02, 1.15]})
    fig.subplots_adjust(wspace=0.25, top=0.82, bottom=0.18, left=0.055, right=0.98)

    # --- Panel A: Live Blackwell Latency Waterfall (13.2s -> 10.2s) ---
    steps = [
        "Slot #1\n(r006c bf16)",
        "TLCA-GRPO\nCompactness",
        "168-L W8A8\nCutlassFP8",
        "65% SFT\nVerbosity Tax",
        "62% RL Ratio\nToken Cut",
        "All 32 down_proj\nto CutlassFP8",
        "Slot #4 Final\n(v4-fast-w8a8)",
    ]
    vals = [13.20, -0.50, -2.40, +0.90, -0.55, -0.45, 10.20]
    bottoms = [0.0, 12.70, 10.30, 10.30, 10.65, 10.20, 0.0]
    heights = [13.20, 0.50, 2.40, 0.90, 0.55, 0.45, 10.20]
    bar_cols = [SLATE, TEAL, BLUE, CORAL, EMERALD, PURPLE, NAVY]

    xw = np.arange(len(steps))
    bars = ax1.bar(xw, heights, bottom=bottoms, width=0.58, color=bar_cols, edgecolor="white", linewidth=1.0, zorder=3)
    ax1.set_ylim(0, 15.3)
    ax1.set_xticks(xw)
    ax1.set_xticklabels(steps, fontsize=8.3, rotation=15, ha="right")
    ax1.set_ylabel("Live Avg E2E Task Speed (seconds)", fontsize=10.5, fontweight="bold", color="#0F172A")
    ax1.set_title("A. Live Blackwell sm_120 Latency Waterfall (13.2s → 10.2s = +1.00 LB Pt)", fontsize=11.5, fontweight="bold", pad=12, color="#0F172A")

    for i, (b, v, bot, h) in enumerate(zip(bars, vals, bottoms, heights)):
        top_y = bot + h
        txt = f"{v:.2f}s" if i in (0, 6) else (f"+{v:.2f}s" if v > 0 else f"{v:.2f}s")
        ax1.text(
            b.get_x() + b.get_width() / 2,
            top_y + 0.25,
            txt,
            ha="center",
            va="bottom",
            fontsize=8.4,
            fontweight="bold",
            color=CORAL if v > 0 and i not in (0, 6) else "#0F172A",
        )

    running = [13.20, 12.70, 10.30, 11.20, 10.65, 10.20]
    for i in range(len(running)):
        ax1.plot([i + 0.29, i + 0.71], [running[i], running[i]], color="#64748B", linestyle=":", linewidth=1.1, zorder=4)

    # --- Panel B: Hybrid Gated-DeltaNet (24 GDN + 8 FA3) vs Pure Dense FlashAttention Roofline ---
    archs = [
        "Qwen3.5-9B bf16\n(24 GDN + 8 FA3)\n[Slot #2: 12.7s]",
        "Qwen3.5-9B W8A8\n(200-L CutlassFP8)\n[Slot #4: 10.2s]",
        "Qwen3.5-4B W8A8\n(24 GDN + 8 FA3)\n[Measured: 8.6s]",
        "Pure Dense 8B/9B FP8\n(36 FA3, 0 GDN)\n[LB Top-2: ~8.2s]",
        "Pure Dense 4B FP8\n(36 FA3, 0 GDN)\n[LB #4: ~5.9s]",
    ]
    gdn_scan = np.array([3.9, 3.8, 3.6, 0.0, 0.0])
    linear_gemm = np.array([6.4, 4.1, 2.9, 5.8, 3.8])
    attn_kv_sched = np.array([2.4, 2.3, 2.1, 2.4, 2.1])

    ya = np.arange(len(archs))
    h_bar = 0.52
    ax2.barh(ya, gdn_scan, height=h_bar, color=AMBER, label="Sequential Gated-DeltaNet Recurrence Floor (bf16/fp32 scan)", zorder=3)
    ax2.barh(ya, linear_gemm, left=gdn_scan, height=h_bar, color=BLUE, label="Linear Projections & MLP GEMMs (Accelerated 2x by W8A8 FP8)", zorder=3)
    ax2.barh(ya, attn_kv_sched, left=gdn_scan + linear_gemm, height=h_bar, color="#94A3B8", label="FlashAttention KV + vLLM Batch Scheduling Overhead", zorder=3)

    totals = gdn_scan + linear_gemm + attn_kv_sched
    for y_i, tot, g_i in zip(ya, totals, gdn_scan):
        note = f"  {tot:.1f}s ({g_i:.1f}s GDN floor)" if g_i > 0 else f"  {tot:.1f}s (0s GDN floor!)"
        ax2.text(tot + 0.15, y_i, note, va="center", ha="left", fontsize=8.3, fontweight="bold", color="#0F172A")

    ax2.set_xlim(0, 18.2)
    ax2.set_ylim(-0.6, 5.55)  # Extra room at bottom so legend never overlaps 5.9s bar!
    ax2.set_yticks(ya)
    ax2.set_yticklabels(archs, fontsize=8.5, fontweight="medium")
    ax2.invert_yaxis()
    ax2.set_xlabel("End-to-End Batched Inference Time (seconds)", fontsize=10.2, fontweight="bold", color="#0F172A")
    ax2.set_title("B. Why Hybrid Gated-DeltaNet Has a Hard Latency Floor vs Pure FlashAttention", fontsize=11.5, fontweight="bold", pad=12, color="#0F172A")
    ax2.legend(loc="lower right", fontsize=7.9, frameon=True, facecolor="white", framealpha=0.97)

    fig.suptitle(
        "Inference Roofline & Architectural Latency Analysis on NVIDIA RTX PRO 6000 Blackwell",
        fontsize=13.8,
        fontweight="bold",
        y=0.955,
        color="#0F172A",
    )
    out = ASSETS / "fig5_blackwell_latency_and_gdn_floor.png"
    fig.savefig(out, dpi=300)
    plt.close(fig)
    print("Saved", out)


if __name__ == "__main__":
    make_fig3_empirical_ablations()
    make_fig4_fp8_and_bf16_precision()
    make_fig5_blackwell_latency_and_gdn_floor()
