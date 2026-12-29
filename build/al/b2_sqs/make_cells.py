"""
Inputs of the 16-atom cells of README.md.      python make_cells.py OUT_DIR PSEUDO_DIR X N_AL [K] [scf|relax]       X = Nb, Ta, Mo; N_AL = 4 or 6 atoms of Al of 16 (8 Ti, rest X)
All arrangements of one sublattice (8 sites) are enumerated; pairs along <100> (2nd shell) and <110> (3rd shell) are compared with the random alloy, the best ones are taken.
"""
import itertools
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "dft"))
from make_inputs import MASS, PP  # noqa: E402

SC = list(itertools.product((0, 1), repeat=3))
PAIRS = {d: [(i, j) for i in range(8) for j in range(i) if sum(a != b for a, b in zip(SC[i], SC[j])) == d] for d in (1, 2, 3)}
# volume per atom of the B2 states, A^3: Vegard with the calculated bcc volumes; only the start, the pressure is corrected in the evaluation
V = {"Ti": 17.1, "Al": 16.5, "Nb": 18.1, "Ta": 18.2, "Mo": 15.8}


def arrangements(n):
    """all distinct occupations of one sublattice with n = {element: number}, sorted by the distance from the random alloy"""
    els = sorted(n)
    x = {e: n[e] / 8 for e in els}
    out = {}
    for t in itertools.product(els, repeat=8):
        if any(t.count(e) != n[e] for e in els):
            continue
        c = []
        for d in (1, 2, 3):
            for a, b in itertools.combinations_with_replacement(els, 2):
                c.append(sum({t[i], t[j]} == {a, b} for i, j in PAIRS[d]) / len(PAIRS[d]))
        out.setdefault(tuple(np.round(c, 6)), t)       # arrangements with the same pair numbers count as one
    ideal = [(1 if a == b else 2) * x[a] * x[b] for a, b in itertools.combinations_with_replacement(els, 2)]
    w = np.repeat([6, 12, 8], len(ideal))              # neighbours in the shells 2, 3 and 5
    return sorted(((float(np.sum(w * (np.array(c) - np.tile(ideal, 3)) ** 2)), t) for c, t in out.items()))


def cells(x, nal):
    a2 = arrangements({"Ti": 4, "Al": nal // 2, x: (8 - nal) // 2})
    b2 = arrangements({"Al": nal, x: 8 - nal})
    r = {}
    for k, (i, j) in enumerate(((0, 1), (2, 3), (4, 5))):
        r[f"A2_{k + 1}"] = (a2[i][1], a2[j][1], a2[i][0] + a2[j][0])
    for k in range(2):
        r[f"B2_{k + 1}"] = (("Ti",) * 8, b2[k][1], b2[k][0])
    return r


if __name__ == "__main__":
    out, pp, x, nal = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4])
    k = sys.argv[5] if len(sys.argv) > 5 else "4 1"
    calc = sys.argv[6] if len(sys.argv) > 6 else "scf"
    os.makedirs(out, exist_ok=True)
    v = (8 * V["Ti"] + nal * V["Al"] + (8 - nal) * V[x]) / 16
    a = (16 * v) ** (1 / 3) / .529177
    for name, (s1, s2, q) in cells(x, nal).items():
        n = f"Ti8Al{nal}{x}{8 - nal}_{name}"
        pos = "\n".join(f"  {e} " + " ".join(f"{(c + o) / 2:.6f}" for c in p) for s, o in ((s1, 0), (s2, .5)) for e, p in zip(s, SC))
        kn, ks = k.split()
        with open(os.path.join(out, n + ".in"), "w") as f:
            f.write(f"""&control
  calculation='{calc}'
  prefix='{n}'
  pseudo_dir='{pp}'
  outdir='./tmp_{n}'
  tprnfor=.true.
  tstress=.true.
  forc_conv_thr=2e-3
  etot_conv_thr=1e-4
/
&system
  ibrav=1
  celldm(1)={a:.5f}
  nat=16
  ntyp=3
  ecutwfc=45
  ecutrho=360
  occupations='smearing'
  smearing='mv'
  degauss=0.02
/
&electrons
  conv_thr=1e-6
  mixing_beta=0.7
/
&ions
/
ATOMIC_SPECIES
""" + "".join(f"  {e} {MASS[e]} {PP[e]}\n" for e in ("Ti", "Al", x)) + f"""ATOMIC_POSITIONS crystal
{pos}
K_POINTS automatic
  {kn} {kn} {kn} {ks} {ks} {ks}
""")
        print(n, f"{q:.2f}", "".join(e[0] for e in s1), "".join(e[0] for e in s2))
