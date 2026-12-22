"""
bcc mixing enthalpy at x = 0.5 for the 36 RHEA9 binaries against two published DFT sets (kJ/mol).

    python survey_dft.py RAPTOR_DIR RHEA9.tdb > survey_dft.txt

RAPTOR_DIR: clone of the RAPTOR code (Omprakash et al., arXiv:2609.06627), which ships the SQS interaction parameters of
Bokas et al. (2021) and those of the Symplex code. omega = 4 dH(0.5), eV/atom. Derived values only are kept here.
"""
import itertools
import json
import os
import sys

import numpy as np
from pycalphad import Database, calculate

F = 96.485 / 4
E = ["Cr", "Hf", "Mo", "Nb", "Ta", "Ti", "V", "W", "Zr"]
root = os.path.join(sys.argv[1], "external")
bokas = json.load(open(os.path.join(root, "Rapid_Phase_Field_Prediction/input/DFT_calculated/bokas_omegas_processed.json")))
bokas = {k: v["BCC"] for k, v in bokas.items() if v.get("BCC") is not None}
symplex = json.load(open(os.path.join(root, "Symplex/data/omegas.json")))["omegas"]["BCC"]
db = Database(sys.argv[2])
PTS = np.array([[.5, .5, 1], [1, 0, 1], [0, 1, 1]])
rows = []
for a, b in itertools.combinations(E, 2):
    h = calculate(db, [a.upper(), b.upper(), "VA"], "BCC_A2", T=1000, P=101325, N=1, output="HM_MIX", points=PTS).HM_MIX.values.squeeze()[0] / 1e3
    k = f"{a}-{b}"
    rows.append((k, h, bokas[k] * F, symplex[k] * F))
rows.sort(key=lambda r: -abs(r[1] - r[2]))
print(f"{'pair':7s}{'RHEA9':>8s}{'Bokas':>8s}{'Symplex':>9s}{'RHEA9-Bokas':>13s}")
for r in rows:
    print(f"{r[0]:7s}{r[1]:8.1f}{r[2]:8.1f}{r[3]:9.1f}{r[1] - r[2]:13.1f}")
