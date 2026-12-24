"""
RHEA10 against the database of the authors (supplementary file of Witusiewicz et al. 2015, not in this repository) on a grid of Al-Cr-Ti compositions. bcc without ordering.

    python compare_source.py RHEA10.tdb SOURCE.tdb T_K
"""
import sys
import warnings

import numpy as np
from pycalphad import Database, equilibrium, variables as v

warnings.filterwarnings("ignore")
NAME = {"AL3TI_H": "AL3M_D022", "AL3TI_L": "AL3TI_LT", "AL8CR5_ALPHA": "AL8CR5_D810", "AL8CR5_BETA": "AL8CR5_D82", "ALCR2": "ALCR2_C11B", "X_PHASE": "ALCR_X", "AL11CR2": "AL5CR", "T1": "TAU_L12"}
C = ["AL", "CR", "TI", "VA"]
T = float(sys.argv[3])
dbs = [Database(q) for q in sys.argv[1:3]]


def eq(db, al, ti):
    ph = [p for p in db.phases if p not in ("A2_BCC", "B2_BCC", "BCC_B2", "GAS") and all({q.name for q in c} & set(C) for c in db.phases[p].constituents)]
    e = equilibrium(db, C, ph, {v.X("AL"): al, v.X("TI"): ti, v.T: T, v.P: 101325, v.N: 1}, calc_opts={"pdens": 200})
    return {NAME.get(str(p), str(p)): float(n) for p, n in zip(e.Phase.values.squeeze(), e.NP.values.squeeze()) if p and n > .02}


n = same = 0
frac = []
for al in np.arange(.05, .80, .1):
    for ti in np.arange(.05, .95 - al + 1e-6, .1):
        a, b = (eq(d, al, ti) for d in dbs)
        n += 1
        same += set(a) == set(b)
        f = 1 - sum(abs(a.get(p, 0) - b.get(p, 0)) for p in set(a) | set(b)) / 2
        frac.append(f)
        if set(a) != set(b):
            print(f"  Al {100 * al:.0f} Cr {100 * (1 - al - ti):.0f} Ti {100 * ti:.0f}: RHEA10 { {p: round(q, 2) for p, q in a.items()} } authors { {p: round(q, 2) for p, q in b.items()} }")
print(f"{T:.0f} K: same phases in {same} of {n} compositions; phase amounts agree by {100 * np.mean(frac):.0f} % on average")
