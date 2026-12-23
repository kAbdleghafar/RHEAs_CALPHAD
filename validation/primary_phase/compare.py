"""Scores of the rules in README.md; output in comparison.txt."""
import os
import sys

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "ml"))
import t0  # noqa: E402

d = pd.read_csv(os.path.join(HERE, "calculated.csv"))
s = pd.read_csv(os.path.join(HERE, "screen.csv"))
assert (s.alloy == d.alloy).all() and (s.system == d.system).all()
d["binary"] = (d.Ta == 0) & (d.V == 0) | (d.Nb == 0)
d["kind"] = np.where(d.first_solid.str.contains("LAVES"), "Laves", "bcc")
d["ok"] = np.where(d.primary == "eutectic", d.solid_before_second <= 0.10, d.kind == d.primary)
for sy, g in list(d.groupby("system")) + [("both", d)]:
    t = g[~g.binary]
    print(f"{sy}: ternary {t.ok.sum()}/{len(t)}; " + "; ".join(
        f"{p} {q.ok.sum()}/{len(q)}" for p, q in t.groupby("primary")) + f"; without U {t[t.type != 'U'].ok.sum()}/{(t.type != 'U').sum()}; binary {g[g.binary].ok.sum()}/{g.binary.sum()}")
q = d[(d.primary == "Laves") & (d.kind == "Laves") & ~d.binary]
print("Laves type right:", {k: f"{(g.first_solid.str[:3] == g.type).sum()}/{len(g)}" for k, g in q.groupby("system")})
print("\nWrong:")
print(d[~d.ok][["system", "alloy", "Cr", "Nb", "Ta", "V", "primary", "type", "first_solid", "T_liquidus_K", "T_second_K", "solid_before_second"]].to_string(index=False))

print("\nCast alloys, single bcc or not (46 alloys, 8 binary)")
from pycalphad import Database  # noqa: E402
db = Database(t0.TDB)
T0 = []
for r in s.itertuples():
    x = {e: float(getattr(r, e)) for e in t0.ELEMENTS}
    n = sum(x.values()); x = {e: v / n for e, v in x.items()}
    b = t0.T[(t0.gibbs(db, x, "HCP_A3") < t0.gibbs(db, x, "BCC_A2")) & (t0.T < r.T_solidus_K)]
    T0.append(b.max() if len(b) else 300.0)
s["T0"], s["binary"] = T0, d.binary
s["pred"] = (s.bcc_window_K >= 100) & (s["T0"] <= 600)
s["pred_window"] = s.bcc_window_K >= 100
print("highest T0:", s["T0"].max())
for name, g in (("Cr-Nb-Ta ternary", s[(s.system == "Cr-Nb-Ta") & ~s.binary]), ("Cr-Nb-V ternary", s[(s.system == "Cr-Nb-V") & ~s.binary]), ("ternary", s[~s.binary])):
    o = g.single_bcc == 1
    print(f"{name}: right {(o == g.pred).sum()}/{len(g)} (window rule alone {(o == g.pred_window).sum()}); single bcc kept {(o & g.pred).sum()}/{o.sum()}; multiphase found {(~o & ~g.pred).sum()}/{(~o).sum()}")
m = s[(s.single_bcc == 1) != s.pred]
print(m[["system", "alloy", "single_bcc", "T_solidus_K", "T_solvus_K", "bcc_window_K", "first_second_phase"]].to_string(index=False))
