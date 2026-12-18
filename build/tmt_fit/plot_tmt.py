"""
Figure for the Ti-Mo-Ta ternary fit (fig_tmt_fit.png) and the section/solvus tables it uses.

  a-c  873 K sections on the RHEA9 binaries with bcc L0(Mo,Ta,Ti) = 0, +20 (adopted) and
       +40 kJ/mol, with the Nikitin samples
  d    1073 K section with Marker's -154.7 kJ/mol on the RHEA9 binaries
  e    Ti corner at 873 K: hcp solvus for 0 and +20 kJ/mol against Nikitin's data
  f    constraints on L0: DFT estimates (dft/dft_ternary.json) and the phase-equilibrium
       window (scan/scan_T0.csv, scan/gap_tmax.csv)

Usage: python plot_tmt.py   (writes sections/*.csv on first run, then reuses them)
"""
import json
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
from pycalphad import equilibrium, variables as v  # noqa: E402

from scan_T0 import solvus_s  # noqa: E402
from tmt_common import COMPS, HERE, NIKITIN, PHASES, db  # noqa: E402

INK, INK2, RULE = "#191919", "#666666", "#e7e7e7"
REGION = {"bcc": "#cce3fd", "bcc+hcp": "#fbd3bd", "bcc#1+bcc#2": "#ee7fac",
          "bcc#1+bcc#2+hcp": "#6a4ce2", "hcp": "#00b894", "other": "#999999"}
SQ3 = np.sqrt(3) / 2


def xy(xmo, xta):
    return xmo + 0.5 * xta, SQ3 * xta


def section(T0, T, step=0.02):
    path = os.path.join(HERE, "sections", f"section_T0_{T0:+.0f}_{T}K.csv")
    if os.path.exists(path):
        return pd.read_csv(path)
    g = np.round(np.arange(step / 2, 1.0, step), 4)
    eq = equilibrium(db(T0=T0), COMPS, PHASES, {v.T: T, v.P: 101325, v.N: 1, v.X("MO"): g, v.X("TA"): g},
                     calc_opts={"pdens": 500})
    ph, npf, X = eq.Phase.values.squeeze(), eq.NP.values.squeeze(), eq.X.values.squeeze()
    comps = list(eq.component.values)
    rows = []
    for i, xm in enumerate(g):
        for j, xt in enumerate(g):
            if xm + xt >= 1:
                continue
            sets = [(ph[i, j, k], X[i, j, k]) for k in range(ph.shape[-1])
                    if ph[i, j, k] and npf[i, j, k] > 1e-4]
            nb = sum(p == "BCC_A2" for p, _ in sets)
            if nb == 2:
                xs = [x for p, x in sets if p == "BCC_A2"]
                if np.abs(xs[0] - xs[1]).max() < 0.02:
                    nb = 1
            nh = any(p == "HCP_A3" for p, _ in sets)
            other = any(p not in ("BCC_A2", "HCP_A3") for p, _ in sets)
            lab = ("other" if other else {(1, False): "bcc", (1, True): "bcc+hcp", (2, False): "bcc#1+bcc#2",
                                           (2, True): "bcc#1+bcc#2+hcp", (0, True): "hcp"}.get((nb, nh), "other"))
            rows.append({"x_Mo": xm, "x_Ta": xt, "region": lab})
    os.makedirs(os.path.dirname(path), exist_ok=True)
    d = pd.DataFrame(rows)
    d.to_csv(path, index=False)
    return d


def solvus_line(T0, T=873):
    path = os.path.join(HERE, "sections", f"hcp_solvus_T0_{T0:+.0f}_{T}K.csv")
    if os.path.exists(path):
        return pd.read_csv(path)
    dbf = db(T0=T0)
    rows = []
    for r in (0, 0.01, 0.02, 0.035, 0.05, 0.075, 0.1, 0.15, 0.2, 0.3, 0.4, 0.5, 0.6, 0.8, 1.0):
        s = solvus_s(dbf, T, r)
        rows.append({"r_Mo": r, "s": s, "x_Mo": r * s, "x_Ta": (1 - r) * s})
    d = pd.DataFrame(rows)
    d.to_csv(path, index=False)
    return d


def triangle(ax, lim=1.0):
    ax.plot([0, lim, 0.5 * lim, 0], [0, 0, SQ3 * lim, 0], color=INK, lw=0.8)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.text(-0.02 * lim, -0.04 * lim, "Ti", ha="right", va="top", fontsize=9, color=INK)
    ax.text(lim + 0.02 * lim, -0.04 * lim, "Mo" if lim == 1 else f"x(Mo) = {lim:g}", ha="left" if lim == 1 else "right",
            va="top", fontsize=9, color=INK)
    ax.text(0.5 * lim, SQ3 * lim + 0.03 * lim, "Ta" if lim == 1 else f"x(Ta) = {lim:g}", ha="center", va="bottom",
            fontsize=9, color=INK)


def nikitin(ax, size=22):
    nk = pd.read_csv(NIKITIN, comment="#")
    for t, mk, fc in (("bcc+hcp", "o", INK), ("hcp_boundary", "o", "white")):
        s = nk[nk.type == t]
        X, Y = xy(s.x_Mo.values, s.x_Ta.values)
        ax.scatter(X, Y, s=size, marker=mk, facecolor=fc, edgecolor=INK, linewidth=0.9, zorder=5,
                   label="Nikitin bcc+hcp sample" if t == "bcc+hcp" else "Nikitin hcp solvus")


def draw_section(ax, d, title):
    for reg, c in REGION.items():
        s = d[d.region == reg]
        if len(s):
            X, Y = xy(s.x_Mo.values, s.x_Ta.values)
            ax.scatter(X, Y, s=9, marker="h", color=c, linewidth=0, label=reg)
    triangle(ax)
    nikitin(ax, size=10)
    ax.set_title(title, fontsize=9.5, color=INK, loc="left", pad=16)


def main():
    fig = plt.figure(figsize=(14, 9.2))
    gs = fig.add_gridspec(2, 3, hspace=0.18, wspace=0.12)
    cases = [(0.0, 873, "(a) binaries only, 873 K"), (20000.0, 873, "(b) + L0 = +20 kJ/mol (adopted), 873 K"),
             (40000.0, 873, "(c) + L0 = +40 kJ/mol, 873 K"),
             (-154731.2, 1073, "(d) + Marker L0 = -154.7 kJ/mol, 1073 K")]
    seen = set()
    for k, (t0, T, title) in enumerate(cases):
        ax = fig.add_subplot(gs[k // 3, k % 3])
        d = section(t0, T)
        seen |= set(d.region)
        draw_section(ax, d, title)
    # Ti corner
    ax = fig.add_subplot(gs[1, 1])
    lim = 0.055
    triangle(ax, lim)
    for t0, c, lab in ((0.0, "#257de0", "hcp solvus, binaries only"), (20000.0, "#f47230", "hcp solvus, L0 = +20 kJ/mol")):
        s = solvus_line(t0)
        X, Y = xy(s.x_Mo.values, s.x_Ta.values)
        ax.plot(X, Y, color=c, lw=2, label=lab, ls="-" if t0 == 0 else "--")
    nikitin(ax, size=36)
    ax.legend(loc="upper left", bbox_to_anchor=(-0.12, 1.04), fontsize=8, frameon=False, labelcolor=INK)
    ax.set_title("(e) Ti corner, 873 K", fontsize=9.5, color=INK, loc="left", pad=16)
    # constraints
    ax = fig.add_subplot(gs[1, 2])
    js = json.load(open(os.path.join(HERE, "dft", "dft_ternary.json")))
    est = [("ML_RHEAs SQS (PBEsol)", js["ML_RHEAs (PBEsol)"]["tern=T0"]["T"], None),
           ("ML_RHEAs, + L2(Ti-Mo)", js["ML_RHEAs (PBEsol)"]["tern=T0 +L2(Ti-Mo)"]["T"], None),
           ("Marker SQS (PBE)", js["Marker 2018 (PBE)"]["tern=T0"]["T"], None),
           ("joint", js["joint"]["T"], js["joint"]["se"]),
           ("joint, + L2(Ti-Mo)", js["joint +L2(Ti-Mo)"]["T"], js["joint +L2(Ti-Mo)"]["se"])]
    se_ml = 8565  # from dft_ternary.txt (T0 fit, ML_RHEAs)
    scan = pd.read_csv(os.path.join(HERE, "scan", "scan_T0.csv"))
    ax.axvspan(-40, 25, color="#cce3fd", lw=0)
    ax.axvspan(25, 40, color="#fbd3bd", lw=0)
    ax.axvspan(40, 75, color="#ee7fac", alpha=0.45, lw=0)
    top = len(est) + 0.35
    ax.text(-7, top, "no bcc gap at 873 K,\n7/7 Nikitin samples bcc+hcp", fontsize=7.8, color=INK, ha="center", va="bottom")
    ax.text(32.5, top, "gap at\n873 K", fontsize=7.8, color=INK, ha="center", va="bottom")
    ax.text(57.5, top, "gap, a sample\nleaves bcc+hcp", fontsize=7.8, color=INK, ha="center", va="bottom")
    for i, (lab, t, se) in enumerate(est):
        y = len(est) - 1 - i
        if lab.startswith("ML_RHEAs SQS"):
            se = se_ml
        if se:
            ax.errorbar(t / 1000, y, xerr=se / 1000, fmt="o", color="#257de0", ms=6, capsize=3, lw=1.5)
        else:
            ax.plot(t / 1000, y, "o", color="#257de0", ms=6)
        ax.text(-38, y, lab, fontsize=7.8, color=INK, ha="left", va="center")
    ax.annotate("Marker CALPHAD fit, -154.7\n(gap at 1073 K on RHEA9)", xy=(-40, -0.9), xytext=(-37, -0.9),
                fontsize=7.8, color=INK, va="center",
                arrowprops=dict(arrowstyle="<-", color="#f47230", lw=1.5))
    ax.axvline(20, color=INK, lw=1.2)
    ax.text(19, -1.75, "adopted +20", fontsize=8, color=INK, ha="right")
    ax.set_xlim(-40, 75)
    ax.set_ylim(-2.1, len(est) + 1.5)
    ax.set_yticks([])
    for sp in ("top", "right", "left"):
        ax.spines[sp].set_visible(False)
    ax.spines["bottom"].set_color(RULE)
    ax.tick_params(colors=INK2, labelsize=8.5)
    ax.set_xlabel("bcc L0(Mo,Ta,Ti), kJ/mol (temperature independent)", fontsize=9, color=INK)
    ax.set_title("(f) DFT estimates vs. the phase-equilibrium window", fontsize=9.5, color=INK, loc="left")
    handles = [plt.Line2D([], [], marker="h", ls="", color=REGION[r], ms=9, label=r) for r in REGION if r in seen]
    handles += [plt.Line2D([], [], marker="o", ls="", mfc=INK, mec=INK, label="Nikitin bcc+hcp sample"),
                plt.Line2D([], [], marker="o", ls="", mfc="white", mec=INK, label="Nikitin hcp solvus")]
    fig.legend(handles=handles, loc="lower center", ncol=len(handles), frameon=False, fontsize=8.5, labelcolor=INK)
    fig.suptitle("Ti-Mo-Ta: bcc ternary parameter on the RHEA9 binaries", fontsize=11.5, color=INK, x=0.125, y=0.95, ha="left")
    fig.savefig(os.path.join(HERE, "fig_tmt_fit.png"), dpi=150, bbox_inches="tight")


if __name__ == "__main__":
    main()
