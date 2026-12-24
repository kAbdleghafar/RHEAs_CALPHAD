"""
Diagnosis after the scores (nothing is changed with it): distance from stability, J/mol of atoms, of the phases that were measured but not calculated. Negative: not stable by this much.
    python gap4.py DB.tdb [PART N]
"""
import os, sys
import pandas as pd
from pycalphad import Database
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, "..", "test"))
import numpy as np
from pycalphad import calculate
from robust import robust_eq  # noqa: E402
E = ["Al", "Cr", "Mo", "Nb", "Ta", "Ti", "V", "Zr"]; F = {"Laves": ["C14_LAVES", "C15_LAVES", "C36_LAVES"], "AlZr": ["AL3M5_D88", "AL4ZR5", "ALZR2_B82", "AL3M2"], "sigma": ["SIGMA_D8B"]}
db = Database(sys.argv[1]); i, n = (int(q) for q in sys.argv[2:4]) if len(sys.argv) > 2 else (0, 1); a = pd.read_csv(os.path.join(H, "alloys.csv")); res = pd.read_csv(os.path.join(H, "v10_result.csv"))
W = [(r, k) for r in a.itertuples() for k in F if getattr(r, k) == 1 and not res[(res.id == r.id) & (res["T_K"] == r.T_K) & (res.mole_percent >= 1)].phase.isin(F[k]).any()]
rng = np.random.default_rng(0)
for r, k in W[i::n]:
    x = {e: float(getattr(r, e)) for e in E if getattr(r, e) > 0}; t = sum(x.values()); _, info = robust_eq(db, {e: 100 * q / t for e, q in x.items()}, float(r.T_K)); mu = info["mu"]
    mu = mu if isinstance(mu, dict) else dict(zip(sorted(e.upper() for e in x), np.ravel(mu))); mu = {str(p).upper(): float(q) for p, q in mu.items()}; best = None; comps = sorted(e.upper() for e in x) + ["VA"]
    for p in F[k]:
        if p not in db.phases: continue
        sh = [sorted(s.name for s in c if s.name in comps) for c in db.phases[p].constituents]
        if any(not s for s in sh): continue
        m = [len(s) for s in sh]; off = np.cumsum([0] + m); Y = np.hstack([rng.dirichlet(np.full(q, .4), 30000) for q in m]); w = None
        for z in [0] + list(np.geomspace(.1, 1e-4, 14)):
            if z:
                Y = np.abs(w[1] + z * rng.normal(size=(800, off[-1])) * np.sqrt(np.maximum(w[1], 1e-6))); Y[0] = w[1]
                for b, c in zip(off[:-1], off[1:]): Y[:, b:c] /= Y[:, b:c].sum(1, keepdims=True)
            q = calculate(db, comps, p, T=float(r.T_K), P=101325, N=1, points=Y, output="GM"); el = [str(s) for s in q.component.values]; X = q.X.values.reshape(-1, len(el)); d = X @ np.array([mu[e] for e in el]) - q.GM.values.ravel(); j = np.nanargmax(d)
            if w is None or d[j] > w[0]: w = (d[j], Y[j], {e.capitalize(): round(100 * float(v)) for e, v in zip(el, X[j])})
        if best is None or w[0] > best[1][0]: best = (p, w)
    print(f"{r.id:22s} {r.T_K} K {k:6s} {best[0]:10s} {best[1][0]:7.0f} J/mol  at {best[1][2]}", flush=True)
