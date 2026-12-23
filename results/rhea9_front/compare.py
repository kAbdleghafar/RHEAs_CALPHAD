"""RHEA9 against RHEA6 for the 172 alloys on the Pareto fronts of ML_RHEAs -> comparison.txt."""
import os
import sys

import pandas as pd

H = os.path.dirname(os.path.abspath(__file__))
E = ["Ti", "Zr", "Nb", "Mo", "Ta", "Hf"]
n = pd.read_csv(sys.argv[1] if len(sys.argv) > 1 else os.path.join(H, "screening_rhea9.csv"))
o = pd.read_csv(os.path.join(H, "..", "calphad_screening_1000.csv"))
d = n.merge(o, on="Alloy", suffixes=("", "_6"), validate="one_to_one")
assert len(d) == len(n)
d["short"] = d.pareto_3obj.astype(bool) & (d.sigma_y_MPa > 1200) & (d.Pugh < 0.35)
print("status RHEA9:", n.status.value_counts().to_dict())
for name, g in (("all front alloys", d), ("shortlist", d[d.short])):
    print(f"\n{name}: {len(g)}")
    for c in ("T_liquidus_K", "T_solidus_K", "T_solvus_K", "bcc_window_K"):
        q = (g[c] - g[c + "_6"]).dropna()
        print(f"  {c}: RHEA9 - RHEA6 median {q.median():+.0f} K, middle 90 % {q.quantile(.05):+.0f} to {q.quantile(.95):+.0f} K")
    print(f"  window >= 100 K: RHEA6 {(g.bcc_window_K_6 >= 100).sum()}, RHEA9 {(g.bcc_window_K >= 100).sum()}, "
          f"class changed {((g.bcc_window_K >= 100) != (g.bcc_window_K_6 >= 100)).sum()}")
    for T in (1073, 1273, 1473):
        a, b = g[f"single_bcc_{T}K_6"].astype(bool), g[f"single_bcc_{T}K"].astype(bool)
        print(f"  single bcc at {T} K: RHEA6 {a.sum()}, RHEA9 {b.sum()}, class changed {(a != b).sum()}")
s = d[d.short & d.single_bcc_1273K.astype(bool)].sort_values("sigma_y_MPa", ascending=False)
print("\nShortlist alloys that are single bcc at 1273 K with RHEA9:")
print(s[["Alloy", "sigma_y_MPa", "Pugh", "E_GPa", "T_solidus_K", "freezing_range_K", "T_solvus_K", "single_bcc_1273K_6"]].round(3).to_string(index=False))
