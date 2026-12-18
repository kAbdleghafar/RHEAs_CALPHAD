"""
Figure: Mo-Ta refit vs Kaufman 1991 (RHEA6), Turchi 2005 (previous RHEA9) and the other
four SGTE assessments.
(a) bcc excess Gibbs energy of Mo0.5Ta0.5 vs temperature. At 0 K it equals the enthalpy of
    mixing, so the DFT values are plotted there; the slope is minus the excess entropy.
(b) bcc enthalpy of mixing at 300 K vs composition, with the DFT points.

    python plot_mota.py SGTE_DATASET_DIR MoTa-26fit.tdb survey/survey_features.csv fig_mota_refit.png
"""
import os
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from pycalphad import Database

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from survey import DFT, g_excess, hmix  # noqa: E402

TEXT, TEXT2, GRID, OTHER = "#191919", "#666666", "#e7e7e7", "#a6a6a6"
MAIN = [("MoTa-91Kau-LB", "Kaufman 1991 (RHEA6)", "#257de0"),
        ("MoTa-05Tur", "Turchi 2005 (previous RHEA9)", "#00b894"),
        ("MoTa-26fit", "Refit (this work)", "#f47230")]
OTHERS = [("MoTa-04Xio", "Xiong 2004"), ("MoTa-20Raj", "Rajkumar 2020"), ("MoTa-22Zha", "Zhang 2022"),
          ("MoTa-99Cui", "Cui 1999")]
T = np.r_[1.0, np.arange(100, 2501, 100)]
X = np.linspace(0.01, 0.99, 50)


def style(ax):
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    for s in ("left", "bottom"):
        ax.spines[s].set_color(GRID)
    ax.tick_params(colors=TEXT2, labelsize=9)
    ax.grid(color=GRID, linewidth=0.8)
    ax.set_axisbelow(True)


def main(sgte, fit_tdb, survey_csv, out_png):
    path = lambda n: fit_tdb if n == "MoTa-26fit" else os.path.join(sgte, n + ".tdb")
    dbs = {n: Database(path(n)) for n, *_ in MAIN + OTHERS}
    fig, (a, b) = plt.subplots(1, 2, figsize=(11, 4.6), gridspec_kw={"width_ratios": [1.2, 1]})
    for ax in (a, b):
        style(ax)

    # (a) G_ex(0.5) vs T
    a.axvspan(1500, 2100, color="#f2f2f2", lw=0, zorder=0)
    a.text(1800, -21.2, "bcc splits in\nMo–Ta RHEAs", color=TEXT2, fontsize=8, ha="center", va="bottom")
    for n, lab in OTHERS:
        g = [g_excess(dbs[n], t, 0.5) for t in T]
        a.plot(T, g, color=OTHER, lw=1.2, zorder=2)
        a.text(2510, min(g[-1], 6.2), lab, color=TEXT2, fontsize=7.5, va="center")
    for n, lab, col in MAIN:
        g = [g_excess(dbs[n], t, 0.5) for t in T]
        a.plot(T, g, color=col, lw=2.2, zorder=3, label=lab)
    sv = pd.read_csv(survey_csv).set_index("tdb")
    t1200 = sv.loc[["MoTa-04Xio", "MoTa-20Raj", "MoTa-22Zha"], "Gex1200_0.5"]
    a.errorbar([1200], [t1200.median()], yerr=[[t1200.median() - t1200.min() + 1], [t1200.max() - t1200.median() + 1]],
               fmt="D", ms=7, color=TEXT, mec="white", mew=1.5, capsize=3, zorder=5)
    a.annotate("target at 1200 K\n(three T-dependent\nassessments)", xy=(1200, t1200.median()), xytext=(1300, -14.5),
               color=TEXT, fontsize=8, arrowprops=dict(arrowstyle="-", color=TEXT2, lw=0.8))
    for v, mk, lab in ((-10.93, "o", "DFT SQS, PBEsol (ML_RHEAs)"), (-15.64, "s", "DFT SQS, PBE (Marker 2018)")):
        a.scatter([0], [v], marker=mk, s=46, facecolor=TEXT, edgecolor="white", linewidth=1.5, zorder=6, clip_on=False, label=lab)
    a.set_xlim(0, 2500)
    a.set_ylim(-22, 7)
    a.set_xlabel("Temperature (K)", color=TEXT, fontsize=10)
    a.set_ylabel("bcc G_excess at x(Ta) = 0.5 (kJ/mol)", color=TEXT, fontsize=10)
    a.set_title("(a) Mo0.5Ta0.5 excess Gibbs energy (at 0 K = ΔH_mix)", loc="left", color=TEXT, fontsize=11)
    leg = a.legend(frameon=False, fontsize=8, loc="upper left", ncol=1)
    for t in leg.get_texts():
        t.set_color(TEXT)

    # (b) dH_mix(x) at 300 K
    for n, lab in OTHERS:
        b.plot(X, hmix(dbs[n], X), color=OTHER, lw=1.2, zorder=2)
    for n, lab, col in MAIN:
        b.plot(X, hmix(dbs[n], X), color=col, lw=2.2, zorder=3)
    b.text(0.5, -3.9, "Kaufman 1991", color=TEXT, fontsize=8.5, ha="center")
    b.text(0.5, -19.9, "Turchi 2005", color=TEXT, fontsize=8.5, ha="center")
    b.text(0.64, -12.6, "Refit", color=TEXT, fontsize=8.5, ha="center")
    b.text(0.86, -19.5, "other four\n(grey)", color=TEXT2, fontsize=8, ha="center")
    for src, mk in (("ML_RHEAs", "o"), ("Marker2018", "s")):
        s = DFT[DFT.source == src]
        b.scatter(s.x_Ta, s.dH, marker=mk, s=46, facecolor=TEXT, edgecolor="white", linewidth=1.5, zorder=5)
    b.axhline(0, color=TEXT2, lw=1)
    b.set_xlim(0, 1)
    b.set_ylim(-23, 1)
    b.set_xlabel("x(Ta)", color=TEXT, fontsize=10)
    b.set_ylabel("bcc ΔH_mix at 300 K (kJ/mol)", color=TEXT, fontsize=10)
    b.set_title("(b) bcc enthalpy of mixing vs DFT", loc="left", color=TEXT, fontsize=11)
    fig.tight_layout()
    fig.savefig(out_png, dpi=200, facecolor="white")


if __name__ == "__main__":
    main(*sys.argv[1:5])
