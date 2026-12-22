"""The RHEA9 bcc solution (Hf, Mo, Nb, Ta, Ti, Zr) as a small Redlich-Kister model, for fast demixing temperatures.

Reads every L(BCC_A2,...) of RHEA9_before.tdb. The reference energies cancel, so only mixing terms are needed.
solvus(x): highest T at which a second bcc can lower the Gibbs energy of a bcc of composition x (tangent-plane test).
Checked against pycalphad: HfNbTaTiZr 1288 K."""
import itertools
import os
import re
import numpy as np
from scipy.optimize import minimize
HERE = os.path.dirname(os.path.abspath(__file__))
TDB = os.path.join(HERE, "RHEA9_before.tdb")      # RHEA9 before the Hf-Nb change that came out of this study
R = 8.314462618
ELS = ["HF", "MO", "NB", "TA", "TI", "ZR"]


def read():
    P = {}
    for m in re.finditer(r"PARAMETER L\(BCC_A2,([A-Z,]+):VA;(\d)\) [\d.]+ ([^;]+);", open(TDB).read()):
        e = tuple(m.group(1).split(","))
        if set(e) <= set(ELS):
            c = compile(m.group(3), "", "eval")
            a = eval(c, {"T": 0.0})
            P[e, int(m.group(2))] = (a, eval(c, {"T": 1.0}) - a)
    return P


BASE = read()


class Bcc:
    """add: {(('HF','TA'), 0): (a, b)} is added to the RHEA9 parameters (a + b T); (('HF','NB','TA'), 0) is a constant ternary"""

    def __init__(self, els, add=None, base=BASE):
        self.els = els
        P = dict(base)
        for k, (a, b) in (add or {}).items():
            o = P.get(k, (0.0, 0.0))
            P[k] = (o[0] + a, o[1] + b)
        self.p = [([els.index(e) for e in k], n, a, b) for (k, n), (a, b) in P.items() if set(k) <= set(els)]

    def ex(self, x, T):
        """excess Gibbs energy and its gradient (x taken as independent variables)"""
        g, d = 0.0, np.zeros(len(x))
        for i, n, a, b in self.p:
            L = a + b * T
            if len(i) == 2:
                p, q = x[i[0]], x[i[1]]
                D = p - q
                g += L * p * q * D ** n
                dn = n * D ** (n - 1) if n else 0.0
                d[i[0]] += L * (q * D ** n + p * q * dn)
                d[i[1]] += L * (p * D ** n - p * q * dn)
            else:
                y = x[i]
                g += L * y.prod()
                for k in range(3):
                    d[i[k]] += L * y.prod() / y[k]
        return g, d

    def gd(self, x, T):
        x = np.maximum(x, 1e-9)
        g, d = self.ex(x, T)
        return g + R * T * (x * np.log(x)).sum(), d + R * T * (np.log(x) + 1)

    def second(self, x0, T, full=False):
        """most stable second bcc: (tangent-plane distance J/mol, composition); negative = splits"""
        x0 = np.array(x0, float) / sum(x0)
        g0, d0 = self.gd(x0, T)
        best = (0.0, x0)
        n = len(x0)
        starts = [.88 * np.eye(n)[i] + .12 * x0 for i in range(n)]
        starts += [.44 * (np.eye(n)[i] + np.eye(n)[j]) + .12 * x0 for i, j in itertools.combinations(range(n), 2)]

        def f(z):
            e = np.exp(z - z.max())
            y = e / e.sum()
            g, d = self.gd(y, T)
            t = d - d0
            return (g - g0 - d0 @ (y - x0)) / 1e3, y * (t - y @ t) / 1e3
        for s in starts:
            r = minimize(f, np.log(np.maximum(s, 1e-6)), jac=True, method="L-BFGS-B")
            e = np.exp(r.x - r.x.max())
            y = e / e.sum()
            if r.fun * 1e3 < best[0] - 1e-3 and abs(y - x0).max() > .01:
                best = (r.fun * 1e3, y)
        return best

    def solvus(self, x0, lo=500.0, hi=2300.0, tol=1.0):
        if self.second(x0, hi)[0] < 0:
            return hi
        if self.second(x0, lo)[0] >= 0:
            return lo
        while hi - lo > tol:
            q = (lo + hi) / 2
            lo, hi = (q, hi) if self.second(x0, q)[0] < 0 else (lo, q)
        return hi
