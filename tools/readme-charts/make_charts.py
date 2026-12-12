"""README charts for TheoryExploration, from numbers stated in the project's own notes.

Bayes factors: research_notes/Phase 4/EV1_everpresent_lambda.md (sections 0, 6b, model 2).
Citation audit: README / audit/A3_citations_data.md (503 rows).
usage: uv run --with matplotlib python tools/readme-charts/make_charts.py docs/media
"""
import math
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

OUT = Path(sys.argv[1])
OUT.mkdir(parents=True, exist_ok=True)

THEMES = {
    "light": dict(bg="#ffffff", ink="#191919", ink2="#666666", grid="#e7e7e7", axis="#c2c2c2",
                  series="#257de0", series_soft="#9dc8f7", good="#0aac23", serious="#f18a59",
                  critical="#dc3c3d", neutral="#b4b4b4", band="#f4f4f4", on_fill="#ffffff"),
    "dark": dict(bg="#0d1117", ink="#efefef", ink2="#9c9c9c", grid="#30363d", axis="#474747",
                 series="#338ced", series_soft="#1757ac", good="#0aac23", serious="#f18a59",
                 critical="#dc3c3d", neutral="#5a5a5a", band="#161b22", on_fill="#ffffff"),
}
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 12})


def rounded_bar(ax, x0, x1, y, h, color, radius=None):
    left, width = min(x0, x1), abs(x1 - x0)
    ax.barh(y, width, left=left, height=h, color=color, linewidth=0, zorder=3)


def bayes(theme, t):
    rows = [
        # label, log10 B (model-favourable end), log10 B (other end of the replicate range) or None, value text
        ("Everpresent Λ, model 2\n(smooth Gaussian-process Λ)", math.log10(9.5e-5), None, "B ≈ 10⁻⁴"),
        ("Everpresent Λ, model 1\n(causal-set recursion)", math.log10(1.2e-10), math.log10(4.1e-11), "B ≈ 4·10⁻¹¹ – 1.2·10⁻¹⁰"),
    ]
    fig, ax = plt.subplots(figsize=(10, 3.6), dpi=150)
    fig.patch.set_facecolor(t["bg"]); ax.set_facecolor(t["bg"])
    ax.axvspan(-12, -2, color=t["band"], zorder=0, linewidth=0)
    ax.text(-11.85, 1.62, "decisive evidence for ΛCDM  (B < 10⁻²)", color=t["ink2"], fontsize=10, va="center")
    for x in range(-12, 1, 2):
        ax.axvline(x, color=t["grid"], linewidth=0.8, zorder=1)
    ax.axvline(0, color=t["axis"], linewidth=1.4, zorder=2)
    ax.text(0.15, 1.62, "ΛCDM\n(B = 1)", color=t["ink2"], fontsize=10, va="center", ha="left")
    for i, (label, best, worst, text) in enumerate(rows):
        if worst is not None:
            rounded_bar(ax, 0, worst, i, 0.46, t["series_soft"])
        rounded_bar(ax, 0, best, i, 0.46, t["series"])
        ax.text(best + 0.2, i, text, ha="left", va="center", color=t["on_fill"], fontsize=11, weight="bold", zorder=4)
    ax.set_yticks(range(len(rows)), [r[0] for r in rows], color=t["ink"], fontsize=11)
    ax.set_xlim(-12.6, 1.4); ax.set_ylim(-0.6, 1.95)
    ax.set_xticks(range(-12, 1, 2), [f"10^{x}" if x else "1" for x in range(-12, 1, 2)])
    ax.set_xticklabels(["10⁻¹²", "10⁻¹⁰", "10⁻⁸", "10⁻⁶", "10⁻⁴", "10⁻²", "1"])
    ax.tick_params(axis="x", colors=t["ink2"], length=0, labelsize=10)
    ax.tick_params(axis="y", length=0)
    ax.set_xlabel("Bayes factor against ΛCDM (log scale; smaller = more strongly disfavoured)", color=t["ink2"], fontsize=10)
    for s in ax.spines.values():
        s.set_visible(False)
    fig.text(0.012, 0.94, "Everpresent Λ vs DESI DR2 BAO + DES-Dovekie SNe + CMB prior", color=t["ink"], fontsize=13, weight="bold")
    fig.text(0.012, 0.87, "Light segment: spread across subset-simulation replicates. Source: research_notes/Phase 4/EV1.",
             color=t["ink2"], fontsize=9.5)
    fig.subplots_adjust(left=0.27, right=0.985, top=0.80, bottom=0.17)
    fig.savefig(OUT / f"bayes-factor-{theme}.png", facecolor=t["bg"])
    plt.close(fig)


def citations(theme, t):
    parts = [("Matches the source", 387, t["good"]), ("Mismatch", 25, t["critical"]),
             ("Overstated", 10, t["serious"]), ("Not checkable", 81, t["neutral"])]
    total = sum(p[1] for p in parts)
    fig, ax = plt.subplots(figsize=(10, 2.5), dpi=150)
    fig.patch.set_facecolor(t["bg"]); ax.set_facecolor(t["bg"])
    x, gap = 0, 1.2
    for name, n, color in parts:
        rounded_bar(ax, x, x + n - gap, 0, 0.5, color, radius=1.2)
        x += n
    # direct labels: big segments inside, small ones above
    x = 0
    above = {"Mismatch": ("right", -6), "Overstated": ("left", 6)}
    for name, n, color in parts:
        mid = x + n / 2
        if name in above:
            ha, dx = above[name]
            ax.plot([mid, mid, mid + dx], [0.27, 0.62, 0.62], color=t["axis"], linewidth=1)
            ax.text(mid + dx + (-1.5 if ha == "right" else 1.5), 0.62, f"{name} · {n}", ha=ha, va="center", color=t["ink"], fontsize=10.5)
        else:
            ink = t["ink"] if name == "Not checkable" else t["on_fill"]
            ax.text(mid, 0, f"{name} · {n}" if n > 100 else f"{name}\n{n}", ha="center", va="center", color=ink,
                    fontsize=11 if n > 100 else 10, weight="bold", linespacing=1.1)
        x += n
    ax.set_xlim(-2, total + 2); ax.set_ylim(-0.4, 1.15)
    ax.axis("off")
    fig.text(0.012, 0.9, f"Citation audit: every one of the {total} references, checked against the paper it cites",
             color=t["ink"], fontsize=13, weight="bold")
    fig.text(0.012, 0.08, "Not checkable = could not be verified automatically. Mismatches and overstatements were corrected (ERRATA.md). No fabrications found.",
             color=t["ink2"], fontsize=9.5)
    fig.subplots_adjust(left=0.01, right=0.99, top=0.82, bottom=0.18)
    fig.savefig(OUT / f"citation-audit-{theme}.png", facecolor=t["bg"])
    plt.close(fig)


for theme, t in THEMES.items():
    bayes(theme, t)
    citations(theme, t)
print("wrote", sorted(p.name for p in OUT.iterdir()))
