"""
dE = E(A2) - E(B2) of the cells of make_cells.py and the ordering temperature 2 dE / R.      python evaluate.py OUTPUT_DIR [OUTPUT_DIR ...]       (*.out or *.out.xz; the last energy and pressure of each file)
"""
import glob
import lzma
import os
import re
import sys

import numpy as np

RY, R, B = 1312749.6, 8.314, 130.0                       # J/mol per Ry; J/mol/K; GPa
MEAS = {("Nb", 4): 1428, ("Ta", 4): 1518, ("Mo", 4): 1695, ("Nb", 6): 1498}


def last(f):
    t = (lzma.open(f, "rt") if f.endswith("xz") else open(f)).read()
    if "JOB DONE" not in t:
        return None
    e = float(re.findall(r"^!\s+total energy\s+=\s+(-?[\d.]+)", t, re.M)[-1])
    p = float(re.findall(r"P=\s*(-?[\d.]+)", t)[-1]) / 10                     # GPa
    v = float(re.findall(r"unit-cell volume\s+=\s+([\d.]+)", t)[0]) * .148185 / 16      # A^3 per atom
    return e * RY / 16 - p ** 2 * v / (2 * B) * 602.214, p, v


for d in sys.argv[1:]:
    print("==", d)
    g, T = {}, {}
    for f in sorted(glob.glob(os.path.join(d, "Ti8*.out*"))):
        m = re.match(r"Ti8Al(\d)([A-Z][a-z])\d_([AB]2)_(\d)", os.path.basename(f))
        r = last(f)
        if r and not f.endswith(".err"):
            g.setdefault((m[2], int(m[1])), {}).setdefault(m[3], []).append(r)
    for k, q in sorted(g.items(), key=lambda z: (z[0][1], ["Nb", "Ta", "Mo"].index(z[0][0]))):
        e = {s: np.array([z[0] for z in q[s]]) for s in q}
        if len(e) < 2:
            continue
        dE = e["A2"].mean() - e["B2"].mean()
        T[k] = 2 * dE / R
        rel = {s: np.round((e[s] - e["B2"].mean()) / 1000, 2).tolist() for s in e}
        print(f"Ti8Al{k[1]}{k[0]}{8 - k[1]}: dE = {dE / 1000:.2f} kJ/mol, 2 dE/R = {T[k]:.0f} K, measured {MEAS.get(k)} K | energies {rel} | P {[round(z[1], 1) for s in q for z in q[s]]} GPa")
    x = [e for e in ("Nb", "Ta", "Mo") if (e, 4) in T]
    if len(x) == 3:
        for e in x:                                      # s from the other two: least squares through zero
            o = [q for q in x if q != e]
            s = sum(T[q, 4] * MEAS[q, 4] for q in o) / sum(T[q, 4] ** 2 for q in o)
            print(f"  {e}: s from the others {s:.2f}, predicted {s * T[e, 4]:.0f} K, measured {MEAS[e, 4]} K, difference {s * T[e, 4] - MEAS[e, 4]:+.0f}")
        s = sum(T[q, 4] * MEAS[q, 4] for q in x) / sum(T[q, 4] ** 2 for q in x)
        print(f"  s from all three {s:.2f}; order Nb < Ta < Mo: {T['Nb', 4] < T['Ta', 4] < T['Mo', 4]}")
