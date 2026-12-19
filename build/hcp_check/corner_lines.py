"""hcp solvus lines in the Ti corner at 873 K for selected variants (rays from Ti).
    python corner_lines.py OUT_CSV"""
import sys
import numpy as np
import pandas as pd
from ternary_check import bisect, has_bcc, make_db

rows = []
for name, dL in (("RHEA9", 0.0), ("dL=-3k", -3000.0), ("dL=-12k", -12000.0)):
    db = make_db(dL)
    for r in np.round(np.linspace(0, 1, 11), 2):
        if r == 1.0:
            s = bisect(lambda s: has_bcc(db, s, None), 1e-4, 0.08)
        else:
            s = bisect(lambda s: has_bcc(db, r * s, (1 - r) * s), 1e-4, 0.08)
        rows.append(dict(variant=name, dL=dL, r_Mo=r, s=s, x_Mo=r * s, x_Ta=(1 - r) * s))
        print(rows[-1], flush=True)
pd.DataFrame(rows).to_csv(sys.argv[1], index=False, float_format="%.5f")
