"""
Rows for ../al_ternary_parameters.csv from the databases of make_source.py (rules: README.md).   python make_rows_zr.py 26Ye|20Wan SOURCE.tdb RHEA10_BEFORE.tdb RHEA10_BEFORE_provenance.csv [write]
"""
import csv
import os
import sys
import warnings

import numpy as np
import symengine
from pycalphad import Database, variables as v

warnings.filterwarnings("ignore")
HERE = os.path.dirname(os.path.abspath(__file__))
TAG, SRC, OLD, PROV = sys.argv[1:5]
X = {"26Ye": "NB", "20Wan": "TI"}[TAG]
src, old = Database(SRC), Database(OLD)
EST = {(r["phase"], r["constituents"], int(r["order"])) for r in csv.DictReader(open(PROV)) if "estimate" in r["source"]}
S = {e: symengine.Symbol("GHSER" + e) for e in ("AL", "NB", "TI", "ZR")}
SOL = ("LIQUID", "BCC_A2", "HCP_A3", "FCC_A1")
ONLY_AL = ("AL3M_D022", "AL3TI_LT", "AL2TI", "AL5TI2")
T1, T2 = 1073., 1473.
FIT = {("BCC_A2", "AL,TI,ZR:VA", o): 27100 for o in range(3)} | {("LIQUID", "AL,TI,ZR", o): -20000 for o in range(3)} if TAG == "20Wan" else {}      # added; fit.py, fit_ti.txt
SET = {("C14_LAVES", "AL,TI:ZR", 0): (symengine.Integer(-143800), "fitted to 22Kah in place of -242340+129*T of 20Wan, whose slope belongs to bcc + Zr5Al3")} if TAG == "20Wan" else {}

if os.environ.get("NOFIT"):
    FIT, SET = {}, {}


def con(q):
    return ":".join(",".join(sorted(s.name for s in c)) for c in q["constituent_array"])


def table(db):
    out = {}
    for q in db._parameters.all():
        if q["parameter_type"] in "GL":
            e = q["parameter"]
            out[q["phase_name"], con(q), q["parameter_order"]] = e.args[0] if isinstance(e, symengine.Piecewise) else e
    return out


def exc(e, sites, c):
    return symengine.expand(e - sum(n * S[x] for n, x in zip(sites, c.split(":"))))


def num(e, T):
    return float(symengine.expand(e).subs({v.T: T}))


a, b = table(src), table(old)
pts = []
for (p, c, o), e in a.items():
    if c == "AL:ZR" and p in ("AL3M_D023", "C14_LAVES", "AL3M2", "ALM_B33", "AL4ZR5", "AL3M4", "AL2M3", "AL3ZR5_D8M", "ALZR2_B82", "ALZR3_L12"):
        n = src.phases[p].sublattices
        x = n[0] / sum(n)
        d = [num(exc(b[p, c, 0], n, c) - exc(e, n, c), T) / sum(n) / x / (1 - x) for T in (T1, T2)]
        pts.append((x, *d))
pts.sort()
print("phi (kJ/mol):", " ".join(f"{x:.2f}:{p / 1000:.1f}/{q / 1000:.1f}" for x, p, q in pts))


def shift(p, c):
    """x(Al) x(Zr) phi, J per formula"""
    n = src.phases[p].sublattices
    f = {e: sum(k for k, q in zip(n, c.split(":")) if q == e) / sum(n) for e in ("AL", "ZR")}
    if not f["AL"] or not f["ZR"]:
        return symengine.Integer(0)
    r = f["AL"] / (f["AL"] + f["ZR"])
    g = [np.interp(r, [q[0] for q in pts], [q[i] for q in pts]) * f["AL"] * f["ZR"] * sum(n) for i in (1, 2)]
    s = (g[1] - g[0]) / (T2 - T1)
    return round(g[0] - s * T1, 1) + round(s, 4) * v.T


new, log = {}, []
for p, c in (("LIQUID", "AL,TI,ZR"), ("BCC_A2", "AL,TI,ZR:VA"), ("HCP_A3", "AL,TI,ZR:VA")):       # orders that the paper leaves out are zero there
    for o in range(3 if TAG == "20Wan" else 0):
        a.setdefault((p, c, o), symengine.Integer(0))
for (p, c, o), e in sorted(a.items()):
    els = set(c.replace(":", ",").split(",")) - {"VA"}
    if p == "TAU2" or not {X, "ZR"} <= els and not (p in ("ALTI_L10", "ALTI3_D019", "AL2TI", "AL5TI2", "AL3TI_LT", "AL3M_D022", "SIGMA_D8B", "ALM3_A15") and "ZR" in els) and not (
            X in els and (p, "AL:ZR", 0) in a and els == {"AL", X}):
        continue
    arr = [q.split(",") for q in c.split(":")]
    if p in ONLY_AL and "ZR" in arr[0] or p == "TAU1" and arr[2] != ["AL"]:
        continue
    if p in SOL:
        if len(els) == 3:
            va = ":VA" if ":VA" in c else ""
            d = 0 if TAG == "26Ye" else a[p, "AL,ZR" + va, 0] - b[p, "AL,ZR" + va, 0]      # orders 0 (Al), 2 (Zr): 4 D, order 1 (Ti): D
            e = symengine.expand(e + (1 if o == 1 else 4) * d)
            if num(e, 1000.) != 0:
                new[p, c, o] = (e, "4 or 1*(difference of the binary L0) added" if d != 0 else "")
        continue
    if p == "AL3ZR5_D8M" and "," in c:
        log.append(f"left out: {p} {c} {e}")
        continue
    k = (p, c, o)
    if k in b and k not in EST:
        if ":".join(q[0] for q in arr) == c:
            n = src.phases[p].sublattices
            log.append(f"stays: {p} {c}: source + shift - RHEA10 = {num(exc(e, n, c) + shift(p, c) - exc(b[k], n, c), 1273.):.0f} J per formula at 1273 K")
        else:
            log.append(f"stays: {p} {c} {o}")
        continue
    if "," not in c:
        new[k] = (symengine.expand(e + shift(p, c)), "shifted with Al-Zr" if shift(p, c) != 0 else "")
        continue
    note, d = "", 0
    i = [j for j, q in enumerate(arr) if len(q) > 1]
    if len(i) == 1 and len(arr[i[0]]) == 2 and o == 0:
        n = src.phases[p].sublattices
        for m in arr[i[0]]:
            q = ":".join(m if j == i[0] else r[0] for j, r in enumerate(arr))
            if (p, q, 0) in b and (p, q, 0) not in EST and (p, q, 0) in a:
                d += exc(a[p, q, 0], n, q) + shift(p, q) - exc(b[p, q, 0], n, q)
        if d != 0 and abs(num(d, 1273.)) > 50:
            note = "2*(difference of the endmembers) added"
            e = symengine.expand(e + 2 * d)
    new[k] = (e, note)


for k, d in FIT.items():
    new[k] = (new[k][0] + d, new[k][1] + f"; {d:+d} fitted to 22Kah")
new.update(SET)
if TAG == "20Wan":                                             # no entropy in the paper; as published 1000 J below the D0_22 form
    new["AL3TI_LT", "AL:ZR", 0] = (symengine.expand(b["AL3M_D022", "AL:ZR", 0] - 1000), "D0_22 form - 1000 J (the published difference)")


def fmt(e):
    e = symengine.expand(e)
    return str(e.xreplace({q: round(float(q), 4) for q in e.atoms(symengine.RealDouble)})).replace(" ", "")


print(len(new), "parameters")
for k, (e, n) in new.items():
    print("  ", *k, fmt(e), "|", n)
print("\n".join(log))
if len(sys.argv) > 5:
    P3 = os.path.join(HERE, "..", "al_ternary_parameters.csv")
    if any(TAG in r["source"] for r in csv.DictReader(open(P3))):
        raise SystemExit("already there")
    with open(P3, "a", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        for (p, c, o), (e, n) in new.items():
            w.writerow([p, c, "L" if "," in c else "G", o, fmt(e), 1, TAG + (" + this work" if n else ""), "adopted", n])
