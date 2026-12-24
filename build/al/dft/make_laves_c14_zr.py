"""
DFT inputs for the C14 Laves phase (P6_3/mmc, 12 atoms) of Al-V-Zr and Al-Mo-Zr: Zr on 4f, the small atoms on 2a and 6h.

    python make_laves_c14_zr.py OUT_DIR PSEUDO_DIR

V2Zr and Mo2Zr, Al on 2a (a quarter of the small site), Al on 6h (three quarters), Al2Zr. Volume between those of the measured binaries, ideal c/a; the free coordinates are relaxed, the remaining pressure is corrected in the evaluation.
"""
import os
import sys

import numpy as np

from make_inputs import MASS, PP

CELLS = {"Al6V2Zr4_C14": ("V", "Al", 7.49), "Al2V6Zr4_C14": ("Al", "V", 7.41), "V8Zr4_C14": ("V", "V", 7.38), "Al8Zr4_C14": ("Al", "Al", 7.50), "Mo8Zr4_C14": ("Mo", "Mo", 7.60), "Al2Mo6Zr4_C14": ("Al", "Mo", 7.57), "Al6Mo2Zr4_C14": ("Mo", "Al", 7.52)}   # atom on 2a, on 6h, equivalent cubic a
out, pp = sys.argv[1:3]
z, x = 1 / 16, 5 / 6
BIG = [(1 / 3, 2 / 3, z), (2 / 3, 1 / 3, z + .5), (2 / 3, 1 / 3, -z), (1 / 3, 2 / 3, .5 - z)]
A2 = [(0, 0, 0), (0, 0, .5)]
H6 = [(x, 2 * x, .25), (-2 * x, -x, .25), (x, -x, .25), (-x, -2 * x, .75), (2 * x, x, .75), (-x, x, .75)]
for name, (p, q, a3) in CELLS.items():
    a = a3 / 2 ** .5
    c = a * (8 / 3) ** .5
    L = np.array([[a, 0, 0], [-a / 2, a * 3 ** .5 / 2, 0], [0, 0, c]])
    atoms = [("Zr", r) for r in BIG] + [(p, r) for r in A2] + [(q, r) for r in H6]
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
