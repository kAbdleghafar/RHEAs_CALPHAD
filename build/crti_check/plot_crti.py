"""fig_crti_check.png: (a) stable Laves polytype of TiCr2 (x_Cr = 2/3) vs T in the open Cr-Ti
assessments and in experiment; (b) formation enthalpy of Cr2Ti vs PBE; (c) bcc excess Gibbs energy.
    python plot_crti.py   (reads survey/features.csv, variants/survey_harmonised/features.csv, energetics.csv)"""
import os
import re

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import pandas as pd  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
INK, INK2, RULE, GREY = "#191919", "#666666", "#e7e7e7", "#d0d0d0"
COL = {"C15": "#257de0", "C36": "#f47230", "C14": "#00b894", "BCC": GREY}
ORDER = ["98Sau", "99Lee", "00Zhu", "02Gho", "10Pav", "22Sun", "24Flo"]
LAB = {"98Sau": "Saunders 1998 (old RHEA9)", "99Lee": "Lee 1999", "00Zhu": "Zhuang 2000", "02Gho": "Ghosh 2002",
       "10Pav": "Pavlů 2010", "22Sun": "Sun 2022", "24Flo": "Flores 2024", "24FloLB": "Flores 2024, harmonised\n(RHEA9 now)"}
PBE = -10.96
plt.rcParams.update({"font.size": 9, "axes.edgecolor": INK2, "axes.labelcolor": INK, "xtick.color": INK2,
                     "ytick.color": INK2, "axes.spines.top": False, "axes.spines.right": False})

f = pd.concat([pd.read_csv(os.path.join(HERE, "survey", "features.csv")),
               pd.read_csv(os.path.join(HERE, "variants", "survey_harmonised", "features.csv")).query("tdb == '24FloLB'")]).set_index("tdb")
e = pd.read_csv(os.path.join(HERE, "energetics.csv")).set_index("tdb")
fig, ax = plt.subplots(1, 3, figsize=(12.5, 4.4), gridspec_kw={"width_ratios": [2.4, 1.15, 0.9]})

a = ax[0]
rows = ["exp"] + ORDER + ["24FloLB"]
for k, name in enumerate(rows):
    y = len(rows) - 1 - k
    if name == "exp":
        # Massalski 1990 via Aufrecht 2010, Table 1.1: C15 < 800-1220 C, C36 < 1270 C, C14 < 1370 C (-> bcc)
        segs = [("C15", 900, 1073), ("C15/C36", 1073, 1493), ("C36", 1493, 1543), ("C14", 1543, 1643), ("BCC", 1643, 1700)]
    else:
        segs = []
        for s in f.loc[name, "lav23"].split("; "):
            lab, lo, hi = re.match(r"(\S+) (\d+)-(\d+)", s).groups()
            lo, hi = max(float(lo) - 1, 900), min(float(hi) + 1, 1700)
            if hi > lo and lab in COL:
                segs.append((lab, lo, hi))
    for lab, lo, hi in segs:
        if lab == "C15/C36":
            a.barh(y, hi - lo, left=lo, height=0.62, color=COL["C15"], edgecolor="white", lw=2, hatch="////")
        else:
            a.barh(y, hi - lo, left=lo, height=0.62, color=COL[lab], edgecolor="white", lw=2)
        if hi - lo > 55 and lab not in ("BCC", "C15/C36"):
            a.text(0.5 * (lo + hi), y, lab, ha="center", va="center", color="white", fontsize=8, fontweight="bold")
a.set_yticks(range(len(rows)))
a.set_yticklabels([LAB.get(r, "experiment (Massalski 1990)") for r in rows][::-1])
a.set_xlim(900, 1700)
a.set_xlabel("T (K)")
a.text(1283, len(rows) - 1 + 0.45, "C15→C36 between 1073 and 1493 K,\ndepending on composition", color=INK2, fontsize=7.5,
       ha="center", va="bottom")
a.grid(axis="x", color=RULE, lw=0.6)
a.set_axisbelow(True)
a.set_title("(a) TiCr₂ (x_Cr = 2/3): stable Laves polytype", loc="left", color=INK, fontsize=10)
for lab in ("C15", "C36", "C14", "BCC"):
    a.barh(-10, 1, color=COL[lab], label={"BCC": "bcc (no Laves)"}.get(lab, lab))
a.set_ylim(-0.6, len(rows) - 0.1 + 0.9)
a.legend(loc="lower left", bbox_to_anchor=(0.0, 1.07), ncol=4, frameon=False, fontsize=8)

for a, col, title, xl, ref in ((ax[1], "C15_dH298", "(b) Cr₂Ti (C15) formation enthalpy", "ΔH_f (kJ/mol-atom)", PBE),
                               (ax[2], "bcc_Gex_1273", "(c) bcc G_ex\n     x = 0.5, 1273 K", "G_ex (kJ/mol-atom)", None)):
    ys = range(len(ORDER))
    vals = [e.loc[n, col] for n in ORDER][::-1]
    cols = [COL["C15"] if n == "98Sau" else INK2 for n in ORDER][::-1]
    a.scatter(vals, ys, s=46, c=cols, edgecolor="white", lw=1, zorder=3)
    for y, val in zip(ys, vals):
        a.text(val + (0.5 if col == "C15_dH298" else 0.22), y, f"{val:.1f}", ha="left", va="center", fontsize=7.5, color=INK)
    if ref is not None:
        a.axvline(ref, color=INK, lw=1, ls="--")
        a.text(ref - 0.3, len(ORDER) - 0.55, "PBE (this work)", ha="right", color=INK, fontsize=7.5)
    a.set_yticks(list(ys))
    a.set_yticklabels([LAB[n] for n in ORDER][::-1])
    a.set_ylim(-0.6, len(ORDER) - 0.2)
    a.grid(axis="x", color=RULE, lw=0.6)
    a.set_axisbelow(True)
    a.set_xlabel(xl)
    a.set_title(title, loc="left", color=INK, fontsize=10)
ax[2].set_yticklabels([])
ax[1].set_xlim(-16, 1.5)
ax[2].set_xlim(0, 6)
fig.tight_layout()
fig.savefig(os.path.join(HERE, "fig_crti_check.png"), dpi=200)
