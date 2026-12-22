"""python combine.py -> combine.txt : how far the data that exist can lower the HfNbTaTiZr solvus, and what the unmeasured Hf ternaries would need"""
import itertools
import os
from multiprocessing import Pool
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")   # small matrices: BLAS threads only slow it down
import numpy as np
from bcc import HERE, Bcc
E = ["HF", "NB", "TA", "TI", "ZR"]


def k(*e):
    return tuple(e), 0


def S(d, x=(1,) * 5, els=E):
    return Bcc(els, {a: (1000 * v, 0) for a, v in d.items()}).solvus(list(x))


out = None


def p(*a):
    print(*a, flush=True); print(*a, file=out, flush=True)


if __name__ == "__main__":
    out = open(os.path.join(HERE, "combine.txt"), "w")
    iso, ntz, ttz = {k("HF", "TA"): -3}, {k("NB", "TI", "ZR"): -20}, {k("TA", "TI", "ZR"): -5}
    p("HfNbTaTiZr solvus, K (single bcc observed at 1173 K)")
    for n, d in (("RHEA9", {}), ("Hf-Ta isomorphous, L0 -3 kJ/mol", iso), ("Nb-Ti-Zr L0 -20", ntz), ("Ta-Ti-Zr L0 -5", ttz), ("all three", {**iso, **ntz, **ttz})):
        p(f"  {n}: {S(d):.0f}")
    hf = [("HF",) + c for c in itertools.combinations(E[1:], 2)]
    p("\nsame constant L0 (kJ/mol) in all six Hf ternaries (no phase data for any): solvus on RHEA9 | on top of 'all three'")
    for L in (0, -5, -10, -15, -20, -30):
        d = {k(*t): L for t in hf}
        p(f"  {L}: {S(d):.0f} | {S({**iso, **ntz, **ttz, **d}):.0f}")
    p("\nother alloys, RHEA9 solvus K")
    for n, els in (("NbTaTiZr", ["NB", "TA", "TI", "ZR"]), ("HfNbTaZr", ["HF", "NB", "TA", "ZR"]), ("HfTaTiZr", ["HF", "TA", "TI", "ZR"]), ("HfNbTaTi", ["HF", "NB", "TA", "TI"]), ("HfNbTiZr", ["HF", "NB", "TI", "ZR"])):
        b = Bcc(els)
        p(f"  {n}: {b.solvus([1] * 4):.0f}")
    b = Bcc(["NB", "TA", "TI", "ZR"])
    g, y = b.second([1] * 4, 1473)
    p(f"  NbTaTiZr at 1473 K: tangent-plane distance {g:.0f} J/mol, second bcc Nb Ta Ti Zr {(100 * y).round()}")
    rng = np.random.default_rng(1)
    P = [k(*c) for c in itertools.combinations(E, 2)]
    with Pool(4) as pool:
        for sd in (1, 2, 3):
            s = np.array(pool.map(S, [dict(zip(P, rng.normal(0, sd, 10))) for _ in range(150)]))
            p(f"\nrandom +-{sd} kJ/mol (1 sigma) on each binary bcc L0: solvus {s.mean():.0f} +- {s.std():.0f} K; share at or below 1173 K {(s <= 1173).mean():.2f}")
