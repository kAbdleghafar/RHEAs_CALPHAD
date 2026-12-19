"""Mixing enthalpy of the Ti8Nb8 SQS for each relaxation scheme, relative to bcc Ti and bcc Nb
computed in the same 16-atom cell and settings. Reads the final total energy ('!' line; for
vc-relax the final scf) of each pw.x output in RUN_DIR and writes results.csv.
Usage: python collect.py RUN_DIR OUT_CSV"""
import os
import re
import sys

RY_KJ = 1312.7497  # kJ/mol per Ry


def final(path):
    e, vol, done = None, None, False
    for line in open(path, errors="ignore"):
        if line.startswith("!"):
            e = float(line.split("=")[1].split()[0])
        m = re.search(r"unit-cell volume\s*=\s*([\d.]+)", line)
        if m:
            vol = float(m.group(1))
        if "bfgs converged" in line or "End final coordinates" in line:
            done = True
    return e, vol, done


def main(run, out):
    E = {j: final(os.path.join(run, f"{j}.out")) for j in ("Ti16", "Nb16", "TiNb_vol", "TiNb_volshape", "TiNb_full")
         if os.path.exists(os.path.join(run, f"{j}.out"))}
    ref = (E["Ti16"][0] + E["Nb16"][0]) / 2 / 16
    rows = ["scheme,E_Ry_per_cell,volume_bohr3,converged,dH_mix_kJ_per_mol"]
    for j in ("TiNb_vol", "TiNb_volshape", "TiNb_full"):
        if j in E and E[j][0] is not None:
            dh = (E[j][0] / 16 - ref) * RY_KJ
            rows.append(f"{j},{E[j][0]:.6f},{E[j][1]},{E[j][2]},{dh:.3f}")
    # bcc - hcp Ti (PBE), to put the result on Marker's scale (relative to hcp Ti)
    if all(os.path.exists(os.path.join(run, f"{j}.out")) for j in ("Ti_hcp", "Ti_bcc1")):
        h = final(os.path.join(run, "Ti_hcp.out"))[0] / 2
        b1 = final(os.path.join(run, "Ti_bcc1.out"))[0]
        d_bh = (b1 - h) * RY_KJ
        d16 = (E["Ti16"][0] / 16 - h) * RY_KJ
        rows.append(f"# bcc - hcp Ti: {d_bh:.2f} kJ/mol (1-atom bcc, 20^3 k); {d16:.2f} (16-atom bcc cell, 4^3 k)")
        for r in list(rows[1:]):
            if r.startswith("TiNb_"):
                dh = float(r.split(",")[-1])
                rows.append(f"# {r.split(',')[0]}: relative to hcp Ti and bcc Nb {dh + 0.5 * d16:.2f} kJ/mol"
                            " (Marker et al. 2018 Table 2: 8.54)")
    txt = "\n".join(rows)
    print(txt)
    open(out, "w").write(txt + "\n")


if __name__ == "__main__":
    main(*sys.argv[1:3])
