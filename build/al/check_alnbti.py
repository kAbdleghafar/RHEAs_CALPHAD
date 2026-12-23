"""
Does RHEA10 reproduce the four-phase points with liquid that Witusiewicz et al. (2009, Table 6) calculated for Al-Nb-Ti? BCC_A2 without ordering.

    python check_alnbti.py RHEA10.tdb

For each reaction the overall composition is the mean of the listed phase compositions; the temperature is scanned and the phase sets are printed where they change.
"""
import sys
import warnings

import numpy as np
from pycalphad import Database, equilibrium, variables as v

warnings.filterwarnings("ignore")
POINTS = {  # paper: T, {phase: (Al, Nb)}
    "U1 L+A15=bcc+sigma": (2203, {"LIQUID": (.322, .589), "ALM3_A15": (.262, .661), "BCC_A2": (.237, .705), "SIGMA_D8B": (.300, .635)}),
    "P1 L+bcc+sigma=gamma": (2012, {"LIQUID": (.415, .338), "BCC_A2": (.378, .374), "SIGMA_D8B": (.360, .438), "ALTI_L10": (.396, .355)}),
    "E L=gamma+Al3M+sigma": (1831, {"LIQUID": (.564, .387), "ALTI_L10": (.529, .385), "AL3M_D022": (.733, .252), "SIGMA_D8B": (.400, .515)}),
}
db = Database(sys.argv[1])
ph = [p for p in db.phases if p not in ("A2_BCC", "B2_BCC") and all({s.name for s in c} & {"AL", "NB", "TI", "VA"} for c in db.phases[p].constituents)]
for name, (T0, comp) in POINTS.items():
    x = np.mean(list(comp.values()), axis=0)
    T = np.arange(T0 - 60, T0 + 61, 10.0)
    eq = equilibrium(db, ["AL", "NB", "TI", "VA"], ph, {v.X("AL"): x[0], v.X("NB"): x[1], v.T: T, v.P: 101325, v.N: 1}, calc_opts={"pdens": 1500})
    print(f"{name}: paper {T0} K; overall Al {x[0]:.3f} Nb {x[1]:.3f}")
    old = None
    for i, t in enumerate(T):
        P, N, X = eq.Phase.values.squeeze()[i], eq.NP.values.squeeze()[i], eq.X.values.squeeze()[i]
        d = {p: tuple(np.round(X[k][:2], 3).tolist()) for k, p in enumerate(P) if p and N[k] > 1e-3}
        if old != set(d):
            print("   ", int(t), {str(p): (c, "paper", comp.get(p)) for p, c in d.items()})
        old = set(d)
