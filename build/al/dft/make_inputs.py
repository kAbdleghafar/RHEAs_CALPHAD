"""
Quantum ESPRESSO inputs for ordered bcc cells of Al with each RHEA9 element (same settings as ../../laves_v/dft/make_inputs.py: PBE, PSlibrary 1.0.0 PAW, 60/650 Ry,
Marzari-Vanderbilt smearing 0.02 Ry, non-magnetic).

    python make_inputs.py OUT_DIR PSEUDO_DIR

  XAl_B2   two atoms, simple cubic, 14 x 14 x 14 k-points
  XAl_B32  four atoms on the diagonal of the 2a x 2a x 2a bcc supercell (fcc cell): X X on (0, 1/4), Al Al on (1/2, 3/4), 8 x 8 x 8
  X3Al     the same cell, X X X on (0, 1/4, 1/2), Al on 3/4 (D0_3), 8 x 8 x 8
Only the volume is free (cubic symmetry fixes the rest), so that the cells stay bcc. References: one-atom bcc cells, 18 x 18 x 18; Al and Mo here, the other
eight elements from ../../laves_v/dft/outputs (same settings). The meshes are equivalent to 14 to 18 points along the axis of the two-atom cubic cell or denser.
"""
import os
import sys

MASS = dict(Al=26.982, Cr=51.996, Hf=178.49, Mo=95.95, Nb=92.906, Ta=180.948, Ti=47.867, V=50.942, W=183.84, Zr=91.224)
PP = {e: f"{e}.pbe-spn-kjpaw_psl.1.0.0.UPF" for e in MASS}
PP.update(Al="Al.pbe-n-kjpaw_psl.1.0.0.UPF", Ta="Ta.pbe-spfn-kjpaw_psl.1.0.0.UPF", V="V.pbe-spnl-kjpaw_psl.1.0.0.UPF")
A = dict(Al=3.24, Cr=2.85, Hf=3.53, Mo=3.16, Nb=3.31, Ta=3.31, Ti=3.25, V=3.00, W=3.18, Zr=3.57)

T = """&control
  calculation='vc-relax'
  prefix='{name}'
  pseudo_dir='{pp}'
  outdir='./tmp_{name}'
  etot_conv_thr=1e-5
  forc_conv_thr=1e-4
/
&system
  ibrav={ibrav}
  celldm(1)={a:.4f}
  nat={nat}
  ntyp={ntyp}
  ecutwfc=60
  ecutrho=650
  occupations='smearing'
  smearing='mv'
  degauss=0.02
/
&electrons
  conv_thr=1e-9
  mixing_beta=0.4
/
&ions
/
&cell
  cell_dofree='ibrav'
  press_conv_thr=0.2
/
ATOMIC_SPECIES
{species}
ATOMIC_POSITIONS alat
{pos}
K_POINTS automatic
  {k} {k} {k} 0 0 0
"""


def write(out, pp, name, sites):
    n = len(sites)
    els = sorted(set(sites), key=list(MASS).index)
    ibrav, scale, step, k = {1: (3, 1, 0, 18), 2: (1, 1, 1 / 2, 14), 4: (2, 2, 1 / 4, 8)}[n]
    a = scale * (sum(A[e] ** 3 for e in sites) / n) ** (1 / 3) / 0.529177
    with open(os.path.join(out, name + ".in"), "w") as f:
        f.write(T.format(name=name, pp=pp, a=a, ibrav=ibrav, nat=n, ntyp=len(els), k=k, species="\n".join(f"  {e} {MASS[e]} {PP[e]}" for e in els),
                         pos="\n".join(f"  {e} {j * step:.6f} {j * step:.6f} {j * step:.6f}" for j, e in enumerate(sites))))


if __name__ == "__main__":
    out, pp = sys.argv[1:]
    os.makedirs(out, exist_ok=True)
    for e in MASS:
        if e in ("Al", "Mo"):
            write(out, pp, f"{e}_bcc", [e])
        if e != "Al":
            write(out, pp, f"{e}Al_B2", [e, "Al"])
            write(out, pp, f"{e}Al_B32", [e, e, "Al", "Al"])
            write(out, pp, f"{e}3Al", [e, e, e, "Al"])
