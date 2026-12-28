"""
Build the three databases again and compare them with the files in database/.

    python build/check_rebuild.py [RHEA6] [RHEA9] [RHEA10]      (default: all; about a minute)

Compared are the phases, every parameter (as a value at five temperatures: the order of the terms in a sum can differ between two builds) and the lines of the provenance tables.
"""
import os
import subprocess
import sys
import tempfile

import numpy as np
from pycalphad import Database, variables as v

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
T = (300.0, 700.0, 1300.0, 2100.0, 3500.0)


def path(*p):
    return os.path.join(ROOT, *p)


def build(name, out):
    run = lambda *a: subprocess.run([sys.executable, *a], check=True, stdout=subprocess.DEVNULL)
    if name == "RHEA6":
        run(path("build", "build_tdb.py"), path("build", "sgte_sources"), out)
    elif name == "RHEA9":
        h = os.path.join(os.path.dirname(out), "harmonised")
        run(path("build", "harmonise_laves.py"), path("build", "sgte_sources"), h)
        run(path("build", "build_rhea9.py"), path("build", "sgte_sources"), h, out)
    else:
        run(path("build", "al", "build_rhea10.py"), path("database", "RHEA9-SGTE.tdb"), path("build", "al", "sgte_sources"), out)


def parameters(tdb):
    db = Database(tdb)
    sym = {s: e for s, e in db.symbols.items()}

    def value(e, t):
        for _ in range(5):                         # functions that contain functions
            e = e.xreplace({s: sym[str(s)] for s in e.free_symbols if str(s) in sym})
        return float(e.xreplace({v.T: t, v.P: 101325.0}).n(real=True))

    par = {}
    for p in db._parameters.all():
        k = p["phase_name"], tuple(tuple(sorted(s.name for s in c)) for c in p["constituent_array"]), p["parameter_type"], p["parameter_order"]
        par[k] = np.array([value(p["parameter"], t) for t in T])
    phases = {n: (tuple(map(float, q.sublattices)), tuple(tuple(sorted(s.name for s in c)) for c in q.constituents)) for n, q in db.phases.items()}
    return phases, par


def compare(name, tmp):
    new, old = os.path.join(tmp, f"{name}-SGTE.tdb"), path("database", f"{name}-SGTE.tdb")
    build(name, new)
    (ph1, p1), (ph0, p0) = parameters(new), parameters(old)
    bad = [k for k in set(p0) | set(p1) if k not in p0 or k not in p1 or not np.allclose(p0[k], p1[k], rtol=1e-9, atol=1e-6)]
    lines = [sorted(open(f[:-4] + "_provenance.csv")) for f in (new, old)]
    ok = ph0 == ph1 and not bad and lines[0] == lines[1]
    print(f"{name}: {len(p0)} parameters, {len(ph0)} phases:", "the same" if ok else f"DIFFERENT: phases {ph0 == ph1}, provenance {lines[0] == lines[1]}, parameters {bad[:10]}")
    return ok


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as tmp:
        result = [compare(n, tmp) for n in sys.argv[1:] or ("RHEA6", "RHEA9", "RHEA10")]
    sys.exit(not all(result))
