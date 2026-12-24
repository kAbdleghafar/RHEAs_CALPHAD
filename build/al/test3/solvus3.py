"""
After the scores (not part of the rules): temperature up to which the Al-Zr phase and sigma are stable in the three alloys, and the solidus.   python solvus3.py DB.tdb
"""
import os
import sys

import pandas as pd
from pycalphad import Database

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "test"))
from robust import robust_eq  # noqa: E402
from score3 import alzr  # noqa: E402

db = Database(sys.argv[1])
a = pd.read_csv(os.path.join(HERE, "alloys.csv")).drop_duplicates("alloy")
for r in a.itertuples():
    x = {e: float(getattr(r, e)) for e in ("Al", "Mo", "Nb", "Ta", "Ti", "Zr") if getattr(r, e) > 0}
    out = []
    for name, f, lo, hi in (("Al-Zr phase up to", lambda s: any(alzr(p) for p in s), 850, 1600), ("sigma up to", lambda s: "SIGMA_D8B" in s, 850, 1600), ("solidus", lambda s: "LIQUID" not in s, 1400, 2500)):
        ok = lambda T: f({p for p, q, *_ in robust_eq(db, x, T, pdens=(100, 300, 500))[0] if q > .001})
        if not ok(lo):
            out.append(f"{name}: not at {lo} K")
            continue
        while hi - lo > 10:
            m = (lo + hi) / 2
            lo, hi = (m, hi) if ok(m) else (lo, m)
        out.append(f"{name} {lo:.0f} K")
    print(r.alloy, "|", "; ".join(out), flush=True)
