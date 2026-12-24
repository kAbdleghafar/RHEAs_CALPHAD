"""
Al-V-Zr alloys of alvzr_alloys.csv against a database.   python check_v.py DB.tdb [PART N]
Line: right (1/0) | alloy T | measured | calculated | x of C14 measured, calculated
"""
import csv, os, sys
from pycalphad import Database
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, "..", "test"))
from robust import robust_eq  # noqa: E402
NAME = {"B2_BCC": "BCC", "AL3M5_D88": "D88", "C14_LAVES": "C14", "C15_LAVES": "C15", "C36_LAVES": "C36", "ALZR2_B82": "B82", "AL3M_D023": "D023", "AL3M_D022": "D022", "HCP_A3": "HCP"}


def calc(db, x, T):
    r, _ = robust_eq(db, x, T)
    return [(NAME.get(p, p), f, c) for p, f, c, _o in r if f > .02]


def score(a, r):
    s = sorted({p for p, f, c in r}); xc = [c["Al"] / (c["Al"] + c["V"]) for p, f, c in r if p == "C14"]
    ok = any(p == a["phases"] and f >= .9 for p, f, c in r) if a["kind"] == "line" else s == sorted(a["phases"].split("+"))
    return ok, xc


if __name__ == "__main__":
    db = Database(sys.argv[1]); i, n = (int(q) for q in sys.argv[2:4]) if len(sys.argv) > 2 else (0, 1)
    for a in list(csv.DictReader(open(os.path.join(H, "alvzr_alloys.csv"))))[i::n]:
        x = {e: float(a[e]) for e in ("Al", "V", "Zr")}; x["Al"] += 100 - sum(x.values()); r = calc(db, x, float(a["T_K"])); ok, xc = score(a, r)
        print(f"{int(ok)} | {a['kind']} {a['alloy']:20s} {a['T_K']} | {a['phases']:9s} | " + " + ".join(f"{p} {100 * f:.0f}% {'/'.join(f'{c[e]:.0f}' for e in ('Al', 'V', 'Zr'))}" for p, f, c in r) + f" | {a['x_C14'] or '-'} {', '.join(f'{q:.2f}' for q in xc) or '-'}", flush=True)
