"""Driving force of C15 in the CrTaVW alloys and the Cr-Ta / Ta-V binaries (RHEA9).
    python crtavw_df.py"""
import os
import numpy as np
from pycalphad import Database, equilibrium, variables as v

db = Database(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "database", "RHEA9-SGTE.tdb"))
PH = ["BCC_A2", "C15_LAVES", "LIQUID"]


def run(x, T):
    els = sorted(x)
    conds = {v.T: T, v.P: 101325, v.N: 1, **{v.X(e): x[e] for e in els[:-1]}}
    full = equilibrium(db, els + ["VA"], PH, conds, calc_opts={"pdens": 1000})
    ph = [p for p, f in zip(full.Phase.values.squeeze(), full.NP.values.squeeze()) if p and f > 1e-4]
    # driving force of C15: equilibrium without C15, then min over C15 of G - sum mu x
    noL = equilibrium(db, els + ["VA"], ["BCC_A2", "LIQUID"], conds, calc_opts={"pdens": 1000})
    mu = noL.MU.values.squeeze()
    from pycalphad import calculate
    c = calculate(db, els + ["VA"], "C15_LAVES", T=T, P=101325, N=1, pdens=4000)
    X = c.X.values.squeeze()
    G = c.GM.values.squeeze()
    df = -np.min(G - X @ mu)
    return "+".join(ph), df


for name, x in (("CrTaVW", dict(CR=.25, TA=.25, V=.25, W=.25)),
                ("Cr24Ta24Ti4V24W24", dict(CR=.24, TA=.24, TI=.04, V=.24, W=.24)),
                ("CrTaV", dict(CR=1/3, TA=1/3, V=1/3)),
                ("Cr2Ta", dict(CR=2/3, TA=1/3)), ("V2Ta", dict(V=2/3, TA=1/3))):
    for T in (1273, 1473, 1773):
        ph, df = run(x, T)
        print(f"{name:20s} {T} K  eq: {ph:25s}  C15 driving force {df/1e3:+.2f} kJ/mol (positive = C15 wants to form)")
