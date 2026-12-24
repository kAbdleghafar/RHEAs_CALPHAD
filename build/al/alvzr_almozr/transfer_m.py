"""
Al-Mo-Zr of Chen et al. 2026 for the binaries of RHEA10 (transfer rule in README.md).    python transfer_m.py RHEA10.tdb CHEN.tdb ROWS.csv      (CHEN.tdb: the supplement with L(...) of endmembers read as G(...))
Values per mole of formula of the RHEA10 phases. Differences RHEA10 - paper: a + b T, fitted between 1173 and 1773 K.
"""
import csv, sys, warnings
import numpy as np
import symengine
from pycalphad import Database, variables as v
warnings.filterwarnings("ignore")
A, B = Database(sys.argv[1]), Database(sys.argv[2]); T = np.linspace(1173, 1773, 13); EL = {"AL": "GHSERAL", "MO": "GHSERMO", "ZR": "GHSERZR"}


def par(db, p, c, o=0):
    c = tuple(tuple(sorted(s.split(","))) for s in c.split(":")); r = [q["parameter"] for q in db._parameters.all() if q["phase_name"] == p and q["parameter_order"] == o and tuple(tuple(sorted(s.name for s in a)) for a in q["constituent_array"]) == c]
    assert len(r) == 1, (p, c, len(r)); return r[0]


def val(db, p, c, t, x=None):                               # J/mol of atoms, against the reference states for endmembers (x: composition)
    n = float(sum(db.phases[p].sublattices)); s = {symengine.Symbol(k): w for k, w in db.symbols.items()}; f = lambda e: float(symengine.sympify(e).subs(s).subs(s).subs({v.T: t}).n(53, real=True))
    return f(par(db, p, c)) / n - (sum(q * f(db.symbols[EL[e]]) for e, q in x.items()) if x else 0)


def diff(pa, ca, pb, cb, x):                                # RHEA10 - paper
    return np.polyfit(T, [val(A, pa, ca, t, x) - val(B, pb, cb, t, x) for t in T], 1)[::-1]


def inter(p, c, o=0):
    y = [val_l(p, c, o, t) for t in T]; return np.polyfit(T, y, 1)[::-1]


def val_l(p, c, o, t):
    return float(symengine.sympify(par(B, p, c, o)).subs({v.T: t}).n(53, real=True)) / float(sum(B.phases[p].sublattices))


rows = []; txt = lambda ab, n: f"{ab[0] * n:.1f}{ab[1] * n:+.4f}*T"; SRC = "26Chen + this work"
REFIT = {("C15_LAVES", "AL,MO:ZR"): 70, ("ALMO4ZR9", "AL:MO:ZR"): 30, ("ALM_B33", "AL,MO:ZR"): -12, ("AL3M_D022", "AL:MO,ZR"): 8}      # kJ per mole of formula, from scan_m.py (README.md)


def put(p, c, ty, o, value, note):
    if (p, c) in REFIT and "--no-refit" not in sys.argv:
        value, note = f"{value}{1000 * REFIT[p, c]:+d}", (note + "; " if note else "") + f"{REFIT[p, c]:+d} kJ fitted to the measured alloys"
    rows.append([p, c, ty, o, value, 1, SRC, "adopted", note])


D = {}
for new, old, na, nz, orders in (("C14_LAVES", "AL2ZR", 2, 1, (0, 1)), ("ALM_B33", "ALZR", 1, 1, (0,)), ("AL3ZR5_D8M", "AL3ZR5", 3, 5, (0, 1)), ("AL2M3", "AL2ZR3", 2, 3, (0,)), ("AL3M2", "AL3ZR2", 3, 2, (0,)), ("AL3M_D023", "AL3ZR", 3, 1, (0,))):
    n = na + nz; D[new] = d = diff(new, "AL:ZR", old, "AL:ZR", {"AL": na / n, "ZR": nz / n}); print(f"{new:11s} RHEA10 - paper: {d[0]:8.0f} {d[1]:+.3f} T  = {d[0] + 1373 * d[1]:.0f} at 1373 K")
    put(new, "MO:ZR", "G", 0, f"{na}*GHSERMO+{nz}*GHSERZR+" + txt(d + [5000, 0], n), "published endmember moved by the difference of the Al endmember (alvzr_almozr/README.md)")
    for o in orders: put(new, "AL,MO:ZR", "L", o, txt(inter(old, "AL,MO:ZR", o), n), "")
put("AL3ZR5_D8M", "MO:TI", "G", 0, "3*GHSERMO+5*GHSERTI+80000", "estimate (compound)")
dz, dm, dm3 = diff("AL3M_D022", "AL:ZR", "AL6MOZR", "AL:ZR", {"AL": .75, "ZR": .25}), diff("AL3M_D022", "AL:MO", "AL6MOZR", "AL:MO", {"AL": .75, "MO": .25}), diff("AL3MO", "AL:MO", "AL3MO", "AL:MO", {"AL": .75, "MO": .25})
put("AL3M_D022", "AL:MO,ZR", "L", 0, txt(inter("AL6MOZR", "AL:MO,ZR") + 4 * ((D["AL3M_D023"] + dm3) / 2 - (dz + dm) / 2), 4), "Al6MoZr; moved with Al3Zr and Al3Mo")
m2 = diff("C15_LAVES", "MO:ZR", "ALPHA_MO2ZR", "MO:ZR", {"MO": .67, "ZR": .33}); a2 = diff("C15_LAVES", "AL:ZR", "ALPHA_MO2ZR", "AL:ZR", {"AL": .67, "ZR": .33})
put("C15_LAVES", "AL,MO:ZR", "L", 0, txt(inter("ALPHA_MO2ZR", "AL,MO:ZR") - a2 + m2, 3), "published slope at Mo2Zr kept")
def bccl(db, t, i, j, x): return sum(x * (1 - x) * float(symengine.sympify(par(db, "BCC_A2", f"{i},{j}:VA", o)).subs({v.T: t}).n(53, real=True)) * (2 * x - 1) ** o for o in range(4) if any(q["phase_name"] == "BCC_A2" and q["parameter_order"] == o and sorted(s.name for s in q["constituent_array"][0]) == [i, j] for q in db._parameters.all()))
db = np.polyfit(T, [bccl(A, t, "AL", "ZR", .1) - bccl(B, t, "AL", "ZR", .1) for t in T], 1)[::-1]
w = np.linalg.solve(np.array([[.375, 0, .625], [.1, 0, .9], [0, 2 / 3, 1 / 3]]).T, np.array([1, 4, 9]) / 14); s = w[0] * D["AL3ZR5_D8M"] + w[1] * db + w[2] * m2; print("AlMo4Zr9 weights", w.round(3), "shift", s.round(3), "Mo2Zr", m2.round(3), "bcc", db.round(3))
f = np.polyfit(T, [val(B, "ALMO4ZR9", "AL:ZR:MO", t, {"AL": .071, "ZR": .643, "MO": .286}) for t in T], 1)[::-1]
put("ALMO4ZR9", "AL:MO:ZR", "G", 0, "GHSERAL+4*GHSERMO+9*GHSERZR+" + txt(f + s, 14), "new phase, moved by the mean difference of Al3Zr5, bcc and Mo2Zr")
csv.writer(open(sys.argv[3], "w"), lineterminator="\n").writerows(rows)
print(open(sys.argv[3]).read())
