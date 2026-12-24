"""
Solidus and liquidus of ordered/disordered bcc against liquid (these two phases only), two databases.   python melting_v9.py DB_OLD.tdb DB_NEW.tdb Nb|Cr
"""
import sys, warnings
import numpy as np
from pycalphad import Database, equilibrium, variables as v
warnings.filterwarnings("ignore")
X = sys.argv[3]; c = ["AL", X.upper(), "TI", "VA"]; dbs = [Database(p) for p in sys.argv[1:3]]


def liquid(db, al, x, T):
    e = equilibrium(db, c, ["B2_BCC", "LIQUID"], {v.X("AL"): al, v.X(X.upper()): x, v.T: T, v.P: 101325, v.N: 1}, calc_opts={"pdens": 60})
    P, N = np.atleast_1d(e.Phase.values.squeeze()), np.atleast_1d(e.NP.values.squeeze())
    return sum(n for p, n in zip(P, N) if p == "LIQUID")


def edge(db, al, x, limit):
    a, b = 1400., 2900.
    while b - a > 2:
        m = (a + b) / 2
        a, b = (a, m) if liquid(db, al, x, m) > limit else (m, b)
    return (a + b) / 2


w = []
for al in (.1, .2, .3, .4):
    for r in (.1, .3, .5, .7, .9):
        x = (1 - al) * r; q = [edge(d, al, x, l) for l in (.005, .995) for d in dbs]
        w.append([q[1] - q[0], q[3] - q[2]]); print(f"Al {al:.2f} {X} {x:.2f}: solidus {q[0]:.0f} -> {q[1]:.0f}, liquidus {q[2]:.0f} -> {q[3]:.0f}", flush=True)
w = np.array(w); print(f"{X}: largest change solidus {abs(w[:, 0]).max():.0f} K, liquidus {abs(w[:, 1]).max():.0f} K")
