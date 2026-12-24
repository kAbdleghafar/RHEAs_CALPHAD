"""
Version 10, rules 2 and 3 (README.md): as compensate_v9.py, up to 2600 K and with a third temperature term.
    python compensate_v10.py table Nb|Cr OUT.csv      D(x, T)
    python compensate_v10.py fit NB.csv CR.csv        the three forms; the best one is printed in full
"""
import itertools, sys
import numpy as np, pandas as pd
from compensate_v9 import order_energy, NEW
F = {"T^2": lambda T: T**2, "T ln T": lambda T: T * np.log(T), "1/T": lambda T: 1 / T}


def table(X):
    els = sorted(["AL", X.upper(), "TI"]); rows = []
    for al, r, T in itertools.product(range(10, 46, 5), (.05, .15, .3, .45, .6, .75, .9), list(range(1173, 2574, 100)) + [2600]):
        m = 100 - al; x = {"AL": al / 100, X.upper(): m * r / 100, "TI": m * (1 - r) / 100}
        if min(x.values()) < .03: continue
        c = [x[e] for e in els]; a, b = order_energy(els, c, T, {}), order_energy(els, c, T, NEW[X])
        rows.append(dict(X=X, Al=al, ratio=r, T=T, E_v8=a, E_new=b, D=a - b, x0=c[0], x1=c[1], x2=c[2]))
    return pd.DataFrame(rows)


def fit(t, f):
    c = t[["x0", "x1", "x2"]].values; T = t["T"].values.astype(float); p = c.prod(1)
    M = np.column_stack([p * c[:, i] * g for i in range(3) for g in (np.ones(len(T)), T, f(T))]); n = np.linalg.norm(M, axis=0)
    s = np.linalg.lstsq(M / n, t.D.values, rcond=None)[0] / n
    return s, M @ s


if __name__ == "__main__":
    if sys.argv[1] == "table":
        table(sys.argv[2]).round(6).to_csv(sys.argv[3], index=False)
    else:
        t = {x: pd.read_csv(p) for x, p in zip(("Nb", "Cr"), sys.argv[2:4])}; score = {}
        for n, f in F.items():
            ms = {x: ((q.D - fit(q, f)[1])**2).mean() for x, q in t.items()}; score[n] = sum(ms.values()); print(f"{n:7s} rms left", {x: round(m**.5, 1) for x, m in ms.items()})
        n = min(score, key=score.get); print("chosen:", n)
        for x, q in t.items():
            s, w = fit(q, F[n]); print(x, "a, b, c for orders of", sorted(["AL", x.upper(), "TI"])); [print("   ", *(f"{v:.8g}" for v in s[3 * i:3 * i + 3])) for i in range(3)]
            print(q.assign(rest=q.D - w).groupby("T")[["D", "rest"]].agg(["min", "max"]).round(0).astype(int).T.to_string())
