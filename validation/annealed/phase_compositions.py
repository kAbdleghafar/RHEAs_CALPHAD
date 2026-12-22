"""Measured phase compositions of the annealed alloys against RHEA9 (at.%).

    OPENBLAS_NUM_THREADS=1 python phase_compositions.py > phase_compositions.txt

Sources: Whitfield et al. 2020 (Ti-Ta-Zr) and 2021 (Nb-Ti-Zr), 1000 h; Feng et al. 2021 (CrMoNbV), 7 days. See annealed_benchmark.csv.
"""
import os
import sys

from pycalphad import Database

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "build", "vzr_ternary"))
from score_tielines import phases  # noqa: E402

DATA = [
    ("Ti45.2Ta24.5Zr30.3", 1173, ["TA", "TI", "ZR"], (24.5, 45.2, 30.3), [("Zr-rich bcc", (21, 46, 33)), ("Ta-rich bcc", (52, 37, 11))]),
    ("Ti5.0Nb40.2Zr54.5", 973, ["NB", "TI", "ZR"], (40.2, 5.0, 54.5), [("Zr-rich bcc", (28.6, 4.3, 67.1)), ("Nb-rich bcc", (82.7, 4.8, 12.5))]),
    ("Ti5.0Nb55.6Zr39.2", 973, ["NB", "TI", "ZR"], (55.6, 5.0, 39.2), [("Zr-rich bcc", (26.9, 4.1, 69.0)), ("Nb-rich bcc", (83.0, 4.5, 12.5))]),
    ("CrMoNbV", 1373, ["CR", "MO", "NB", "V"], (1, 1, 1, 1), [("bcc", (22.5, 25.1, 23.7, 28.7)), ("C15", (43.8, 5.6, 33.2, 17.4))]),
    ("CrMoNbV", 1473, ["CR", "MO", "NB", "V"], (1, 1, 1, 1), [("bcc", (24.4, 23.9, 25.0, 26.7)), ("C15", (45.5, 6.8, 31.0, 16.7))]),
]

if __name__ == "__main__":
    db = Database(os.path.join(HERE, "..", "..", "database", "RHEA9-SGTE.tdb"))
    for name, T, els, x, obs in DATA:
        print(f"\n{name}, {T} K   ({', '.join(e.title() for e in els)})")
        for lab, c in obs:
            print(f"  measured  {lab:12s} {'  '.join(f'{v:5.1f}' for v in c)}")
        for p in phases(db, els, x, T)[0]:
            print(f"  RHEA9     {p[0]:12s} {'  '.join(f'{v:5.1f}' for v in p[1])}   fraction {p[2]:.2f}")
