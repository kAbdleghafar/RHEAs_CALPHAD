"""
bcc/B2 in test A: labels from XRD (after cooling) against the calculation at 1673 K. python b2_kozlik.py CALCULATED.csv
"order" is the largest difference of the site fractions of the two bcc sublattices (0 = disordered).
"""
import os
import sys

import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
m = pd.read_csv(os.path.join(HERE, "kozlik2026_measured.csv"))
t = pd.read_csv(os.path.join(HERE, "kozlik2026_tchea.csv"))
c = pd.read_csv(sys.argv[1])
n = {"B2 seen": [0, 0], "no B2 seen": [0, 0]}
for a, g in m[m.alloy.str.startswith("S1")].groupby("alloy"):
    lab = sorted({x for q in g.label.dropna() for x in q.split() if x in ("BCC", "B2")})
    b = c[(c.alloy == a) & (c.phase == "B2_BCC")]
    ordered = bool((b.order > .05).any())
    n["B2 seen" if "B2" in lab else "no B2 seen"][int(ordered)] += 1
    v = g[g.row == "valid"].iloc[0]
    t8 = t[(t.alloy == a) & (t.database == "TCHEA8") & (t.phase == "BCC_B2")]
    print(a, dict(v[["Al", "Ti", "Zr", "Nb", "Ta"]]), "| XRD", "+".join(lab), "| ours", [(r.mole_percent, r.order) for r in b.itertuples()], "| TCHEA8 bcc/B2 phases:", len(t8))
print("alloys [calculated disordered, calculated ordered]:", n)
