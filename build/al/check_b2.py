"""
Phases of the Al binaries when the ordered bcc phase is allowed (B2_BCC in place of BCC_A2): where does B2 order, and does anything change against BCC_A2 alone?

    python check_b2.py RHEA10.tdb Al-X [...]
"""
import sys
import warnings

import numpy as np
from pycalphad import Database, equilibrium, variables as v

warnings.filterwarnings("ignore")
db = Database(sys.argv[1])
X, T = np.linspace(.05, .75, 15), np.arange(900., 2101., 200.)
for s in sys.argv[2:]:
    c = s.upper().split("-") + ["VA"]
    cond = {v.X("AL"): X, v.T: T, v.P: 101325, v.N: 1}
    base = [p for p in db.phases if p not in ("A2_BCC", "B2_BCC", "BCC_A2")]
    a = equilibrium(db, c, base + ["BCC_A2"], cond, calc_opts={"pdens": 400})
    b = equilibrium(db, c, base + ["B2_BCC"], cond, calc_opts={"pdens": 400})
    pa, pb, nb, yb = a.Phase.values.squeeze(), b.Phase.values.squeeze(), b.NP.values.squeeze(), b.Y.values.squeeze()
    ch, ordered = [], []
    for i, t in enumerate(T):
        for j, x in enumerate(X):
            sa = sorted({str(q) for q in pa[i, j] if q})
            sb = sorted({str(q).replace("B2_BCC", "BCC_A2") for q in pb[i, j] if q})
            o = [round(float(abs(yb[i, j, k][0] - yb[i, j, k][2])), 2) for k, q in enumerate(pb[i, j]) if q == "B2_BCC" and nb[i, j, k] > 1e-3]
            if o and max(o) > .05:
                ordered.append((int(t), round(float(x), 2)))
            if sa != sb:
                ch.append((int(t), round(float(x), 2), "+".join(sa), "->", "+".join(sb)))
    print(s, "ordered at", ordered[:12], "" if len(ordered) < 13 else f"... {len(ordered)} points", "\n    changes:", len(ch), ch[:6], flush=True)
