"""
Functional test for Mo-Ta: formation energy of B2 MoTa with PBEsol and with PBE.

ML_RHEAs (PBEsol, 32-atom SQS) gives dH_mix(Mo0.5Ta0.5) = -10.9 kJ/mol; Marker et al. 2018
(PBE, SQS) give -15.6. Is the difference the functional? Same settings as ML_RHEAs
(PSlibrary 1.0.0 PAW, 55/550 Ry, Gaussian smearing 0.009 Ry), each functional with its own
PSlibrary pseudopotentials. Mo2 (bcc), Ta2 (bcc) and MoTa (B2) all in the same 2-atom simple
cubic cell and 16x16x16 mesh, so k-point errors cancel; lattice parameter relaxed (vc-relax).

    python run_b2.py PSEUDO_DIR WORKDIR OUT_CSV [--np 4]
"""
import csv, os, re, subprocess, sys

RY_KJ = 13.605693123 * 96.48533212
PP = {"pbesol": {"Mo": "Mo.pbesol-spn-kjpaw_psl.1.0.0.UPF", "Ta": "Ta.pbesol-spfn-kjpaw_psl.1.0.0.UPF"},
      "pbe": {"Mo": "Mo.pbe-spn-kjpaw_psl.1.0.0.UPF", "Ta": "Ta.pbe-spfn-kjpaw_psl.1.0.0.UPF"}}
MASS = {"Mo": 95.95, "Ta": 180.948}
CELLS = {"Mo2": ("Mo", "Mo", 5.95), "Ta2": ("Ta", "Ta", 6.25), "MoTa": ("Mo", "Ta", 6.10)}


def inp(fn, name, pseudo_dir):
    a, b, alat = CELLS[name]
    sp = sorted({a, b})
    species = "\n".join(f"{e} {MASS[e]} {PP[fn][e]}" for e in sp)
    return f"""&control
  calculation='vc-relax', prefix='{name}_{fn}', pseudo_dir='{pseudo_dir}', outdir='./tmp_{name}_{fn}'
  etot_conv_thr=1e-6, forc_conv_thr=1e-4
/
&system
  ibrav=1, celldm(1)={alat}, nat=2, ntyp={len(sp)}, ecutwfc=55, ecutrho=550,
  occupations='smearing', smearing='gaussian', degauss=0.009
/
&electrons
  conv_thr=1e-10, mixing_beta=0.3
/
&ions
/
&cell
  cell_dofree='ibrav', press_conv_thr=0.2
/
ATOMIC_SPECIES
{species}
ATOMIC_POSITIONS crystal
{a} 0 0 0
{b} 0.5 0.5 0.5
K_POINTS automatic
16 16 16 0 0 0
"""


def main(pseudo_dir, work, out_csv, np_=4):
    os.makedirs(work, exist_ok=True)
    E, A = {}, {}
    for fn in PP:
        for name in CELLS:
            tag = f"{name}_{fn}"
            out = os.path.join(work, tag + ".out")
            if not (os.path.exists(out) and "JOB DONE" in open(out).read()):
                open(os.path.join(work, tag + ".in"), "w").write(inp(fn, name, pseudo_dir))
                with open(out, "w") as f:
                    subprocess.run(["mpirun", "--allow-run-as-root", "-np", str(np_), "pw.x", "-nk", "2",
                                    "-in", tag + ".in"], cwd=work, stdout=f, stderr=subprocess.STDOUT, check=True)
            txt = open(out).read()
            E[tag] = float(re.findall(r"!\s+total energy\s+=\s+(-?\d+\.\d+)", txt)[-1])
            cell = re.findall(r"CELL_PARAMETERS \(alat=\s*([\d.]+)\)\s*\n\s*([-\d.]+)", txt)
            A[tag] = float(cell[-1][0]) * float(cell[-1][1]) if cell else CELLS[name][2]
    rows = []
    for fn in PP:
        dH = (E[f"MoTa_{fn}"] - 0.5 * E[f"Mo2_{fn}"] - 0.5 * E[f"Ta2_{fn}"]) / 2 * RY_KJ
        rows.append({"functional": fn, "a_Mo_bohr": round(A[f"Mo2_{fn}"], 4), "a_Ta_bohr": round(A[f"Ta2_{fn}"], 4),
                     "a_B2_bohr": round(A[f"MoTa_{fn}"], 4), "dH_B2_kJ_per_mol_atoms": round(dH, 3)})
        print(rows[-1])
    with open(out_csv, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)


if __name__ == "__main__":
    a = sys.argv[1:]
    np_ = int(a[a.index("--np") + 1]) if "--np" in a else 4
    main(a[0], a[1], a[2], np_)
