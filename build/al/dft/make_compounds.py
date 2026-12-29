"""
DFT inputs for Al-X compounds, as a check of the assessments: fcc Al, D0_22 Al3X and sigma X2Al (X on 4f, 8i1 and 8j; Al on 2a and 8i2 = the endmember AL:X:X of SIGMA_D8B).

    python make_compounds.py OUT_DIR PSEUDO_DIR

Measured lattice parameters, internal positions of the prototypes (sigma: relaxed only by symmetry-fixed CrFe values), one self-consistent calculation each.
"""
import os
import sys

import numpy as np

from make_inputs import MASS, PP

D022 = {"Ti": (3.846, 8.594), "Nb": (3.845, 8.601), "Ta": (3.839, 8.535)}
SIGMA = {"Nb": (9.943, 5.186), "Ta": (9.864, 5.215)}
# (metal on 4f, metal on 8i1 and 8j); the two mixed cells (AL:NB:TA and AL:TA:NB of SIGMA_D8B) have the mean lattice parameters, weighted with the sites
SIGMA_CELLS = {"Nb2Al_sigma": ("Nb", "Nb"), "Ta2Al_sigma": ("Ta", "Ta"), "Al10Nb4Ta16_sigma": ("Nb", "Ta"), "Al10Ta4Nb16_sigma": ("Ta", "Nb")}


def p42mnm(x, y, z):
    ops = [(x, y, z), (-x, -y, z), (-y + .5, x + .5, z + .5), (y + .5, -x + .5, z + .5), (-x + .5, y + .5, -z + .5), (x + .5, -y + .5, -z + .5), (y, x, -z), (-y, -x, -z)]
    ops += [tuple(-q for q in o) for o in ops]
    out = []
    for o in ops:
        q = np.round(np.array(o) % 1, 6) % 1
        if not any(np.allclose(q, r, atol=1e-5) for r in out):
            out.append(q)
    return out


def write(path, name, cell, atoms, pp, k):
    sp = sorted({a for a, _ in atoms})
    with open(path, "w") as g:
        g.write(f"&control\n  calculation='scf'\n  prefix='{name}'\n  pseudo_dir='{pp}'\n  outdir='./tmp_{name}'\n  tprnfor=.true.\n  tstress=.true.\n/\n"
                f"&system\n  ibrav=0\n  nat={len(atoms)}\n  ntyp={len(sp)}\n  ecutwfc=60\n  ecutrho=650\n  occupations='smearing'\n  smearing='mv'\n  degauss=0.02\n/\n"
                "&electrons\n  conv_thr=1e-7\n  mixing_beta=0.4\n/\nATOMIC_SPECIES\n" + "".join(f"  {s} {MASS[s]} {PP[s]}\n" for s in sp)
                + "CELL_PARAMETERS angstrom\n" + "".join("  " + " ".join(f"{q:.8f}" for q in r) + "\n" for r in cell)
                + "ATOMIC_POSITIONS crystal\n" + "".join(f"  {s} " + " ".join(f"{q:.8f}" for q in r) + "\n" for s, r in atoms)
                + "K_POINTS automatic\n  " + " ".join(map(str, k)) + " 0 0 0\n")


out, pp = sys.argv[1:3]
a = 4.04
write(os.path.join(out, "Al_fcc.in"), "Al_fcc", np.array([[0, .5, .5], [.5, 0, .5], [.5, .5, 0]]) * a, [("Al", (0, 0, 0))], pp, (18, 18, 18))
for x, (a, c) in D022.items():
    L = np.array([[-.5, .5, .5], [.5, -.5, .5], [.5, .5, -.5]]) * np.array([a, a, c])
    cart = [(x, (0, 0, 0)), ("Al", (0, 0, .5)), ("Al", (0, .5, .25)), ("Al", (.5, 0, .25))]
    write(os.path.join(out, f"Al3{x}_D022.in"), f"Al3{x}_D022", L, [(s, (np.array(r) * [a, a, c]) @ np.linalg.inv(L) % 1) for s, r in cart], pp, (10, 10, 10))
for name, (x, y) in SIGMA_CELLS.items():
    a, c = (round((4 * p + 16 * q) / 20, 4) for p, q in zip(SIGMA[x], SIGMA[y]))
    sites = [("Al", (0, 0, 0)), (x, (.3986, .3986, 0)), (y, (.4635, .1312, 0)), ("Al", (.7393, .0661, 0)), (y, (.1827, .1827, .2520))]
    atoms = [(s, r) for s, w in sites for r in p42mnm(*w)]
    assert len(atoms) == 30 and sum(s == "Al" for s, _ in atoms) == 10
    pos = np.array([r for _, r in atoms])
    d = min(np.linalg.norm(((pos[i] - pos[j] + .5) % 1 - .5) * [a, a, c]) for i in range(30) for j in range(i))
    print(name, "shortest distance %.2f A" % d)
    write(os.path.join(out, f"{name}.in"), name, np.diag([a, a, c]), atoms, pp, (2, 2, 4))
