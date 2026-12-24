"""
DFT inputs for the C14 Laves phase (P6_3/mmc, 12 atoms) of Al-Cr-Ta: Ta on 4f, the small atoms on 2a and 6h.

    python make_laves_c14.py OUT_DIR PSEUDO_DIR

Cr2Ta, Al on 2a (a quarter of the small site), Al on 6h (three quarters), Al2Ta. Volume from the C15 cells, ideal c/a; the free coordinates are relaxed, the remaining pressure is corrected in the evaluation.
"""
import os
import sys

import numpy as np

from make_inputs import MASS, PP

CELLS = {"Cr8Ta4_C14": ("Cr", "Cr", 6.917), "Al2Cr6Ta4_C14": ("Al", "Cr", 6.99), "Al6Cr2Ta4_C14": ("Cr", "Al", 7.15), "Al8Ta4_C14": ("Al", "Al", 7.225)}   # atom on 2a, on 6h, equivalent cubic a
out, pp = sys.argv[1:3]
z, x = 1 / 16, 5 / 6
TA = [(1 / 3, 2 / 3, z), (2 / 3, 1 / 3, z + .5), (2 / 3, 1 / 3, -z), (1 / 3, 2 / 3, .5 - z)]
A2 = [(0, 0, 0), (0, 0, .5)]
H6 = [(x, 2 * x, .25), (-2 * x, -x, .25), (x, -x, .25), (-x, -2 * x, .75), (2 * x, x, .75), (-x, x, .75)]
for name, (p, q, a3) in CELLS.items():
    a = a3 / 2 ** .5
    c = a * (8 / 3) ** .5
    L = np.array([[a, 0, 0], [-a / 2, a * 3 ** .5 / 2, 0], [0, 0, c]])
    atoms = [("Ta", r) for r in TA] + [(p, r) for r in A2] + [(q, r) for r in H6]
    d = min(np.linalg.norm((np.array(r) - s + np.array(t)) @ L) for i, (_, r) in enumerate(atoms) for _, s in atoms[:i] for t in np.ndindex(3, 3, 3) for t in [np.array(t) - 1])
    assert abs(d - a / 2) < 1e-6, d                      # shortest distance of the ideal structure
    sp = sorted({e for e, _ in atoms})
    with open(os.path.join(out, name + ".in"), "w") as g:
        g.write(f"&control\n  calculation='relax'\n  prefix='{name}'\n  pseudo_dir='{pp}'\n  outdir='./tmp_{name}'\n  tprnfor=.true.\n  tstress=.true.\n  etot_conv_thr=1e-4\n  forc_conv_thr=1e-3\n/\n"
                f"&system\n  ibrav=0\n  nat=12\n  ntyp={len(sp)}\n  ecutwfc=60\n  ecutrho=650\n  occupations='smearing'\n  smearing='mv'\n  degauss=0.02\n/\n"
                "&electrons\n  conv_thr=1e-7\n  mixing_beta=0.4\n/\n&ions\n/\nATOMIC_SPECIES\n" + "".join(f"  {s} {MASS[s]} {PP[s]}\n" for s in sp)
                + "CELL_PARAMETERS angstrom\n" + "".join("  " + " ".join(f"{q:.8f}" for q in r) + "\n" for r in L)
                + "ATOMIC_POSITIONS crystal\n" + "".join(f"  {s} " + " ".join(f"{q % 1:.8f}" for q in r) + "\n" for s, r in atoms)
                + "K_POINTS automatic\n  8 8 5 0 0 0\n")
