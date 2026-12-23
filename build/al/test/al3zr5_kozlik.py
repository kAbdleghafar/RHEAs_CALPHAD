"""Al3Zr5 in test A: measured (volume fraction, composition) against calculated (mole percent, composition) at 1673 K. python al3zr5_kozlik.py CALCULATED.csv"""
import os
import sys

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
E = ["Al", "Ti", "Zr", "Nb", "Ta"]
m = pd.read_csv(os.path.join(HERE, "kozlik2026_measured.csv"))
c = pd.read_csv(sys.argv[1])
a = m[m.row.str.startswith("P") & m.label.fillna("").str.contains("Al3Zr5")]
d, f = [], []
for _, r in a.iterrows():
    q = c[(c.alloy == r.alloy) & (c.phase == "AL3M5_D88")]
    x = r[E].fillna(0).values.astype(float)
    print(r.alloy, "measured", x, "vol. fraction", r.volume_fraction, "| calculated", *([q[E].fillna(0).values[0], "mol%", q.mole_percent.iloc[0]] if len(q) else ["absent"]))
    if len(q):
        d.append(q[E].fillna(0).values[0] - x)
        f.append((q.mole_percent.iloc[0], r.volume_fraction))
d = np.array(d)
print("mean difference", dict(zip(E, d.mean(0).round(1))), "mean absolute", dict(zip(E, abs(d).mean(0).round(1))), "over", len(d), "of", len(a))
print("wrongly predicted in", sorted(set(c[c.phase == "AL3M5_D88"].alloy) - set(m[m.label.fillna("").str.contains("Al3Zr5")].alloy)))
