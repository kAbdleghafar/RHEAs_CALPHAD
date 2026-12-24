"""
The databases of 26Ye (Al-Nb-Zr) and 20Wan (Al-Ti-Zr), rebuilt from their tables and the binaries they name, in the phase models and names of RHEA10.

    python make_source.py nb|ti RHEA10.tdb SGTE_DATASETS_DIR OUT.tdb [TAU2L1]

Binaries: nb = Al-Zr 01Wan, Al-Nb 09Wit, Nb-Zr 91Fer; ti = Al-Zr 15Fis (fcc 18Khv), Al-Ti 08Wit, Ti-Zr 08Tur (all in the SGTE collection). G values of the tables are the excess over the elements (GHSER) per formula.
The number of each ternary order is that of the element in alphabetical order, in both papers (checked for 26Ye with primary.py). 26Ye prints +57.9*T in the bcc term 2L; -57.9*T is used (README.md, correction).
26Ye prints 1L(Zr,Nb:Al) of tau2 as "-346624*T"; -346624 without T is used, with the sign changed for the order Nb,Zr (TAU2L1). 20Wan gives Al:Zr of Al3Ti_LT without entropy, which makes it
stable up to melting in place of TiAl and ZrAl2, unlike the figures of the paper: the value of 19Den is used. B2 is left out (26Ye has none; 20Wan takes it from 19Den).
"""
import csv
import os
import re
import sys

import symengine
from pycalphad import Database, variables as v
from pycalphad.variables import Species

HERE = os.path.dirname(os.path.abspath(__file__))
WHAT, RH, DS, OUT = sys.argv[1:5]
X, BIN, CSV = {"nb": ("NB", ["AlZr-01Wan", "AlNb-09Wit", "NbZr-91Fer-LB"], "parameters_26ye.csv"), "ti": ("TI", ["AlZr-18Khv", "AlTi-08Wit", "TiZr-08Tur"], "parameters_20wan.csv")}[WHAT]
L1 = sys.argv[5] if len(sys.argv) > 5 else "346624"
E = {"AL", X, "ZR", "VA"}
NAME = {"AL3ZR_D023": "AL3M_D023", "AL2ZR_C14": "C14_LAVES", "AL3ZR2": "AL3M2", "ALZR_B33": "ALM_B33", "AL3ZR4": "AL3M4", "AL2ZR3": "AL2M3", "AL3NB_D022": "AL3M_D022", "ALNB3_A15": "ALM3_A15", "AL3TI_D022": "AL3M_D022"}
S = {e: symengine.Symbol("GHSER" + e) for e in E - {"VA"}}
SITES = {"TAU1": (4., 2., 7.), "TAU2": (3., 5.)}
rh = Database(RH)
P, sites, sym = {}, dict(SITES) if WHAT == "nb" else {}, {}
for b in BIN:
    d = Database(os.path.join(DS, b + ".tdb"))
    for k, x in d.symbols.items():
        sym.setdefault(k, x)
    for q in d._parameters.all():
        p = NAME.get(q["phase_name"], q["phase_name"])
        if p in ("A2_BCC", "B2_BCC") or q["parameter_type"] not in ("G", "L"):
            continue
        c = ":".join(",".join(sorted(s.name for s in a)) for a in q["constituent_array"])
        P.setdefault((p, "L" if "," in c else "G", c, q["parameter_order"]), q["parameter"])
        sites[p] = d.phases[q["phase_name"]].sublattices
for r in csv.DictReader(open(os.path.join(HERE, CSV))):
    p, c = r["phase"], r["constituents"].split(":")
    if p not in sites:
        sys.exit(f"{p} has no binary part; phases: {sorted(sites)}")
    e = symengine.sympify(re.sub("TAU2L1", L1, r["value"])).xreplace({symengine.Symbol("T"): v.T})
    if r["type"] == "G":
        e = e + sum(n * S[x] for n, x in zip(sites[p], c))
    k = p, r["type"], r["constituents"], int(r["order"])
    if k in P:
        print("replaced:", k, str(P[k])[:80], "->", e)
    P[k] = symengine.Piecewise((e, v.T >= .01), (0, True))
db = Database()
db.elements, db.species = set(E), {Species(e) for e in E}
db.refstates = {e: rh.refstates[e] for e in E if e in rh.refstates}
db.symbols.update(sym)
for p, st in sites.items():
    con = [set() for _ in st]
    for (q, _, c, _o) in P:
        if q == p:
            for a, b in zip(con, c.split(":")):
                a |= set(b.split(","))
    if p in rh.phases and tuple(rh.phases[p].sublattices) != tuple(st):
        print("site numbers differ:", p, st, rh.phases[p].sublattices)
    db.add_phase(p, {}, st)
    db.add_phase_constituents(p, [sorted(a) for a in con])
for (p, t, c, o), e in P.items():
    db.add_parameter(t, p, [q.split(",") for q in c.split(":")], o, e)
if hasattr(db, "process_parameter_queue"):
    db.process_parameter_queue()
db.to_file(OUT, if_exists="overwrite")
Database(OUT)
print("wrote", OUT, len(P), sorted(sites))
