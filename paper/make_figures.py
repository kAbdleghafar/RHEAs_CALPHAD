"""
Figures of the manuscript, drawn from the result files of the repository (nothing is recalculated).

    python paper/make_figures.py        # run from anywhere; writes paper/figures/*.png and *.pdf

fig1_dft_parity     bcc mixing enthalpy at x = 0.5 of the 36 binaries, RHEA9 against DFT (build/mov_check/survey_dft.txt)
fig2_binaries       the five binaries of Table 2: calculated diagrams (validation/binary_diagrams.csv) and the data they are judged by
fig3_ascast_map     as-cast alloys with checked labels: single-bcc window and T0(bcc/hcp) (ml/data/features.csv)
fig4_annealed       annealed alloys: anneal temperature minus calculated solvus (validation/annealed/annealed_rhea9.csv)
figS1_melting       calculated solidus and liquidus minus the measured melting temperature (validation/melting/calculated.csv)
fig5_primary_phase  first phase to solidify in Cr-Nb-Ta and Cr-Nb-V: observed symbols, calculated Laves field (validation/primary_phase/)
fig6_aluminium      alloys with Al: measured phase sets of the ternary systems (build/al/ternary/summary.csv); B2 ordering temperatures
                    (build/al/b2_order/v11.csv, build/al/test2/v11_ordering_result.csv)
"""
import os
import re

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.collections import LineCollection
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


def binaries():
    """data: Rudy 1969 as in build/mov_check/melting_and_refit.py, build/vw_check/rudy_vw.py, build/tiw_check/compare_tiw.py;
    Mo-Ti and Mo-Ta: median and range of the published assessments, build/*_refit/survey/survey_features.csv"""
    d = pd.read_csv(os.path.join(ROOT, "validation", "binary_diagrams.csv"))
    C = 273.
    solid = {"Mo-V": [(20, 2418), (30, 2376), (40, 2299), (50, 2233), (60, 2190), (70, 2124), (80, 2047), (90, 1981)],
             "V-W": [(5, 1975), (10, 2013), (20, 2106), (30, 2189), (50, 2366), (60, 2456), (80, 2734)],
             "Ti-W": [(2.2, 1720), (9.7, 1795), (14.7, 1833), (20, 1853), (25, 1935), (30, 1920), (35, 1990), (40, 2006), (45, 2020),
                      (50, 2067), (55, 2102), (65, 2157), (70, 2235), (80, 2407), (90, 2870)]}
    collapse = {"Mo-V": [(20, 2517), (30, 2480), (40, 2411), (50, 2347), (60, 2277), (70, 2217), (80, 2129), (90, 2063)],
                "V-W": [(5, 2009), (10, 2170), (20, 2226), (30, 2293), (50, 2507), (60, 2605), (80, 2949)],
                "Ti-W": [(10, 1845), (15, 1950), (20, 2003), (25, 2136), (30, 2143), (40, 2405), (50, 2532), (70, 2842), (80, 3042), (90, 3212)]}
    two, one = [(25, 1206), (25, 1128), (35, 1204), (35, 1122), (45, 1131)], [(25, 1291), (35, 1287), (15, 1124), (55, 1125), (65, 1130)]
    fig, axes = plt.subplots(2, 3, figsize=(7.3, 5.0))
    pts = lambda ax, v, **k: ax.scatter([x / 100 for x, _ in v], [t + C for _, t in v], zorder=4, **k)  # noqa: E731
    full, hollow = dict(s=13, color=INK, lw=0), dict(s=13, facecolor="white", edgecolor=INK, lw=0.7)
    for ax, (pair, tag) in zip(axes.flat, (("Mo-Ti", "a"), ("Mo-Ta", "b"), ("Mo-V", "c"), ("V-W", "d"), ("Ti-W", "e"))):
        for new, c, lw in ((False, ORANGE, 1.0), (True, BLUE, 1.4)):
            g = d[(d.pair == pair) & ((d.database == "RHEA9") == new)]
            seg = []
            for (a, b), h in g.groupby(["phase_1", "phase_2"]):
                h = h.sort_values(["T_K", "x_1"])
                if h.T_K.duplicated().any():       # two fields of the same phases at one temperature: keep them apart
                    h = h.assign(n=h.groupby("T_K").cumcount())
                else:
                    h = h.assign(n=0)
                for _, q in h.groupby("n"):
                    for x in ("x_1", "x_2"):
                        p = q[["T_K", x]].to_numpy()
                        seg += [[(u[1], u[0]), (w[1], w[0])] for u, w in zip(p[:-1], p[1:]) if w[0] - u[0] < 6 and abs(w[1] - u[1]) < 0.12]
                    if a == b:                      # close the top of a miscibility gap
                        e = q.iloc[-1]
                        seg.append([(e.x_1, e.T_K), (e.x_2, e.T_K)])
            h = g[(g.phase_1 == "HCP_A3") & (g.x_2 > 0.3)]
            if pair == "Ti-W":                      # three-phase line hcp + bcc + bcc
                e = h.loc[h.T_K.idxmax()]
                seg.append([(e.x_1, e.T_K), (e.x_2, e.T_K)])
            ax.add_collection(LineCollection(seg, colors=c, linewidths=lw, zorder=3 if new else 2, linestyles="-"))
        if pair in solid:
            pts(ax, solid[pair], marker="o", **full)
            pts(ax, collapse[pair], marker="^", **hollow)
        else:
            f = pd.read_csv(os.path.join(ROOT, "build", {"Mo-Ti": "timo_refit", "Mo-Ta": "mota_refit"}[pair], "survey", "survey_features.csv"))
            for k in f.columns:
                if k[:3] in ("TL_", "TS_") or k.startswith("Tbeta_"):
                    x = float(k.split("_")[1])
                    x = 1 - x if pair == "Mo-Ti" else x
                    ax.errorbar([x], [f[k].median()], [[f[k].median() - f[k].min()], [f[k].max() - f[k].median()]], fmt="s", ms=2.6,
                                color=INK, ecolor=SOFT, elinewidth=0.7, zorder=4)
        if pair == "Ti-W":
            pts(ax, two, marker="D", **full)
            pts(ax, one, marker="D", **hollow)
        A, B = pair.split("-")
        lo = {"Mo-Ti": 700, "Mo-Ta": 2800, "Mo-V": 700, "V-W": 700, "Ti-W": 700}[pair]
        ax.set(xlim=(0, 1), ylim=(lo, {"Mo-Ti": 3000, "Mo-Ta": 3350, "Mo-V": 3000}.get(pair, 3800)), xlabel=f"$x$({B})")
        ax.set_title(f"({tag}) {A}–{B}", fontsize=8.5, loc="left")
    for ax in axes[:, 0]:
        ax.set_ylabel("temperature (K)")
    k = axes[1, 2]
    k.axis("off")
    h = [plt.Line2D([], [], color=BLUE, lw=1.4), plt.Line2D([], [], color=ORANGE, lw=1.0),
         plt.Line2D([], [], marker="s", ms=3, color=INK, lw=0), plt.Line2D([], [], marker="o", ms=3.6, color=INK, lw=0),
         plt.Line2D([], [], marker="^", ms=3.8, mfc="white", mec=INK, lw=0), plt.Line2D([], [], marker="D", ms=3.4, color=INK, lw=0),
         plt.Line2D([], [], marker="D", ms=3.4, mfc="white", mec=INK, lw=0)]
    k.legend(h, ["RHEA9", "assessment used before", "median and range of\npublished assessments", "measured solidus",
                 "specimen collapsed\n(lower limit of liquidus)", "two bcc phases observed", "one bcc phase observed"],
             loc="center left", bbox_to_anchor=(-0.05, 0.5), fontsize=7.5, labelspacing=0.8)
    fig.tight_layout(w_pad=1.0, h_pad=1.2)
    save(fig, "fig2_binaries")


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
    save(fig, "fig3_ascast_map")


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
    save(fig, "fig4_annealed")


def melting():
    d = pd.read_csv(os.path.join(ROOT, "validation", "melting", "calculated.csv"))
    fig, (a, b) = plt.subplots(1, 2, figsize=(7.2, 3.3), gridspec_kw={"width_ratios": [1.25, 1], "wspace": 0.75})
    m = d[d.source == "Nb-Ti-Zr map"]
    for kind, face, name in (("binary edge", "white", "binary edges (20)"), ("ternary", BLUE, "ternary alloys (54)")):
        g = m[m.kind == kind]
        a.scatter(100 * g.Nb, g.T_solidus_K - g.T_meas_K, s=20, facecolor=face, edgecolor=BLUE if face == "white" else "white",
                  lw=1.0 if face == "white" else 0.6, zorder=3, label=name)
    a.axhline(0, color=SOFT, lw=0.8, zorder=1)
    a.set(xlabel="Nb content (at.%)", ylabel="calculated solidus minus measured (K)", xlim=(-3, 93), ylim=(-175, 75))
    a.set_title("(a) Nb–Ti–Zr", loc="left", fontsize=8.5)
    a.legend(loc="upper right", fontsize=7.5, handletextpad=0.1)
    s = d[d.kind.isin(["single alloy", "commercial alloy"])].iloc[::-1].reset_index(drop=True)
    for i, r in s.iterrows():
        lo, hi = r.T_solidus_K - r.T_meas_K, r.T_liquidus_K - r.T_meas_K
        if r.quantity != "liquidus":
            b.plot([lo, hi], [i, i], color=BLUE, lw=1.4, solid_capstyle="butt", zorder=2)
            b.scatter([lo], [i], s=24, color=BLUE, edgecolor="white", lw=0.6, zorder=3)
        b.scatter([hi], [i], s=24, facecolor="white", edgecolor=BLUE, lw=1.1, zorder=3)
    b.scatter([], [], s=24, color=BLUE, label="solidus")
    b.scatter([], [], s=24, facecolor="white", edgecolor=BLUE, lw=1.1, label="liquidus")
    b.axvline(0, color=SOFT, lw=0.8, zorder=1)
    b.set(yticks=range(len(s)), yticklabels=[re.sub(r" \(.*", "", n) for n in s.alloy], xlabel="calculated minus measured (K)",
          ylim=(-0.6, len(s) - 0.4), xlim=(-150, 390))
    b.tick_params(axis="y", length=0, labelcolor=INK, labelsize=7.5)
    b.set_title("(b) Single alloys (wt% unless equiatomic)", loc="left", fontsize=8.5, x=-0.55)
    b.legend(loc="lower right", bbox_to_anchor=(1.02, 0.12), fontsize=7.5, handletextpad=0.1)
    save(fig, "figS1_melting")


def primary_phase():
    d = pd.read_csv(os.path.join(ROOT, "validation", "primary_phase", "labels.csv"))
    f = pd.read_csv(os.path.join(ROOT, "validation", "primary_phase", "field.csv"))
    h = np.sqrt(3) / 2
    fig, axes = plt.subplots(1, 2, figsize=(7.2, 3.5), gridspec_kw={"wspace": 0.08})
    for ax, sy, el, tag in zip(axes, ("Cr-Nb-Ta", "Cr-Nb-V"), ("Ta", "V"), "ab"):
        g = f[f.system == sy]
        nb, z = g.Nb.values, 1 - g.Cr.values - g.Nb.values
        ax.tricontourf(z + nb / 2, nb * h, g.first_solid.str.contains("LAVES").astype(float), levels=[0.5, 1.5], colors=["#fbdccb"], zorder=1)
        if sy == "Cr-Nb-V":      # the same field without the ternary Laves parameter
            o = pd.read_csv(os.path.join(ROOT, "validation", "primary_phase", "field_before_crnbv.csv"))
            o = o[o.system == sy]
            ax.tricontour(1 - o.Cr.values - o.Nb.values / 2, o.Nb.values * h, o.first_solid.str.contains("LAVES").astype(float), levels=[0.5],
                          colors=[INK], linestyles="--", linewidths=0.9, zorder=3)
        ax.plot([0, 1, 0.5, 0], [0, 0, h, 0], color=SOFT, lw=0.9, zorder=2, clip_on=False)
        for t in (0.2, 0.4, 0.6, 0.8):
            for a, b in (((t, 0), (0.5 + t / 2, (1 - t) * h)), ((t, 0), (t / 2, t * h)), ((t / 2, t * h), (1 - t / 2, t * h))):
                ax.plot([a[0], b[0]], [a[1], b[1]], color=GRID, lw=0.5, zorder=1.5)
            ax.text(t, -0.025, f"{100 * t:.0f}", ha="center", va="top", fontsize=6.5, color=SOFT)
            ax.text(t / 2 - 0.02, t * h, f"{100 * t:.0f}", ha="right", va="center", fontsize=6.5, color=SOFT)
        ax.text(-0.02, -0.03, "Cr", ha="right", va="top")
        ax.text(1.02, -0.03, el, ha="left", va="top")
        ax.text(0.5, h + 0.02, "Nb", ha="center", va="bottom")
        ax.text(0.5, -0.09, f"at.% {el}", ha="center", va="top", fontsize=7.5, color=SOFT)
        ax.text(0.15, 0.47, "at.% Nb", ha="right", va="bottom", rotation=60, fontsize=7.5, color=SOFT)
        q = d[d.system == sy]
        for sel, mk, c, face, size in ((q.primary == "bcc", "o", BLUE, BLUE, 24), ((q.primary == "Laves") & (q.type != "U"), "^", ORANGE, ORANGE, 30),
                                       (q.type == "U", "^", ORANGE, "white", 30), (q.primary == "eutectic", "s", INK, "white", 20)):
            tot = q[["Cr", "Nb", "Ta", "V"]].sum(axis=1)
            x, y = (q[el] + q.Nb / 2) / tot, q.Nb / tot * h
            ax.scatter(x[sel], y[sel], s=size, marker=mk, facecolor=face, edgecolor="white" if face == c else c, lw=0.6 if face == c else 1.0, zorder=4)
        ax.set_title(f"({tag}) {sy.replace('-', '–')}", loc="left", fontsize=8.5)
        ax.set_aspect("equal")
        ax.set(xlim=(-0.08, 1.08), ylim=(-0.12, 0.95))
        ax.axis("off")
    hs = [plt.Line2D([], [], ls="", marker="o", color=BLUE, mec="white", ms=6), plt.Line2D([], [], ls="", marker="^", color=ORANGE, mec="white", ms=6.5),
          plt.Line2D([], [], ls="", marker="^", mfc="white", mec=ORANGE, ms=6), plt.Line2D([], [], ls="", marker="s", mfc="white", mec=INK, ms=5),
          plt.Rectangle((0, 0), 1, 1, fc="#fbdccb"), plt.Line2D([], [], color=INK, ls="--", lw=0.9)]
    fig.legend(hs, ["bcc first", "Laves first", "unidentified phase first", "eutectic", "calculated: Laves first", "without ternary parameter"], loc="lower center",
               ncol=3, fontsize=7.5, bbox_to_anchor=(0.5, -0.08), handletextpad=0.5, columnspacing=1.6)
    save(fig, "fig5_primary_phase")


def aluminium():
    t = pd.read_csv(os.path.join(ROOT, "build", "al", "ternary", "summary.csv")).iloc[::-1].reset_index(drop=True)
    fig, (a, b) = plt.subplots(1, 2, figsize=(7.2, 3.3), gridspec_kw={"width_ratios": [1, 1.05], "wspace": 0.32})
    x0, x1 = 100 * t.without_ternary / t.states, 100 * t.version11 / t.states
    for i in range(len(t)):
        a.plot([x0[i], x1[i]], [i, i], color=BLUE, lw=1.4, zorder=2)
    a.scatter(x0, t.index, s=24, facecolor="white", edgecolor=BLUE, lw=1.1, zorder=3, label="without ternary terms", clip_on=False)
    a.scatter(x1, t.index, s=24, color=BLUE, edgecolor="white", lw=0.6, zorder=3, label="RHEA10", clip_on=False)
    a.set(yticks=t.index, yticklabels=[f"{s.replace('-', '–')} ({n})" for s, n in zip(t.system, t.states)], xlim=(0, 100), ylim=(-0.6, len(t) - 0.4),
          xlabel="measured phase sets reproduced (%)")
    a.tick_params(axis="y", length=0, labelcolor=INK, labelsize=7.5)
    a.set_title("(a) Ternary systems", loc="left", fontsize=8.5, y=1.09)
    a.legend(loc="lower center", bbox_to_anchor=(0.45, 0.985), ncol=2, fontsize=7.5, handletextpad=0.1, columnspacing=1.0)
    o = pd.read_csv(os.path.join(ROOT, "build", "al", "b2_order", "v11.csv"))
    o = o[o.kind.isin(["exact", "range"])]
    q = pd.read_csv(os.path.join(ROOT, "build", "al", "test2", "v11_ordering_result.csv"))
    q = q[(q.certain == 1) & q.measured_K.notna()]
    lim = (1000, 1850)
    b.plot(lim, lim, color=SOFT, lw=0.8, zorder=1)
    b.scatter(o.T_K, o.T_calc, s=22, color=BLUE, edgecolor="white", lw=0.6, zorder=3, label=f"Al and two metals ({len(o)})")
    b.scatter(q.measured_K, q.calculated_K, s=34, marker="^", color=ORANGE, edgecolor="white", lw=0.6, zorder=4, label=f"Al and three or four metals ({len(q)})")
    b.text(1262, 1590, "Al–Cr–Ti", ha="center", va="bottom", fontsize=7.5, color=SOFT)
    b.set(xlim=lim, ylim=lim, xlabel="measured ordering temperature (K)", ylabel="calculated (K)")
    b.set_title("(b) Bcc–B2 order", loc="left", fontsize=8.5, y=1.09)
    b.legend(loc="lower center", bbox_to_anchor=(0.45, 0.985), ncol=2, fontsize=7.5, handletextpad=0.1, columnspacing=0.8)
    save(fig, "fig6_aluminium")


if __name__ == "__main__":
    os.makedirs(os.path.join(HERE, "figures"), exist_ok=True)
    dft_parity()
    binaries()
    ascast_map()
    annealed()
    melting()
    primary_phase()
    aluminium()
