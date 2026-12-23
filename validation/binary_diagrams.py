"""
Phase boundaries of the five binaries changed because of their bcc mixing energy (paper, Table 2): RHEA9 and the
assessment used before. Lower convex hull of the Gibbs energies of liquid, bcc and hcp on a grid of 1201 compositions.

    python binary_diagrams.py SGTE_DATASET_DIR binary_diagrams.csv

Output: one row per two-phase field and temperature (x = mole fraction of the second element).
"""
import os
import sys
import warnings
from multiprocessing import Pool

import numpy as np
import pandas as pd
from pycalphad import Database, calculate
from scipy.spatial import ConvexHull

warnings.filterwarnings("ignore")
HERE = os.path.dirname(os.path.abspath(__file__))
RHEA9 = os.path.join(HERE, "..", "database", "RHEA9-SGTE.tdb")
BEFORE = {("MO", "TI"): "MoTi-98Sau-LB", ("MO", "TA"): "MoTa-91Kau-LB", ("MO", "V"): "MoV-02Bra-LB",
          ("V", "W"): "VW-05Bra-LB", ("TI", "W"): "TiW-96Jon-LB"}
X = np.linspace(1e-5, 1 - 1e-5, 1201)
T = np.arange(500., 3701., 5.)


def fields(job):
    pair, name, tdb = job
    db = Database(tdb)
    G, names = [], []
    for ph in ("LIQUID", "BCC_A2", "HCP_A3"):
        if ph not in db.phases:
            continue
        pts = np.column_stack([1 - X, X] + [np.ones_like(X)] * (len(db.phases[ph].constituents) - 1))
        G.append(calculate(db, [*pair, "VA"], ph, T=T, P=101325, N=1, points=pts).GM.values.reshape(len(T), len(X)))
        names.append(ph)
    G = np.array(G)
    rows = []
    for k, t in enumerate(T):
        low, who = G[:, k].min(0), G[:, k].argmin(0)
        ref = low - (low[0] + (low[-1] - low[0]) * X)
        v = ConvexHull(np.column_stack([np.r_[X, .5], np.r_[ref, 1e6]])).vertices
        v = np.sort(v[v < len(X)])
        for a, b in zip(v[:-1], v[1:]):
            if b - a > 2 or who[a] != who[b]:
                rows.append(("-".join(p.capitalize() for p in pair), name, t, names[who[a]], round(X[a], 4), names[who[b]], round(X[b], 4)))
    return rows


if __name__ == "__main__":
    jobs = [(p, n, f) for p, old in BEFORE.items() for n, f in (("RHEA9", RHEA9), (old, os.path.join(sys.argv[1], old + ".tdb")))]
    with Pool(4) as pool:
        r = [x for y in pool.map(fields, jobs) for x in y]
    pd.DataFrame(r, columns=["pair", "database", "T_K", "phase_1", "x_1", "phase_2", "x_2"]).to_csv(sys.argv[2], index=False)
    print(len(r), "rows")
