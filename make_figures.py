"""
Figures for the CALPHAD screening (static PNG, light surface).

  fig_phase_class_by_set.png  share of alloys that are single BCC, contain Laves, or
                              contain another second phase at 1000 C, for all alloys,
                              the 2- and 3-objective fronts and the shortlist
  fig_sigma_y_vs_pugh.png     sigma_y vs Pugh ratio G/B, coloured and shaped by the
                              same classes; original 3-objective front ringed

Usage: python make_figures.py results/calphad_screening_ranked.csv results/
"""
import os
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

SURFACE, TEXT, TEXT2, GRID = "#ffffff", "#191919", "#666666", "#e5e5e5"
# categorical slots 1-3 of the reference palette (validated all-pairs, light).
# Alloys are classed by their equilibrium phases at 1000 C (1273 K).
CLASSES = [
    ("single", "#257de0", "o", "single BCC at 1000 °C"),
    ("laves", "#f47230", "^", "Laves present at 1000 °C"),
    ("other", "#00b894", "s", "2nd BCC or HCP at 1000 °C (no Laves)"),
]


def class_1273(d):
    return np.where(d["single_bcc_1273K"].astype(bool), "single",
                    np.where(d["laves_frac_1273K"] > 0, "laves", "other"))

plt.rcParams.update({
    "font.size": 11, "axes.edgecolor": TEXT2, "axes.labelcolor": TEXT, "xtick.color": TEXT2,
    "ytick.color": TEXT2, "axes.facecolor": SURFACE, "figure.facecolor": SURFACE,
    "axes.spines.top": False, "axes.spines.right": False, "axes.linewidth": 0.8,
})


def fig_sets(d, out):
    sets = [("All 1000 compositions", np.ones(len(d), bool)),
            ("2-objective front (E, G/B)", d["two_all"].to_numpy()),
            ("3-objective front (+ σy)", d["three_all"].to_numpy()),
            ("Shortlist (σy > 1200 MPa, G/B < 0.35)", d["short_all"].to_numpy())]
    fig, ax = plt.subplots(figsize=(10, 3.8))
    for k, (name, m) in enumerate(sets):
        s = d[m]
        left = 0.0
        for cls, col, _, lab in CLASSES:
            share = (s["cls"] == cls).mean() * 100
            ax.barh(k, share, left=left, height=0.56, color=col, edgecolor=SURFACE, linewidth=2)
            if share >= 7:
                ax.text(left + share / 2, k, f"{share:.0f}%", ha="center", va="center",
                        color=TEXT, fontsize=10)
            left += share
        ax.text(101, k, f"n = {len(s)}", va="center", color=TEXT2, fontsize=10)
    ax.set_yticks(range(len(sets)), [n for n, _ in sets])
    ax.invert_yaxis()
    ax.set_xlim(0, 100)
    ax.set_xlabel("Share of alloys (%)")
    ax.xaxis.grid(True, color=GRID, linewidth=0.8)
    ax.set_axisbelow(True)
    ax.tick_params(axis="y", length=0)
    handles = [plt.Rectangle((0, 0), 1, 1, color=c) for _, c, _, _ in CLASSES]
    ax.legend(handles, [l for *_, l in CLASSES], loc="lower left", bbox_to_anchor=(-0.02, 1.0),
              ncol=3, frameon=False, fontsize=9, handlelength=1.2, columnspacing=1.2)
    fig.suptitle("Equilibrium phases at 1000 °C predicted by CALPHAD (RHEA6-SGTE)", x=0.01, ha="left",
                 color=TEXT, fontsize=12)
    fig.tight_layout()
    fig.savefig(os.path.join(out, "fig_phase_class_by_set.png"), dpi=200)
    plt.close(fig)


def fig_scatter(d, out):
    fig, ax = plt.subplots(figsize=(8, 5.6))
    for cls, col, mk, lab in CLASSES:
        s = d[d["cls"] == cls]
        ax.scatter(s["Pugh"], s["sigma_y_MPa"], s=26, marker=mk, color=col, alpha=0.75,
                   edgecolor=SURFACE, linewidth=0.6, label=f"{lab} ({len(s)})", zorder=2)
    f = d[d["three_all"]]
    ax.scatter(f["Pugh"], f["sigma_y_MPa"], s=70, facecolor="none", edgecolor=TEXT,
               linewidth=0.8, label=f"original 3-objective front ({len(f)})", zorder=3)
    ax.axhline(1200, color=TEXT2, linewidth=0.8, linestyle="--", zorder=1)
    ax.axvline(0.35, color=TEXT2, linewidth=0.8, linestyle="--", zorder=1)
    ax.text(0.351, ax.get_ylim()[1], " G/B = 0.35", color=TEXT2, fontsize=9, va="top")
    ax.text(ax.get_xlim()[0], 1215, " σy = 1200 MPa", color=TEXT2, fontsize=9, va="bottom")
    ax.set_xlabel("Pugh ratio G/B (lower = more ductile)")
    ax.set_ylabel("σy at 300 K, Maresca–Curtin (MPa)")
    ax.grid(True, color=GRID, linewidth=0.8)
    ax.set_axisbelow(True)
    ax.legend(frameon=False, fontsize=9, loc="upper left")
    ax.set_title("Strength–ductility map, coloured by CALPHAD phases at 1000 °C", loc="left",
                 color=TEXT, fontsize=12)
    fig.tight_layout()
    fig.savefig(os.path.join(out, "fig_sigma_y_vs_pugh.png"), dpi=200)
    plt.close(fig)


def main(path, out):
    d = pd.read_csv(path)
    d["cls"] = class_1273(d)
    os.makedirs(out, exist_ok=True)
    fig_sets(d, out)
    fig_scatter(d, out)
    print("figures written to", out)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
