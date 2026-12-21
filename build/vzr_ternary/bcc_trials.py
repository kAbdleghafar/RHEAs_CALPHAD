"""Where does the NbTiVZr / Ti-V-Zr bcc demixing shortfall come from? Two trial changes to the bcc phase:
- slope: L0 and L1 of L(BCC_A2,V,ZR) pivoted at the V-Zr eutectic (1503 K), keeping a fraction s of their RHEA9 slope;
- TiVZr: a composition-independent ternary L(BCC_A2,TI,V,ZR;0) in J/mol.
Diagnosis only: nothing is written to the database.

    python bcc_trials.py             (about 1 min)   -> bcc_trials.csv"""
import csv
import os
import re
import warnings
from multiprocessing import Pool
import numpy as np
from pycalphad import Database, calculate, equilibrium, variables as v
warnings.filterwarnings("ignore")

HERE = os.path.dirname(os.path.abspath(__file__))
TDB = open(os.path.join(HERE, "..", "..", "database", "RHEA9-SGTE.tdb")).read()
PIVOT, COEF = 1503.0, {0: (2253.9668, 19.4731), 1: (-9657.3231, 10.8995)}
Q = ["NB", "TI", "V", "ZR"]
MEASURED = {1273: [(45.5, 5.8, 46.0, 2.7), (7.5, 10.4, 2.2, 79.9)], 1073: [(33.0, 29.5, 35.0, 2.5), (9.3, 7.5, 12.3, 70.9)]}


def database(s, tern):
    t = TDB
    for k, (a, b) in COEF.items():
        new = f"PARAMETER L(BCC_A2,V,ZR:VA;{k}) 0.01 {a + (1 - s) * b * PIVOT:.4f}+{s * b:.6f}*T; , N !"
        t, n = re.subn(rf"PARAMETER L\(BCC_A2,V,ZR:VA;{k}\)[^!]*!", new, t)
        assert n == 1
    if tern:
        t += f"\nPARAMETER L(BCC_A2,TI,V,ZR:VA;0) 0.01 {tern}; , N !\n"
    return Database.from_string(t, fmt="tdb")


def phases(db, els, x, T):
    e = equilibrium(db, els + ["VA"], ["BCC_A2", "HCP_A3", "C15_LAVES", "LIQUID"],
                    {v.T: T, v.P: 101325, v.N: 1, **{v.X(a): b for a, b in zip(els[1:], x[1:])}})
    p = [(str(q), X) for q, n, X in zip(e.Phase.values.squeeze(), e.NP.values.squeeze(), e.X.values.squeeze()) if q and n > 1e-6]
    # drop solver duplicates: same phase, same composition
    p = [a for i, a in enumerate(p) if not any(a[0] == b[0] and abs(a[1] - b[1]).max() < .02 for b in p[:i])]
    return p, e.MU.values.squeeze()


def bisect(f, lo, hi, tol=2):
    """f(lo) True, f(hi) False -> temperature where it changes"""
    while hi - lo > tol:
        m = (lo + hi) / 2
        lo, hi = (m, hi) if f(m) else (lo, m)
    return (lo + hi) / 2


def case(a):
    s, tern = a
    db = database(s, tern)
    names = lambda els, x, T: sorted(q for q, _ in phases(db, els, x, T)[0])
    r = {"slope_fraction": s, "L0_TiVZr": tern}
    r["VZr_eutectoid_K"] = round(bisect(lambda T: "BCC_A2" not in names(["V", "ZR"], [.2, .8], T), 800, 1300))
    r["VZr_eutectic_K"] = round(bisect(lambda T: "LIQUID" not in names(["V", "ZR"], [.45, .55], T), 1400, 1560))
    grid = [(i / 10, j / 20, 1 - i / 10 - j / 20) for i in range(1, 6) for j in range(3, 14, 2) if i / 10 + j / 20 < .95]
    two_bcc = [T for T in range(720, 1200, 20)
               if any(names(["TI", "V", "ZR"], x, T) == ["BCC_A2", "BCC_A2", "C15_LAVES"] for x in grid)]
    r["TiVZr_bcc+bcc+C15_lowest_K"] = min(two_bcc) if two_bcc else ""
    r["TiVZr_liquid+C15_lowest_K"] = round(bisect(lambda T: not any({"LIQUID", "C15_LAVES"} <= set(names(["TI", "V", "ZR"], x, T))
                                                                    for x in [(.05, .6, .35), (.08, .5, .42), (.1, .45, .45)]), 1380, 1530))
    r["NbTiVZr_solvus_K"] = round(bisect(lambda T: len(phases(db, Q, [.25] * 4, T)[0]) > 1, 600, 1500, 4))
    for T, X in MEASURED.items():
        mu = phases(db, Q, [.25] * 4, T)[1]
        for name, x in zip(("NbV-rich", "Zr-rich"), X):
            x = np.array(x) / sum(x)
            g = float(calculate(db, Q + ["VA"], "BCC_A2", T=T, P=101325, N=1, points=np.array([list(x) + [1.0]])).GM.values.squeeze())
            r[f"{name}_{T}K_above_plane_kJ"] = round((g - x @ mu) / 1e3, 2)
    r["NbVZr_1373K"] = "+".join(names(["NB", "V", "ZR"], [1 / 3] * 3, 1373))
    return r


if __name__ == "__main__":
    with Pool(4) as p:
        rows = p.map(case, [(1.0, 0), (0.75, 0), (0.5, 0), (0.0, 0), (1.0, 5000), (1.0, 10000), (1.0, 20000), (1.0, 30000), (1.0, 40000)], chunksize=1)
    with open(os.path.join(HERE, "bcc_trials.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, rows[0].keys(), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    for k in rows[0]:
        print(f"{k:32s}", *[f"{str(r[k]):>9.9s}" for r in rows])
