"""
Test A (README.md): the alloys of Kozlik et al. (2026) at 1673 K.

    python run_kozlik.py DATABASE.tdb OUT.csv [PART N_PARTS]      equilibria, one row per phase
"""
import os
import sys
import warnings

import pandas as pd
from pycalphad import Database, equilibrium, variables as v

from robust import robust_eq

warnings.filterwarnings("ignore")
HERE = os.path.dirname(os.path.abspath(__file__))
E = ["Al", "Ti", "Zr", "Nb", "Ta"]
db = Database(sys.argv[1])
m = pd.read_csv(os.path.join(HERE, "kozlik2026_measured.csv"))
m = m[m.row == "valid"].reset_index(drop=True)
i, n = (int(q) for q in sys.argv[3:5]) if len(sys.argv) > 4 else (0, 1)
rows = []
for _, r in m.iloc[i::n].iterrows():
    x = {e: float(r[e]) for e in E if pd.notna(r[e]) and r[e] > 0}
    s = sum(x.values())
    x = {e: max(q / s, 1e-4) for e, q in x.items()}
    comps = sorted(e.upper() for e in x) + ["VA"]
    skip = {"A2_BCC", "BCC_A2"} if "AL" in comps and "B2_BCC" in db.phases else {"A2_BCC", "B2_BCC"}
    ph = [p for p in db.phases if p not in skip and all({q.name for q in c} & set(comps) for c in db.phases[p].constituents)]
    if "AL" in comps and "B2_BCC" in db.phases:
        res, info = robust_eq(db, x, 1673.15)
        for p, f, c, o in res:
            rows.append({"alloy": r.alloy, "phase": p, "mole_percent": round(100 * f, 2), **{e: c.get(e) for e in E}, "order": o if p == "B2_BCC" else "", "G": info["G"]})
        print(r.alloy, [(q["phase"], q["mole_percent"]) for q in rows if q["alloy"] == r.alloy], info, flush=True)
        pd.DataFrame(rows).to_csv(sys.argv[2], index=False)
        continue
    dep = max(x, key=x.get)
    eq = equilibrium(db, comps, ph, {**{v.X(e.upper()): q for e, q in x.items() if e != dep}, v.T: 1673.15, v.P: 101325, v.N: 1}, calc_opts={"pdens": 300})
    P, N, X, Y = (a.values.squeeze() for a in (eq.Phase, eq.NP, eq.X, eq.Y))
    names = [str(q) for q in eq.component.values]
    for k, p in enumerate(P):
        if p and N[k] > 1e-4:
            o = ""
            if p == "B2_BCC":
                c = len([q for q in db.phases[p].constituents[0] if q.name in comps])
                o = round(float(max(abs(Y[k][:c] - Y[k][c:2 * c]))), 3)
            rows.append({"alloy": r.alloy, "phase": str(p), "mole_percent": round(100 * float(N[k]), 2), **{e: round(100 * float(X[k][names.index(e.upper())]), 2) if e.upper() in names else None for e in E}, "order": o})
    print(r.alloy, [(q["phase"], q["mole_percent"]) for q in rows if q["alloy"] == r.alloy], flush=True)
    pd.DataFrame(rows).to_csv(sys.argv[2], index=False)
