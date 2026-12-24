"""
Independent check of annealed_rhea9.csv for local minima, with build/al/test/robust.py (several samplings, lowest Gibbs energy, all phases tested).

    python check_minimum.py RHEA9.tdb PART N_PARTS [STEP]         every STEP-th alloy; phases below 1 mol% are ignored on both sides
"""
import os
import re
import sys

import pandas as pd
from pycalphad import Database

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "build", "al", "test"))
from robust import robust_eq  # noqa: E402

sys.path.insert(0, HERE)
from run_annealed import parse  # noqa: E402

db = Database(sys.argv[1])
i, n, step = int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]) if len(sys.argv) > 4 else 1
d = pd.read_csv(os.path.join(HERE, "annealed_rhea9.csv"))
d = d[(d.status == "ok")].iloc[::step].iloc[i::n]
for r in d.itertuples():
    res, info = robust_eq(db, {k: float(q) for k, q in dict(parse(r.alloy)).items()}, r.T_K, bcc="BCC_A2")
    new = {p for p, f, _, _ in res if f > .01}
    old = {re.sub("#.*", "", p) for p in str(r.predicted).split("+")}
    print("same" if new == old else "DIFFERENT", r.alloy, r.T_K, "stored", r.predicted, "new", [(p, round(f, 3)) for p, f, _, _ in res], info, flush=True)
