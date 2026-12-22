"""Where hcp is an established equilibrium phase, does RHEA9 have it right?     python real_hcp.py   (under 1 min)

Transus of Ti, Zr and Ti-Zr at the Ti:Zr ratio of each reported hcp phase (Nb and V left out: they only lower it), Cui's hcp-bearing
alloy at 1073 K, and the lowest reaction in Ti-V-Zr (803 K by DTA)."""
import os
import sys
import warnings
from pycalphad import Database
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "vzr_ternary"))
from score_tielines import phases  # noqa: E402
warnings.filterwarnings("ignore")
db = Database(os.path.join(HERE, "..", "..", "database", "RHEA9-SGTE.tdb"))


def hcp_first(els, x, lo=700, hi=1250):
    has = lambda T: any(p[0] == "HCP_A3" for p in phases(db, els, x, T)[0])
    while hi - lo > 2:
        q = (lo + hi) / 2
        lo, hi = (q, hi) if has(q) else (lo, q)
    return round(hi)


for n, T, ti, zr in (("King NbTiVZr0.5", 973, 40.2, 31.3), ("King NbTiVZr", 973, 43.4, 29.8), ("King NbTiVZr2", 973, 42.5, 32.7),
                     ("Yurchenko", 1073, 7.5, 70.9), ("Yurchenko", 1273, 10.4, 79.9), ("nearly pure Zr", 0, .1, 99.9), ("nearly pure Ti", 0, 99.9, .1),
                     ("50-50 (measured about 878 K)", 0, 50, 50)):
    print(f"{n:30s} anneal {T} K: Ti{100 * ti / (ti + zr):.0f}Zr{100 * zr / (ti + zr):.0f} becomes hcp on cooling at {hcp_first(['TI', 'ZR'], (ti, zr))} K")
for T in (1023, 1073):
    print(f"Ti-V-Zr #13 (Ti3 V49.8 Zr47.2) {T} K:", [(p[0], p[1].round(1).tolist(), round(p[2], 2)) for p in phases(db, ["TI", "V", "ZR"], (3, 49.82, 47.18), T)[0]])
for T in range(870, 770, -10):
    s = sorted({" + ".join(sorted(p[0].split("_")[0] for p in phases(db, ["TI", "V", "ZR"], (i, j, 100 - i - j), T)[0]))
                for i in (10, 20, 30, 40) for j in (30, 45, 60) if i + j < 95})
    print(T, "K three-phase fields met:", [a for a in s if a.count("+") == 2])
