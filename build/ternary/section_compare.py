"""
Isothermal-section phase maps of a ternary for a base database and for the
same database with one added ternary parameter, and how much they differ.

Usage (as a module): compare(db_path, elements, T, params, step=0.05)
  params: list of (phase, [el1, el2, el3], order, value_J)
"""
import warnings

import numpy as np
import symengine
from pycalphad import Database, equilibrium, variables as v
from pycalphad.variables import Species

warnings.filterwarnings("ignore")


def add_params(db, params):
    sp = {s.name: s for s in db.species}
    rng = symengine.And(v.T >= 298.15, v.T < 6000)
    for ph, els, order, val in params:
        els = sorted(e.upper() for e in els)
        nsub = len(db.phases[ph].constituents)
        arr = (tuple(sp[e] for e in els),) + tuple((sp["VA"],) for _ in range(nsub - 1))
        db._parameters.insert({"phase_name": ph, "constituent_array": arr, "parameter_type": "L",
                               "parameter_order": order,
                               "parameter": symengine.Piecewise((symengine.sympify(val), rng), (0, True)),
                               "diffusing_species": Species(None), "reference": "TEST"})
    return db


def phase_map(db, els, T, step):
    a, b, c = [e.upper() for e in els]
    comps = [a, b, c, "VA"]
    phases = [p for p, ph in db.phases.items()
              if all(any(s.name in comps for s in sub) for sub in ph.constituents)]
    xs = np.round(np.arange(step, 1.0, step), 4)
    eq = equilibrium(db, comps, phases, {v.T: T, v.P: 101325, v.N: 1, v.X(b): xs, v.X(c): xs},
                     calc_opts={"pdens": 1500})
    P = eq.Phase.values.squeeze()
    F = eq.NP.values.squeeze()
    X = eq.X.values.squeeze()
    out = {}
    for i, xb in enumerate(xs):
        for j, xc in enumerate(xs):
            if xb + xc >= 1 - 1e-9:
                continue
            names = []
            for n, f, xx in zip(P[i, j], F[i, j], X[i, j]):
                if n and f > 1e-3:
                    names.append((n, tuple(np.round(xx, 2))))
            # count distinct BCC compositions (miscibility gap)
            lab = {}
            for n, xx in names:
                lst = lab.setdefault(n, [])
                if not any(max(abs(p - q) for p, q in zip(xx, o)) < 0.02 for o in lst):
                    lst.append(xx)
            out[(xb, xc)] = "+".join(f"{n}#{len(l)}" if len(l) > 1 else n for n, l in sorted(lab.items()))
    return out


def compare(db_path, els, T, params, step=0.05):
    base = phase_map(Database(db_path), els, T, step)
    new = phase_map(add_params(Database(db_path), params), els, T, step)
    diff = [k for k in base if base[k] != new[k]]
    return base, new, diff


def summary(m):
    from collections import Counter
    return Counter(m.values()).most_common()
