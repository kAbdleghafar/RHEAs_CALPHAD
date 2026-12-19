"""
24-atom bcc SQS for V16X8 (x = 1/3; 2x2x3 conventional cell) and pw.x inputs, the bcc solid-solution
reference at the composition of the C15 V2X endmembers.

Exhaustive search over the C(24,8) = 735471 configurations for the smallest weighted deviation of the
pair correlations of shells 1-3 from the random alloy ((1-2x)^2 = 1/9 with spins +-1); weights 1, 0.5, 0.25.
Settings as make_inputs.py (PBE PSlibrary PAW, 60/650 Ry, MV 0.02 Ry); full vc-relax (cell and ions),
4x4x3 k-points (6x6x4 was too slow: about 5 h per relaxation on 4 cores).

    python make_sqs24.py OUT_DIR X [X ...]      (e.g. Nb Ti Zr Hf Ta)
"""
import itertools
import os
import sys

import numpy as np

from make_inputs import BOHR, MASS, PP

N = (2, 2, 3)
A_GUESS = dict(Nb=3.12, Ti=3.06, Zr=3.25, Hf=3.22, Ta=3.11)


def sites():
    base = [(0, 0, 0), (0.5, 0.5, 0.5)]
    return np.array([[(i + b[0]) / N[0], (j + b[1]) / N[1], (k + b[2]) / N[2]]
                     for i in range(N[0]) for j in range(N[1]) for k in range(N[2]) for b in base])


def shell_pairs(pos):
    L = np.array(N, float)
    d = pos[:, None, :] - pos[None, :, :]
    d -= np.round(d)
    r = np.sqrt(((d * L) ** 2).sum(-1))  # in units of the conventional a
    out = []
    for target in (np.sqrt(3) / 2, 1.0, np.sqrt(2)):
        i, j = np.where(np.isclose(r, target, atol=1e-6))
        m = i < j
        out.append((i[m], j[m]))
    return out


def search(pos):
    pairs = shell_pairs(pos)
    W = np.array([1.0, 0.5, 0.25])
    best, best_s = None, 1e9
    combos = np.array(list(itertools.combinations(range(24), 8)), dtype=np.int8)
    for chunk in np.array_split(combos, 40):
        s = np.ones((len(chunk), 24))
        np.put_along_axis(s, chunk.astype(int), -1.0, axis=1)  # X = -1, V = +1
        dev = np.zeros(len(chunk))
        for w, (i, j) in zip(W, pairs):
            corr = (s[:, i] * s[:, j]).mean(axis=1)
            dev += w * np.abs(corr - 1 / 9)
        k = int(np.argmin(dev))
        if dev[k] < best_s - 1e-12:
            best_s, best = dev[k], chunk[k].copy()
    corrs = []
    s = np.ones(24)
    s[best.astype(int)] = -1
    for i, j in pairs:
        corrs.append(float((s[i] * s[j]).mean()))
    return sorted(best.astype(int).tolist()), corrs


def main(out, els):
    os.makedirs(out, exist_ok=True)
    pos = sites()
    xs, corrs = search(pos)
    with open(os.path.join(out, "sqs24_V16X8.txt"), "w") as f:
        f.write(f"X sites (0-based): {xs}\npair correlations shells 1-3: {corrs} (random: 0.1111)\n")
    print("X sites", xs, "correlations", np.round(corrs, 4))
    for X in els:
        a = A_GUESS[X]
        name = f"V16{X}8_sqs"
        t = f"""&control
  calculation='vc-relax'
  prefix='{name}'
  pseudo_dir='PSEUDO_DIR'
  outdir='./tmp_{name}'
  etot_conv_thr=1e-4
  forc_conv_thr=1e-3
/
&system
  ibrav=0
  nat=24
  ntyp=2
  ecutwfc=60
  ecutrho=650
  occupations='smearing'
  smearing='mv'
  degauss=0.02
/
&electrons
  conv_thr=1e-8
  mixing_beta=0.2
  mixing_mode='local-TF'
  mixing_ndim=12
/
&ions
/
&cell
  cell_dofree='all'
  press_conv_thr=0.5
/
ATOMIC_SPECIES
  V {MASS['V']} {PP['V']}
  {X} {MASS[X]} {PP[X]}
CELL_PARAMETERS angstrom
  {N[0]*a:.5f} 0 0
  0 {N[1]*a:.5f} 0
  0 0 {N[2]*a:.5f}
ATOMIC_POSITIONS crystal
"""
        for k, p in enumerate(pos):
            t += f"  {X if k in xs else 'V'} {p[0]:.6f} {p[1]:.6f} {p[2]:.6f}\n"
        t += "K_POINTS automatic\n  4 4 3 0 0 0\n"
        with open(os.path.join(out, f"{name}.in"), "w") as f:
            f.write(t)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2:])
