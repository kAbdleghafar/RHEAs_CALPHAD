"""
How certain is the pooled class score of the Al alloys? Exact McNemar tests and bootstrap intervals (whole alloy systems resampled).
    python pooled_stats.py > pooled_stats.txt          (reads pooled_v11.csv, pooled_first.csv and ternary/noternary_pooled.csv)
"without ternary": version 11 built with RHEA10_NO_TERNARY=1 (see ternary/summary.py), all seven sets calculated and scored in the same way.
"""
import os
from math import comb
import numpy as np, pandas as pd
H = os.path.dirname(os.path.abspath(__file__)); E = ["Al", "Cr", "Hf", "Mo", "Nb", "Ta", "Ti", "V", "W", "Zr"]
a, b, c = (pd.read_csv(os.path.join(H, v)) for v in ("pooled_first.csv", "pooled_v11.csv", "ternary/noternary_pooled.csv"))
t = lambda s: s.astype(str) == "True"
a, b, c = (d[t(d.use)].reset_index(drop=True) for d in (a, b, c))
assert all((d.alloy == b.alloy).all() and (d["T_K"] == b["T_K"]).all() for d in (a, c))
o = t(b.obs_single); m = pd.DataFrame(dict(final=t(b.calc_single) == o, first=t(a.calc_single) == o, bare=t(c.calc_single) == o, last=b.set.isin(["test4", "test5"]), multi=~o, zr=b.Zr >= 1, sys=["-".join(e for e in E if r[e] > 0) for _, r in b.iterrows()]))


def mcnemar(x, y):
    n1, n2 = int((x & ~y).sum()), int((~x & y).sum()); n = n1 + n2
    return f"right only one way {n1} / only the other {n2}, p = {min(1, 2 * sum(comb(n, i) for i in range(min(n1, n2) + 1)) / 2 ** n):.3f}"


rng = np.random.default_rng(0)
for name, q in (("all", m), ("without Zr", m[~m.zr]), ("with Zr", m[m.zr])):
    q = q.copy(); q["fixed"] = q.multi if q.multi.mean() >= .5 else ~q.multi
    A = q.assign(n=1).groupby("sys")[["n", "final", "first", "fixed"]].sum().to_numpy(); B = A[rng.integers(0, len(A), (20000, len(A)))].sum(1)
    ci = lambda z: "{:+.2f} to {:+.2f}".format(*np.percentile(z / B[:, 0], [2.5, 97.5]))
    print(f"{name}: {len(q)} states, {len(A)} systems; final {q.final.sum()}, first {q['first'].sum()}, fixed answer {q.fixed.sum()}")
    print(f"  final against fixed: {mcnemar(q.final, q.fixed)}; difference in accuracy, 95 %: {ci(B[:, 1] - B[:, 3])}")
    print(f"  first against fixed: {mcnemar(q['first'], q.fixed)}; {ci(B[:, 2] - B[:, 3])}")
    print(f"  final against first: {mcnemar(q.final, q['first'])}")
    print(f"  without ternary terms {q.bare.sum()}; final against this: {mcnemar(q.final, q.bare)}")
q = m[m["last"]]; print(f"last two sets: {len(q)} states; without ternary terms {q.bare.sum()}, first {q['first'].sum()}, final {q.final.sum()}; first against without: {mcnemar(q['first'], q.bare)}; final against without: {mcnemar(q.final, q.bare)}")
