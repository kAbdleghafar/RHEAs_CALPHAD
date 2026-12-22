"""python nbtizr.py -> nbtizr.txt. Nb-Ti-Zr bcc gap at 973 K: RHEA9 against the section in US patent 6,238,491, Fig. 7b (700 C), read as at.% or wt.%."""
import os
import numpy as np
from pycalphad import Database, equilibrium, variables as v
from bcc import HERE, TDB, Bcc
M = np.array([92.906, 47.867, 91.224])                      # Nb Ti Zr
C = np.array([[690, 305, 1042], [160, 766, 772], [1, 1, 1]], float)   # pixel corners Nb, Ti, Zr of the enlarged drawing
PX = [(740, 245), (688, 295), (659, 370), (675, 430), (720, 495), (800, 545), (945, 606)]
out = open(os.path.join(HERE, "nbtizr.txt"), "w")


def p(*a):
    print(*a, flush=True); print(*a, file=out, flush=True)


def conv(px, wt):
    x = np.linalg.solve(C, [*px, 1.0]).clip(0)
    x = x / M if wt else x
    return x / x.sum()


b = Bcc(["NB", "TI", "ZR"])
db = Database(TDB)
p("alpha + beta ends on the binary edges at 973 K, at.% (RHEA9 against the drawing)")
for els, px, k, lab in ((["NB", "TI"], (375, 655), 0, "beta in Ti-Nb, Nb"), (["TI", "ZR"], (443, 767), 2, "Ti-rich Ti-Zr boundary, Zr"), (["TI", "ZR"], (900, 771), 1, "Zr-rich Ti-Zr boundary, Ti")):
    minor = ["NB", "TI", "ZR"][k]
    xs = np.arange(.01, .5, .01)
    e = equilibrium(db, els + ["VA"], ["BCC_A2", "HCP_A3"], {v.X(minor): xs, v.T: 973, v.P: 101325, v.N: 1})
    ph = e.Phase.values.reshape(len(xs), -1)
    bc = next(x for x, q in zip(xs, ph) if "HCP_A3" not in q)
    p(f"  {lab}: RHEA9 bcc from {100 * bc:.0f}; drawing {100 * conv(px, 0)[k]:.0f} (read as at.%), {100 * conv(px, 1)[k]:.0f} (read as wt.%)")
for wt in (0, 1):
    p(f"\nbcc gap boundary read as {'wt' if wt else 'at'}.%: at.% Nb Ti Zr | RHEA9 solvus there, K (973 = agreement) with Nb-Ti-Zr L0 = 0, -20, -40, -80, +20 kJ/mol")
    X = [conv(q, wt) for q in PX]
    S = np.array([[Bcc(["NB", "TI", "ZR"], {(("NB", "TI", "ZR"), 0): (L, 0)}).solvus(np.maximum(x, 1e-4)) for L in (0, -2e4, -4e4, -8e4, 2e4)] for x in X])
    for x, s in zip(X, S):
        p("  ", (100 * x).round(1), s.round().astype(int))
    p("   mean / rms deviation from 973 K:", [f"{(c - 973).mean():+.0f} / {np.sqrt(((c - 973) ** 2).mean()):.0f}" for c in S.T])
