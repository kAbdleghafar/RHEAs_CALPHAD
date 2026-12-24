"""
After the scores: temperature up to which bcc is ordered (B2), one phase alone, at a given composition.   python b2_matrix.py DB.tdb RESULT.csv [PART N]
Compositions: overall alloy and calculated bcc matrix at each temperature (RESULT.csv of run3.py), and the measured B2 phase (phases.csv).
"""
import os, sys, warnings
import numpy as np, pandas as pd
from pycalphad import Database, equilibrium, variables as v
warnings.filterwarnings("ignore")
HERE = os.path.dirname(os.path.abspath(__file__)); E = ["Al", "Mo", "Nb", "Ta", "Ti", "Zr"]
db = Database(sys.argv[1]); i, n = (int(q) for q in sys.argv[3:5]) if len(sys.argv) > 3 else (0, 1)


def order(x, T):
    x = {k.upper(): q for k, q in x.items() if q > 0}; s = sum(x.values()); c = sorted(x)
    e = equilibrium(db, c + ["VA"], ["B2_BCC"], {**{v.X(k): x[k] / s for k in c[1:]}, v.T: T, v.P: 101325, v.N: 1}, calc_opts={"pdens": 300})
    y, m, out = e.Y.values.squeeze(), np.nan_to_num(e.NP.values.squeeze()), 0
    for a, b in zip(np.atleast_2d(y), np.atleast_1d(m)):
        if b > 1e-3:
            out = max(out, np.abs(a[:len(c)] - a[len(c):2 * len(c)]).max())
    return out


def tmax(x):
    lo, hi = 600., 2200.
    if order(x, lo) < .05: return "<600"
    while hi - lo > 15:
        m = (lo + hi) / 2
        lo, hi = (m, hi) if order(x, m) > .05 else (lo, m)
    return round(lo)


a = pd.read_csv(os.path.join(HERE, "alloys.csv")); r = pd.read_csv(sys.argv[2]); ph = pd.read_csv(os.path.join(HERE, "phases.csv")); job = []
for _, q in a[a.alloy.str.startswith("Al") & ~a.alloy.str.startswith("Al10")].iterrows():
    k = r[(r.alloy == q.alloy) & (r.T_K == q.T_K) & (r.phase == "B2_BCC")].sort_values("mole_percent").iloc[-1]
    job += [(q.alloy, q.T_K, "alloy", {e: q[e] for e in E}), (q.alloy, q.T_K, "calculated matrix", {e: np.nan_to_num(k[e]) for e in E})]
    m = ph[(ph.alloy == q.alloy) & (ph.T_K == q.T_K) & (ph.phase == "B2")]
    if len(m): job.append((q.alloy, q.T_K, "measured B2", {e: np.nan_to_num(float(m.iloc[0][e])) for e in E}))
for q in job[i::n]:
    print(q[0], q[1], q[2], "ordered up to", tmax(q[3]), "K", flush=True)
