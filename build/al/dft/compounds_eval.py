"""
Enthalpies of formation of the compound cells of make_compounds.py (kJ/mol of atoms, against fcc Al and bcc X;
for Ti the reference is hcp, with the SGTE difference bcc - hcp at 300 K)
next to the assessments (same endmember at 300 K).

    python compounds_eval.py DIR SGTE_DATASET_DIR        -> compounds.csv
"""
import glob
import os
import re
import sys
import warnings

import pandas as pd
import symengine
from pycalphad import Database, variables as v

from collect import find

warnings.filterwarnings("ignore")
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "outputs")


def enthalpy(db, expr, T=300.0):
    def g(t):
        e = expr
        for _ in range(12):
            if not e.free_symbols - {v.T}:
                break
            e = e.xreplace({symengine.Symbol(k): x for k, x in db.symbols.items()})
        return float(e.xreplace({v.T: symengine.Float(t)}).n(real=True))
    return g(T) - T * (g(T + .5) - g(T - .5))


def assessed(path, x, kind):
    db = Database(path)
    el = {"Al": "GHSERAL", x: "GHSER" + (x.upper() if len(x) == 2 else 2 * x)}
    h = {k: enthalpy(db, symengine.Symbol(n)) for k, n in el.items()}
    for r in db._parameters.all():
        c = [sorted(s.name for s in q) for q in r["constituent_array"]]
        if r["parameter_type"] != "G" or r["phase_name"] not in db.phases or any(len(q) != 1 for q in c):
            continue
        c = [q[0] for q in c]
        s = db.phases[r["phase_name"]].sublattices
        n = {e: sum(w for w, q in zip(s, c) if q == e.upper()) for e in ("Al", x)}
        f = n["Al"] / sum(s)
        if (kind == "D022" and "D022" in r["phase_name"] and abs(f - .75) < .01) or (kind == "sigma" and "SIGMA" in r["phase_name"] and c == ["AL", x.upper(), x.upper()]):
            return round((enthalpy(db, r["parameter"]) - n["Al"] * h["Al"] - n[x] * h[x]) / sum(s) / 1000, 1)
    return None


d, sgte = sys.argv[1:3]
rows = []
al = find(d, "Al_fcc") or find(OUT, "Al_fcc")
print("bcc - fcc Al: %.1f kJ/mol (SGTE 10.1)" % ((find(OUT, "Al_bcc")[0] - al[0])))
for x, kind, name, frac in [(x, "D022", f"Al3{x}_D022", .75) for x in ("Ti", "Nb", "Ta")] + [(x, "sigma", f"{x}2Al_sigma", 1 / 3) for x in ("Ta", "Nb")]:
    e = find(d, name) or find(OUT, name)
    if e is None:
        continue
    h = e[0] - frac * al[0] - (1 - frac) * find(OUT, x + "_bcc")[0]
    if x == "Ti":
        t = Database(os.path.join(sgte, "AlTi-08Wit.tdb"))
        h += (1 - frac) * (enthalpy(t, symengine.Symbol("GBCCTI")) - enthalpy(t, symengine.Symbol("GHSERTI"))) / 1000
    rows.append({"compound": name, "DFT": round(h, 1), **{os.path.basename(f)[5:-4]: assessed(f, x, kind) for f in sorted(glob.glob(os.path.join(sgte, f"Al{x}-*.tdb"))) if "92Kat" not in f}})
r = pd.DataFrame(rows)
r.to_csv(os.path.join(HERE, "compounds.csv"), index=False)
for q in rows:
    print({k: w for k, w in q.items() if w is not None})
