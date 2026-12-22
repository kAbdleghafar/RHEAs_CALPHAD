"""Ti-rich side of the four Ti-W assessments: bcc -> hcp + (W) and W in hcp Ti.   python eutectoid.py SGTE_DATASET_DIR"""
import os
import sys

import numpy as np
from pycalphad import Database, equilibrium, variables as v

for n in ("TiW-96Jon-LB", "TiW-93Jon", "TiW-93Jin", "TiW-98Sau"):
    db = Database(os.path.join(sys.argv[1], n + ".tdb"))
    out = []
    for T in np.arange(1155, 900, -5.):
        e = equilibrium(db, ["TI", "W", "VA"], ["BCC_A2", "HCP_A3"], {v.X("W"): .3, v.T: T, v.P: 101325, v.N: 1})
        p = [(str(a), float(x)) for a, x, k in zip(e.Phase.values.squeeze(), e.X.sel(component="W").values.squeeze(), e.NP.values.squeeze()) if a and k > 1e-5]
        out.append((T, p))
    i = next(k for k, (T, p) in enumerate(out) if any(a == "HCP_A3" for a, x in p))
    print(n, "eutectoid between", out[i][0], "and", out[i - 1][0], "K; bcc at", [f"{100 * x:.1f}" for a, x in out[i - 1][1]], "-> ", [(a, f"{100 * x:.2f}") for a, x in out[i][1]], "at.% W")
