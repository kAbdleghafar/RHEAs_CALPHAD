"""C15 driving force (RHEA9) in the V-containing annealed alloys, and the binary ZrV2 / HfV2 stability.
    python v_laves_df.py"""
import os
import numpy as np
from pycalphad import Database, calculate, equilibrium, variables as v

db = Database(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "database", "RHEA9-SGTE.tdb"))
PH = ["BCC_A2", "HCP_A3", "LIQUID"]


def df(x, T):
    els = sorted(x)
    conds = {v.T: T, v.P: 101325, v.N: 1, **{v.X(e): x[e] for e in els[:-1]}}
    noL = equilibrium(db, els + ["VA"], PH, conds, calc_opts={"pdens": 1000})
    mu = noL.MU.values.squeeze()
    c = calculate(db, els + ["VA"], "C15_LAVES", T=T, P=101325, N=1, pdens=6000)
    X, G = c.X.values.squeeze(), c.GM.values.squeeze()
    d = G - X @ mu
    k = int(np.argmin(d))
    return -d[k], dict(zip(els, np.round(X[k], 3)))


for name, x, T in (("NbTiVZr", dict(NB=.25, TI=.25, V=.25, ZR=.25), 1073),  # Yurchenko 2016: bcc + hcp + C15
                   ("NbTiVZr", dict(NB=.25, TI=.25, V=.25, ZR=.25), 1273),  # Yurchenko 2016: bcc + hcp + C15
                   ("NbTiVZr", dict(NB=.25, TI=.25, V=.25, ZR=.25), 1473),  # Yurchenko 2016: single bcc after 24 h
                   ("NbTiV2Zr", dict(NB=.2, TI=.2, V=.4, ZR=.2), 1473),
                   ("HfNbTiVZr", dict(HF=.2, NB=.2, TI=.2, V=.2, ZR=.2), 1073),   # compilation's temperature
                   ("HfNbTiVZr", dict(HF=.2, NB=.2, TI=.2, V=.2, ZR=.2), 1173),   # Fazakas 2014: 600 s at 1173 K
                   ("CrNbTiVZr", dict(CR=.2, NB=.2, TI=.2, V=.2, ZR=.2), 1473)):
    d, comp = df(x, T)
    print(f"{name:10s} {T} K: C15 driving force {d/1e3:+.2f} kJ/mol; most favourable C15 composition {comp}")

# binary: highest T at which C15 is stable at x_V = 2/3
for X in ("ZR", "HF"):
    for T in np.arange(1273, 2001, 25):
        r = equilibrium(db, ["V", X, "VA"], ["BCC_A2", "HCP_A3", "LIQUID", "C15_LAVES"],
                        {v.T: T, v.P: 101325, v.N: 1, v.X("V"): 2 / 3})
        ph = [p for p, f in zip(r.Phase.values.squeeze(), r.NP.values.squeeze()) if p and f > 1e-4]
        if "C15_LAVES" not in ph:
            print(f"{X}V2: C15 disappears between {T-25} and {T} K ({'+'.join(ph)})")
            break
