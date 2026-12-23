"""
DFT inputs for the compound Al3Zr5 with Nb, Ta, Ti on the Zr sites.

    python make_al3m5.py OUT_DIR PSEUDO_DIR

Hexagonal D8_8 (P6_3/mcm, 16 atoms, the form identified by Kozlik et al. in the alloys): metal A on 4d, metal B on 6g, Al on 6g; file Al3_A2B3_D88.
hcp Zr, Ti, Hf (measured lattice parameters) for the reference states: X_hcp.
Tetragonal D8_m (I4/mcm, 16 atoms in the primitive cell, the form of the binary): Al3Zr5_D8m.
The volume follows from the measured cell of Al3Zr5 and the atomic volumes of the metals; al3m5_eval.py corrects the remaining pressure.
"""
import os
import sys

import numpy as np

from make_inputs import MASS, PP

VOL = {"Zr": 23.3, "Hf": 22.3, "Nb": 18.0, "Ta": 18.0, "Ti": 17.6}      # A^3 per atom of the element
A, C = 8.184, 5.702                                             # Al3Zr5, D8_8


def write(path, name, cell, atoms, pp, k):
    sp = sorted({a for a, _ in atoms})
    with open(path, "w") as g:
        g.write(f"&control\n  calculation='scf'\n  prefix='{name}'\n  pseudo_dir='{pp}'\n  outdir='./tmp_{name}'\n  tprnfor=.true.\n  tstress=.true.\n/\n"
                f"&system\n  ibrav=0\n  nat={len(atoms)}\n  ntyp={len(sp)}\n  ecutwfc=60\n  ecutrho=650\n  occupations='smearing'\n  smearing='mv'\n  degauss=0.02\n/\n"
                "&electrons\n  conv_thr=1e-6\n  mixing_beta=0.4\n/\nATOMIC_SPECIES\n" + "".join(f"  {s} {MASS[s]} {PP[s]}\n" for s in sp)
                + "CELL_PARAMETERS angstrom\n" + "".join("  " + " ".join(f"{q:.10f}" for q in r) + "\n" for r in cell)
                + "ATOMIC_POSITIONS crystal\n" + "".join(f"  {s} " + " ".join(f"{q:.10f}" for q in r) + "\n" for s, r in atoms)
                + "K_POINTS automatic\n  " + " ".join(map(str, k)) + " 0 0 0\n")


out, pp = sys.argv[1:3]
x, y = .2360, .5990
g6 = lambda q: [(q, 0, .25), (0, q, .25), (-q, -q, .25), (-q, 0, .75), (0, -q, .75), (q, q, .75)]
d4 = [(1 / 3, 2 / 3, 0), (2 / 3, 1 / 3, 0), (2 / 3, 1 / 3, .5), (1 / 3, 2 / 3, .5)]
for a, b in [("Zr", "Zr")] + [p for e in ("Nb", "Ta", "Ti", "Hf") for p in ((e, "Zr"), ("Zr", e), (e, e))]:
    v0 = A * A * C * np.sqrt(3) / 2
    s = ((v0 - 4 * (VOL["Zr"] - VOL[a]) - 6 * (VOL["Zr"] - VOL[b])) / v0) ** (1 / 3)
    cell = np.array([[1, 0, 0], [-.5, np.sqrt(3) / 2, 0], [0, 0, C / A]]) * A * s
    atoms = [(e, tuple(np.array(r, float) % 1)) for e, w in ((a, d4), (b, g6(x)), ("Al", g6(y))) for r in w]
    n = f"Al3_{a}2{b}3_D88"
    f = np.array([r for _, r in atoms])
    dist = min(np.linalg.norm((((f[i] - f[j] + .5) % 1) - .5) @ cell) for i in range(16) for j in range(i))
    print(n, "shortest distance %.2f A" % dist)
    write(os.path.join(out, n + ".in"), n, cell, atoms, pp, (4, 4, 6))
# D8_m, body-centred
a, c = 11.049, 5.396
u, v, w = .074, .223, .1659
base = [("Al", (0, 0, .25)), ("Al", (0, 0, .75)), ("Zr", (0, .5, .25)), ("Zr", (.5, 0, .25))]
base += [("Al", r) for r in ((w, w + .5, 0), (-w, -w + .5, 0), (-w + .5, w, 0), (w + .5, -w, 0))]
base += [("Zr", r) for r in ((u, v, 0), (-u, -v, 0), (-v, u, 0), (v, -u, 0), (-u, v, .5), (u, -v, .5), (v, u, .5), (-v, -u, .5))]
L = np.array([[-.5, .5, .5], [.5, -.5, .5], [.5, .5, -.5]]) * np.array([a, a, c])
atoms = [(e, tuple((np.array(r) * [a, a, c]) @ np.linalg.inv(L) % 1)) for e, r in base]
f = np.array([r for _, r in atoms])
img = [np.array(t) for t in np.ndindex(3, 3, 3)]
print("Al3Zr5_D8m shortest distance %.2f A" % min(np.linalg.norm((f[i] - f[j] + t - 1) @ L) for i in range(16) for j in range(i) for t in img))
write(os.path.join(out, "Al3Zr5_D8m.in"), "Al3Zr5_D8m", L, atoms, pp, (4, 4, 4))
for e, a, c in (("Zr", 3.232, 5.147), ("Ti", 2.951, 4.684), ("Hf", 3.195, 5.051)):
    write(os.path.join(out, f"{e}_hcp.in"), f"{e}_hcp", np.array([[a, 0, 0], [-a / 2, a * np.sqrt(3) / 2, 0], [0, 0, c]]), [(e, (1 / 3, 2 / 3, .25)), (e, (2 / 3, 1 / 3, .75))], pp, (14, 14, 9))
