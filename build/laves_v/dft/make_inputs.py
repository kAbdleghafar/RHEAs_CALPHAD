"""
Quantum ESPRESSO inputs for C15 Laves cells and element references (PBE, PSlibrary 1.0.0 PAW).

    python make_inputs.py OUT_DIR

C15 (MgCu2, Fd-3m, origin choice 1), fcc primitive cell of 6 atoms (ibrav=2), positions in alat:
  large-atom site B (8a): (0,0,0), (1/4,1/4,1/4)
  small-atom site A (16d): (5/8,5/8,5/8), (5/8,7/8,7/8), (7/8,5/8,7/8), (7/8,7/8,5/8)
Endmembers A2B keep the C15 symmetry: only the volume is relaxed (cell_dofree='ibrav').
Mixed cells (two species on one site, the single ordered arrangement the primitive cell allows)
are relaxed fully (cell and positions).
References: bcc (ibrav=3) for all nine elements, hcp (ibrav=4) for Ti, Zr, Hf.
Common settings: ecutwfc 60 Ry, ecutrho 650 Ry, Methfessel-Paxton 0.02 Ry, non-magnetic.
"""
import os
import sys

MASS = dict(V=50.942, Nb=92.906, Ta=180.948, Cr=51.996, W=183.84, Ti=47.867, Zr=91.224, Hf=178.49)
PP = dict(V="V.pbe-spnl-kjpaw_psl.1.0.0.UPF", Nb="Nb.pbe-spn-kjpaw_psl.1.0.0.UPF",
          Ta="Ta.pbe-spfn-kjpaw_psl.1.0.0.UPF", Cr="Cr.pbe-spn-kjpaw_psl.1.0.0.UPF",
          W="W.pbe-spn-kjpaw_psl.1.0.0.UPF", Ti="Ti.pbe-spn-kjpaw_psl.1.0.0.UPF",
          Zr="Zr.pbe-spn-kjpaw_psl.1.0.0.UPF", Hf="Hf.pbe-spn-kjpaw_psl.1.0.0.UPF")
BOHR = 0.529177
A_BCC = dict(V=3.00, Nb=3.31, Ta=3.31, Cr=2.85, W=3.17, Ti=3.25, Zr=3.57, Hf=3.53)
HCP = dict(Ti=(2.93, 1.58), Zr=(3.23, 1.60), Hf=(3.19, 1.58))
B_SITES = [(0, 0, 0), (0.25, 0.25, 0.25)]
A_SITES = [(0.625, 0.625, 0.625), (0.625, 0.875, 0.875), (0.875, 0.625, 0.875), (0.875, 0.875, 0.625)]

# name: (A-site species x4, B-site species x2, conventional a guess in Angstrom)
C15 = {
    # assessed compounds (calibration)
    "V2Zr": (["V"] * 4, ["Zr"] * 2, 7.44), "V2Hf": (["V"] * 4, ["Hf"] * 2, 7.38),
    "V2Ta": (["V"] * 4, ["Ta"] * 2, 7.15), "Cr2Ta": (["Cr"] * 4, ["Ta"] * 2, 6.99),
    "Cr2Nb": (["Cr"] * 4, ["Nb"] * 2, 6.99), "Cr2Zr": (["Cr"] * 4, ["Zr"] * 2, 7.21),
    "Cr2Hf": (["Cr"] * 4, ["Hf"] * 2, 7.15), "Cr2Ti": (["Cr"] * 4, ["Ti"] * 2, 6.94),
    "W2Hf": (["W"] * 4, ["Hf"] * 2, 7.59), "W2Zr": (["W"] * 4, ["Zr"] * 2, 7.61),
    # estimated in RHEA9 (+60000 J/mol-formula)
    "V2Nb": (["V"] * 4, ["Nb"] * 2, 7.20), "V2Ti": (["V"] * 4, ["Ti"] * 2, 7.10),
    "W2Ta": (["W"] * 4, ["Ta"] * 2, 7.30), "W2Nb": (["W"] * 4, ["Nb"] * 2, 7.30),
    "Cr2W": (["Cr"] * 4, ["W"] * 2, 7.00), "V2W": (["V"] * 4, ["W"] * 2, 7.10),
    # mixed large site (ordered B1B2 on the diamond sublattice)
    "V4ZrNb": (["V"] * 4, ["Zr", "Nb"], 7.32), "V4ZrTi": (["V"] * 4, ["Zr", "Ti"], 7.27),
    "V4HfNb": (["V"] * 4, ["Hf", "Nb"], 7.29), "V4HfTi": (["V"] * 4, ["Hf", "Ti"], 7.24),
    # mixed small site (W in (Cr,V)2Ta)
    "Cr2W2Ta2": (["Cr", "Cr", "W", "W"], ["Ta"] * 2, 7.15),
    "V2W2Ta2": (["V", "V", "W", "W"], ["Ta"] * 2, 7.22),
}

HEAD = """&control
  calculation='vc-relax'
  prefix='{name}'
  pseudo_dir='PSEUDO_DIR'
  outdir='./tmp_{name}'
  etot_conv_thr=1e-5
  forc_conv_thr=1e-4
/
&system
  ibrav={ibrav}
  celldm(1)={a:.4f}{extra}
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
  cell_dofree='{dof}'
  press_conv_thr=0.2
/
ATOMIC_SPECIES
{species}
"""


def species(els):
    return "\n".join(f"  {e} {MASS[e]} {PP[e]}" for e in els)


def write(out, name, text):
    with open(os.path.join(out, f"{name}.in"), "w") as f:
        f.write(text)


def main(out):
    os.makedirs(out, exist_ok=True)
    for e, a in A_BCC.items():
        t = HEAD.format(name=f"{e}_bcc", ibrav=3, a=a / BOHR, extra="", nat=1, ntyp=1, dof="ibrav",
                        species=species([e]))
        t += f"ATOMIC_POSITIONS crystal\n  {e} 0 0 0\nK_POINTS automatic\n  18 18 18 0 0 0\n"
        write(out, f"{e}_bcc", t)
    for e, (a, ca) in HCP.items():
        t = HEAD.format(name=f"{e}_hcp", ibrav=4, a=a / BOHR, extra=f"\n  celldm(3)={ca:.4f}", nat=2, ntyp=1,
                        dof="all", species=species([e]))
        t += (f"ATOMIC_POSITIONS crystal\n  {e} 0.333333333 0.666666667 0.25\n"
              f"  {e} 0.666666667 0.333333333 0.75\nK_POINTS automatic\n  16 16 10 0 0 0\n")
        write(out, f"{e}_hcp", t)
    for name, (A, B, a) in C15.items():
        els = sorted(set(A + B), key=list(MASS).index)
        sym = len(set(A)) == 1 and len(set(B)) == 1
        t = HEAD.format(name=name, ibrav=2, a=a / BOHR, extra="", nat=6, ntyp=len(els),
                        dof="ibrav" if sym else "all", species=species(els))
        t += "ATOMIC_POSITIONS alat\n"
        for e, p in list(zip(B, B_SITES)) + list(zip(A, A_SITES)):
            t += f"  {e} {p[0]:.6f} {p[1]:.6f} {p[2]:.6f}\n"
        t += "K_POINTS automatic\n  8 8 8 0 0 0\n"
        write(out, name, t)


if __name__ == "__main__":
    main(sys.argv[1])
