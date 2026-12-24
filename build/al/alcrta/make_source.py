"""
Database of X. Xia et al., J. Alloys Compd. 980 (2024) 173607, doi:10.1016/j.jallcom.2024.173607 (24Xia), rebuilt from its Table 2 in the phase models of RHEA10.

    python make_source.py RHEA10.tdb SGTE_DATASETS_DIR OUT.tdb

parameters_24xia.csv: Table 2 without the binary parameters taken from the literature that the SGTE collection or RHEA10 has in the same form; G values are the excess over the elements (GHSER) per formula of the paper,
sigma in the order of the paper (0.533:0.333:0.134). Binaries: Al-Cr 13Hu (SGTE collection; Al11Cr4 is left out, Al8Cr5 LT with the three sublattices of the paper), Al-Ta 10Wit (SGTE collection), Cr-Ta
of RHEA10 (Dupin and Ansara, the one the paper uses). Not in the paper and set here: C14 Al:Al, Cr:Cr, Ta:Ta +15000 J; the five missing sigma endmembers +60000 J/mol
of atoms (the published sections need them this unstable: with +10000 sigma dissolves 24 instead of about 13 at.% Cr; Thermo-Calc takes G = 0 for a missing parameter, which has the same effect at 1300 K).
Table 2 lists Cr:Ta of Al69Ta39 twice (0 and +10000): the last one is used. "Tl:Ta" there and the two bcc parameters "Al,Cr" of [23] are misprints (Al:Ta; Cr,Ta).
"""
import csv
import itertools
import os
import re
import sys

import symengine
from pycalphad import Database, variables as v

HERE = os.path.dirname(os.path.abspath(__file__))
RH, DS, OUT = sys.argv[1:4]
E = {"AL", "CR", "TA", "VA"}
S = {e: symengine.Symbol("GHSER" + e) for e in E - {"VA"}}
FORM = {"AL69TA39": (.6389, .3611), "AL3M_D022": (.75, .25), "AL38TA48": (.8837, 1.1163), "SIGMA_D8B": (.533, .333, .134)}
ren = {"AL3TA_D022": "AL3M_D022"}
hu, wi, rh = Database(os.path.join(DS, "AlCr-13Hu.tdb")), Database(os.path.join(DS, "AlTa-10Wit.tdb")), Database(RH)
P, sites = {}, {}


def flat(db, e):
    for _ in range(6):
        e = e.xreplace({symengine.Symbol(k): (x.args[0] if isinstance(x, symengine.Piecewise) else x) for k, x in db.symbols.items() if not k.startswith("GHSER")})
    return e


def els(q):
    return {s.name for c in q["constituent_array"] for s in c}


def put(db, phases, want):
    for q in db._parameters.all():
        p = ren.get(q["phase_name"], q["phase_name"])
        if p in phases and els(q) <= E and want(els(q) - {"VA"}):
            k = p, q["parameter_type"], ":".join(",".join(sorted(s.name for s in c)) for c in q["constituent_array"]), q["parameter_order"]
            e = q["parameter"]
            P[k] = e if len(els(q) - {"VA"}) == 1 and q["parameter_type"] == "G" else flat(db, e.args[0])
            sites[p] = db.phases[q["phase_name"]].sublattices


sol = ["LIQUID", "BCC_A2", "HCP_A3", "FCC_A1"]
put(rh, sol, lambda x: len(x) == 1 or x == {"CR", "TA"})
put(rh, ["C14_LAVES", "C15_LAVES"], lambda x: x <= {"CR", "TA"})
put(hu, sol, lambda x: x == {"AL", "CR"})
put(wi, sol, lambda x: x == {"AL", "TA"})
put(hu, ["AL45CR7", "AL5CR", "AL4CR", "AL8CR5_D82", "ALCR2_C11B"], lambda x: x - {"VA"})
L1, L2 = symengine.sympify("-181214.621"), -63956.7903 - 25.6399 * v.T    # 13Hu, for every element on the other sublattice (*), Ta included
for x in ("AL", "CR", "TA"):
    P["AL8CR5_D82", "L", f"AL,CR:{x}:CR:AL", 0], P["AL8CR5_D82", "L", f"{x}:AL,CR:CR:AL", 0] = L1, L2
put(wi, ["AL3M_D022", "AL69TA39", "AL38TA48", "SIGMA_D8B"], lambda x: x)
P["C14_LAVES", "G", "AL:AL", 0] = 3 * S["AL"] + 15000
sites["AL8CR5_D810"] = (12.0, 5.0, 9.0)
for r in csv.DictReader(open(os.path.join(HERE, "parameters_24xia.csv"))):
    p, c, o = r["phase"], r["constituents"].split(":"), int(r["order"])
    e = symengine.sympify(r["value"]).xreplace({symengine.Symbol("T"): v.T})
    if p in FORM:
        n = FORM[p]
        if p == "SIGMA_D8B":
            c, n = [c[1], c[2], c[0]], (n[1], n[2], n[0])
        e = e * round(sum(sites[p]) / sum(n))
    if r["type"] == "G":
        e = e + sum(n * S[x] for n, x in zip(sites[p], c))
    k = p, r["type"], ":".join(c), o
    if k in P and r["ref"] == "TW":
        print("replaced:", k, P[k], "->", e)
    P[k] = e
for c in itertools.product(("AL", "CR", "TA"), ("CR", "TA"), ("AL", "CR", "TA")):
    k = "SIGMA_D8B", "G", ":".join(c), 0
    if k not in P:
        print("sigma endmember set here:", k[2])
        P[k] = 1800000 + sum(n * S[x] for n, x in zip(sites["SIGMA_D8B"], c))
db = Database()
from pycalphad.variables import Species  # noqa: E402

db.elements, db.species = set(E), {Species(e) for e in E}
db.refstates = {e: rh.refstates[e] for e in E if e in rh.refstates}
for k, x in rh.symbols.items():
    db.symbols[k] = x
for p, st in sites.items():
    con = [set() for _ in st]
    for (q, _, c, _o) in P:
        if q == p:
            for a, b in zip(con, c.split(":")):
                a |= set(b.split(","))
    db.add_phase(p, dict(rh.phases[p].model_hints) if p in rh.phases else {}, st)
    db.add_phase_constituents(p, [sorted(a) for a in con])
for (p, t, c, o), e in P.items():
    db.add_parameter(t, p, [q.split(",") for q in c.split(":")], o, e if isinstance(e, symengine.Piecewise) else symengine.Piecewise((e, v.T >= 0.01), (0, True)))
db.process_parameter_queue() if hasattr(db, "process_parameter_queue") else None
db.to_file(OUT, if_exists="overwrite")
Database(OUT)
print("wrote", OUT, len(P), "parameters", sorted(sites))
