"""
Version 9, rule 2 (README.md): ternary term of disordered bcc that takes over the ordering energy lost with the new B2 terms.     python compensate_v9.py OUT.csv
D(x, T) = min over order of [G_ord(y) - G_ord(x)], version 8 terms minus new terms (disordered part cancels), J/mol. Fit: x_Al x_X x_Ti sum v_i (a_i + b_i T).
"""
import csv, itertools, os, sys
import numpy as np, pandas as pd
from scipy.optimize import minimize
from fit_v8 import term, names
HERE = os.path.dirname(os.path.abspath(__file__)); R = 8.314462618
NEW = {"Nb": {"AL,TI:NB": -26800., "NB,TI:AL": 6900.}, "Cr": {"AL,TI:CR": -34800.}}


def energy(els, T, extra):
    P = {}
    for r in csv.DictReader(open(os.path.join(HERE, "..", "b2_parameters.csv"))):
        n = r["elements"] + ("" if r["order"] == "0" else "," + r["order"])
        if r["status"] == "adopted" and names(n) <= set(els): P[n] = eval(r["value"], {"T": T})
    for n, q in extra.items(): P[n] = P.get(n, 0.) + q
    F = [(term(n, els), q) for n, q in P.items()]
    return lambda p, q: sum(c * f(p, q) for f, c in F) + .5 * R * T * sum((a * np.log(np.maximum(a, 1e-12))).sum(0) for a in (p, q))


def order_energy(els, x, T, extra):
    """min over d of G(x + d, x - d) - G(x, x)"""
    f = energy(els, T, extra); x = np.array(x)
    g = np.linspace(-1, 1, 41); A, B = np.meshgrid(g * x[0], g * x[1]); d = np.array([A.ravel(), B.ravel(), -(A + B).ravel()])
    ok = (abs(d[2]) <= x[2]); d = d[:, ok]; X = x[:, None] + 0 * d
    e = f(X + d, X - d) - f(X, X); best = 0.
    h = lambda s: (lambda dd: 1e6 * (1 + (abs(dd) - x).max()) if (abs(dd) > x).any() else float(f(x + dd, x - dd) - f(x, x)))(np.array([s[0], s[1], -s[0] - s[1]]))
    for k in np.argsort(e)[:2]: best = min(best, minimize(h, d[:2, k], method="Nelder-Mead", options=dict(xatol=1e-5, fatol=1e-3)).fun)
    return best


def table(X):
    els = sorted(["AL", X.upper(), "TI"]); rows = []
    for al, r, T in itertools.product(range(10, 46, 5), (.05, .15, .3, .45, .6, .75, .9), range(1173, 1974, 100)):
        m = 100 - al; x = {"AL": al / 100, X.upper(): m * r / 100, "TI": m * (1 - r) / 100}
        if min(x.values()) < .03: continue
        c = [x[e] for e in els]; a, b = order_energy(els, c, T, {}), order_energy(els, c, T, NEW[X])
        rows.append(dict(X=X, Al=al, ratio=r, T=T, E_v8=a, E_new=b, D=a - b, **{"x_" + e: x[e] for e in els}))
    return els, pd.DataFrame(rows)


if __name__ == "__main__":
    out = []
    for X in ("Nb", "Cr"):
        els, t = table(X); c = t[["x_" + e for e in els]].values; p = c.prod(1)
        M = np.column_stack([p * c[:, i] * f for i in range(3) for f in (1, t["T"].values)])
        s, *_ = np.linalg.lstsq(M, t.D.values, rcond=None); t["fit"] = M @ s; out.append(t)
        print(X, "orders", els, "a, b:", [(round(s[2 * i]), round(s[2 * i + 1], 2)) for i in range(3)])
        print("   D:", round(t.D.min()), "to", round(t.D.max()), "J/mol; rms D", round((t.D**2).mean()**.5), " rms left", round(((t.D - t.fit)**2).mean()**.5), " largest left", round((t.D - t.fit).abs().max()))
        print(t.assign(rest=t.D - t.fit).groupby("T")[["D", "rest"]].agg(["min", "max"]).round(0).to_string())
    pd.concat(out).round(4).to_csv(sys.argv[1], index=False)
