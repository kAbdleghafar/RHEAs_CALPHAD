"""
Mo-V in RHEA9 with one assessment: bcc gap, mixing properties, solidus and liquidus.

    python compare_assessments.py RHEA9_VARIANT.tdb LABEL > LABEL.txt
"""
import sys

import numpy as np
from pycalphad import Database, calculate, equilibrium, variables as v

EL = ["MO", "V", "VA"]
X = np.linspace(0.001, 0.999, 999)


def prop(db, T, out, x=X):
    x = np.atleast_1d(x)
    pts = np.c_[1 - x, x, np.ones(len(x))]
    return np.atleast_1d(calculate(db, EL, "BCC_A2", T=T, P=101325, N=1, output=out, points=pts)[out].values.squeeze())


def gap(db, T):
    """tie-line of the bcc miscibility gap from the lower convex hull of G(x)"""
    g = prop(db, T, "GM_MIX")
    h = []
    for i in range(len(X)):
        while len(h) > 1 and (g[h[-1]] - g[h[-2]]) * (X[i] - X[h[-2]]) >= (g[i] - g[h[-2]]) * (X[h[-1]] - X[h[-2]]):
            h.pop()
        h.append(i)
    w = [(X[a], X[b]) for a, b in zip(h, h[1:]) if b - a > 6]
    return " + ".join(f"{100 * a:.0f}-{100 * b:.0f}" for a, b in w) or "none"


def melting(db, x):
    """solidus, liquidus by bisection on the liquid fraction"""
    def liq(T):
        e = equilibrium(db, EL, ["BCC_A2", "LIQUID"], {v.T: T, v.P: 101325, v.N: 1, v.X("V"): x})
        p, n = e.Phase.values.squeeze(), e.NP.values.squeeze()
        return float(sum(b for a, b in zip(np.atleast_1d(p), np.atleast_1d(n)) if a == "LIQUID" and b == b))
    out = []
    for test in (lambda f: f > 1e-6, lambda f: f > 1 - 1e-6):
        lo, hi = 2000.0, 3000.0
        while hi - lo > 1:
            m = (lo + hi) / 2
            lo, hi = (lo, m) if test(liq(m)) else (m, hi)
        out.append((lo + hi) / 2)
    return out


if __name__ == "__main__":
    db = Database(sys.argv[1])
    print(f"# {sys.argv[2]}")
    print("dH_mix (kJ/mol) at x(V) = 0.25, 0.5, 0.75: " + ", ".join(f"{h / 1e3:.1f}" for h in prop(db, 1000, "HM_MIX", [.25, .5, .75])))
    for T in (873, 1023, 1100, 1124, 1160, 1300):
        print(f"bcc gap at {T} K, at.% V: {gap(db, T)}")
    for x in (0.2, 0.4, 0.5, 0.6, 0.8):
        s, l = melting(db, x)
        print(f"x(V) = {x}: solidus {s:.0f} K, liquidus {l:.0f} K")
