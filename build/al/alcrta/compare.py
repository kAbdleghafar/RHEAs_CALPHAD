"""
RHEA10 against the database of 24Xia (make_source.py) for Al-Cr-Ta.   python compare.py RHEA10.tdb SOURCE.tdb T_K [PART N_PARTS]      isothermal section, 45 compositions
                                                                      python compare.py RHEA10.tdb SOURCE.tdb primary [PART N_PARTS]  first solid of the 29 as-cast alloys, measured and calculated
"""
import csv
import os
import sys

import numpy as np
from pycalphad import Database

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "test"))
from robust import robust_eq  # noqa: E402

dbs = [Database(q) for q in sys.argv[1:3]]
i, n = (int(q) for q in sys.argv[4:6]) if len(sys.argv) > 4 else (0, 1)
PD = (100, 300, 1000)
one = {"AL8CR5_GAMMA": "AL8CR5_D82", "AL45V7": "AL45CR7", "BCC_A2": "bcc", "B2_BCC": "bcc"}


def eq(db, x, T):
    bcc = "B2_BCC" if "B2_BCC" in db.phases else "BCC_A2"
    r, _ = robust_eq(db, x, T, bcc=bcc, pdens=PD)
    out = {}
    for p, f, c, _o in r:
        if f > .02:
            q = out.setdefault(one.get(p, p), [0, c])
            q[0] += f
    return out


def show(r):
    return " + ".join(f"{100 * f:.0f} % {p} ({c.get('Al', 0):.0f}/{c.get('Cr', 0):.0f}/{c.get('Ta', 0):.0f})" for p, (f, c) in sorted(r.items()))


def primary(db, x):
    hi, lo = 3300., 1200.
    while hi - lo > 4:
        m = (hi + lo) / 2
        hi, lo = (m, lo) if set(eq(db, x, m)) == {"LIQUID"} else (hi, m)
    return lo, [p for p in eq(db, x, lo - 3) if p != "LIQUID"]


if sys.argv[3] == "primary":
    for r in list(csv.DictReader(open(os.path.join(HERE, "ascast_24xia.csv"))))[i::n]:
        x = {e: float(r[e]) for e in ("Al", "Cr", "Ta")}
        a, b = (primary(d, x) for d in dbs)
        print(f"{r['alloy']} {x['Al']:.0f}/{x['Cr']:.0f}/{x['Ta']:.0f} measured {r['primary']} | RHEA10 {'+'.join(a[1])} {a[0]:.0f} K | 24Xia {'+'.join(b[1])} {b[0]:.0f} K | {int(r['primary'] in a[1])} {int(r['primary'] in b[1])}", flush=True)
else:
    T = float(sys.argv[3])
    grid = [(al, ta) for al in range(5, 95, 10) for ta in range(5, 100 - al, 10)]
    for al, ta in grid[i::n]:
        x = {"Al": al, "Ta": ta, "Cr": 100 - al - ta}
        a, b = (eq(d, x, T) for d in dbs)
        f = 1 - sum(abs(a.get(p, [0])[0] - b.get(p, [0])[0]) for p in set(a) | set(b)) / 2
        print(f"{int(set(a) == set(b))} {f:.2f} {al}/{100 - al - ta}/{ta} RHEA10 {show(a)} | 24Xia {show(b)}", flush=True)
