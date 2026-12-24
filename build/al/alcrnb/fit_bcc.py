"""
RHEA10 with the published ternary parameters of Al-Cr-Nb; the bcc interaction (three orders, each a + b*T) and, if needed, L0(Al,Cr:Nb) of C14 and C15 are varied.

    python fit_bcc.py DB.tdb "NAME: PHASE;CONSTITUENTS;ORDER;VALUE | ..." ...        each argument is one variant; "before" = without the ternary
"""
import sys
from concurrent.futures import ProcessPoolExecutor

import pandas as pd
from pycalphad import Database

import check_alcrnb as c
import model

AL = [tuple(r) for r in pd.read_csv(c.os.path.join(c.HERE, "alloys.csv")).itertuples(index=False)]


def run(a):
    path, variant = a
    db = Database(path)
    name, _, spec = variant.partition(":")
    if name != "before":
        model.ternary(db)
        for s in filter(None, map(str.strip, spec.split("|"))):
            p, k, o, val = s.split(";")
            model.put(db, p, k, "L", int(o), val)
    return variant, [(al, c.solve(db, al[1], *al[2:5])) for al in AL]


if __name__ == "__main__":
    show = len(sys.argv) < 5
    with ProcessPoolExecutor(4) as ex:
        for v_, rows in ex.map(run, [(sys.argv[1], q) for q in sys.argv[2:]]):
            print("##", v_)
            c.score(rows, show)
