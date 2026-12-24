"""
Al-Mo-Zr alloys of almozr_tielines.csv against a database.   python check_m.py DB.tdb [PART N]
Line: right (1/0) | alloy T | measured | calculated (amount, Al/Mo/Zr) | largest composition difference per phase found.  Phases below 2 % are left out; with more than 5 % liquid measured, all the same.
Alloys whose printed composition does not fit their own phases (more than 5 at.% off: a11, b8) are calculated at the mean of the measured phase compositions.
"""
import csv, os, sys
from pycalphad import Database
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, "..", "test"))
from robust import robust_eq  # noqa: E402
E = ("Al", "Mo", "Zr")
NAME = {"B2_BCC": "BCC", "BCC_A2": "BCC", "AL3M5_D88": "D88", "C14_LAVES": "C14", "C15_LAVES": "C15", "C36_LAVES": "C36", "ALZR2_B82": "B82", "AL3M_D023": "D023", "AL3M_D022": "D022", "HCP_A3": "HCP", "ALM3_A15": "A15", "ALM_B33": "B33",
        "AL3ZR5_D8M": "AL3ZR5", "AL2M3": "AL2ZR3", "AL3M2": "AL3ZR2", "AL3M4": "AL3ZR4", "AL4ZR5": "D88", "AL4M": "AL4MO", "ALMO4ZR9": "TAU",
        "ALPHA_MO2ZR": "C15", "ALMO3": "A15", "AL2ZR": "C14", "ALZR": "B33", "AL3ZR": "D023", "AL6MOZR": "D022", "ALZR2": "B82"}
OFF = ("a11", "b8")


def read():
    g = {}
    for r in csv.DictReader(open(os.path.join(H, "almozr_tielines.csv"))):
        a = g.setdefault(r["alloy"], dict(T=float(r["T_K"]), x={e: float(r[e]) for e in E}, m=[])); a["m"].append((r["phase"], {e: float(r[e + "_phase"]) for e in E}))
    for k in OFF:
        g[k]["x"] = {e: sum(c[e] for _, c in g[k]["m"]) / len(g[k]["m"]) for e in E}
    return g


def calc(db, x, T):
    x = {e: max(v, .01) for e, v in x.items()}; s = sum(x.values())
    r, _ = robust_eq(db, {e: 100 * v / s for e, v in x.items()}, T, bcc="B2_BCC" if "B2_BCC" in db.phases else "BCC_A2")
    return [(NAME.get(p, p), f, c) for p, f, c, _o in r if f > .02]


def score(a, r):
    d = {}
    for p, m in a["m"]:
        q = [max(abs(c[e] - m[e]) for e in E) for n, f, c in r if n == p]
        if q: d[p] = min(q)
    return sorted({p for p, f, c in r}) == sorted({p for p, m in a["m"]}), d


if __name__ == "__main__":
    db = Database(sys.argv[1]); i, n = (int(q) for q in sys.argv[2:4]) if len(sys.argv) > 2 else (0, 1); f = lambda c: "/".join(f"{c[e]:.0f}" for e in E)
    for k, a in list(read().items())[i::n]:
        r = calc(db, a["x"], a["T"]); ok, d = score(a, r)
        print(f"{int(ok)} | {k:3s} {a['T']:.0f} {f(a['x']):8s} | " + " + ".join(f"{p} {f(m)}" for p, m in a["m"]) + " | " + " + ".join(f"{p} {100 * q:.0f}% {f(c)}" for p, q, c in r) + " | " + " ".join(f"{p} {q:.0f}" for p, q in d.items()), flush=True)
