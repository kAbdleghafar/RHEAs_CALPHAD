"""First solid phase on a 2.5 at.% grid of Cr-Nb-Ta and Cr-Nb-V -> field.csv (for the figure of the paper; about 5 minutes).

    python field.py [Cr-Nb-V]     one system only: the rows of the other are kept
"""
import os
import sys
from multiprocessing import Pool

import numpy as np
import pandas as pd

import calculate as c

cs = c.cs


def first(job):
    s, x = job
    cs._use_system(x)
    seeds = {}
    lo, hi = 1700.0, 3400.0
    grid = np.arange(1700.0, 3401.0, 100.0)
    res = cs._robust(x, grid, seeds, max_passes=2)
    k = next(i for i, (_, p) in enumerate(res) if cs._state(p) == "L")
    lo, hi = grid[max(k - 1, 0)], grid[k]
    while hi - lo > 2:
        m = 0.5 * (lo + hi)
        if cs._state(cs._robust(x, [m], seeds, max_passes=2)[0][1]) == "L":
            hi = m
        else:
            lo = m
    p = cs._robust(x, [lo], seeds, max_passes=2)[0][1]
    return s, x["Cr"], x["Nb"], round(hi, 1), max(c.solids(p), key=lambda q: q[1])[0]


if __name__ == "__main__":
    jobs = []
    for s, e, top in (("Cr-Nb-Ta", "Ta", 60), ("Cr-Nb-V", "V", 40)):
        for a in np.arange(1.0, top + 0.1, 2.5):
            for n in np.arange(1.0, 100 - a, 2.5):
                cr = 100 - a - n
                if cr >= 25:
                    jobs.append((s, {"Cr": cr / 100, "Nb": n / 100, e: a / 100}))
    only = sys.argv[1] if len(sys.argv) > 1 else None
    jobs = [j for j in jobs if only in (None, j[0])]
    print(len(jobs))
    with Pool(4, initializer=cs._init, initargs=(os.path.join(c.HERE, "..", "..", "database", "RHEA9-SGTE.tdb"),)) as p:
        r = p.map(first, jobs, chunksize=4)
    out = os.path.join(c.HERE, "field.csv")
    d = pd.DataFrame(r, columns="system Cr Nb T_liquidus_K first_solid".split()).round(4)
    if only:
        old = pd.read_csv(out)
        d = pd.concat([old[old.system != only], d]).sort_values("system", kind="stable")
    d.to_csv(out, index=False, lineterminator="\n")
