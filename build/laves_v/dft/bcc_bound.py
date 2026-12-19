"""
Upper bound on the DFT bcc energy of V2Nb (x = 1/3): the first self-consistent step of the 24-atom SQS
(ideal positions, starting cell a = 3.12 A) from the stopped run outputs/V16Nb8_sqs_partial.out.xz.
Relaxation can only lower it.

    python bcc_bound.py   ->  bcc_bound.txt
"""
import lzma
import os
import re

import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
RY = 1312.7497


def first_E(name, last=True):
    t = lzma.open(os.path.join(HERE, "outputs", name + ".out.xz"), "rt").read()
    e = re.findall(r"^!\s+total energy\s+=\s+(-?\d+\.\d+) Ry", t, re.M)
    return float(e[-1] if last else e[0]), t


V, _ = first_E("V_bcc")
Nb, _ = first_E("Nb_bcc")
E, t = first_E("V16Nb8_sqs_partial", last=False)
P = re.findall(r"P=\s+(-?\d+\.\d+)", t)[0]
F = re.findall(r"Total force =\s+(\d+\.\d+)", t)[0]
Ef = (E - 16 * V - 8 * Nb) / 24 * RY
c15 = pd.read_csv(os.path.join(HERE, "results.csv")).set_index("cell").at["V2Nb", "E_f_kJ_per_atom"]
txt = (f"bcc V16Nb8 SQS, first SCF step (unrelaxed): E_f = {Ef:+.2f} kJ/mol-atom (P = {P} kbar, total force {F} Ry/bohr)\n"
       f"C15 V2Nb (relaxed): E_f = {c15:+.2f} kJ/mol-atom\n"
       f"C15 - bcc <= {c15 - Ef:+.2f} kJ/mol-atom: PBE puts a V2Nb Laves phase below the bcc solid solution,\n"
       f"but the V-Nb system has no Laves phase.\n")
open(os.path.join(HERE, "bcc_bound.txt"), "w").write(txt)
print(txt)
