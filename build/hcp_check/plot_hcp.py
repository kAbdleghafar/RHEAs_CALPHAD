"""fig_hcp_check.png: (a) Mo in alpha-Ti, (b) Ta in alpha-Ti, (c) Ti corner of Ti-Mo-Ta at 873 K.
    python plot_hcp.py   (reads binary_solvus.csv, out/corner_lines_873K.csv, ../tmt_fit/nikitin1971_873K.csv)"""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
INK, INK2, RULE, GREY = "#191919", "#666666", "#e7e7e7", "#b8b8b8"
C = {"RHEA9": "#257de0", "dL=-3k": "#f47230", "dL=-12k": "#00b894"}
LAB = {"RHEA9": "RHEA9", "dL=-3k": "hcp Mo–Ti L0 − 3 kJ/mol", "dL=-12k": "hcp Mo–Ti L0 − 12 kJ/mol"}
plt.rcParams.update({"font.size": 9, "axes.edgecolor": INK2, "axes.labelcolor": INK, "xtick.color": INK2,
                     "ytick.color": INK2, "axes.spines.top": False, "axes.spines.right": False})

b = pd.read_csv(os.path.join(HERE, "binary_solvus.csv"))
cl = pd.read_csv(os.path.join(HERE, "out", "corner_lines_873K.csv"))
nk = pd.read_csv(os.path.join(HERE, "..", "tmt_fit", "nikitin1971_873K.csv"), comment="#")

fig, ax = plt.subplots(1, 3, figsize=(13.6, 3.9), gridspec_kw={"width_ratios": [1, 1, 1.25]})
for a in ax:
    a.grid(color=RULE, lw=0.6)
    a.set_axisbelow(True)

# (a) Mo in alpha-Ti
a = ax[0]
mo = b[b.solute == "MO"]
first = True
for name, g in mo.groupby("database"):
    if name.startswith(("RHEA9", "MoTi-26fit", "MoTi-93Jin", "MoTi-20Jia")):
        continue
    a.plot(100 * g.x_hcp, g["T"], color=GREY, lw=1, label="SGTE Mo–Ti assessments (6)" if first else None)
    first = False
g = mo[mo.database == "RHEA9"]
a.plot(100 * g.x_hcp, g["T"], color=C["RHEA9"], lw=2, label="RHEA9")
a.axvline(0.4, color=INK, lw=1, ls="--")
a.text(0.41, 790, "Hansen 1951:\nmax ≈ 0.4 at.%", color=INK, fontsize=8, va="bottom")
a.set_xlim(0, 0.9)
a.set_ylim(760, 1110)
a.set_xlabel("Mo in α-Ti (at.%)")
a.set_ylabel("T (K)")
a.set_title("(a) Ti–Mo: α solvus", loc="left", color=INK, fontsize=10)
a.legend(frameon=False, fontsize=7.5, loc="upper right")

# (b) Ta in alpha-Ti
a = ax[1]
g = b[(b.solute == "TA") & (b.database == "RHEA9")]
a.plot(100 * g.x_hcp, g["T"], color=C["RHEA9"], lw=2, label="RHEA9 (= Saunders 1998)")
a.errorbar([3.0], [873], xerr=[0.2], fmt="o", ms=6, mfc="white", mec=INK, ecolor=INK, capsize=3,
           label="Murray 1987, 873 K")
a.set_xlim(0, 4.5)
a.set_ylim(760, 1110)
a.set_xlabel("Ta in α-Ti (at.%)")
a.set_title("(b) Ti–Ta: α solvus", loc="left", color=INK, fontsize=10)
a.legend(frameon=False, fontsize=7.5, loc="lower left")

# (c) Ti corner at 873 K
a = ax[2]
for name, g in cl.groupby("variant", sort=False):
    a.plot(100 * g.x_Ta, 100 * g.x_Mo, color=C[name], lw=2, label=LAB[name])
two = nk[nk.type == "bcc+hcp"]
sol = nk[nk.type == "hcp_boundary"]
a.plot(100 * two.x_Ta, 100 * two.x_Mo, "o", ms=6, color=INK2, mec="white", mew=1, label="Nikitin 1971: bcc+hcp")
a.plot(100 * sol.x_Ta, 100 * sol.x_Mo, "o", ms=8, mfc="white", mec=INK, mew=1.5,
       label="Nikitin 1971: hcp solvus")
for i, (_, p) in enumerate(sol.iterrows(), 1):
    a.annotate(str(i), (100 * p.x_Ta, 100 * p.x_Mo), xytext=(6, 4), textcoords="offset points", fontsize=8,
               color=INK)
r = sol.iloc[0].x_Mo / (sol.iloc[0].x_Mo + sol.iloc[0].x_Ta)
s = np.linspace(0, 0.04, 2)
a.plot(100 * (1 - r) * s, 100 * r * s, color=INK2, lw=0.8, ls=":")
a.text(2.3, 1.42, "ray from Ti\nthrough 1 and 2", color=INK2, fontsize=7.5)
a.set_xlim(0, 4.5)
a.set_ylim(0, 4.0)
a.set_xlabel("Ta (at.%)")
a.set_ylabel("Mo (at.%)")
a.set_title("(c) Ti corner of Ti–Mo–Ta, 873 K: hcp solvus", loc="left", color=INK, fontsize=10)
a.legend(frameon=False, fontsize=7.5, loc="upper left", bbox_to_anchor=(1.01, 1.0))

fig.tight_layout()
fig.savefig(os.path.join(HERE, "fig_hcp_check.png"), dpi=200)
