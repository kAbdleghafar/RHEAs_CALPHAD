"""
Energies of the eight-atom SQS cells relative to the bcc elements, next to the two-shell estimate and the assessments.

    python sqs_eval.py DIR [DIR ...]        -> sqs.csv

The SQS has a second-shell correlation of -1/3 instead of 0. In the pair model of collect.py this adds 3 w2 / 6 = (E_B32 - E_B2/2) / 6, which is subtracted (E_random_SQS).
"""
import glob
import os
import re
import sys

import pandas as pd

from collect import find

HERE = os.path.dirname(os.path.abspath(__file__))


def main(dirs):
    ref = pd.read_csv(os.path.join(HERE, "results.csv")).set_index("X")
    cmp = pd.read_csv(os.path.join(HERE, "comparison.csv")).groupby("X").H_A2_calphad.agg(["min", "max"])
    rows = []
    for d in dirs + [os.path.join(HERE, "outputs")]:
        al = find(d, "Al_bcc") or find(os.path.join(HERE, "outputs"), "Al_bcc")
        for f in sorted(glob.glob(os.path.join(d, "*Al_sqs8*.out*"))):
            name = os.path.basename(f).split(".")[0]
            x = name.split("Al_")[0]
            if name in [r["cell"] for r in rows]:
                continue
            e = find(d, name)
            if e is None:
                continue
            el = find(os.path.join(HERE, "outputs"), x + "_bcc")
            E = e[0] - al[0] / 2 - el[0] / 2
            c = (ref.E_B32[x] - ref.E_B2[x] / 2) / 6
            import lzma
            t = lzma.open(f, "rt").read() if f.endswith("xz") else open(f).read()
            force = re.findall(r"Total force =\s+(\d+\.\d+)", t)
            p = re.findall(r"P=\s*(-?\d+\.\d+)", t)
            rows.append(dict(cell=name, E_SQS=E, E_random_SQS=E - c, E_random_two_shell=ref.E_random[x], assessments_min=cmp["min"][x], assessments_max=cmp["max"][x],
                             total_force_Ry_per_bohr=float(force[-1]) if force else None, pressure_kbar=float(p[-1]) if p else None))
    r = pd.DataFrame(rows).round(3)
    r.to_csv(os.path.join(HERE, "sqs.csv"), index=False)
    print(r.to_string(index=False))


if __name__ == "__main__":
    main(sys.argv[1:])
