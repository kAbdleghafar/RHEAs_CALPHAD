"""
What would the benchmarks gain if the V- and W-Laves phases (C15) were stable enough?

    python vw_sensitivity.py driving_forces.csv        # about 1.5 min on 4 cores
    python score_sensitivity.py driving_forces.csv sensitivity.md

RHEA9 is not changed. Two trial variants are built in memory by adding three-element C15 interactions, which leave
every binary as it is (J/mol of formula units, all negative):

    term                                                            medium    strong
    L(C15; Cr,V : Nb) and L(C15; Cr,V : Ta)                          70000    100000
    L(C15; Cr,W : Nb) and L(C15; Cr,W : Ta)                          30000     60000
    L(C15; V : Nb,Zr), (V : Ti,Zr), (V : Hf,Nb), (V : Hf,Ti)         25000     40000

The sizes were chosen by hand to close the known C15 shortfalls (../README.md), so the scores are a best case.

Method: one RHEA9 equilibrium per alloy and temperature gives the chemical potentials. The driving force of C15
against them (positive: C15 becomes stable) is then calculated for RHEA9 and both variants.
  annealed entries:  all solid phases, at the anneal temperature;
  as-cast/ML alloys: bcc only, at nine temperatures between 10 and 950 K below the solidus.
Only alloys that contain a combination touched by the new terms are calculated.
"""
import os
import re
import sys
import warnings
import zlib
from multiprocessing import Pool

os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
warnings.filterwarnings("ignore")
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
from pycalphad import Database, calculate, equilibrium, variables as v  # noqa: E402

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..")
SIZES = {"medium": (70000.0, 30000.0, 25000.0), "strong": (100000.0, 60000.0, 40000.0)}
BELOW_SOLIDUS = (10, 100, 200, 300, 400, 500, 650, 800, 950)
NAMES = ("RHEA9", "medium", "strong")
_DB = {}


def variant(tdb, size):
    crv, crw, vx = size
    terms = [("CR,V", "NB", crv), ("CR,V", "TA", crv), ("CR,W", "NB", crw), ("CR,W", "TA", crw),
             ("V", "NB,ZR", vx), ("V", "TI,ZR", vx), ("V", "HF,NB", vx), ("V", "HF,TI", vx)]
    # Cr,V:Nb has been in RHEA9 (-60000) since build/crnbv_ternary/; the variants replace it
    tdb = "\n".join(l for l in tdb.split("\n") if not l.startswith("PARAMETER L(C15_LAVES,CR,V:NB;0)"))
    return tdb + "\n" + "".join(f"PARAMETER L(C15_LAVES,{a}:{b};0) 298.15 {-x}; 6000 N !\n" for a, b, x in terms)


def init():
    with open(os.path.join(ROOT, "database", "RHEA9-SGTE.tdb")) as f:
        tdb = f.read()
    _DB["RHEA9"] = Database.from_string(tdb, fmt="tdb")
    for n, s in SIZES.items():
        _DB[n] = Database.from_string(variant(tdb, s), fmt="tdb")


def touched(x):
    cr = "Cr" in x and ("Nb" in x or "Ta" in x) and ("V" in x or "W" in x)
    vz = "V" in x and (("Zr" in x and ("Nb" in x or "Ti" in x)) or ("Hf" in x and ("Nb" in x or "Ti" in x)))
    return cr or vz


def composition(name):
    parts = {e: float(n) if n else 1.0 for e, n in re.findall(r"([A-Z][a-z]?)([0-9.]*)", name)}
    s = sum(parts.values())
    return {e: n / s for e, n in parts.items()}


def driving_force(db, els, T, mu, rng):
    """Largest sum(mu x) - G of C15 (J/mol of atoms): random site fractions, then nine rounds of local refinement."""
    n, best = len(els), None
    pts = np.vstack([np.hstack([rng.dirichlet(np.full(n, a), 6000), rng.dirichlet(np.full(n, a), 6000)])
                     for a in (0.15, 0.4, 1.0)])
    for it in range(9):
        g = calculate(db, els + ["VA"], "C15_LAVES", T=T, P=101325, N=1, points=pts, output="GM")
        d = g.X.values.squeeze() @ mu - g.GM.values.squeeze()
        i = int(np.nanargmax(d))
        if best is None or d[i] > best[0]:
            best = (float(d[i]), pts[i])
        step = rng.normal(0, 0.25 * 0.5 ** it, (3000, 2 * n)) * (rng.random((3000, 2 * n)) < 0.6)
        q = np.clip(best[1] + step, 1e-9, None)
        q[:, :n] /= q[:, :n].sum(1)[:, None]
        q[:, n:] /= q[:, n:].sum(1)[:, None]
        pts = np.vstack([best[1], q])
    return best[0]


def job(j):
    kind, alloy, x, temps = j
    temps = sorted(temps)                       # equilibrium() returns the temperatures in ascending order
    els = sorted(e.upper() for e in x)
    rng = np.random.default_rng(zlib.crc32(alloy.encode()))
    db = _DB["RHEA9"]
    phases = ["BCC_A2"] if kind == "ascast" else [p for p in db.phases if p != "LIQUID"]
    phases = [p for p in phases if all(any(s.name in els + ["VA"] for s in sub) for sub in db.phases[p].constituents)]
    cond = {v.N: 1, v.P: 101325, v.T: temps}
    cond.update({v.X(e): x[e.capitalize()] for e in els[:-1]})
    eq = equilibrium(db, els + ["VA"], phases, cond, calc_opts={"pdens": 300})
    out = []
    for k, T in enumerate(temps):
        assert abs(float(eq["T"].values[k]) - T) < 1e-6
        mu = np.array([float(eq.MU.sel(component=e).values.reshape(-1)[k]) for e in els])
        out.append(dict(kind=kind, alloy=alloy, T_K=round(T, 1),
                        **{n: round(driving_force(_DB[n], els, T, mu, rng), 1) for n in NAMES}))
    return out


def main(out):
    a = pd.read_csv(os.path.join(ROOT, "validation", "annealed", "annealed_rhea9.csv"))
    f = pd.read_csv(os.path.join(ROOT, "ml", "data", "features.csv"))
    jobs = [("annealed", al, composition(al), [float(t) for t in g.T_K.unique()])
            for al, g in a.groupby("alloy", sort=False) if touched(composition(al))]
    for key, window, ratio in zip(f.key, f.bcc_window_K, f.solvus_over_solidus):
        if window > 0 and touched(composition(key)):
            solidus = window / (1 - ratio)
            jobs.append(("ascast", key, composition(key), [float(solidus - d) for d in BELOW_SOLIDUS]))
    with Pool(4, initializer=init) as pool:
        rows = [r for part in pool.imap(job, jobs) for r in part]
    pd.DataFrame(rows).to_csv(out, index=False)
    print(len(jobs), "alloys,", len(rows), "points")


if __name__ == "__main__":
    main(sys.argv[1])
