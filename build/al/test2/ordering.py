"""
Ordering temperature of the bcc phase at a fixed composition: the temperature at which the disordered state becomes unstable against B2 order (E2 of README.md).

    python ordering.py DB.tdb [OUT.csv]
"""
import os
import sys
import warnings

import numpy as np
import pandas as pd
from pycalphad import Database, calculate

warnings.filterwarnings("ignore")
HERE = os.path.dirname(os.path.abspath(__file__))
E = ["Al", "Cr", "Mo", "Nb", "Ta", "Ti"]


def eigen(db, x, T, h=2e-3):
    """lowest eigenvalue (J/mol of atoms) of d2G/d(delta)2, y' = x + delta, y'' = x - delta, sum(delta) = 0; and its direction"""
    els = sorted(x)
    c = np.array([x[e] for e in els])
    n = len(els)
    Q = np.linalg.qr(np.column_stack([np.ones(n), np.eye(n)[:, :n - 1]]))[0][:, 1:]      # directions with sum = 0
    m = n - 1
    D = [np.zeros(n)]
    idx = {}
    for i in range(m):
        for j in range(i, m):
            idx[i, j] = len(D)
            D.append(h * (Q[:, i] + (Q[:, j] if j != i else 0)))
    D = np.array(D)
    pts = np.column_stack([c + D, c - D, np.ones(len(D))])
    g = calculate(db, [e.upper() for e in els] + ["VA"], "B2_BCC", T=float(T), P=101325, N=1, points=pts, output="GM").GM.values.ravel()
    g = g - g[0]                       # G is even in delta, so G = 1/2 d H d
    H = np.zeros((m, m))
    for i in range(m):
        H[i, i] = 2 * g[idx[i, i]] / h**2
    for i in range(m):
        for j in range(i + 1, m):
            H[i, j] = H[j, i] = (2 * g[idx[i, j]] / h**2 - H[i, i] - H[j, j]) / 2
    w, V = np.linalg.eigh(H)
    return w[0], dict(zip(els, np.round(Q @ V[:, 0], 2)))


def tord(db, x, lo=300., hi=2500.):
    """highest temperature (K) at which the disordered state is unstable; None below 300 K"""
    T = np.arange(hi, lo - 1, -100.)
    for a, b in zip(T[:-1], T[1:]):
        if eigen(db, x, b)[0] < 0:
            while a - b > 2:
                k = (a + b) / 2
                a, b = (a, k) if eigen(db, x, k)[0] < 0 else (k, b)
            return b
    return None


if __name__ == "__main__":
    db = Database(sys.argv[1])
    d = pd.read_csv(os.path.join(HERE, "ordering_measured.csv"))
    out = []
    for _, r in d.iterrows():
        s = sum(r[e] for e in E)
        x = {e: r[e] / s for e in E if r[e] > 0}
        t = tord(db, x)
        out.append(dict(alloy=r.alloy, measured_K=r.Tord_K, calculated_K=t, other_database_K=r.other_database_K, certain=r.certain, order=str(eigen(db, x, t or 300)[1]).replace("np.float64", "")))
    o = pd.DataFrame(out)
    o["difference"] = o.calculated_K - o.measured_K
    print(o.to_string(index=False))
    k = o[(o.certain == 1) & o.measured_K.notna()]
    print(f"\ncertain, with a transition: {len(k)}; mean difference {k.difference.mean():.0f} K; mean absolute {k.difference.abs().mean():.0f} K; within 100 K: {(k.difference.abs() <= 100).sum()}; "
          f"rank correlation {k.measured_K.corr(k.calculated_K, method='spearman'):.2f}")
    q = o[(o.certain == 1) & o.measured_K.isna()]
    print("no transition measured, right:", int((q.calculated_K.fillna(0) < 873).sum()), "of", len(q))
    if len(sys.argv) > 2:
        o.to_csv(sys.argv[2], index=False)
