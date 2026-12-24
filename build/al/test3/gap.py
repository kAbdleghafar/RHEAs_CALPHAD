"""
Diagnosis after the scores: energy distance (J/mol of atoms) of the Al-Zr phase, AlZr2 and sigma from stability in the alloys and at the temperatures where they were measured or not. Negative: not stable.
The gap is taken against the phases that are stable without the phase in question; positive values are its driving force.   python gap.py DB.tdb [PART N]
"""
import os
import sys

import numpy as np
import pandas as pd
from pycalphad import Database, calculate, equilibrium, variables as v
import warnings

warnings.filterwarnings("ignore")
HERE = os.path.dirname(os.path.abspath(__file__))
db = Database(sys.argv[1])
i, n = (int(q) for q in sys.argv[2:4]) if len(sys.argv) > 2 else (0, 1)
A = {"A AlNbTa0.5TiZr0.5": dict(Al=23.4, Nb=24.5, Ta=12.5, Ti=26.8, Zr=12.8), "B AlMo0.5NbTa0.5TiZr0.5": dict(Al=20.8, Mo=10.8, Nb=21.9, Ta=11.4, Ti=22.8, Zr=12.3),
     "C AlMo0.5NbTa0.5TiZr": dict(Al=18.4, Mo=8.8, Nb=19.3, Ta=10.5, Ti=21.0, Zr=21.9), "D Al10Nb15Ta5Ti30Zr40": dict(Al=9.3, Nb=14.9, Ta=5.0, Ti=31.2, Zr=39.7)}
RUN = [("A", 1673, "AL3M5_D88", "below 1 %"), ("A", 1473, "AL3M5_D88", "16 %"), ("A", 1473, "SIGMA_D8B", "present (orthorhombic)"), ("A", 1273, "AL3M5_D88", "6 %"), ("B", 1673, "AL3M5_D88", "8 %"),
       ("B", 1473, "AL3M5_D88", "24 %"), ("B", 1273, "AL3M5_D88", "13 %"), ("C", 1673, "AL3M5_D88", "13 %"), ("C", 1473, "AL3M5_D88", "50 %"), ("D", 1373, "ALZR2_B82", "none"), ("D", 1023, "ALZR2_B82", "2 %"),
       ("D", 1023, "AL3M5_D88", "Al2Zr3-like weak lines")]
for a, T, p, m in RUN[i::n]:
    name, x = next((k, q) for k, q in A.items() if k.startswith(a))
    s = sum(x.values())
    comps = sorted(e.upper() for e in x) + ["VA"]
    dep = max(x, key=x.get)
    cond = {**{v.X(e.upper()): q / s for e, q in x.items() if e != dep}, v.T: T, v.P: 101325, v.N: 1}
    r = min((equilibrium(db, comps, ["B2_BCC"], cond, calc_opts={"pdens": pd}) for pd in (100, 300, 1000)), key=lambda q: float(q.GM.values.squeeze()))
    mu = dict(zip([str(q) for q in r.component.values], r.MU.values.squeeze()))
    c = calculate(db, comps, p, T=T, P=101325, N=1, pdens=20000, output="GM")
    el = [str(q) for q in c.component.values]
    X = c.X.values.reshape(-1, len(el))
    d = X @ np.array([mu[e] for e in el]) - c.GM.values.ravel()
    k = np.nanargmax(d)
    print(f"{name:26s} {T} K {p:10s} measured {m:24s} gap {d[k]:7.0f} J/mol  at", {e.capitalize(): round(100 * float(q)) for e, q in zip(el, X[k])}, flush=True)
