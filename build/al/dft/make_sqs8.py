"""
Eight-atom special quasirandom structure (SQS) of bcc A4B4, as a direct check of the two-shell estimate of the disordered bcc energy.

    python make_sqs8.py OUT_DIR PSEUDO_DIR [X ...]        (default X: Ti Nb Ta)

All eight-atom supercells of the bcc lattice with four Al atoms are enumerated. The one kept has the pair correlations closest to zero in shells 1 to 5 (weights = number of
neighbours / shell number), then the smallest nearest-neighbour triangle (1-1-2) and tetrahedron correlations, then the most compact cell. Ideal lattice positions; the lattice
parameter is that of the mean volume of the B2 and B32 cells (results.csv). One self-consistent calculation with the k-point density of the
four-atom cells (about 2000 points x atoms). The second-shell correlation left over (-1/3) is corrected with the pair model in collect.py.
"""
import itertools
import os
import sys

import numpy as np
import pandas as pd

from make_inputs import MASS, PP

HERE = os.path.dirname(os.path.abspath(__file__))
P = np.array([[-.5, .5, .5], [.5, -.5, .5], [.5, .5, -.5]])      # primitive bcc vectors, units of a
R = np.array([r for r in itertools.product(np.arange(-2.5, 2.51, .5), repeat=3) if abs(np.ptp(np.array(r) % 1)) < 1e-9])
D2 = (R ** 2).sum(1)
SHELL = [R[np.isclose(D2, d)] for d in (0.75, 1, 2, 2.75, 3)]
TRI = [((.5, .5, .5), q) for q in ((1, 0, 0), (0, 1, 0), (0, 0, 1))]
OPS = [np.array([[s[i] if p[i] == j else 0 for j in range(3)] for i in range(3)]) for p in itertools.permutations(range(3)) for s in itertools.product((1, -1), repeat=3)]


def hnf(n):
    for a in range(1, n + 1):
        for c in range(1, n // a + 1):
            if n % (a * c) == 0:
                f = n // (a * c)
                for b, d, e in itertools.product(range(c), range(f), range(f)):
                    yield np.array([[a, 0, 0], [b, c, 0], [d, e, f]])


def reduce(L):
    L = L.copy()
    while True:
        best = min(((np.linalg.norm(L[i] + s * L[j]) - np.linalg.norm(L[i]), i, j, s) for i in range(3) for j in range(3) if i != j for s in (1, -1)))
        if best[0] > -1e-9:
            return L
        L[best[1]] += best[3] * L[best[2]]


def search():
    out = []
    for H in hnf(8):
        L = reduce(H @ P)
        inv = np.linalg.inv(L)
        pts = [np.array(q) @ P for q in itertools.product(range(8), repeat=3)]
        sites = []
        key = lambda r: tuple(np.round((r @ inv) % 1, 6) % 1)
        index = {}
        for p in pts:
            if key(p) not in index:
                index[key(p)] = len(sites)
                sites.append(p)
        assert len(sites) == 8
        nb = [np.array([[index[key(s + r)] for r in sh] for s in sites]) for sh in SHELL]
        tri = [(np.array([index[key(s + o @ np.array(a))] for s in sites]), np.array([index[key(s + o @ np.array(b))] for s in sites])) for a, b in TRI for o in OPS]
        tet = [tuple(np.array([index[key(s + o @ np.array(v))] for s in sites]) for v in ((.5, .5, .5), (.5, .5, -.5), (1, 0, 0))) for o in OPS]
        for c in itertools.combinations(range(1, 8), 4):
            z = np.ones(8)
            z[list(c)] = -1
            pc = [float((z[:, None] * z[n]).mean()) for n in nb]
            w = sum(abs(q) * len(sh) / (k + 1) for k, (q, sh) in enumerate(zip(pc, SHELL)))
            t3 = abs(np.mean([(z * z[a] * z[b]).mean() for a, b in tri]))
            t4 = abs(np.mean([(z * z[a] * z[b] * z[d]).mean() for a, b, d in tet]))
            out.append((round(w, 6), round(t3 + t4, 6), round(float(np.linalg.norm(L, axis=1).max()), 4), L, np.array(sites), z, pc, t3, t4))
    out.sort(key=lambda q: q[:3])
    return out[0]


def main(out, pp, xs):
    _, _, _, L, S, z, pc, t3, t4 = search()
    print("cell (units of a):\n", L, "\npair correlations, shells 1-5:", np.round(pc, 3), " triangle %.3f tetrahedron %.3f" % (t3, t4))
    v = pd.read_csv(os.path.join(HERE, "results.csv")).set_index("X")
    rec = 2 * np.pi * np.linalg.norm(np.linalg.inv(L).T, axis=1)
    k = np.ceil(9 * rec / (2 * np.pi)).astype(int)
    os.makedirs(out, exist_ok=True)
    for x in xs:
        a = (2 * (v.V_B2[x] + v.V_B32[x]) / 2) ** (1 / 3)
        f = (S @ np.linalg.inv(L)) % 1
        with open(os.path.join(out, f"{x}Al_sqs8.in"), "w") as g:
            g.write(f"""&control
  calculation='scf'
  prefix='{x}Al_sqs8'
  pseudo_dir='{pp}'
  outdir='./tmp_{x}Al_sqs8'
  tprnfor=.true.
  tstress=.true.
/
&system
  ibrav=0
  nat=8
  ntyp=2
  ecutwfc=60
  ecutrho=650
  occupations='smearing'
  smearing='mv'
  degauss=0.02
/
&electrons
  conv_thr=1e-7
  mixing_beta=0.4
/
ATOMIC_SPECIES
  Al {MASS['Al']} {PP['Al']}
  {x} {MASS[x]} {PP[x]}
CELL_PARAMETERS angstrom
""" + "\n".join("  " + " ".join(f"{q:.8f}" for q in r * a) for r in L) + "\nATOMIC_POSITIONS crystal\n"
                    + "\n".join(f"  {'Al' if s > 0 else x} " + " ".join(f"{q:.8f}" for q in r) for r, s in zip(f, z)) + f"\nK_POINTS automatic\n  {k[0]} {k[1]} {k[2]} 0 0 0\n")
    print("k-points", k)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], sys.argv[3:] or ["Ti", "Nb", "Ta"])
