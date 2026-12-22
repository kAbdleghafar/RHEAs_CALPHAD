"""
Why did the trained models gain AUC with the Mo-V change?  python ablation_mov.py OLD_features.csv

The outputs for both Mo-V steps, the V-W step and the Ti-W step are collected in results/ablation_mov.txt; the old feature files are in the git history.

Logistic model, CALPHAD features, training on A + B + C, the same 20 grouped CV repeats as train_eval.py. The features of the old database
are exchanged for the new ones group by group (only alloys with the changed pair differ).
"""
import os
import sys

import numpy as np
import pandas as pd
from sklearn.metrics import roc_auc_score

from features import CALPHAD
from train_eval import HERE, cv_oof

FLAGS = ["first_laves", "first_hcp", "first_bcc2"]
new = pd.read_csv(os.path.join(HERE, "data", "features.csv"))
old = pd.read_csv(sys.argv[1])
assert (new.key == old.key).all() and (new.status == "ok").all()
AC = new.tier.isin(["A", "C"]).values
SURE = AC & ~new.doubtful.values.astype(bool)


def run(label, d, cols):
    ps = [cv_oof(d, cols, "logistic", np.ones(len(d), bool), s) for s in range(20)]
    p = np.mean(ps, axis=0)
    y = d.multiphase.values
    print(f"{label:62s} A+C {roc_auc_score(y[AC], p[AC]):.2f}   without doubtful {roc_auc_score(y[SURE], p[SURE]):.2f}")


print(f"T_solvus/T_solidus, no training: old {roc_auc_score(old.multiphase[AC], old.solvus_over_solidus[AC]):.2f} / {roc_auc_score(old.multiphase[SURE], old.solvus_over_solidus[SURE]):.2f}, "
      f"new {roc_auc_score(new.multiphase[AC], new.solvus_over_solidus[AC]):.2f} / {roc_auc_score(new.multiphase[SURE], new.solvus_over_solidus[SURE]):.2f}")
rest = [c for c in CALPHAD if c not in FLAGS]
run("old features", old, CALPHAD)
run("new features", new, CALPHAD)
run("old, with the new first-second-phase flags", old.assign(**{c: new[c] for c in FLAGS}), CALPHAD)
run("old, with everything new except the flags", new.assign(**{c: old[c] for c in FLAGS}), CALPHAD)
run("old, flags not used at all", old, rest)
run("new, flags not used at all", new, rest)
f = (new[FLAGS] != old[FLAGS]).any(axis=1)
print(f"\nflags changed in {int(f.sum())} alloys, {int((f & AC).sum())} of them with checked labels:")
for i in np.where(f & AC)[0]:
    name = lambda d: next((c[6:] for c in FLAGS if d[c][i]), "none")  # noqa: E731
    print(f"  {new.key[i]:52s} {name(old):6s} -> {name(new):6s} multiphase={new.multiphase[i]} doubtful={bool(new.doubtful[i])}")
