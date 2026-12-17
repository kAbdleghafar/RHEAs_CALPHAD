"""
Compare the phase diagram of a binary in two databases (source vs harmonised,
or source vs merged multicomponent database).

Grid: x(B) = 0.01..0.99 (step 0.02), T = 800..T_max (step 50 K). For each point
the stable phase set is compared; for the named Laves phase the composition
range it takes at each temperature (single-phase or as one phase of a
two-phase equilibrium) is compared as well.

Usage: python compare_binary.py db_ref.tdb db_new.tdb A B [laves_phase] [T_max] [OLD:NEW,...]
The last argument renames phases of the reference database before comparing.
"""
import sys
import warnings

import numpy as np
from pycalphad import Database, equilibrium, variables as v

warnings.filterwarnings("ignore")


def phase_map(db, a, b, temps, xs):
    comps = [a, b, "VA"]
    phases = [p for p in db.phases
              if all(any(s.name in comps for s in sub) for sub in db.phases[p].constituents)
              and all(s.name in comps for sub in db.phases[p].constituents for s in sub
                      if s.name in ("CR", "HF", "MO", "NB", "TA", "TI", "V", "W", "ZR", "VA"))]
    eq = equilibrium(db, comps, phases, {v.T: temps, v.X(b): xs, v.P: 101325, v.N: 1},
                     calc_opts={"pdens": 2000})
    ph = eq.Phase.values.squeeze()        # (nT, nx, vertex)
    xph = eq.X.sel(component=b).values.squeeze()
    npm = eq.NP.values.squeeze()
    sets = np.empty(ph.shape[:2], dtype=object)
    lav = {}
    for i in range(ph.shape[0]):
        for j in range(ph.shape[1]):
            names = sorted({n for n, f in zip(ph[i, j], npm[i, j]) if n and f > 1e-4})
            sets[i, j] = "+".join(names)
            for n, x, f in zip(ph[i, j], xph[i, j], npm[i, j]):
                if n and f > 1e-4:
                    lav.setdefault((n, i), []).append(x)
    return sets, lav


def main(ref, new, a, b, laves=None, tmax=None, alias=""):
    tmax = float(tmax) if tmax else 2600.0
    ren = dict(p.split(":") for p in alias.split(",") if p)
    temps = np.arange(800.0, tmax + 1, 50.0)
    xs = np.round(np.arange(0.01, 1.0, 0.02), 4)
    s1, l1 = phase_map(Database(ref), a, b, temps, xs)
    for o, n in ren.items():
        s1 = np.vectorize(lambda z: "+".join(sorted(n if q == o else q for q in z.split("+"))) if z else z, otypes=[object])(s1)
        l1 = {((n if k[0] == o else k[0]), k[1]): val for k, val in l1.items()}
    s2, l2 = phase_map(Database(new), a, b, temps, xs)
    agree = (s1 == s2)
    print(f"{a}-{b}: phase sets agree at {agree.sum()}/{agree.size} grid points "
          f"({100 * agree.mean():.1f}%)")
    bad = [(temps[i], xs[j], s1[i, j], s2[i, j]) for i, j in zip(*np.where(~agree))]
    for t, x, p, q in bad[:15]:
        print(f"   T={t:.0f} x({b})={x:.2f}: {p}  ->  {q}")
    if len(bad) > 15:
        print(f"   ... {len(bad) - 15} more")
    if laves and laves != "-":
        dmax = 0.0
        for i, t in enumerate(temps):
            r1, r2 = l1.get((laves, i)), l2.get((laves, i))
            if r1 is None and r2 is None:
                continue
            if (r1 is None) != (r2 is None):
                print(f"   {laves} present in only one database at {t:.0f} K")
                continue
            d = max(abs(min(r1) - min(r2)), abs(max(r1) - max(r2)))
            dmax = max(dmax, d)
            if i % 4 == 0:
                print(f"   {t:.0f} K {laves} x({b}) range: ref {min(r1):.3f}-{max(r1):.3f}  "
                      f"new {min(r2):.3f}-{max(r2):.3f}")
        print(f"   max shift of {laves} composition limits: {dmax:.3f}")
    return agree.mean()


if __name__ == "__main__":
    main(*sys.argv[1:])
