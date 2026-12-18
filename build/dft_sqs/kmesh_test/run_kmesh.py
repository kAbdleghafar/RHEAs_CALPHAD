"""
Does the k-mesh of the ML_RHEAs SQS cells shift the bcc element energies?

The 32-atom SQS cells are 2x2x4 conventional bcc cells with a 4x4x2 Monkhorst-Pack mesh
(unshifted). For a pure element this is exactly equivalent, by Brillouin-zone folding, to the
2-atom conventional cell with an 8x8x8 mesh. (40-atom cells: 2x2x5 with 4x4x2 -> 8x8x10;
36-atom cells: 3x3x2 with 4x4x5 -> 12x12x10.)

For each element, at the lattice parameter of ML_RHEAs data/pure_elements.csv:
  ref   : 1-atom bcc cell, 20x20x20  (reproduces pure_elements.csv)
  sqs32 : 2-atom cubic cell, 8x8x8   (= 32-atom SQS mesh)
  sqs40 : 2-atom cubic cell, 8x8x10
  sqs36 : 2-atom cubic cell, 12x12x10
Settings as in dft_references.py: PBEsol (input_dft), PSlibrary 1.0.0 PAW, 55/550 Ry,
Gaussian smearing 0.009 Ry, conv_thr 1e-10.

    python run_kmesh.py PSEUDO_DIR PURE_ELEMENTS_CSV WORKDIR OUT_CSV [--np 4]
"""
import csv
import os
import re
import subprocess
import sys

RY_EV = 13.605693123
EV_KJ = 96.48533212
PSEUDO = {"Ti": "Ti.pbesol-spn-kjpaw_psl.1.0.0.UPF", "Zr": "Zr.pbesol-spn-kjpaw_psl.1.0.0.UPF",
          "Mo": "Mo.pbesol-spn-kjpaw_psl.1.0.0.UPF", "Hf": "Hf.pbe-spn-kjpaw_psl.1.0.0.UPF"}
MASS = {"Ti": 47.867, "Zr": 91.224, "Mo": 95.95, "Hf": 178.49}
RUNS = [("ref", 3, ["0 0 0"], (20, 20, 20)),
        ("sqs32", 1, ["0 0 0", "0.5 0.5 0.5"], (8, 8, 8)),
        ("sqs40", 1, ["0 0 0", "0.5 0.5 0.5"], (8, 8, 10)),
        ("sqs36", 1, ["0 0 0", "0.5 0.5 0.5"], (12, 12, 10))]


def inp(el, tag, ibrav, alat, pos, k, pseudo_dir):
    atoms = "\n".join(f"{el} {p}" for p in pos)
    return f"""&control
  calculation='scf', prefix='{el}_{tag}', pseudo_dir='{pseudo_dir}', outdir='./tmp_{el}_{tag}'
/
&system
  ibrav={ibrav}, celldm(1)={alat:.6f}, nat={len(pos)}, ntyp=1, ecutwfc=55, ecutrho=550,
  occupations='smearing', smearing='gaussian', degauss=0.009, input_dft='pbesol'
/
&electrons
  conv_thr=1e-10, mixing_beta=0.3
/
ATOMIC_SPECIES
{el} {MASS[el]} {PSEUDO[el]}
ATOMIC_POSITIONS crystal
{atoms}
K_POINTS automatic
{k[0]} {k[1]} {k[2]} 0 0 0
"""


def main(pseudo_dir, pure_csv, work, out_csv, np_=4):
    os.makedirs(work, exist_ok=True)
    ref = {(r["element"], r["structure"]): r for r in csv.DictReader(open(pure_csv))}
    rows = []
    for el in ["Mo", "Hf", "Ti", "Zr"]:
        r = ref[(el, "bcc")]
        alat = float(r["final_alat_bohr"])
        for tag, ibrav, pos, k in RUNS:
            name = f"{el}_{tag}"
            out = os.path.join(work, name + ".out")
            if not os.path.exists(out) or "JOB DONE" not in open(out).read():
                open(os.path.join(work, name + ".in"), "w").write(
                    inp(el, tag, ibrav, alat, pos, k, os.path.relpath(pseudo_dir, work)))
                with open(out, "w") as f:
                    subprocess.run(["mpirun", "--allow-run-as-root", "-np", str(np_), "pw.x",
                                    "-nk", str(np_), "-in", name + ".in"],
                                   cwd=work, stdout=f, stderr=subprocess.STDOUT, check=True)
            txt = open(out).read()
            e = float(re.findall(r"^!\s+total energy\s+=\s+(-?[\d.]+) Ry", txt, re.M)[-1])
            nk = int(re.search(r"number of k points=\s+(\d+)", txt).group(1))
            e_at = e / len(pos) * RY_EV
            row = {"element": el, "run": tag, "kmesh": "x".join(map(str, k)), "nat": len(pos),
                   "irr_kpoints": nk, "E_Ry_cell": e, "E_eV_per_atom": round(e_at, 6),
                   "pure_elements_E_eV_per_atom": float(r["E_eV_per_atom"])}
            row["diff_vs_pure_elements_kJ"] = round((e_at - row["pure_elements_E_eV_per_atom"]) * EV_KJ, 3)
            rows.append(row)
            print(row, flush=True)
    with open(out_csv, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=rows[0].keys())
        w.writeheader()
        w.writerows(rows)


if __name__ == "__main__":
    a = sys.argv[1:]
    n = 4
    if "--np" in a:
        k = a.index("--np"); n = int(a[k + 1]); del a[k:k + 2]
    main(*a, np_=n)
