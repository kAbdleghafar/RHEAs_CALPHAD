"""
DFT inputs for Al on the small site of the C15 Laves phases (6 atoms): Al2X, and the ordered half-filled cells M2Al2X2 = (M,Al)2X with M = Cr, V; quarter cells Cr3AlTa2 and CrAl3Ta2.

    python make_laves_al.py OUT_DIR PSEUDO_DIR

One self-consistent calculation each at an estimated lattice parameter (Al2Nb, Al2Ta, M2Al2Nb2: second estimate from the pressure of a first run); laves_al_eval.py corrects the remaining pressure.
"""
import os
import sys

import numpy as np

from make_inputs import MASS, PP

A2X = {"Zr": 7.62, "Hf": 7.57, "Nb": 7.284, "Ta": 7.248, "Ti": 7.33, "V": 7.12}
HALF = {("Cr", "Nb"): 7.064, ("V", "Nb"): 7.21, ("Cr", "Zr"): 7.40, ("V", "Zr"): 7.52, ("Cr", "Ti"): 7.12, ("Cr", "Ta"): 7.07}
QUARTER = {("Cr", 3, "Ta"): 6.99, ("Cr", 1, "Ta"): 7.15}                    # M(n)Al(4-n)X2: is one regular interaction enough?
SMALL = [(5 / 8, 5 / 8, 5 / 8), (5 / 8, 7 / 8, 7 / 8), (7 / 8, 5 / 8, 7 / 8), (7 / 8, 7 / 8, 5 / 8)]
out, pp = sys.argv[1:3]
L = np.array([[0, .5, .5], [.5, 0, .5], [.5, .5, 0]])
for name, a, small, x in [(f"Al2{x}_C15", a, ["Al"] * 4, x) for x, a in A2X.items()] + [(f"{m}2Al2{x}2_C15", a, [m, m, "Al", "Al"], x) for (m, x), a in HALF.items()] \
        + [(f"{m}{n}Al{4 - n}{x}2_C15", a, [m] * n + ["Al"] * (4 - n), x) for (m, n, x), a in QUARTER.items()]:
    atoms = [(x, (0, 0, 0)), (x, (.25, .25, .25))] + list(zip(small, SMALL))
    sp = sorted({e for e, _ in atoms})
    with open(os.path.join(out, name + ".in"), "w") as g:
        g.write(f"&control\n  calculation='scf'\n  prefix='{name}'\n  pseudo_dir='{pp}'\n  outdir='./tmp_{name}'\n  tprnfor=.true.\n  tstress=.true.\n/\n"
                f"&system\n  ibrav=0\n  nat=6\n  ntyp={len(sp)}\n  ecutwfc=60\n  ecutrho=650\n  occupations='smearing'\n  smearing='mv'\n  degauss=0.02\n/\n"
                "&electrons\n  conv_thr=1e-7\n  mixing_beta=0.4\n/\nATOMIC_SPECIES\n" + "".join(f"  {s} {MASS[s]} {PP[s]}\n" for s in sp)
                + "CELL_PARAMETERS angstrom\n" + "".join("  " + " ".join(f"{q:.8f}" for q in r) + "\n" for r in L * a)
                + "ATOMIC_POSITIONS crystal\n" + "".join(f"  {s} " + " ".join(f"{q:.8f}" for q in np.array(r) @ np.linalg.inv(L)) + "\n" for s, r in atoms)
                + "K_POINTS automatic\n  8 8 8 0 0 0\n")
