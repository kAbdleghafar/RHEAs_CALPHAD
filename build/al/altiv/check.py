"""States inside and outside the measured one-phase fields of Al-Ti-V (boundaries.csv).   python check.py DB.tdb [PART N]     Line: right (1/0) | in/out, T, id, phase, composition | calculated"""
import csv
import os
import sys

from pycalphad import Database

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "test"))
from robust import robust_eq  # noqa: E402

NAME = {"B2_BCC": "BCC", "HCP_A3": "HCP", "ALTI_L10": "ALTI", "ALTI3_D019": "ALTI3", "AL8V5_D82": "AL8V5", "AL3M_D022": "AL3M"}

if __name__ == "__main__":
    db = Database(sys.argv[1])
    i, n = (int(q) for q in sys.argv[2:4]) if len(sys.argv) > 2 else (0, 1)
    jobs = [(s, r) for r in csv.DictReader(open(os.path.join(HERE, "boundaries.csv"))) for s in ("in", "out")]
    for s, r in jobs[i::n]:
        x = {e.upper(): max(float(r[f"{s}_{e}"]), .01) for e in ("Al", "Ti", "V")}
        q, _ = robust_eq(db, x, float(r["T_K"]))
        ph = sorted((NAME.get(p, p), round(100 * f), "/".join(f"{c[e]:.0f}" for e in x)) for p, f, c, o in q if f > .02)
        names = {p for p, *_ in ph}
        ok = names == {r["phase"]} if s == "in" else len(ph) > 1 and r["phase"] in names
        print(int(ok), f"{s:3s} {r['T_K']} {r['id']:>3s} {r['phase']:5s} {'/'.join(f'{v:.0f}' for v in x.values())} |", " + ".join(f"{p} {f}% {c}" for p, f, c in ph), flush=True)
