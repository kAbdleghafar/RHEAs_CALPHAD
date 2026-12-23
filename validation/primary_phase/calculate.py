"""First and second solid phase on cooling (equilibrium) for the alloys of labels.csv -> calculated.csv.

    python calculate.py [--tdb ../../database/RHEA9-SGTE.tdb] [--out calculated.csv]
"""
import argparse
import os
import sys
from multiprocessing import Pool

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
import calphad_screen as cs  # noqa: E402

cs.TOL_K = 0.5   # the second solid often appears a few K below the first

ELS = ["Cr", "Nb", "Ta", "V"]


def solids(p):
    return [q for q in p if q[0] != "LIQUID"]


def kinds(p):
    return {"Laves" if "LAVES" in q[0] else q[0] for q in solids(p)}


def one(job):
    i, x = job
    cs._use_system(x)
    grid = np.arange(1500.0, 3001.0, 50.0)
    seeds = {}
    res = cs._robust(x, grid, seeds)
    get = lambda T: cs._robust(x, [T], seeds)[0][1]
    iL = next(k for k, (_, p) in enumerate(res) if cs._state(p) == "L")
    TL = cs._bisect(x, grid[iL - 1], grid[iL], lambda p: cs._state(p) == "L", seeds)
    first = max(solids(get(TL - 1)), key=lambda q: q[1])[0]
    kind = "Laves" if "LAVES" in first else first
    other = "Laves" if kind == "BCC_A2" else "BCC_A2"
    # highest temperature at which the other kind of solid is present
    hit = [k for k in range(iL) if other in kinds(res[k][1])]
    r = dict(i=i, T_liquidus_K=round(TL, 1), first_solid=first)
    if hit:
        k = max(hit)
        hi = min(grid[k + 1], TL)
        T2 = cs._bisect(x, grid[k], hi, lambda p: other not in kinds(p), seeds)
        up = get(T2 + 0.6)
        dn = get(T2 - 1)
        liq = [q for q in up if q[0] == "LIQUID"]
        r.update(T_second_K=round(T2, 1), solid_before_second=round(1 - (liq[0][1] if liq else 0), 3),
                 second_solid="+".join(sorted(q[0] for q in solids(dn) if ("LAVES" in q[0]) == (other == "Laves"))))
    return r


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--tdb", default=os.path.join(HERE, "..", "..", "database", "RHEA9-SGTE.tdb"))
    ap.add_argument("--out", default=os.path.join(HERE, "calculated.csv"))
    a = ap.parse_args()
    d = pd.read_csv(os.path.join(HERE, "labels.csv"))
    jobs = [(i, {e: r[e] / sum(r[k] for k in ELS) for e in ELS if r[e] > 0}) for i, r in d.iterrows()]
    with Pool(4, initializer=cs._init, initargs=(a.tdb,)) as p:
        out = pd.DataFrame(p.map(one, jobs, chunksize=2)).set_index("i").sort_index()
    d.join(out).to_csv(a.out, index=False, lineterminator="\n")
