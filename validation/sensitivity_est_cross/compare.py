"""
Compare RHEA9 with its variants whose estimated Laves endmembers are 45000 or 90000 J/mol instead of 60000.

    python compare.py > comparison.txt
"""
import os
import sys

import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "annealed"))
from score_annealed import obs_types, pred_types  # noqa: E402

base = pd.read_csv(os.path.join(HERE, "..", "mpea_ascast_9el_calphad.csv")).set_index("composition")
ann = pd.read_csv(os.path.join(HERE, "..", "annealed", "annealed_rhea9.csv"))


def score(d):
    u = d[~d.exclude]
    s, p = u.observed.str.strip() == "BCC", u.predicted == "BCC_A2"
    t = [not q and obs_types(o) <= pred_types(x) for q, o, x in zip(p, u.observed, u.predicted)]
    return f"class right {(s == p).sum()}/{len(u)}, phase type right {sum(a and not b for a, b in zip(t, s))}/{(~s).sum()}"


print("RHEA9 (60000), heat-treated:", score(ann))
for e in (45000, 90000):
    print(f"\n== estimate {e} J/mol")
    v = pd.read_csv(os.path.join(HERE, f"crvw_est{e}_calphad.csv")).set_index("composition")
    b = base.loc[v.index]
    assert (v.status == "ok").all() and len(v) == 33
    for c in ("T_liquidus_K", "T_solidus_K", "T_solvus_K"):
        print(f"as cast, {c}: largest change {(v[c] - b[c]).abs().max():.1f} K")
    print("as cast, class (window < 100 K) changed:", int(((v.bcc_window_K < 100) != (b.bcc_window_K < 100)).sum()), "of", len(v))
    for c in ("phases_1273K", "first_second_phase"):
        print(f"as cast, {c} changed:", int((v[c] != b[c]).sum()), "of", len(v))
    for a, r in v[(v.T_solvus_K - b.T_solvus_K).abs() > 10].iterrows():
        print(f"    {a}: solvus {b.T_solvus_K[a]:.0f} -> {r.T_solvus_K:.0f} K, {b.first_second_phase[a]} -> {r.first_second_phase}")
    w = pd.read_csv(os.path.join(HERE, f"annealed_est{e}.csv"))
    assert (w.alloy == ann.alloy).all() and (w.T_K == ann.T_K).all()
    d = (w.T_solvus_K - ann.T_solvus_K).abs()
    print("heat-treated:", score(w), f"| largest solvus change {d.max():.1f} K")
    m = w.predicted != ann.predicted
    print("heat-treated, predicted phases changed:", int((m & ~w.exclude).sum()), "scored entries")
    for i in w.index[m | (d > 10)]:
        print(f"    {w.alloy[i]} {w.T_K[i]:.0f} K ({w.observed[i]}): {ann.predicted[i]} -> {w.predicted[i]}, solvus {ann.T_solvus_K[i]:.0f} -> {w.T_solvus_K[i]:.0f} K")
