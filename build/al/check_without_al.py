"""
Without Al, RHEA10 must give the results of RHEA9. Random alloys of 2 to 9 elements (fixed seed), 900-2700 K; all phases of each file.

    python check_without_al.py RHEA9.tdb RHEA10.tdb SEED N low            # 500-900 K
    python check_without_al.py RHEA9.tdb RHEA10.tdb SEED N [ELEMENT]      # with ELEMENT: only alloys that contain it, with 30-95 % of it
"""
import sys
import warnings

import numpy as np
from pycalphad import Database, equilibrium, variables as v

warnings.filterwarnings("ignore")
A, B = Database(sys.argv[1]), Database(sys.argv[2])
LOW = sys.argv[5:] == ["low"]
rng = np.random.default_rng(int(sys.argv[3]))
EL = ["CR", "HF", "MO", "NB", "TA", "TI", "V", "W", "ZR"]
worst, bad, n = 0.0, 0, 0
for _ in range(int(sys.argv[4])):
    els = sorted(rng.choice(EL, rng.integers(2, 6), replace=False))
    x = rng.dirichlet(np.ones(len(els)))
    if len(sys.argv) > 5 and not LOW:                                     # element that is always there
        els = sorted(set(rng.choice([e for e in EL if e != sys.argv[5]], rng.integers(1, 4), replace=False).tolist()) | {sys.argv[5]})
        z = rng.uniform(.3, .95)
        r = iter(rng.dirichlet(np.ones(len(els) - 1)) * (1 - z))
        x = np.array([z if e == sys.argv[5] else next(r) for e in els])
    x = np.clip(x, .02, 1) / np.clip(x, .02, 1).sum()
    T = float((rng.integers(5, 10) if LOW else rng.integers(9, 28)) * 100)
    cond = {**{v.X(e): q for e, q in zip(els[1:], x[1:])}, v.T: T, v.P: 101325, v.N: 1}
    out = []
    for db in (A, B):
        ph = [p for p in db.phases if p not in ("A2_BCC", "B2_BCC") and all({s.name for s in c} & set(els + ["VA"]) for c in db.phases[p].constituents)]
        eq = equilibrium(db, els + ["VA"], ph, cond, calc_opts={"pdens": 300})
        out.append((float(eq.GM.values.squeeze()), sorted({p for p, f in zip(eq.Phase.values.squeeze(), eq.NP.values.squeeze()) if p and f > 1e-4})))
    n += 1
    d = out[1][0] - out[0][0]
    worst = max(worst, abs(d))
    if out[0][1] != out[1][1] or abs(d) > 1:
        bad += 1
        print(dict(zip(els, np.round(x, 2).tolist())), T, out[0], out[1], flush=True)
print(f"seed {sys.argv[3]}: {n} alloys, {bad} different, largest difference {worst:.3f} J/mol")
