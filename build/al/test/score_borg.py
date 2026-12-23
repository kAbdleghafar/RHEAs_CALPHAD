"""Score test C with the rules of README.md. python score_borg.py CALCULATED.csv annealed|ascast"""
import os
import sys

import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
m = pd.read_csv(os.path.join(HERE, "borg_al.csv"))
m = m[m.state == sys.argv[2]]
c = pd.read_csv(sys.argv[1])
c = c[c.mole_percent >= 1].drop_duplicates(["alloy", "T_K", "phase", "mole_percent"])
r = []
for a in m.itertuples():
    q = c[c.alloy == a.alloy] if sys.argv[2] == "ascast" else c[(c.alloy == a.alloy) & (c.T_K == a.T_K)]
    s = len(q) > 0 and all(list(g.phase) == ["B2_BCC"] for _, g in q.groupby("T_K"))
    r.append((a.single, s if len(q) else None))
    print(a.alloy, "" if pd.isna(a.T_K) else int(a.T_K), "| measured", a.label, "| calculated", [(int(T), [(p, f, o) for p, f, o in zip(g.phase, g.mole_percent, g.order)]) for T, g in q.groupby("T_K")])
r = pd.DataFrame(r, columns=["measured_single", "calculated_single"])
print(pd.crosstab(r.measured_single, r.calculated_single, dropna=False), f"\ncorrect: {(r.measured_single == r.calculated_single).sum()} of {len(r)}")
