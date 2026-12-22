"""
Score RAPTOR and RHEA9 on the same heat-treated entries.

    python score_raptor.py annealed_raptor.csv comparison.md

Class only (single bcc or more than one phase): RAPTOR has no hexagonal Laves phases and names its compounds
differently, so the phase type is not compared.
"""
import os
import sys
from math import comb

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "annealed"))
from score_annealed import system  # noqa: E402

r = pd.read_csv(sys.argv[1])
o = pd.read_csv(os.path.join(HERE, "..", "annealed", "annealed_rhea9.csv"))
assert (r.alloy == o.alloy).all() and (r.T_K == o.T_K).all()
d = pd.DataFrame(dict(alloy=r.alloy, T_K=r.T_K, observed=r.observed, RHEA9=o.predicted, RAPTOR=r.predicted, exclude=r.exclude))
d["later"] = np.arange(len(d)) >= 45
d["single"] = d.observed.str.strip() == "BCC"
for n in ("RHEA9", "RAPTOR"):
    d[n + "_ok"] = (d[n] == "BCC_A2") == d.single
u = d[~d.exclude]
out = ["# RAPTOR and RHEA9 on the same heat-treated alloys", "",
       "| entries | scored | database | class accuracy | single bcc kept | multiphase found | MCC |", "|---|---|---|---|---|---|---|"]
for name, g in (("all", u), ("first 45", u[~u.later]), ("later 58", u[u.later])):
    for n in ("RHEA9", "RAPTOR"):
        s, m = g[g.single], g[~g.single]
        y, p = ~g.single, g[n] != "BCC_A2"
        mcc = np.corrcoef(y, p)[0, 1] if p.nunique() > 1 else float("nan")
        out.append(f"| {name} | {len(g)} | {n} | {g[n + '_ok'].mean():.2f} ({g[n + '_ok'].sum()}/{len(g)}) | {s[n + '_ok'].sum()}/{len(s)} "
                   f"| {m[n + '_ok'].sum()}/{len(m)} | {mcc:.2f} |")
b, c = int((u.RHEA9_ok & ~u.RAPTOR_ok).sum()), int((~u.RHEA9_ok & u.RAPTOR_ok).sum())
p = min(1.0, 2 * sum(comb(b + c, k) for k in range(min(b, c) + 1)) / 2 ** (b + c))
sysm = u.groupby(u.alloy.map(system))[["RHEA9_ok", "RAPTOR_ok"]].mean().mean()
out += ["", f"- Right only with RHEA9: {b}. Right only with RAPTOR: {c}. Exact McNemar test: p = {p:.3g}.",
        f"- Each alloy system counted once: RHEA9 {sysm.RHEA9_ok:.2f}, RAPTOR {sysm.RAPTOR_ok:.2f}.", "",
        "Entries where the two differ:", "", "| alloy | T (K) | observed | RHEA9 | RAPTOR | right |", "|---|---|---|---|---|---|"]
for x in u[u.RHEA9_ok != u.RAPTOR_ok].itertuples():
    out.append(f"| {x.alloy} | {x.T_K:.0f} | {x.observed} | {x.RHEA9} | {x.RAPTOR} | {'RHEA9' if x.RHEA9_ok else 'RAPTOR'} |")
both = u[~u.RHEA9_ok & ~u.RAPTOR_ok]
out += ["", "Wrong with both: " + "; ".join(f"{x.alloy} {x.T_K:.0f} K" for x in both.itertuples()) + "."]
open(sys.argv[2], "w").write("\n".join(out) + "\n")
print("\n".join(out))
