"""
Calculated phases and compositions of the measured Al-Cr-Nb alloys.

    python check_alcrnb.py he SGTE_DIR | DB.tdb [OUT.csv]        "he": the database of the paper
"""
import os
import re
import sys
import warnings
from concurrent.futures import ProcessPoolExecutor

import numpy as np
import pandas as pd
from pycalphad import Database

import model
sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "test"))
from robust import robust_eq  # noqa: E402

warnings.filterwarnings("ignore")
HERE = os.path.dirname(os.path.abspath(__file__))
SHORT = {"BCC_A2": "BCC", "B2_BCC": "BCC", "SIGMA_D8B": "SIGMA", "C14_LAVES": "C14", "C15_LAVES": "C15", "ALM3_A15": "A15", "AL3M_D022": "AL3NB"}
G = {}


def init(args):
    G["db"] = model.he_stein(args[1]) if args[0] == "he" else Database(args[0])


def solve(db, T, al, cr, nb):
    r, _ = robust_eq(db, {"Al": al, "Cr": cr, "Nb": nb}, T, bcc="B2_BCC" if "B2_BCC" in db.phases else "BCC_A2")
    return [(SHORT.get(p, p), f, np.array([c[e] for e in ("Al", "Cr", "Nb")]).round(1)) for p, f, c, _ in r if f > 1e-3]


def job(a):
    return a, solve(G["db"], a[1], *a[2:5])


def phases_ok(meas, calc):
    m, c = set(meas.split()), {p for p, f, _ in calc}
    cl = {"LAVES" if p in ("C14", "C15") else p for p in c}
    ml = {"LAVES" if p in ("C14", "C15") else p for p in m}
    return ml == cl, ml == cl and ("LAVES" in m or m <= c)


def score(rows, show=True):
    ties = pd.read_csv(os.path.join(HERE, "tielines.csv"))
    n1 = n2 = 0
    dev = []
    for a, r in rows:
        ok, full = phases_ok(a[5], r)
        n1 += ok
        n2 += full
        d = []
        for t in ties[ties.alloy == a[0]].itertuples():
            near = [np.abs(x - [t.Al, t.Cr, t.Nb]).max() for p, f, x in r if p == t.phase or (t.phase == "LAVES" and p in ("C14", "C15"))]
            if near:
                d.append((t.phase, round(float(min(near)), 1)))
                dev.append((t.phase, min(near)))
        if show:
            print(a[0], [float(q) for q in a[2:5]], "| measured", a[5], "|", "ok   " if ok else "WRONG", " ".join(f"{p}:{f:.2f}{[float(q) for q in x]}" for p, f, x in r), "| largest difference", d)
    m = pd.DataFrame(dev, columns=["phase", "d"]).groupby("phase").d.agg(["mean", "count"]).round(1)
    print(f"phases right: {n1} of {len(rows)}; with the type of Laves phase: {n2}; mean of the largest difference, at.%: " + ", ".join(f"{p} {r['mean']} ({int(r['count'])})" for p, r in m.iterrows()), flush=True)
    return n1, n2, dev


if __name__ == "__main__":
    args = sys.argv[1:]
    al = [tuple(r) for r in pd.read_csv(os.path.join(HERE, "alloys.csv")).itertuples(index=False)]
    if args[0] == "he":
        init(args)
        from pycalphad import calculate
        db = G["db"]
        for x, h in ((.10, -11.12), (.20, -19.95), (.30, -27.04), (.40, -32.35)):
            y = np.array([[x * 1.5, 1 - 1.5 * x, 0, 0, 0, 1.]])
            f = lambda p, y, c: float(calculate(db, c, p, T=298.15, P=101325, N=1, points=y, output="HM").HM.values.squeeze())
            ref = lambda e, p: f(p, np.array([[1., 1.]]), [e, "VA"])
            hf = f("C14_LAVES", y, ["AL", "CR", "NB", "VA"]) - x * ref("AL", "FCC_A1") - (2 / 3 - x) * ref("CR", "BCC_A2") - ref("NB", "BCC_A2") / 3
            print(f"enthalpy of formation of C14 with {100 * x:.0f} at.% Al: {hf / 1000:.2f}, paper {h} kJ/mol")
    with ProcessPoolExecutor(4, initializer=init, initargs=(args,)) as ex:
        score(list(ex.map(job, al)))
