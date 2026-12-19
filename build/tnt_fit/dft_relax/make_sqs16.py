"""16-atom bcc SQS for Ti8Nb8 (2x2x2 conventional cell) and Quantum ESPRESSO inputs.

The SQS minimises the deviation of the pair correlations of the first three neighbour
shells from the random alloy (0 for x = 0.5), by exhaustive search over the 12870
configurations, keeping the first best found. Writes sqs16_TiNb.csv (fractional positions) and
the pw.x inputs:
  Ti16 / Nb16          bcc elements in the same 16-atom cell (volume relaxed)
  TiNb_vol             Ti8Nb8, cell volume only (ions fixed at ideal bcc sites)   Marker scheme 1
  TiNb_volshape        Ti8Nb8, volume and shape (ions fixed)                      Marker scheme 2
  TiNb_full            Ti8Nb8, volume, shape and ions                             Marker scheme 3 / ML_RHEAs
PBE PAW (PSlibrary 1.0.0), 55/580 Ry, Marzari-Vanderbilt 0.01 Ry, 4x4x4 k-points.
Usage: python make_sqs16.py OUTDIR
"""
import itertools
import os
import sys

import numpy as np

A0 = 3.28  # starting bcc lattice parameter (Angstrom), between Ti and Nb


def sites():
    base = [(0, 0, 0), (0.5, 0.5, 0.5)]
    return np.array([[(i + b[0]) / 2, (j + b[1]) / 2, (k + b[2]) / 2]
                     for i in range(2) for j in range(2) for k in range(2) for b in base])


def shells(pos, n=3):
    d = pos[:, None, :] - pos[None, :, :]
    d -= np.round(d)
    r = np.linalg.norm(d * 2, axis=-1)  # in units of a (cell is 2a)
    vals = sorted(set(np.round(r[r > 1e-6], 4)))[:n]
    return [np.isclose(r, s, atol=1e-3) for s in vals], vals


def best_sqs(pos):
    masks, vals = shells(pos)
    best, cfg = 1e9, None
    for occ in itertools.combinations(range(16), 8):
        s = -np.ones(16); s[list(occ)] = 1
        if s[0] != 1:
            continue  # symmetry: fix the first site
        corr = [float((s[:, None] * s[None, :])[m].sum() / m.sum()) for m in masks]
        err = sum(c * c for c in corr)
        if err < best - 1e-9:
            best, cfg, cbest = err, s.copy(), corr
    return cfg, cbest, vals


def pw_input(name, species, pos, calc, dofree, fix_ions, k=4):
    pseudo = {"Ti": "Ti.pbe-spn-kjpaw_psl.1.0.0.UPF", "Nb": "Nb.pbe-spn-kjpaw_psl.1.0.0.UPF"}
    mass = {"Ti": 47.867, "Nb": 92.906}
    used = sorted(set(species))
    a = 2 * A0
    flag = " 0 0 0" if fix_ions else ""
    cubic = dofree == "volume"   # QE: isotropic expansion only with ibrav=1
    lattice = (f"  ibrav=1\n  celldm(1)={a / 0.52917721:.6f}\n" if cubic else "  ibrav=0\n")
    lines = [f"&control\n  calculation='{calc}'\n  prefix='{name}'\n  pseudo_dir='PSEUDO_DIR'\n  outdir='./tmp_{name}'\n"
             f"  etot_conv_thr=1e-5\n  forc_conv_thr=1e-3\n  tprnfor=.true.\n  tstress=.true.\n/",
             f"&system\n{lattice}  nat=16\n  ntyp={len(used)}\n  ecutwfc=55\n  ecutrho=580\n"
             f"  occupations='smearing'\n  smearing='mv'\n  degauss=0.01\n/",
             "&electrons\n  conv_thr=1e-8\n  mixing_beta=0.3\n/",
             "&ions\n  ion_dynamics='bfgs'\n/",
             f"&cell\n  cell_dynamics='bfgs'\n  cell_dofree='{"ibrav" if dofree == "volume" else dofree}'\n  press_conv_thr=0.5\n/",
             "ATOMIC_SPECIES"] + [f"  {e} {mass[e]} {pseudo[e]}" for e in used] + \
            ([] if cubic else [f"CELL_PARAMETERS angstrom\n  {a:.6f} 0 0\n  0 {a:.6f} 0\n  0 0 {a:.6f}"]) + \
            ["ATOMIC_POSITIONS crystal"] + \
            [f"  {e} {p[0]:.6f} {p[1]:.6f} {p[2]:.6f}{flag}" for e, p in zip(species, pos)] + \
            [f"K_POINTS automatic\n  {k} {k} {k} 0 0 0"]
    return "\n".join(lines) + "\n"


def main(out):
    os.makedirs(out, exist_ok=True)
    pos = sites()
    cfg, corr, vals = best_sqs(pos)
    sp = ["Ti" if c > 0 else "Nb" for c in cfg]
    with open(os.path.join(out, "sqs16_TiNb.csv"), "w") as f:
        f.write(f"# pair correlations shells {vals} (units of a): {[round(c, 3) for c in corr]}\nspecies,x,y,z\n")
        for e, p in zip(sp, pos):
            f.write(f"{e},{p[0]},{p[1]},{p[2]}\n")
    print("correlations", vals, corr)
    jobs = {"Ti16": (["Ti"] * 16, "vc-relax", "volume", True), "Nb16": (["Nb"] * 16, "vc-relax", "volume", True),
            "TiNb_vol": (sp, "vc-relax", "volume", True), "TiNb_volshape": (sp, "vc-relax", "all", True),
            "TiNb_full": (sp, "vc-relax", "all", False)}
    for name, (species, calc, dofree, fix) in jobs.items():
        with open(os.path.join(out, f"{name}.in"), "w") as f:
            f.write(pw_input(name, species, pos, calc, dofree, fix))


if __name__ == "__main__":
    main(sys.argv[1])
