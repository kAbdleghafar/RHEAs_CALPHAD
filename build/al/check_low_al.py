"""
Alloys with little Al, calculated with RHEA10: which compounds of Al hold less than 5 % Al ("Known error" in README.md)?

    python check_low_al.py nbti    PART PARTS     Nb-Ti with 0.5 to 5 % Al, and with a third metal (116 states)
    python check_low_al.py pairs   PART PARTS     every pair of metals with 1 % Al (216 states)
    python check_low_al.py random  PART PARTS N   the first N random alloys of three to five metals with 0.5 to 5 % Al

About 2 to 10 s per state; PART (0, 1, ...) of PARTS runs every PARTS-th state, so that several processes can share the work.
"""
import itertools
import os
import sys

import numpy as np
from pycalphad import Database

H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "test"), os.path.join(H, "..", "..")]
from calphad_screen import AL_MIN, NO_AL_NEEDED  # noqa: E402
from robust import robust_eq  # noqa: E402

E = ["Cr", "Hf", "Mo", "Nb", "Ta", "Ti", "V", "W", "Zr"]


def states(what, n):
    if what == "nbti":
        for al in (.5, 1, 2, 3, 5):
            for z in (.25, .4, .5):
                for T in (700, 750, 800, 850):
                    yield {"Nb": (100 - al) * z, "Ti": (100 - al) * (1 - z), "Al": al}, T
        for e in ("Zr", "Hf", "Ta", "V", "Mo", "Cr", "W"):
            for m in (5., 15.):
                for al in (1., 2.):
                    for T in (700, 800):
                        yield {"Nb": (100 - al - m) / 2, "Ti": (100 - al - m) / 2, "Al": al, e: m}, T
    elif what == "pairs":
        for a, b in itertools.combinations(E, 2):
            for z in (.25, .5, .75):
                for T in (750, 1000):
                    yield {a: 99 * z, b: 99 * (1 - z), "Al": 1.}, T
    else:
        rng = np.random.default_rng(7)
        for _ in range(n):
            e = rng.choice(E, rng.integers(3, 6), replace=False)
            al = float(rng.choice([.5, 1, 2, 3, 5]))
            w = rng.dirichlet(np.full(len(e), 2.)) * (100 - al)
            yield {**dict(zip(map(str, e), map(float, w))), "Al": al}, int(rng.choice([700, 800, 900, 1000, 1100, 1200, 1300]))


what, part, parts = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
jobs = list(states(what, int(sys.argv[4]) if len(sys.argv) > 4 else 0))[part::parts]
db, bad = Database(os.path.join(H, "..", "..", "database", "RHEA10-SGTE.tdb")), 0
for x, T in sorted(jobs, key=lambda j: sorted(j[0])):          # alloys of one system together: its models are built once
    false = [p for p in robust_eq(db, x, T)[0] if p[0] not in NO_AL_NEEDED and p[2].get("Al", 0) < 100 * AL_MIN]
    bad += bool(false)
    for p in false:
        print({e: round(q, 1) for e, q in x.items()}, f"{T} K: {100 * p[1]:.0f} % {p[0]} with {p[2].get('Al', 0):.1f} % Al", flush=True)
print(f"{what}, part {part} of {parts}: {len(jobs)} states, {bad} with a false phase")
