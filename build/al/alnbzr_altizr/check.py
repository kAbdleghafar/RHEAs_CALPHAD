"""
Measured phases and compositions against a database.   python check.py nb|ti DB.tdb [PART N]
nb: ye26_tielines.csv (Al-Nb-Zr, 1073 and 1273 K, Ye et al. 2026, Tables 2 and 3; tau2 = D8_8, see index_tau2.py)   ti: kahrobaee22_tielines.csv (Al-Ti-Zr, 1273-1573 K, Kahrobaee et al. 2022, Tables 2-6)
Line: set of phases right (1/0) | measured | calculated (amount, Al/X/Zr) ; phases below 2 % are left out.
"""
import csv
import os
import sys

from pycalphad import Database

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "test"))
from robust import robust_eq  # noqa: E402

X, F = {"nb": ("Nb", "ye26_tielines.csv"), "ti": ("Ti", "kahrobaee22_tielines.csv")}[sys.argv[1]]
NAME = {"B2_BCC": "BCC", "BCC_A2": "BCC", "AL3M5_D88": "D88", "TAU2": "D88", "C14_LAVES": "C14", "SIGMA_D8B": "SIGMA", "ALM3_A15": "A15", "ALTI3_D019": "TI3AL", "ALTI_L10": "TIAL", "HCP_A3": "HCP"}


def read():
    al = {}
    for r in csv.DictReader(open(os.path.join(HERE, F))):
        a = al.setdefault((r["alloy"], int(r["T_K"])), ({e: float(r[e]) for e in ("Al", X, "Zr")}, []))
        a[1].append((r["phase"], tuple(float(r[e + "_phase"]) if r[e + "_phase"] else None for e in ("Al", X, "Zr"))))
    return al


def calc(db, x, T, pdens=(100, 300, 1000)):
    r, info = robust_eq(db, x, T, bcc="B2_BCC" if "B2_BCC" in db.phases else "BCC_A2", pdens=pdens)
    return [(NAME.get(p, p), f, tuple(c[e] for e in ("Al", X, "Zr")), o) for p, f, c, o in r if f > .02], info


if __name__ == "__main__":
    db = Database(sys.argv[2])
    i, n = (int(q) for q in sys.argv[3:5]) if len(sys.argv) > 3 else (0, 1)
    for (a, T), (x, meas) in list(read().items())[i::n]:
        r, _ = calc(db, x, T)
        ok = sorted(q[0] for q in meas) == sorted(q[0] for q in r)
        m = " + ".join(f"{p} {'/'.join('-' if q is None else f'{q:.0f}' for q in c)}" for p, c in meas)
        print(f"{int(ok)} {T} {a:>3s} {'/'.join(f'{q:.0f}' for q in x.values())} | {m} | " + " + ".join(f"{p}{'*' if o > .05 else ''} {100 * f:.0f}% {'/'.join(f'{q:.0f}' for q in c)}" for p, f, c, o in r), flush=True)
