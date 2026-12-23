"""
Energies of the cells of make_laves_al.py. python laves_al_eval.py DIR [DIR ...] -> laves_al.csv

E_f: kJ/mol of atoms against fcc Al, hcp Zr, Ti, Hf and bcc Cr, V, Nb, Ta (DFT), after -P^2 V / (2 B) with B = 140 GPa. L: J per mole of formula M2X, regular interaction of Cr or V with Al on the small site,
4 [E(M2Al2X2) - (E(M2X) + E(Al2X)) / 2]; M2X from ../../laves_v/dft/outputs (relaxed volume).
"""
import glob
import lzma
import os
import re
import sys

import pandas as pd

from collect import RY, find

HERE = os.path.dirname(os.path.abspath(__file__))
O = os.path.join(HERE, "outputs")
B = 140.
REF = {x: find(O, x + ("_fcc" if x == "Al" else "_hcp" if x in ("Zr", "Ti", "Hf") else "_bcc"))[0] for x in ("Al", "Zr", "Ti", "Hf", "Cr", "V", "Nb", "Ta")}
rows, E = [], {}
for d in sys.argv[1:] + [O]:
    for f in sorted(glob.glob(os.path.join(d, "*Al2*_C15.out*"))):
        n = os.path.basename(f).split(".")[0]
        t = lzma.open(f, "rt").read() if f.endswith("xz") else open(f).read()
        if n in E or "JOB DONE" not in t:
            continue
        el = {a: int(b) for a, b in re.findall(r"([A-Z][a-z]?)(\d)", n[:-4])}
        x = n[:-4].lstrip("0123456789")
        el = {"Al": 4, n[3:-4]: 2} if n.startswith("Al2") else el
        e = float(re.findall(r"^! +total energy +=\s+(-?\d+\.\d+)", t, re.M)[-1]) / 6 * RY - sum(k * REF[a] for a, k in el.items()) / 6
        vol = float(re.findall(r"unit-cell volume +=\s+(\d+\.\d+)", t)[0]) * .148185 / 6
        p = float(re.findall(r"P=\s*(-?\d+\.\d+)", t)[-1]) / 10
        E[n] = e - p * p * vol / 2 / B * .6022
        rows.append(dict(cell=n, E_uncorrected=e, E_f=E[n], pressure_GPa=p, L_J_per_formula=None))
for r in rows:
    m = re.match(r"(Cr|V)2Al2([A-Z][a-z]?)2_C15", r["cell"])
    if m and f"Al2{m[2]}_C15" in E:
        c = find(O, f"{m[1]}2{m[2]}")[0] - (2 * REF[m[1]] + REF[m[2]]) / 3
        r["E_M2X"] = c
        r["L_J_per_formula"] = 4 * 3000 * (r["E_f"] - (c + E[f"Al2{m[2]}_C15"]) / 2)
r = pd.DataFrame(rows).round(3)
r.to_csv(os.path.join(HERE, "laves_al.csv"), index=False)
print(r.to_string(index=False))
