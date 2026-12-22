"""
Figures of the manuscript, drawn from the result files of the repository (nothing is recalculated).

    python paper/make_figures.py        # run from anywhere; writes paper/figures/*.png and *.pdf

fig1_dft_parity     bcc mixing enthalpy at x = 0.5 of the 36 binaries, RHEA9 against DFT (build/mov_check/survey_dft.txt)
fig2_ascast_map     as-cast alloys with checked labels: single-bcc window and T0(bcc/hcp) (ml/data/features.csv)
fig3_annealed       annealed alloys: anneal temperature minus calculated solvus (validation/annealed/annealed_rhea9.csv)
"""
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..")
INK, SOFT, GRID = "#191919", "#666666", "#e4e4e4"
BLUE, ORANGE = "#257de0", "#f47230"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 8.5, "axes.edgecolor": SOFT, "axes.labelcolor": INK,
                     "xtick.color": SOFT, "ytick.color": SOFT, "axes.linewidth": 0.6, "axes.spines.top": False,
                     "axes.spines.right": False, "legend.frameon": False, "text.color": INK})
# bcc mixing enthalpy at x = 0.5 (kJ/mol) of the assessments that RHEA9 replaced: README.md, "Mo-Ta refit" to "Ti-W"
REPLACED = {"Mo-Ti": 0.5, "Mo-Ta": -4.75, "Mo-V": 4.8, "V-W": 4.5, "Ti-W": 1.1}


def save(fig, name):
    for ext in ("png", "pdf"):
        fig.savefig(os.path.join(HERE, "figures", f"{name}.{ext}"), dpi=300, bbox_inches="tight")
    plt.close(fig)


def dft_parity():
    d = pd.read_csv(os.path.join(ROOT, "build", "mov_check", "survey_dft.txt"), sep=r"\s+").set_index("pair")
    fig, ax = plt.subplots(figsize=(4.6, 4.4))
    lim = (-18, 28)
    ax.plot(lim, lim, color=SOFT, lw=0.8, zorder=1)
    ax.axhline(0, color=GRID, lw=0.6, zorder=0)
    ax.axvline(0, color=GRID, lw=0.6, zorder=0)
    changed = d.index.isin(REPLACED)
    ax.scatter(d.Bokas[~changed], d.RHEA9[~changed], s=24, color=BLUE, edgecolor="white", lw=0.7, zorder=3,
               label="published assessment, kept")
    for p, old in REPLACED.items():
        x, y = d.Bokas[p], d.RHEA9[p]
        ax.annotate("", (x, y + 0.5), (x, old), arrowprops=dict(arrowstyle="-|>", color=ORANGE, lw=0.9, shrinkA=3, shrinkB=0), zorder=2)
        ax.scatter([x], [old], s=24, facecolor="white", edgecolor=ORANGE, lw=1.1, zorder=3)
        ax.text(x + (0.6 if p == "V-W" else 0), old + (1.0 if p != "Mo-Ta" else 0.9), p.replace("-", "–"),
                ha={"V-W": "left", "Mo-V": "center", "Mo-Ta": "right"}.get(p, "center"), va="center", fontsize=7.5)
    ax.scatter(d.Bokas[changed], d.RHEA9[changed], s=26, color=ORANGE, edgecolor="white", lw=0.7, zorder=4,
               label="refitted or replaced (open: before)")
    for p, dx, dy, ha in (("Cr-Zr", -0.8, 0, "right"), ("V-Zr", 0.8, 0, "left"), ("Ta-W", 0.8, -0.6, "left"), ("Cr-Hf", 0.8, 0, "left")):
        ax.text(d.Bokas[p] + dx, d.RHEA9[p] + dy, p.replace("-", "–"), ha=ha, va="center", fontsize=7.5, color=SOFT)
    ax.set(xlim=lim, ylim=lim, xlabel="DFT mixing enthalpy, random bcc, $x$ = 0.5 (kJ/mol)",
           ylabel="RHEA9 mixing enthalpy, bcc, $x$ = 0.5 (kJ/mol)")
    ax.set_aspect("equal")
    ax.legend(loc="upper left", fontsize=7.5, handletextpad=0.3)
    save(fig, "fig1_dft_parity")


def ascast_map():
    f = pd.read_csv(os.path.join(ROOT, "ml", "data", "features.csv"))
    f = f[f.tier.isin(["A", "C"])]
    fig, ax = plt.subplots(figsize=(5.4, 3.7))
    xmax = 2450
    ax.axvspan(-40, 100, color="#f1f1f1", lw=0, zorder=0)
    ax.fill_between([100, xmax], 600, 1250, color="#f1f1f1", lw=0, zorder=0)
    t0 = f.T0_bcc_hcp_K.fillna(300).clip(lower=300)   # 300 K is the lower end of the T0 search
    m, q = f.multiphase == 1, f.doubtful.astype(bool)
    ax.scatter(f.bcc_window_K[~m], t0[~m], s=22, color=BLUE, edgecolor="white", lw=0.6, zorder=3, label=f"observed single bcc ({(~m).sum()})")
    ax.scatter(f.bcc_window_K[m & ~q], t0[m & ~q], s=30, marker="D", color=ORANGE, edgecolor="white", lw=0.6, zorder=4,
               label=f"observed multiphase ({(m & ~q).sum()})")
    ax.scatter(f.bcc_window_K[m & q], t0[m & q], s=28, marker="D", facecolor="white", edgecolor=ORANGE, lw=1.0, zorder=4,
               label=f"multiphase, doubtful phases ({(m & q).sum()})")
    ax.text(xmax - 20, 1225, "predicted multiphase (shaded)", ha="right", va="top", fontsize=7.5, color=SOFT)
    ax.set(xlim=(-40, xmax), ylim=(250, 1250), xlabel="calculated single-bcc window below the solidus (K)",
           ylabel="calculated $T_0$ (bcc/hcp) (K)")
    ax.set_yticks([300, 600, 900, 1200], ["≤ 300", "600", "900", "1200"])
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, 1.13), ncol=3, fontsize=7.5, handletextpad=0.1, columnspacing=1.2)
    save(fig, "fig2_ascast_map")


def annealed():
    d = pd.read_csv(os.path.join(ROOT, "validation", "annealed", "annealed_rhea9.csv"))
    d = d[~d.exclude].copy()
    d["dT"] = d.T_K - d.T_solvus_K
    single = d.observed.str.strip() == "BCC"
    pred = d.predicted == "BCC_A2"
    rng = np.random.default_rng(1)
    fig, ax = plt.subplots(figsize=(5.8, 2.7))
    ax.axvline(0, color=SOFT, lw=0.8)
    for y, sel, name in ((1, single, "single bcc"), (0, ~single, "multiphase")):
        for ok, c, mk in ((True, BLUE, "o"), (False, ORANGE, "X")):
            s = sel & ((pred == single) == ok)
            ax.scatter(d.dT[s], y + rng.uniform(-0.24, 0.24, s.sum()), s=22 if ok else 34, marker=mk, color=c, edgecolor="white", lw=0.6, zorder=3)
    ax.scatter([], [], s=22, color=BLUE, label=f"class right ({int((pred == single).sum())})")
    ax.scatter([], [], s=34, marker="X", color=ORANGE, label=f"class wrong ({int((pred != single).sum())})")
    ax.text(12, 1.55, "RHEA9: single bcc", fontsize=7.5, color=SOFT, ha="left", va="center")
    ax.text(-12, 1.55, "RHEA9: more than one phase", fontsize=7.5, color=SOFT, ha="right", va="center")
    ax.set(yticks=[0, 1], yticklabels=["observed\nmultiphase", "observed\nsingle bcc"], xlim=(-820, 1420), ylim=(-0.45, 1.7),
           xlabel="heat-treatment temperature minus calculated bcc solvus (K)")
    ax.legend(loc="upper center", bbox_to_anchor=(0.45, 1.16), ncol=2, fontsize=7.5, handletextpad=0.1)
    save(fig, "fig3_annealed")


if __name__ == "__main__":
    os.makedirs(os.path.join(HERE, "figures"), exist_ok=True)
    dft_parity()
    ascast_map()
    annealed()
