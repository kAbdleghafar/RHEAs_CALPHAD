"""Which pair drives the bcc split of HfNbTaTiZr?     python sensitivity.py   -> sensitivity.csv
For each binary (and ternary): the solvus with the term removed, the change per -1 kJ/mol of L0, and the L0 change that puts the
solvus at 1173 K (single bcc after 1000 h, Poulain et al. 2024)."""
import csv
import itertools
import os
from bcc import BASE, HERE, Bcc
E = ["HF", "NB", "TA", "TI", "ZR"]
X = [1] * 5
s0 = Bcc(E).solvus(X, tol=.2)
d, y = Bcc(E).second(X, 1173)
print(f"RHEA9 solvus {s0:.0f} K; at 1173 K the first second bcc is", dict(zip(E, (100 * y).round())), f"driving force {-d:.0f} J/mol")
rows = []
for k in list(itertools.combinations(E, 2)) + list(itertools.combinations(E, 3)):
    f = 1 if len(k) == 2 else 5
    off = {(q, n): (-a, -b) for (q, n), (a, b) in BASE.items() if q == k}
    slope = (Bcc(E, {(k, 0): (-1000 * f, 0)}).solvus(X, tol=.2) - s0) / f
    need, best = None, s0
    for v in range(1, 41):
        for sgn in (-1, 1):
            if need is None and Bcc(E, {(k, 0): (sgn * v * 1000 * f, 0)}).second(X, 1173)[0] >= 0:
                need = sgn * v * f
        if need is not None:
            break
    a, b = BASE.get((k, 0), (0, 0))
    rows.append(["-".join(k), round((a + b * 1173) / 1e3, 1), round(Bcc(E, off).solvus(X)) if off else "", round(slope, 1), need if need is not None else "none up to %d" % (40 * f)])
rows.sort(key=lambda r: -abs(r[3]))
with open(os.path.join(HERE, "sensitivity.csv"), "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["term", "L0 at 1173 K, kJ/mol", "solvus without it, K", "K per -1 kJ/mol", "L0 change for 1173 K, kJ/mol"])
    w.writerows(rows)
for r in rows:
    print(*r, sep=" | ")
