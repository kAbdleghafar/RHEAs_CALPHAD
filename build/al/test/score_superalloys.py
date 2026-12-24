"""Score test D with the rules of README.md. python score_superalloys.py CALCULATED.csv"""
import os
import sys

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
E = ["Al", "Mo", "Nb", "Ta", "Ti", "V", "Zr"]
m = pd.read_csv(os.path.join(HERE, "superalloys_measured.csv"))
c = pd.read_csv(sys.argv[1])
c = c[c.mole_percent >= 1]


def kind(r):
    if r.phase == "B2_BCC":
        return "B2" if r.order > .05 else "bcc"
    return "AlZr" if r.phase == "AL3M5_D88" or "ZR" in r.phase or r.phase in ("AL3M2", "AL2M3", "AL3M4", "ALM_B33") else r.phase


n = dict.fromkeys(["AlZr", "B2", "bcc", "whole"], 0)
t = dict.fromkeys(n, 0)
for (a, T), g in m.groupby(["alloy", "T_K"], sort=False):
    obs = set(g.phase) - {"overall"}
    q = c[(c.alloy == a) & (c.T_K == T)].copy()
    q["kind"] = [kind(r) for r in q.itertuples()]
    cal = set(q.kind)
    only = a.endswith("Zr0.5") and T == 1473
    for k in (["AlZr"] if only else ["AlZr", "B2", "bcc", "whole"]):
        t[k] += 1
        n[k] += (cal == obs) if k == "whole" else ((k in cal) == (k in obs))
    print(f"{a} {T} K: measured {sorted(obs)}{' (order not known)' if only else ''}, calculated", [(r.kind, r.mole_percent) for r in q.itertuples()])
    for r in g[g.phase != "overall"].dropna(subset=["Al"]).itertuples():
        k = q[q.kind == r.phase]
        if len(k):
            x = k[E].fillna(0).values
            y = np.nan_to_num(np.array([getattr(r, e) for e in E], float))
            d = x[np.argmin(abs(x - y).sum(1))] - y
            print(f"    {r.phase}: calculated - measured", {e: round(float(q), 1) for e, q in zip(E, d) if q}, "mean absolute %.1f at.%%" % abs(d[[0, 1, 2, 3, 4, 6]]).mean())
print("correct:", {k: f"{n[k]} of {t[k]}" for k in n})
