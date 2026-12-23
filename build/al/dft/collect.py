"""
Energies of the ordered bcc cells relative to the bcc elements, next to the published CALPHAD descriptions.

    python collect.py DIR_WITH_OUT_FILES SGTE_DATASET_DIR        -> results.csv, comparison.csv

DFT columns, kJ per mol of atoms: E_B2, E_B32 (both XAl) and E_X3Al (D0_3), relative to bcc X and bcc Al.
E_random(x) of the disordered solution follows from the cells with pair interactions in the first and second shell (8 and 6 neighbours). With w1 and w2 per unlike pair,
  E_B2 = 4 w1,   E_B32 = 2 w1 + 3 w2,   E_X3Al = 2 w1 + 1.5 w2 (not used: check of the pair model),   E_random(1/2) = 2 w1 + 1.5 w2 = E_B2/4 + E_B32/2.
Unrelaxed ideal lattices; no vibrations. CALPHAD columns: enthalpy of mixing of BCC_A2 at x = 1/2 at 298.15 K, and the enthalpy of ordered B2 where it is modelled.
bcc Ti, Zr and Hf are mechanically unstable at 0 K, so for them the bcc reference in DFT and in CALPHAD can differ by several kJ/mol.
"""
import glob
import lzma
import os
import re
import sys
import warnings

import numpy as np
import pandas as pd

warnings.filterwarnings("ignore")
HERE = os.path.dirname(os.path.abspath(__file__))
RY = 1312.7497
OLD = os.path.join(HERE, "..", "..", "laves_v", "dft", "outputs")


def energy(path):
    t = lzma.open(path, "rt").read() if path.endswith(".xz") else open(path).read()
    if "JOB DONE" not in t:
        return None
    n = int(re.search(r"number of atoms/cell\s+=\s+(\d+)", t)[1])
    v = float(re.findall(r"unit-cell volume\s+=\s+(\d+\.\d+)", t)[-1]) * 0.529177 ** 3
    return float(re.findall(r"^!\s+total energy\s+=\s+(-?\d+\.\d+) Ry", t, re.M)[-1]) / n * RY, v / n


def find(d, name):
    for p in (os.path.join(d, name + ".out"), os.path.join(d, name + ".out.xz"), os.path.join(OLD, name + ".out.xz")):
        if os.path.exists(p):
            return energy(p)


def calphad(path, x):
    from pycalphad import Database, calculate, variables as v
    db = Database(path)
    X = x.upper()

    def h(phase, ys):
        """enthalpy, J per mol of atoms, for site fractions given as one dictionary per metal sublattice"""
        subs = [sorted(str(c.name) for c in q) for q in db.phases[phase].constituents]
        pts = [[y.get(c, 0.0) for y, q in zip(list(row) + [dict(VA=1.0)], subs) for c in q] for row in ys]
        return calculate(db, ["AL", X, "VA"], phase, T=298.15, P=101325, N=1, points=np.array(pts), output="HM").HM.values.reshape(-1)
    A, B, M = dict(AL=1.0), {X: 1.0}, {"AL": 0.5, X: 0.5}
    a = h("BCC_A2", [[A], [B], [M]])
    b2 = h("B2_BCC", [[A, B], [A, A], [B, B]]) if "B2_BCC" in db.phases else None
    return (a[2] - (a[0] + a[1]) / 2) / 1000, None if b2 is None else (b2[0] - (b2[1] + b2[2]) / 2) / 1000


def main(d, sgte):
    al = find(d, "Al_bcc")
    rows, cmp = [], []
    for x in "Cr Hf Mo Nb Ta Ti V W Zr".split():
        r = find(d, x + "_bcc")
        q = dict(X=x)
        for k, f in ((f"{x}Al_B2", .5), (f"{x}Al_B32", .5), (f"{x}3Al", .25)):
            c = find(d, k)
            n = k.split("_")[-1] if "_" in k else "X3Al"
            if c:
                q["E_" + n] = c[0] - f * al[0] - (1 - f) * r[0]
                q["V_" + n] = c[1]
        if "E_B32" in q:
            q["E_random"] = q["E_B2"] / 4 + q["E_B32"] / 2
            if "E_X3Al" in q:
                q["X3Al_pair_model_error"] = q["E_X3Al"] - q["E_random"]
        rows.append(q)
        for p in sorted(glob.glob(os.path.join(sgte, f"Al{x}-*.tdb"))):
            if os.path.basename(p)[:-4] in ("AlCr-87Sau", "AlTi-92Kat", "AlCr-17Cui-incomplete"):
                continue
            a2, b2 = calphad(p, x)
            cmp.append(dict(X=x, dataset=os.path.basename(p)[:-4], H_A2_calphad=a2, H_B2_calphad=b2, E_random_DFT=q.get("E_random"), E_B2_DFT=q.get("E_B2")))
    pd.DataFrame(rows).round(2).to_csv(os.path.join(HERE, "results.csv"), index=False)
    pd.DataFrame(cmp).round(1).to_csv(os.path.join(HERE, "comparison.csv"), index=False)
    print(pd.DataFrame(rows).round(1).to_string(index=False), "\n")
    print(pd.DataFrame(cmp).round(1).to_string(index=False))


if __name__ == "__main__":
    main(*sys.argv[1:])
