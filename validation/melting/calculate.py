"""Solidus and liquidus of every point in measured_points.csv with a TDB file.

Same equilibrium routines as calphad_screen.py, but only the temperature range
of melting is scanned (50 K grid from 1500 K, boundaries refined to 5 K).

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

ELS = ["Cr", "Hf", "Mo", "Nb", "Ta", "Ti", "V", "W", "Zr"]


def one(job):
    i, x = job
    cs._use_system(x)
    grid = np.arange(1500.0, (cs.T_MAX_W if "W" in x else cs.T_MAX) + 1, 50.0)
    seeds = {}
    res = cs._robust(x, grid, seeds)
    st = [cs._state(p) for _, p in res]
    iL = next(k for k, s in enumerate(st) if s == "L")
    iS = max(k for k, s in enumerate(st) if s in "BM" and k < iL)
    TL = cs._bisect(x, grid[iL - 1], grid[iL], lambda p: cs._state(p) == "L", seeds)
    TS = cs._bisect(x, grid[iS], grid[iS + 1], lambda p: "LIQUID" in [q[0] for q in p], seeds)
    below = cs._robust(x, [TL - cs.TOL_K], seeds)[0][1]
    first = "+".join(sorted(p[0] for p in below if p[0] != "LIQUID"))
    return i, TS, TL, first, cs._label(res[iS][1])


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--tdb", default=os.path.join(HERE, "..", "..", "database", "RHEA9-SGTE.tdb"))
    ap.add_argument("--out", default=os.path.join(HERE, "calculated.csv"))
    a = ap.parse_args()
    d = pd.read_csv(os.path.join(HERE, "measured_points.csv"))
    jobs = [(i, {e: r[e] / sum(r[k] for k in ELS) for e in ELS if r[e] > 1e-6}) for i, r in d.iterrows()]
    jobs.sort(key=lambda j: sorted(j[1]))
    with Pool(4, initializer=cs._init, initargs=(a.tdb,)) as p:
        for i, TS, TL, first, solid in p.imap_unordered(one, jobs, chunksize=4):
            d.loc[i, "T_solidus_K"], d.loc[i, "T_liquidus_K"] = round(TS, 1), round(TL, 1)
            d.loc[i, "primary_phase"], d.loc[i, "solid_below_solidus"] = first, solid
    d.to_csv(a.out, index=False, lineterminator="\n")
