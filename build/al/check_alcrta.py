"""
Al-Cr-Ta: stable phases on a grid and the composition range of the Laves phases, without any fit.   python check_alcrta.py DB.tdb T [STEP]

To compare with Wang et al., J. Phase Equilib. Diffus. 42 (2021) 107 (1273 and 1473 K): hexagonal Cr2Ta with a large composition range, no ternary compound.
"""
import os
import sys
from collections import Counter

from pycalphad import Database

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "test"))
from robust import robust_eq  # noqa: E402

db, T, step = Database(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3]) if len(sys.argv) > 3 else 10
print("section with 33.3 at.% Ta")
for al in range(0, 67, max(step // 2, 4)):
    res, _ = robust_eq(db, {e: x for e, x in (("Al", al), ("Cr", 66.7 - al), ("Ta", 33.3)) if x > 0}, T)
    print(f"  Al {al}:", " + ".join(f"{100 * f:.0f} % {p} (Al {c.get('Al', 0):.1f} Cr {c.get('Cr', 0):.1f})" for p, f, c, _ in res), flush=True)
seen, lav = Counter(), {}
for al in range(step, 100, step):
    for ta in range(step, 100 - al, step):
        res, _ = robust_eq(db, {"Al": al, "Ta": ta, "Cr": 100 - al - ta}, T)
        seen[" + ".join(sorted(p for p, f, *_ in res if f > .005))] += 1
        for p, f, c, _ in res:
            if "LAVES" in p:
                lav.setdefault(p, []).append(c)
print("\nphase sets on the grid:", *(f"{n:4d} {k}" for k, n in seen.most_common()), sep="\n  ")
for p, c in lav.items():
    print(p, {e: (round(min(q[e] for q in c), 1), round(max(q[e] for q in c), 1)) for e in ("Al", "Cr", "Ta")})
