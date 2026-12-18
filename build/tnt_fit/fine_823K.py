"""823 K boundary residuals only, on a fine L0 grid, to locate the value the Na & Warnes points
prefer. Usage: python fine_823K.py OUT_CSV L0 [L0 ...]"""
import sys

import numpy as np
import pandas as pd

from common import NA, bcc_boundary_s, db

na = pd.read_csv(NA, comment="#")
rows = []
for t in [float(a) for a in sys.argv[2:]]:
    d = db(L0=t)
    ds = [bcc_boundary_s(d, r.T_K, r.x_Nb / (r.x_Nb + r.x_Ta)) - (r.x_Nb + r.x_Ta) for _, r in na.iterrows()]
    rows.append({"L0": t, **{f"ds_{i+1}": round(x, 4) for i, x in enumerate(ds)},
                 "ds_mean": round(float(np.mean(ds)), 4), "ds_rms": round(float(np.sqrt(np.mean(np.square(ds)))), 4)})
    print(rows[-1], flush=True)
pd.DataFrame(rows).to_csv(sys.argv[1], index=False)
