"""
Figure: Mo-Ti refit vs Saunders 1998 and Jiang 2020 (without its DFT-only compounds).
(a) liquidus, solidus and beta transus from the pycalphad phase maps of survey.py, with the
    range of the eight SGTE assessments as a grey band;
(b) bcc enthalpy of mixing at 300 K vs the DFT points.

    python plot_timo.py survey fits/fit_B.json fig_timo_refit.png
survey/ holds map_<tdb>.csv (from survey.py) for every assessment and survey_hmix.csv.
"""
import glob
import os
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

TEXT, TEXT2, GRID = "#191919", "#666666", "#e7e7e7"
SERIES = [("MoTi-98Sau-LB", "Saunders 1998 (previous RHEA9)", "#257de0"),
          ("MoTi-26fit", "Refit (this work)", "#f47230"),
          ("MoTi-20Jia-nocomp", "Jiang 2020, no compounds", "#00b894")]
ASSESSMENTS = ["MoTi-16Yan", "MoTi-18Hu", "MoTi-20Jia", "MoTi-23Dac", "MoTi-93Jin", "MoTi-96Shi",
               "MoTi-98Sau-LB", "MoTi-99Chu"]


def lines(mapcsv):
    m = pd.read_csv(mapcsv).fillna("")
    out = []
    for x, g in m.groupby("x_Mo"):
        g = g.sort_values("T")
        liq = g[g.phases.str.contains("LIQUID")]
        only = g[g.phases == "LIQUID"]
        tl = only["T"].min() if len(only) else np.nan
        ts = liq["T"].min() if len(liq) else np.nan
        bcc = (g.phases == "BCC_A2").to_numpy()
        T = g["T"].to_numpy()
        tb = np.nan
        if bcc.any():
            i = np.where(bcc)[0].max()
            while i > 0 and bcc[i - 1]:
                i -= 1
            tb = T[i] if i > 0 else np.nan  # nan: single bcc down to the grid bottom
        out.append((x, tl, ts, tb))
    return pd.DataFrame(out, columns=["x", "TL", "TS", "Tb"])


def style(ax):
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    for s in ("left", "bottom"):
        ax.spines[s].set_color(GRID)
    ax.tick_params(colors=TEXT2, labelsize=9)
    ax.grid(color=GRID, linewidth=0.8)
    ax.set_axisbelow(True)


def main(root, fit_json, out_png):
    fig, (a, b) = plt.subplots(1, 2, figsize=(11, 4.6), gridspec_kw={"width_ratios": [1.25, 1]})
    for ax in (a, b):
        style(ax)

    # (a) range of the eight assessments
    L = {n: lines(os.path.join(root, f"map_{n}.csv")) for n in ASSESSMENTS}
    allL = pd.concat([d.assign(tdb=n) for n, d in L.items()])
    for col in ("TL", "TS"):
        r = allL.groupby("x")[col].agg(["min", "max"])
        a.fill_between(r.index, r["min"], r["max"], color="#d9d9d9", lw=0, zorder=1)
    rb = allL[allL.x <= 0.2].groupby("x")["Tb"].agg(["min", "max"])
    a.fill_between(rb.index, rb["min"], rb["max"], color="#d9d9d9", lw=0, zorder=1)
    for name, label, col in SERIES:
        d = lines(os.path.join(root, f"map_{name}.csv"))
        for c in ("TL", "TS"):
            a.plot(d.x, d[c], color=col, lw=2, solid_capstyle="round", zorder=3)
        db = d[d.x <= 0.3]
        a.plot(db.x, db.Tb, color=col, lw=2, zorder=3, label=label)
    a.text(0.22, 2700, "L", color=TEXT2, fontsize=10)
    a.annotate("L + β", xy=(0.66, 2560), xytext=(0.76, 2250), color=TEXT2, fontsize=9,
               arrowprops=dict(arrowstyle="-", color=TEXT2, lw=0.8))
    a.text(0.55, 1600, "β (bcc)", color=TEXT2, fontsize=10)
    a.text(0.03, 760, "α + β", color=TEXT2, fontsize=9)
    a.set_xlim(0, 1)
    a.set_ylim(700, 3000)
    a.set_xlabel("x(Mo)", color=TEXT, fontsize=10)
    a.set_ylabel("Temperature (K)", color=TEXT, fontsize=10)
    a.set_title("(a) Mo–Ti phase boundaries", loc="left", color=TEXT, fontsize=11)
    a.text(0.98, 720, "grey band: range of the eight SGTE assessments", color=TEXT2, fontsize=8, ha="right")
    leg = a.legend(frameon=False, fontsize=9, loc="lower right", bbox_to_anchor=(1.0, 0.08))
    for t in leg.get_texts():
        t.set_color(TEXT)

    # (b) bcc enthalpy of mixing
    x = np.linspace(0, 1, 201)
    hm = pd.read_csv(os.path.join(root, "survey_hmix.csv"))
    import json
    fitp = json.load(open(fit_json))["parameters"]
    Ls = {"MoTi-98Sau-LB": [2000, -2000], "MoTi-26fit": [fitp["a0"], fitp["a1"]],
          "MoTi-20Jia-nocomp": [-43423.99, -25154.59, -8461.4]}
    for name, label, col in SERIES:
        d = 2 * x - 1
        h = x * (1 - x) * sum(Lk * d ** k for k, Lk in enumerate(Ls[name])) / 1e3
        b.plot(x, h, color=col, lw=2, zorder=3)
    for txt, xy in (("Saunders 1998", (0.30, 0.95)), ("Refit", (0.60, -8.95)), ("Jiang 2020", (0.66, -12.4))):
        b.text(*xy, txt, color=TEXT, fontsize=8.5, ha="center")
    dft = hm.drop_duplicates(["x_Mo", "source"])
    for src, mk, lab in (("ML_RHEAs", "o", "DFT, ML_RHEAs SQS (PBEsol)"), ("Marker2018", "s", "DFT, Marker et al. 2018 (PBE)")):
        s = dft[dft.source == src]
        b.scatter(s.x_Mo, s.dH_DFT, marker=mk, s=42, facecolor=TEXT, edgecolor="white", linewidth=1.5, zorder=4, label=lab)
    b.axhline(0, color=TEXT2, lw=1)
    b.set_ylim(-13, 1.6)
    b.set_xlim(0, 1)
    b.set_xlabel("x(Mo)", color=TEXT, fontsize=10)
    b.set_ylabel("bcc ΔH_mix at 300 K (kJ/mol)", color=TEXT, fontsize=10)
    b.set_title("(b) bcc enthalpy of mixing vs DFT", loc="left", color=TEXT, fontsize=11)
    leg = b.legend(frameon=False, fontsize=8.5, loc="lower left")
    for t in leg.get_texts():
        t.set_color(TEXT)
    fig.tight_layout()
    fig.savefig(out_png, dpi=200, facecolor="white")


if __name__ == "__main__":
    main(*sys.argv[1:4])
