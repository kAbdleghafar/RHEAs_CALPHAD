"""Highest temperature (25 K steps, 648-898 K) at which a stable bcc miscibility gap
appears anywhere in the Ti-Mo-Ta section, for several bcc ternary L0 values.
Usage: python gap_tmax.py OUT_CSV T0 [T0 ...]"""
import sys

import pandas as pd

from scan_T0 import gap_scan
from tmt_common import db

rows = []
for t0 in [float(a) for a in sys.argv[2:]]:
    d = db(T0=t0)
    for T in range(898, 623, -25):
        n = len(gap_scan(d, T))
        rows.append({"T0": t0, "T": T, "gap_points": n})
        print(t0, T, n, flush=True)
        if n:
            break
pd.DataFrame(rows).to_csv(sys.argv[1], index=False)
