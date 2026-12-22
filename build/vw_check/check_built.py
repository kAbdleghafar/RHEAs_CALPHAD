"""V-W in the built database: bcc gap, solidus and liquidus with full equilibria, against the solidus of Rudy 1969.   python check_built.py > VW-26fit.txt"""
import os

import numpy as np
from pycalphad import Database, equilibrium, variables as v

from rudy_vw import CP, SP, XP

db = Database(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "database", "RHEA9-SGTE.tdb"))
PH = ["LIQUID", "BCC_A2", "FCC_A1", "HCP_A3"]


def phases(x, T):
    e = equilibrium(db, ["V", "W", "VA"], PH, {v.X("W"): x, v.T: T, v.P: 101325, v.N: 1})
    return [str(p) for p, n in zip(e.Phase.values.squeeze(), e.NP.values.squeeze()) if p and n > 1e-5]


def edge(x, test, lo=2100., hi=3700.):
    """lowest temperature at which test(phases) is true"""
    while hi - lo > 1:
        m = (lo + hi) / 2
        lo, hi = (lo, m) if test(phases(x, m)) else (m, hi)
    return hi


print("VW-26fit in RHEA9: phases at x(W) = 0.1, 0.3, 0.5, 0.7, 0.9")
for T in (500, 800, 1100, 1500, 1900):
    print(f"  {T} K:", [" + ".join(phases(x, T)) for x in (.1, .3, .5, .7, .9)])
s = np.array([edge(x, lambda p: "LIQUID" in p) for x in XP])
q = np.array([edge(x, lambda p: p == ["LIQUID"]) for x in XP])
for x, a, b, c, d in zip(XP, s, SP, q, CP):
    print(f"x(W) = {x:.2f}: solidus {a:.0f} K (Rudy {b:.0f}), liquidus {c:.0f} K (specimen collapsed at {d:.0f})")
print(f"solidus rms {np.sqrt(((s - SP) ** 2).mean()):.0f} K")
