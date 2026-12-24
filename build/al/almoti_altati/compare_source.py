"""
RHEA10 against the database of the authors (supplementary files, not in this repository) on a grid of Al-Mo-Ti or Al-Ta-Ti compositions. bcc without ordering
(ordering depends only on the B2 parameters, which are the same in both).

    python compare_source.py RHEA10.tdb SOURCE.tdb MO|TA T_K
"""
import sys
import warnings

import numpy as np
from pycalphad import Database, equilibrium, variables as v

warnings.filterwarnings("ignore")
NAME = {"AL12MO": "AL12M", "AL4MO": "AL4M", "AL5MO": "AL5M", "AL3M_L": "AL3TI_LT", "ALM3_D019": "ALTI3_D019", "ALTI": "ALTI_L10", "DELTA_A15": "ALM3_A15", "SIGMA": "SIGMA_D8B",
        "GAMMA_PRIME": "AL6MOTI3", "ETA_AL2TI": "AL2TI", "EPSILON": "AL3M_D022", "EPSILON_L": "AL3TI_LT", "ZETA_AL5TI2": "AL5TI2", "KAPPA": "AL69TA39", "PHI_ALTA": "AL38TA48", "GAMMA": "ALTI_L10",
        "O_ALTATI2": "ALTATI2_O", "TAU_B82": "TI3TAAL2_B82"}
M, T = sys.argv[3], float(sys.argv[4])
C = ["AL", M, "TI", "VA"]
dbs = [Database(q) for q in sys.argv[1:3]]


def eq(db, al, ti):
    ph = [p for p in db.phases if p not in ("A2_BCC", "B2_BCC", "BCC_B2", "GAS") and all({q.name for q in c} & set(C) for c in db.phases[p].constituents)]
    e = equilibrium(db, C, ph, {v.X("AL"): al, v.X("TI"): ti, v.T: T, v.P: 101325, v.N: 1}, calc_opts={"pdens": 200})
    return {NAME.get(str(p), str(p)): float(n) for p, n in zip(e.Phase.values.squeeze(), e.NP.values.squeeze()) if p and n > .02}


out = []
for al in np.arange(.05, .80, .1):
    for ti in np.arange(.05, .95 - al + 1e-6, .1):
        a, b = (eq(d, al, ti) for d in dbs)
        f = 1 - sum(abs(a.get(p, 0) - b.get(p, 0)) for p in set(a) | set(b)) / 2
        out.append((al, ti, set(a) == set(b), f))
        if set(a) != set(b):
            print(f"  Al {100 * al:.0f} {M.capitalize()} {100 * (1 - al - ti):.0f} Ti {100 * ti:.0f}: RHEA10 { {p: round(q, 2) for p, q in a.items()} } authors { {p: round(q, 2) for p, q in b.items()} }")
for name, sel in (("all", out), ("Al <= 45, Ti >= 25", [o for o in out if o[0] < .46 and o[1] > .24])):
    print(f"{T:.0f} K, {name}: same phases in {sum(o[2] for o in sel)} of {len(sel)} compositions; phase amounts agree by {100 * np.mean([o[3] for o in sel]):.0f} % on average")
