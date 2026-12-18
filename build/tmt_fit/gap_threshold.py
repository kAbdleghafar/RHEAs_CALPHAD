"""Number of grid points (step 0.025) with a stable bcc miscibility gap at 873 K for
L0 values between the scan points, to bracket the threshold.
Usage: python gap_threshold.py OUT_CSV T0 [T0 ...]"""
import sys

import pandas as pd

from scan_T0 import gap_scan
from tmt_common import db

rows = [{"T0": float(t), "T": 873, "gap_points": len(gap_scan(db(T0=float(t)), 873))} for t in sys.argv[2:]]
print(rows)
pd.DataFrame(rows).to_csv(sys.argv[1], index=False)
