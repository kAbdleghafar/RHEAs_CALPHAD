"""
Energies of the Al3M5 cells of make_al3m5.py.

    python al3m5_eval.py DIR [DIR ...]      -> al3m5.csv      (relaxed cells, file names ending in r, go first)

E_f: kJ/mol of atoms against fcc Al and bcc M (DFT), after the correction for the remaining pressure, -P^2 V / (2 B) with B = 120 GPa.
E_HSER: the same against fcc Al, hcp Zr, Ti, Hf and bcc Nb, Ta (DFT), the reference states of the database.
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
B = 120.
hcp = {x: find(sys.argv[1], x + "_hcp") or find(O, x + "_hcp") for x in ("Zr", "Ti", "Hf")}
stab = {x: find(O, x + "_bcc")[0] - e[0] for x, e in hcp.items() if e}          # bcc - hcp
print("bcc - hcp, kJ/mol:", {x: round(e, 2) for x, e in stab.items()})
rows, seen = [], set()
for d in sys.argv[1:] + [O]:
    for f in sorted(glob.glob(os.path.join(d, "Al3*_D8*.out*")), key=lambda q: (not os.path.basename(q).split(".")[0].endswith("r"), q)):
        name = os.path.basename(f).split(".")[0]
        relaxed = name.endswith("r")
        name = name[:-1] if relaxed else name
        t = lzma.open(f, "rt").read() if f.endswith("xz") else open(f).read()
        if name in seen or "JOB DONE" not in t:
            continue
        seen.add(name)
        m = re.match(r"Al3_([A-Z][a-z]?)2([A-Z][a-z]?)3_D88", name)
        a, b = m.groups() if m else ("Zr", "Zr")
        e = float(re.findall(r"^! +total energy +=\s+(-?\d+\.\d+)", t, re.M)[-1]) / 16 * RY
        vol = float(re.findall(r"unit-cell volume +=\s+(\d+\.\d+)", t)[0]) * .148185 / 16
        p = float(re.findall(r"P=\s*(-?\d+\.\d+)", t)[-1]) / 10
        force = float(re.findall(r"Total force =\s+(\d+\.\d+)", t)[-1])
        ref = 3 / 8 * find(O, "Al_fcc")[0] + 2 / 8 * find(O, a + "_bcc")[0] + 3 / 8 * find(O, b + "_bcc")[0]
        ef = e - ref - p * p * vol / 2 / B * .6022
        eh = None if any(x in hcp and x not in stab for x in (a, b)) else ef + 2 / 8 * stab.get(a, 0) + 3 / 8 * stab.get(b, 0)
        rows.append(dict(cell=name, relaxed=relaxed, M_4d=a, M_6g=b, E_uncorrected=e - ref, E_f=ef, E_HSER=eh, volume_A3=vol, pressure_GPa=p, total_force_Ry_per_bohr=force))
r = pd.DataFrame(rows).round(3)
r.to_csv(os.path.join(HERE, "al3m5.csv"), index=False)
print(r.to_string(index=False))
