"""
Measured phases and compositions of an Al ternary against a database.   python check.py FILE.csv DB.tdb [PART N]
FILE.csv: id, T_K, alloy composition, phase, phase composition (p_El); one line per measured phase. Line: set of phases right (1/0) | measured | calculated; phases below 2 % are left out.
"""
import csv
import os
import sys

from pycalphad import Database

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "test"))
from robust import robust_eq  # noqa: E402

NAME = {"B2_BCC": "BCC", "BCC_A2": "BCC", "SIGMA_D8B": "SIGMA", "ALM3_A15": "A15", "AL3M_D022": "AL3M", "AL38TA48": "PHI", "AL8V5_D82": "AL8V5", "C14_LAVES": "C14", "C15_LAVES": "C15", "HCP_A3": "HCP", "AL8CR5_D82": "AL8CR5_B", "AL8CR5_D810": "AL8CR5_A", "TAU_ALTAV": "TAU"}

if __name__ == "__main__":
    al = {}
    for r in csv.DictReader(open(sys.argv[1])):
        E = [k[2:] for k in r if k.startswith("p_")]
        al.setdefault((r["id"], float(r["T_K"])), ([float(r[e]) for e in E], []))[1].append((r["phase"], [float(r["p_" + e]) for e in E]))
    db = Database(sys.argv[2])
    i, n = (int(q) for q in sys.argv[3:5]) if len(sys.argv) > 3 else (0, 1)
    for (a, T), (x, meas) in list(al.items())[i::n]:
        r, _ = robust_eq(db, dict(zip(E, x)), T)
        r = [(NAME.get(p, p), f, [c[e] for e in E]) for p, f, c, o in r if f > .02]
        ok = sorted(p for p, _ in meas) == sorted(p for p, _, _ in r)
        used, dif = set(), []
        for p, c in meas:                                    # largest difference of each measured phase that is also calculated
            q = min(((max(abs(u - w) for u, w in zip(c, d)), k) for k, (s, f, d) in enumerate(r) if s == p and k not in used), default=None)
            if q:
                used.add(q[1]); dif.append(f"{p} {q[0]:.1f}")
        z = lambda c: "/".join(f"{q:.0f}" for q in c)
        print(f"{int(ok)} {T:.0f} {a:>4s} {z(x)} | " + " + ".join(f"{p} {z(c)}" for p, c in meas) + " | " + " + ".join(f"{p} {100 * f:.0f}% {z(c)}" for p, f, c in r) + " | " + ", ".join(dif), flush=True)
