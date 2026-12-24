"""Databases for the Al-Cr-Nb work."""
import csv
import os

import symengine
from pycalphad import Database, variables as v

HERE = os.path.dirname(os.path.abspath(__file__))
RENAME = {"AL3NB_D022": "AL3M_D022", "ALNB3_A15": "ALM3_A15"}
RNG = symengine.And(v.T >= 298.15, v.T < 6000)


def put(db, phase, cons, ptype, order, value):
    """Set (add or replace) a parameter; value: text or expression."""
    sp = {s.name: s for s in db.species}
    arr = tuple(tuple(sp[e] for e in sorted(c.split(","))) for c in cons.split(":"))
    e = symengine.sympify(str(value)).xreplace({symengine.Symbol("T"): v.T}) if isinstance(value, (str, int, float)) else value
    db._parameters.remove(lambda r: r["phase_name"] == phase and r["parameter_type"] == ptype and r["parameter_order"] == order
                          and tuple(tuple(s.name for s in c) for c in r["constituent_array"]) == tuple(tuple(s.name for s in c) for c in arr))
    ph = db.phases[phase]
    ph.constituents = tuple(frozenset(a) | set(b) for a, b in zip(ph.constituents, arr))
    db._parameters.insert({"phase_name": phase, "constituent_array": arr, "parameter_type": ptype, "parameter_order": order, "parameter": symengine.Piecewise((e, RNG), (0, True)),
                           "diffusing_species": v.Species(None), "reference": "Al-Cr-Nb"})


def ternary(db, skip=()):
    """The published ternary parameters, without the phases in skip."""
    for r in csv.DictReader(open(os.path.join(HERE, "he_stein.csv"))):
        if r["phase"] not in skip:
            put(db, r["phase"], r["constituents"] + (":VA" if r["phase"] == "BCC_A2" and ":VA" not in r["constituents"] else ""), r["type"], int(r["order"]), r["value"])
    return db


def he_stein(sgte):
    """The database of the paper: AlCr-08Lia, AlNb-09Wit, CrNb-93Cos-LB and the ternary parameters."""
    db = Database(os.path.join(sgte, "AlNb-09Wit.tdb"))
    for a, b in RENAME.items():
        db.phases[b] = db.phases.pop(a)
        db.phases[b].name = b
    recs = [{**r, "phase_name": RENAME.get(r["phase_name"], r["phase_name"])} for r in db._parameters.all() if r["phase_name"] not in ("A2_BCC", "B2_BCC")]
    for p in ("A2_BCC", "B2_BCC"):
        db.phases.pop(p)
    k = lambda r: (r["phase_name"], r["constituent_array"], r["parameter_type"], r["parameter_order"])
    have = {k(r) for r in recs}
    for f in ("AlCr-08Lia", "CrNb-93Cos-LB"):
        s = Database(os.path.join(sgte, f + ".tdb"))
        db.elements |= s.elements
        db.species |= s.species
        for n, q in s.refstates.items():
            db.refstates.setdefault(n, q)
        for n, e in s.symbols.items():
            db.symbols.setdefault(n, e)
        for p, ph in s.phases.items():
            if p in db.phases:
                q = db.phases[p]
                q.constituents = tuple(a | b for a, b in zip(q.constituents, ph.constituents))
                q.model_hints.update(ph.model_hints)
            else:
                db.phases[p] = ph
        for r in s._parameters.all():
            if k(r) not in have:
                have.add(k(r))
                recs.append(dict(r))
    db._parameters.truncate()
    for r in recs:
        db._parameters.insert(r)
    return ternary(db)
