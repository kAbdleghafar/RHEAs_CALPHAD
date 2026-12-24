"""
Version 8: fit of ternary B2 terms to the measured ordering temperatures (rules in README.md).
    python fit_v8.py BASE.tdb
G_ord is linear in its parameters, so the second derivative of G against order, H(T), is linear too: H = H0(T; base) + sum p_i B_i(composition). T_calc = highest T at which the lowest eigenvalue of H on sum(delta) = 0 is negative.
B_i for one term, y' = x + d, y'' = x - d (second order in d):  see quad(). H0 numerically from ../test2/ordering.py on a grid of temperatures (linear interpolation).
"""
import itertools, os, sys
import numpy as np, pandas as pd
from scipy.optimize import least_squares
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "test2"))
from pycalphad import Database, calculate
TG = np.arange(500., 2401., 50.)


def basis(n):
    return np.linalg.qr(np.column_stack([np.ones(n), np.eye(n)[:, :n - 1]]))[0][:, 1:]


def hess(f, x, h=1e-3):
    """second derivative matrix of f(y', y'') along d in the space sum(d) = 0"""
    Q = basis(len(x)); m = Q.shape[1]; f0 = f(x, x)
    g = lambda d: f(x + d, x - d) - f0
    H = np.zeros((m, m))
    for i in range(m): H[i, i] = 2 * g(h * Q[:, i]) / h**2
    for i, j in itertools.combinations(range(m), 2): H[i, j] = H[j, i] = (2 * g(h * (Q[:, i] + Q[:, j])) / h**2 - H[i, i] - H[j, j]) / 2
    return H


def term(name, els):
    """'AL,TI:NB,1' -> function of (y', y'') of the symmetric Redlich-Kister term (order after the comma of the second part)"""
    left, right = name.split(":")
    right, order = (right.split(",") + ["0"])[:2]
    a = [els.index(e) for e in left.split(",")]; b = els.index(right); v = int(order)
    def one(p, q):
        if len(a) == 1: return p[a[0]] * q[b]
        if len(a) == 2: return p[a[0]] * p[a[1]] * q[b] * (p[a[0]] - p[a[1]])**v
        s = 1 - sum(p[i] for i in a)
        return p[a[0]] * p[a[1]] * p[a[2]] * q[b] * (p[a[v]] + s / 3)
    return lambda p, q: one(p, q) + one(q, p)


def names(n):
    return {e for e in n.replace(":", ",").split(",") if e.isalpha()}


class Data:
    def __init__(self, db, d):
        self.rows, self.cache = [], {}
        for r in d.itertuples():
            x = {k: v for k, v in {"Al": r.Al, r.Xel: r.X, "Ti": r.Ti}.items() if v > 0}
            els = sorted(e.upper() for e in x); s = sum(x.values()); c = np.array([{k.upper(): v for k, v in x.items()}[e] / s for e in els])
            Q = basis(len(els)); m = Q.shape[1]; h = 2e-3
            D = [np.zeros(len(els))] + [h * Q[:, i] for i in range(m)] + [h * (Q[:, i] + Q[:, j]) for i, j in itertools.combinations(range(m), 2)]
            P = np.array([np.r_[c + d_, c - d_, 1.] for d_ in D])
            g = np.array([calculate(db, els + ["VA"], "B2_BCC", T=t, P=101325, N=1, points=P, output="GM").GM.values.ravel() for t in TG]); g = g - g[:, :1]
            H = np.zeros((len(TG), m, m))
            for i in range(m): H[:, i, i] = 2 * g[:, 1 + i] / h**2
            for k, (i, j) in enumerate(itertools.combinations(range(m), 2)): H[:, i, j] = H[:, j, i] = (2 * g[:, 1 + m + k] / h**2 - H[:, i, i] - H[:, j, j]) / 2
            self.rows.append((r.Index, els, c, H))

    def B(self, n, els, c):
        k = (n, tuple(els), tuple(c))
        if k not in self.cache: self.cache[k] = hess(term(n, els), c)
        return self.cache[k]

    def tcalc(self, p):
        out = []
        for r, els, c, H in self.rows:
            A = H.copy()
            for n, val in p.items():
                if names(n) <= set(els): A = A + val * self.B(n, els, c)
            w = np.linalg.eigvalsh(A)[:, 0]
            k = np.where((w[:-1] < 0) & (w[1:] >= 0))[0]
            out.append(np.nan if w[0] >= 0 and not len(k) else TG[-1] if not len(k) else TG[k[-1]] - w[k[-1]] * 50 / (w[k[-1] + 1] - w[k[-1]]))
        return np.array(out)


def load():
    d = pd.read_csv(os.path.join(HERE, "ordering_ternary.csv"))
    d = d[d.kind.isin(["exact", "range"])].reset_index(drop=True)
    d["group"] = d.system + np.where((d.Xel == "Nb") & (d.X > 40), " Nb-rich", np.where(d.Al < 21, " 17-20", np.where(d.Al < 26, " 22-26", " 30-40")))
    return d


def err(d, t):
    return np.where(t < d.T_low, t - d.T_low, np.where(t > d.T_high, t - d.T_high, 0))
