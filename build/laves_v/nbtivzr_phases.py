"""NbTiVZr after 100 h at 1073 and 1273 K: measured phases (Yurchenko et al., Metals 6 (2016) 298,
Tables 2 and 3, EDS at.%; volume fractions) against RHEA9.

For each measured phase: its Gibbs energy in RHEA9 as bcc and hcp, relative to the tangent plane of the
RHEA9 equilibrium (single bcc). Positive = that phase at that composition is not stable in RHEA9, by this much.
Then the energy of the whole measured assemblage relative to a single bcc of the same overall composition.

    python nbtivzr_phases.py"""
import os
import numpy as np
from pycalphad import Database, calculate, equilibrium, variables as v

db = Database(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "database", "RHEA9-SGTE.tdb"))
ELS = ["NB", "TI", "V", "ZR"]
DATA = {1273: [("matrix (bcc)", .46, (45.5, 5.8, 46.0, 2.7)), ("Zr-rich (hcp)", .35, (7.5, 10.4, 2.2, 79.9)),
               ("Ti-rich ('C15')", .19, (9.2, 77.2, 8.8, 4.8))],
        1073: [("matrix (bcc)", .46, (33.0, 29.5, 35.0, 2.5)), ("Zr-rich (hcp)", .37, (9.3, 7.5, 12.3, 70.9)),
               ("Ti-rich ('C15')", .17, (5.3, 56.4, 2.6, 35.7))]}


def gm(ph, x, T):
    return float(calculate(db, ELS + ["VA"], ph, T=T, P=101325, N=1, points=np.array([list(x) + [1.0]])).GM.values.squeeze())


for T, phases in DATA.items():
    f = np.array([p[1] for p in phases])   # volume ~ atomic fraction (molar volumes ignored)
    X = np.array([np.array(p[2]) / sum(p[2]) for p in phases])
    x0 = f @ X
    eq = equilibrium(db, ELS + ["VA"], ["BCC_A2", "HCP_A3", "C15_LAVES", "LIQUID"],
                     {v.T: T, v.P: 101325, v.N: 1, v.X("TI"): .25, v.X("V"): .25, v.X("ZR"): .25})
    print(f"{T} K: RHEA9 at NbTiVZr = {[p for p in eq.Phase.values.squeeze() if p]}; mass balance of the measured "
          f"phases {dict(zip(ELS, np.round(100 * x0, 1)))}")
    mu = eq.MU.values.squeeze()
    tot = 0
    for (name, fr, _), x in zip(phases, X):
        b, h = gm("BCC_A2", x, T), gm("HCP_A3", x, T)
        tot += fr * min(b, h)
        print(f"  {name:16s} above the tangent plane: bcc {(b - x @ mu) / 1e3:+.2f}, hcp {(h - x @ mu) / 1e3:+.2f} kJ/mol")
    print(f"  measured assemblage (each phase as bcc or hcp, whichever is lower) - single bcc: "
          f"{(tot - gm('BCC_A2', x0, T)) / 1e3:+.2f} kJ/mol")
