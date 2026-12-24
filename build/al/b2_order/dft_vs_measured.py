"""
Rule 2 of the DFT section in README.md: do the DFT cells agree with the measured ordering temperatures?
    python dft_vs_measured.py [OUT.csv]
Measured: effective K = -R T / (2 x (1 - x)), the constant that gives the measured T in the pair (Bragg-Williams) model.
DFT: K of the binaries (dft_low_al.csv), interpolated in the Al content and weighted with the two metals (both metals share the Al-poor sites equally; interaction between the two metals neglected, which is
doubtful for Mo, whose place is with Al).
"""
import os, sys
import numpy as np, pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__))
R = 8.314462618e-3
k = pd.read_csv(os.path.join(HERE, "dft_low_al.csv"))
K = lambda el, x: np.interp(x, k[k.X == el].Al, k[k.X == el].K_DFT) if el in set(k.X) else np.nan          # no cells with Cr
d = pd.read_csv(os.path.join(HERE, "ordering_ternary.csv"))
v = pd.read_csv(os.path.join(HERE, "v7.csv"))
d = d.merge(v[["alloy", "system", "source", "T_calc"]], on=["alloy", "system", "source"], how="left")
d = d[d.kind.isin(["exact", "range"]) & d.system.isin(["Al-Nb-Ti", "Al-Ta-Ti", "Al-Mo-Ti", "Al-Cr-Ti"])].copy()
x = d.Al / 100
f = d.X / (d.X + d.Ti)
d["K_meas"] = -R * d.T_K / 2 / x / (1 - x)
d["K_v7"] = -R * d.T_calc / 2 / x / (1 - x)
d["K_DFT"] = [fi * K(e, xi) + (1 - fi) * K("Ti", xi) for e, xi, fi in zip(d.Xel, x, f)]
d["T_DFT"] = (-2 * d.K_DFT * x * (1 - x) / R).clip(lower=0)
t = d.sort_values(["system", "Al"])[["system", "alloy", "Al", "X", "Ti", "T_K", "T_calc", "T_DFT", "K_meas", "K_v7", "K_DFT"]].round({"T_K": 0, "T_calc": 0, "T_DFT": 0, "K_meas": 1, "K_v7": 1, "K_DFT": 1})
print(t.to_string(index=False))
t["range"] = np.where(t.Al < 21, "11-18", np.where(t.Al < 28, "22-26", "30-40"))
print(t.groupby(["system", "range"])[["T_K", "T_calc", "T_DFT", "K_meas", "K_v7", "K_DFT"]].mean().round(1).to_string())
if len(sys.argv) > 1:
    t.to_csv(sys.argv[1], index=False)
