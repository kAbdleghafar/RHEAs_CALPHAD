"""
Figure for the Ti-Nb-Ta ternary check (fig_tnt_fit.png).

  a  823 K section, RHEA9 binaries only, with the Na & Warnes boundary points
  b  823 K section with Marker et al.'s ternary (v_Nb, v_Ta form)
  c  1073 K section with Marker et al.'s ternary: bcc miscibility gap
  d  823 K boundary residual (model - data, along the ray from Ti) vs L0
  e  HfNbTaTiZr bcc solvus vs L0 (calphad_screen.py), against single bcc at 1473 K
  f  DFT estimates of the ternary excess

Usage: python plot_tnt.py   (computes sections/*.csv on first run)
"""
import json
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
from pycalphad import equilibrium, variables as v  # noqa: E402

from common import COMPS, HERE, NA, PHASES, db  # noqa: E402

INK, INK2, RULE = "#191919", "#666666", "#e7e7e7"
BLUE, ORANGE = "#257de0", "#f47230"
REGION = {"bcc": "#cce3fd", "bcc+hcp": "#fbd3bd", "bcc#1+bcc#2": "#ee7fac",
          "bcc#1+bcc#2+hcp": "#6a4ce2", "other": "#999999"}
SQ3 = np.sqrt(3) / 2
MARKER = dict(L0=-136603.3, L1=-136602.7)


def xy(xnb, xta):
    return xnb + 0.5 * xta, SQ3 * xta


def section(tag, kw, T, step=0.02):
    path = os.path.join(HERE, "sections", f"section_{tag}_{T}K.csv")
    if os.path.exists(path):
        return pd.read_csv(path)
    g = np.round(np.arange(step / 2, 1.0, step), 4)
    eq = equilibrium(db(**kw), COMPS, PHASES, {v.T: T, v.P: 101325, v.N: 1, v.X("NB"): g, v.X("TA"): g},
                     calc_opts={"pdens": 500})
    ph, npf, X = eq.Phase.values.squeeze(), eq.NP.values.squeeze(), eq.X.values.squeeze()
    rows = []
    for i, xn in enumerate(g):
        for j, xt in enumerate(g):
            if xn + xt >= 1:
                continue
            sets = [(ph[i, j, k], X[i, j, k]) for k in range(ph.shape[-1]) if ph[i, j, k] and npf[i, j, k] > 1e-4]
            bx = [x for p, x in sets if p == "BCC_A2"]
            nb = len(bx)
            if nb == 2 and np.abs(bx[0] - bx[1]).max() < 0.02:
                nb = 1
            nh = any(p == "HCP_A3" for p, _ in sets)
            other = any(p not in ("BCC_A2", "HCP_A3") for p, _ in sets)
            lab = "other" if other else {(1, False): "bcc", (1, True): "bcc+hcp", (2, False): "bcc#1+bcc#2",
                                         (2, True): "bcc#1+bcc#2+hcp"}.get((nb, nh), "other")
            rows.append({"x_Nb": xn, "x_Ta": xt, "region": lab})
    os.makedirs(os.path.dirname(path), exist_ok=True)
    d = pd.DataFrame(rows)
    d.to_csv(path, index=False)
    return d


def triangle(ax):
    ax.plot([0, 1, 0.5, 0], [0, 0, SQ3, 0], color=INK, lw=0.8)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.text(-0.02, -0.04, "Ti", ha="right", va="top", fontsize=9, color=INK)
    ax.text(1.02, -0.04, "Nb", ha="left", va="top", fontsize=9, color=INK)
    ax.text(0.5, SQ3 + 0.03, "Ta", ha="center", va="bottom", fontsize=9, color=INK)


def draw_section(ax, d, title, points=True):
    for reg, c in REGION.items():
        s = d[d.region == reg]
        if len(s):
            X, Y = xy(s.x_Nb.values, s.x_Ta.values)
            ax.scatter(X, Y, s=9, marker="h", color=c, linewidth=0)
    triangle(ax)
    if points:
        na = pd.read_csv(NA, comment="#")
        X, Y = xy(na.x_Nb.values, na.x_Ta.values)
        ax.scatter(X, Y, s=30, facecolor="white", edgecolor=INK, linewidth=1.1, zorder=5)
        for i, (a, b) in enumerate(zip(X, Y)):
            ax.text(a + 0.025, b, str(i + 1), fontsize=8, color=INK, va="center")
    ax.set_title(title, fontsize=9.5, color=INK, loc="left", pad=16)


def style(ax):
    for sp in ("top", "right"):
        ax.spines[sp].set_visible(False)
    for sp in ("left", "bottom"):
        ax.spines[sp].set_color(RULE)
    ax.tick_params(colors=INK2, labelsize=8.5)
    ax.grid(color=RULE, lw=0.6)


def main():
    fig = plt.figure(figsize=(14, 9.4))
    gs = fig.add_gridspec(2, 3, hspace=0.32, wspace=0.22)
    for k, (tag, kw, T, title) in enumerate([("L0_0", dict(L0=0.0), 823, "(a) binaries only, 823 K"),
                                            ("marker", MARKER, 823, "(b) + Marker ternary, 823 K"),
                                            ("marker", MARKER, 1073, "(c) + Marker ternary, 1073 K")]):
        ax = fig.add_subplot(gs[0, k])
        draw_section(ax, section(tag, kw, T), title, points=(T == 823))
    # (d) boundary residuals
    ax = fig.add_subplot(gs[1, 0])
    f = pd.read_csv(os.path.join(HERE, "scan", "fine_823K.csv"))
    sc = pd.read_csv(os.path.join(HERE, "scan", "scan_boundary_823K.csv"))
    sc = sc[sc.variant.str.startswith("L0=")].copy()
    sc["L0"] = sc.variant.str[3:].astype(float)
    for i, mk in zip(range(3), ("o", "s", "D")):
        pts = pd.concat([f[["L0", f"ds_{i+1}"]].rename(columns={f"ds_{i+1}": "ds"}),
                         sc.groupby("L0").nth(i)[["L0", "ds"]] if False else
                         sc.iloc[i::3][["L0", "ds"]]]).drop_duplicates("L0").sort_values("L0")
        pts = pts[(pts.L0 >= -50000) & (pts.L0 <= 40000)]
        ax.plot(pts.L0 / 1000, pts.ds, marker=mk, ms=4.5, lw=1.4, color=[BLUE, ORANGE, "#00b894"][i],
                label=f"point {i+1}")
    ax.axhline(0, color=INK2, lw=1)
    ax.axvline(0, color=INK, lw=1.2)
    ax.set_xlabel("bcc L0(Nb,Ta,Ti), kJ/mol", fontsize=9, color=INK)
    ax.set_ylabel("s_model - s_data (s = 1 - x_Ti)", fontsize=9, color=INK)
    ax.legend(fontsize=8, frameon=False, labelcolor=INK, loc="upper left")
    ax.set_title("(d) Na & Warnes 823 K boundary points", fontsize=9.5, color=INK, loc="left")
    style(ax)
    # (e) HfNbTaTiZr solvus
    ax = fig.add_subplot(gs[1, 1])
    h = pd.read_csv(os.path.join(HERE, "scan", "hfnbtatizr_solvus.csv"))
    hc = h[h.variant != "Marker"]
    ax.plot(hc.L0 / 1000, hc.T_solvus_K, "o-", color=BLUE, ms=5, lw=1.6, label="constant L0")
    m = h[h.variant == "Marker"].iloc[0]
    ax.plot([-91.1], [m.T_solvus_K], "s", color=ORANGE, ms=7, label="Marker form (at its mean, -91)")
    ax.axhline(1473, color=INK, lw=1, ls="--")
    ax.text(-95, 1478, "single bcc after 24-48 h at 1473 K", fontsize=8, color=INK, va="bottom")
    ax.set_xlabel("bcc L0(Nb,Ta,Ti), kJ/mol", fontsize=9, color=INK)
    ax.set_ylabel("HfNbTaTiZr bcc solvus (K)", fontsize=9, color=INK)
    ax.set_ylim(1270, 1560)
    ax.legend(fontsize=8, frameon=False, labelcolor=INK, loc="upper center", bbox_to_anchor=(0.64, 1.0))
    ax.set_title("(e) HfNbTaTiZr", fontsize=9.5, color=INK, loc="left")
    style(ax)
    # (f) DFT
    ax = fig.add_subplot(gs[1, 2])
    js = json.load(open(os.path.join(HERE, "dft", "dft_ternary.json")))
    est = [("ML_RHEAs SQS (PBEsol)", js["ML_RHEAs (PBEsol)"]["tern=T0"]["T"], 10663),
           ("ML_RHEAs, + L2(Ti-Nb)", js["ML_RHEAs (PBEsol)"]["tern=T0 +L2(Ti-Nb)"]["T"], 7727),
           ("Marker SQS (PBE)", js["Marker 2018 (PBE)"]["tern=T0"]["T"], 35916),
           ("Marker, + L2(Ti-Nb)", js["Marker 2018 (PBE)"]["tern=T0 +L2(Ti-Nb)"]["T"], 11261),
           ("joint", js["joint"]["T"], js["joint"]["se"])]
    for i, (lab, t, se) in enumerate(est):
        y = len(est) - 1 - i
        c = BLUE if lab.startswith("ML") else (ORANGE if lab.startswith("Marker") else INK2)
        ax.errorbar(t / 1000, y, xerr=se / 1000, fmt="o", color=c, ms=6, capsize=3, lw=1.5)
        ax.text(-138, y + 0.33, lab, fontsize=8, color=INK, va="center")
    ax.axvline(0, color=INK, lw=1.2)
    ax.axvspan(5, 10, color="#cce3fd", lw=0)
    ax.text(11, -0.85, "823 K points\nprefer +5 to +10", fontsize=7.8, color=INK)
    ax.set_xlim(-140, 40)
    ax.set_ylim(-1.2, len(est) - 0.2)
    ax.set_yticks([])
    for sp in ("top", "right", "left"):
        ax.spines[sp].set_visible(False)
    ax.spines["bottom"].set_color(RULE)
    ax.tick_params(colors=INK2, labelsize=8.5)
    ax.set_xlabel("DFT ternary excess T, kJ/mol", fontsize=9, color=INK)
    ax.set_title("(f) DFT: the two sets disagree", fontsize=9.5, color=INK, loc="left")
    handles = [plt.Line2D([], [], marker="h", ls="", color=REGION[r], ms=9, label=r)
               for r in ("bcc", "bcc+hcp", "bcc#1+bcc#2", "bcc#1+bcc#2+hcp")]
    handles += [plt.Line2D([], [], marker="o", ls="", mfc="white", mec=INK, label="Na & Warnes bcc boundary, 823 K")]
    fig.legend(handles=handles, loc="upper center", bbox_to_anchor=(0.5, 0.52), ncol=len(handles), frameon=False,
               fontsize=8.5, labelcolor=INK)
    fig.suptitle("Ti-Nb-Ta: no bcc ternary is adopted; Marker et al.'s is rejected on the RHEA9 binaries",
                 fontsize=11.5, color=INK, x=0.125, y=0.96, ha="left")
    fig.savefig(os.path.join(HERE, "fig_tnt_fit.png"), dpi=150, bbox_inches="tight")


if __name__ == "__main__":
    main()
