"""
Equilibria with RHEA10 for a list of alloys and temperatures (tests C and D).

    python run_phases.py DATABASE.tdb superalloys|annealed|ascast OUT.csv [PART N_PARTS [EARLIER_ASCAST.csv]]
"""
import os
import sys
import warnings

import numpy as np
import pandas as pd
from pycalphad import Database, equilibrium, variables as v

from robust import robust_eq

warnings.filterwarnings("ignore")
HERE = os.path.dirname(os.path.abspath(__file__))
E = ["Al", "Cr", "Hf", "Mo", "Nb", "Ta", "Ti", "V", "W", "Zr"]


def eq(db, x, T, pdens=200):
    """phases at one temperature: (phase, mole fraction, {element: at.%}, order)"""
    x = {e: q for e, q in x.items() if q > 0}
    s = sum(x.values())
    comps = sorted(e.upper() for e in x) + ["VA"]
    skip = {"A2_BCC", "BCC_A2"}
    ph = [p for p in db.phases if p not in skip and all({q.name for q in c} & set(comps) for c in db.phases[p].constituents)]
    dep = max(x, key=x.get)
    r = equilibrium(db, comps, ph, {**{v.X(e.upper()): q / s for e, q in x.items() if e != dep}, v.T: float(T), v.P: 101325, v.N: 1}, calc_opts={"pdens": pdens})
    P, N, X, Y = (a.values.squeeze() for a in (r.Phase, r.NP, r.X, r.Y))
    names = [str(q) for q in r.component.values]
    out = []
    for k, p in enumerate(P):
        if p and N[k] > 1e-4:
            c = len(comps) - 1
            o = float(max(abs(Y[k][:c] - Y[k][c:2 * c]))) if p == "B2_BCC" else 0.
            out.append((str(p), float(N[k]), {e: round(100 * float(X[k][names.index(e.upper())]), 2) for e in x}, round(o, 3)))
    return out


def solidus(db, x):
    """highest temperature without liquid, to 5 K; None if the equilibrium fails"""
    lo, hi = 1000., 3400.
    while hi - lo > 5:
        m = (lo + hi) / 2
        r = eq(db, x, m)
        if not r:
            return None
        lo, hi = (lo, m) if any(p == "LIQUID" for p, *_ in r) else (m, hi)
    return lo


if __name__ == "__main__":
    db = Database(sys.argv[1])
    kind, out = sys.argv[2:4]
    i, n = (int(q) for q in sys.argv[4:6]) if len(sys.argv) > 4 else (0, 1)
    if kind == "superalloys":
        d = pd.read_csv(os.path.join(HERE, "superalloys_measured.csv"))
        d = d[d.phase == "overall"]
    else:
        d = pd.read_csv(os.path.join(HERE, "borg_al.csv"))
        d = d[d.state == kind]
    SOL = pd.read_csv(sys.argv[6]) if len(sys.argv) > 6 else None
    rows = []
    d = d.drop_duplicates(["alloy", "T_K"])
    for _, r in d.iloc[i::n].iterrows():
        x = {e: float(r[e]) for e in E if e in r and pd.notna(r[e]) and r[e] > 0}
        if kind == "ascast" and SOL is not None:                                 # solidus of an earlier run with the same database
            q = SOL[SOL.alloy == r.alloy].solidus_K
            ts = None if q.empty else float(q.iloc[0])
        else:
            ts = None if kind != "ascast" else solidus(db, x)
        for T in ([r.T_K] if kind != "ascast" else [] if ts is None else [ts - 10, ts - 50, ts - 100]):
            res, info = robust_eq(db, x, T)
            for p, f, c, o in res:
                rows.append(dict(alloy=r.alloy, T_K=T, solidus_K=ts, G=info["G"], phase=p, mole_percent=round(100 * f, 2), order=o, **{e: c.get(e) for e in E}))
            print(r.alloy, T, [(q["phase"], q["mole_percent"], q["order"]) for q in rows if q["alloy"] == r.alloy and q["T_K"] == T], info, flush=True)
        pd.DataFrame(rows).to_csv(out, index=False)
