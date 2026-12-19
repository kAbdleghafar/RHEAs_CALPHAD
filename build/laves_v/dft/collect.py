"""
Collect the C15 DFT results and compare them with RHEA9.

    python collect.py OUT_DIR_WITH_.out_FILES results.csv mixing.csv

- E_f: formation energy per atom relative to the SER structures (bcc V, Nb, Ta, Cr, W; hcp Ti, Zr, Hf).
- dH_RHEA9: formation enthalpy per atom of the same C15 endmember in RHEA9 at 298.15 K
  (pycalphad HM of the endmember minus the SER enthalpies). Estimated endmembers give +20 kJ/mol-atom.
- Mixed cells: the excess energy of the ordered cell over the two endmembers, converted to a regular
  sublattice interaction per mole of formula (A2B1):
    large site (1 site per formula): L = 4 * dE_formula   (y = 1/2: G_ex = y(1-y) L)
    small site (2 sites per formula): L = 2 * dE_formula   (G_ex = 2 y(1-y) L)
  The ordered arrangement is the only one the primitive cell allows (on the large site every
  neighbour is unlike), so |L| is likely overestimated where the interaction is attractive.
"""
import glob
import os
import re
import sys

import numpy as np
import pandas as pd

RY = 1312.7497  # kJ/mol per Ry
SER = dict(V="bcc", Nb="bcc", Ta="bcc", Cr="bcc", W="bcc", Ti="hcp", Zr="hcp", Hf="hcp")


def parse(path):
    txt = open(path).read()
    if "JOB DONE" not in txt:
        return None
    E = float(re.findall(r"^!\s+total energy\s+=\s+(-?\d+\.\d+) Ry", txt, re.M)[-1])
    nat = int(re.search(r"number of atoms/cell\s+=\s+(\d+)", txt).group(1))
    vol = float(re.findall(r"unit-cell volume\s+=\s+(\d+\.\d+) \(a\.u\.\)\^3", txt)[-1])
    names = re.findall(r"^\s+([A-Z][a-z]?)\s+-?\d+\.\d+\s+-?\d+\.\d+\s+-?\d+\.\d+\s*$",
                       txt.split("Begin final coordinates")[-1].split("End final coordinates")[0], re.M)
    if not names:  # symmetric runs print positions too; fall back to the input
        names = re.findall(r"^\s+([A-Z][a-z]?)\s+-?\d", open(path.replace(".out", ".in")).read().split("ATOMIC_POSITIONS")[1], re.M)
    comp = {e: names.count(e) for e in set(names)}
    return dict(E_Ry=E, nat=nat, V_A3_per_atom=vol * 0.529177 ** 3 / nat, comp=comp)


def rhea9_dH(A, B):
    """formation enthalpy per atom of C15 A:B at 298.15 K in RHEA9 (kJ/mol-atom)"""
    from pycalphad import Database, calculate
    db = Database(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "database",
                               "RHEA9-SGTE.tdb"))
    A, B = A.upper(), B.upper()
    comps = sorted({A, B}) + ["VA"]
    consA = sorted(c.name for c in db.phases["C15_LAVES"].constituents[0] if c.name in comps)
    consB = sorted(c.name for c in db.phases["C15_LAVES"].constituents[1] if c.name in comps)
    y = [1.0 if c == A else 0.0 for c in consA] + [1.0 if c == B else 0.0 for c in consB]
    h = float(calculate(db, comps, "C15_LAVES", T=298.15, P=101325, N=1, points=np.array([y]),
                        output="HM").HM.values.squeeze())
    href = {}
    for e in (A, B):
        ph = "HCP_A3" if e in ("TI", "ZR", "HF") else "BCC_A2"
        href[e] = float(calculate(db, [e, "VA"], ph, T=298.15, P=101325, N=1, output="HM").HM.values.squeeze().ravel()[0])
    return (h - (2 * href[A] + href[B]) / 3) / 1e3


def main(d, out, outmix):
    R = {os.path.basename(p)[:-4]: parse(p) for p in sorted(glob.glob(os.path.join(d, "*.out")))}
    R = {k: v for k, v in R.items() if v}
    ref = {}
    for e, s in SER.items():
        k = f"{e}_{s}"
        if k in R:
            ref[e] = R[k]["E_Ry"] / R[k]["nat"]
    rows = []
    for k, r in R.items():
        if "_" in k:
            continue
        if not all(e in ref for e in r["comp"]):
            continue
        Ef = (r["E_Ry"] - sum(n * ref[e] for e, n in r["comp"].items())) / r["nat"] * RY
        rec = dict(cell=k, comp=" ".join(f"{e}{n}" for e, n in sorted(r["comp"].items())), E_f_kJ_per_atom=round(Ef, 2),
                   V_A3_per_atom=round(r["V_A3_per_atom"], 3), E_Ry=r["E_Ry"])
        m = re.fullmatch(r"([A-Z][a-z]?)2([A-Z][a-z]?)", k)
        if m:
            rec["dH_RHEA9_kJ_per_atom"] = round(rhea9_dH(m.group(1), m.group(2)), 2)
        rows.append(rec)
    for e, s in SER.items():
        for alt in ("bcc", "hcp"):
            k = f"{e}_{alt}"
            if alt != s and k in R and e in ref:
                rows.append(dict(cell=k, comp=e, E_f_kJ_per_atom=round((R[k]["E_Ry"] / R[k]["nat"] - ref[e]) * RY, 2),
                                 V_A3_per_atom=round(R[k]["V_A3_per_atom"], 3), E_Ry=R[k]["E_Ry"]))
    df = pd.DataFrame(rows)
    df.to_csv(out, index=False)
    print(df.drop(columns="E_Ry").to_string(index=False))
    # mixing
    E = {r["cell"]: r["E_Ry"] for r in rows}
    mix = []
    for cell, (e1, e2, site) in {"V4ZrNb": ("V2Zr", "V2Nb", "large"), "V4ZrTi": ("V2Zr", "V2Ti", "large"),
                                 "V4HfNb": ("V2Hf", "V2Nb", "large"), "V4HfTi": ("V2Hf", "V2Ti", "large"),
                                 "Cr2W2Ta2": ("Cr2Ta", "W2Ta", "small"), "V2W2Ta2": ("V2Ta", "W2Ta", "small")}.items():
        if all(c in E for c in (cell, e1, e2)):
            dE_formula = (E[cell] - 0.5 * (E[e1] + E[e2])) / 2 * RY * 1e3  # J per mole formula
            L = (4 if site == "large" else 2) * dE_formula
            mix.append(dict(cell=cell, endmembers=f"{e1}/{e2}", site=site,
                            dE_J_per_formula=round(dE_formula), L_regular_J_per_formula=round(L)))
    pd.DataFrame(mix).to_csv(outmix, index=False)
    print(pd.DataFrame(mix).to_string(index=False))


if __name__ == "__main__":
    main(*sys.argv[1:4])
