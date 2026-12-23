"""
Does RHEA10 reproduce the nine source Al binaries (phase sets and Gibbs energy)? BCC_A2 is used, ordering (A2_BCC, B2_BCC) is left out on both sides.
For Al-Ta the dataset is compared with the changed bcc interaction (CHANGED in build_rhea10.py).

    python check_binaries10.py RHEA10.tdb SGTE_DATASET_DIR OUT.csv [Al-X ...]       (appends one row per system)
"""
import os
import sys
import warnings

import numpy as np
from pycalphad import Database, equilibrium, variables as v

warnings.filterwarnings("ignore")
from build_rhea10 import CHANGED, NEW, SELECTION, SKIP  # noqa: E402

T = np.arange(700.0, 2301.0, 200.0)
X = np.linspace(0.04, 0.96, 24)


def stable(db, comps, rename):
    eq = equilibrium(db, comps, [p for p in db.phases if p not in SKIP], {v.X("AL"): X, v.T: T, v.P: 101325, v.N: 1}, calc_opts={"pdens": 500})
    n, f = eq.Phase.squeeze().values, eq.NP.squeeze().values
    s = np.array([["+".join(sorted({rename.get(a, a) for a, b in zip(n[i, j], f[i, j]) if a and b > 1e-4})) for j in range(len(X))] for i in range(len(T))])
    return s, eq.GM.squeeze().values


def source(name):
    """The dataset, with the documented changes of build_rhea10.CHANGED."""
    db = Database(os.path.join(sys.argv[2], name + ".tdb"))
    for (n, phase, cons, order), expr in CHANGED.items():
        if n == name:
            def change(doc):
                c = ":".join(",".join(sorted(s.name for s in q)) for q in doc["constituent_array"])
                if (doc["phase_name"], doc["parameter_type"], c, doc["parameter_order"]) == (phase, "L", cons, order):
                    doc["parameter"] = expr
            db._parameters.update(change)
    return db


merged = Database(sys.argv[1])
for system in sys.argv[4:] or SELECTION:
    comps = system.upper().split("-") + ["VA"]
    (s0, g0), (s1, g1) = stable(source(SELECTION[system]), comps, NEW), stable(merged, comps, {})
    bad = np.argwhere(s0 != s1)
    line = f"{system},{SELECTION[system]},{s0.size},{len(bad)},{np.nanmax(np.abs(g0 - g1)):.4f},{int(np.isnan(g0 - g1).sum())}"
    with open(sys.argv[3], "a") as f:
        f.write(line + "\n")
    print(line, flush=True)
    for i, j in bad[:5]:
        print(f"     T={T[i]:.0f} x(Al)={X[j]:.2f}: source {s0[i, j]}  merged {s1[i, j]}  dG {g1[i, j] - g0[i, j]:.2f}", flush=True)
