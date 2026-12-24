"""
Scores of E1 and E3 (README.md).   python score2.py RESULT.csv
"""
import json
import os
import sys

import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
m = pd.read_csv(os.path.join(HERE, "phases_measured.csv"))
r = pd.read_csv(sys.argv[1]).set_index("row")
rows = []
for k, a in m.iterrows():
    ph = [p for p in json.loads(r.phases[k]) if p[1] >= .01]
    bcc = [p for p in ph if p[0] == "B2_BCC"]
    lav = [p for p in ph if "LAVES" in p[0]]
    a15 = [p for p in ph if "A15" in p[0]]
    c = dict(two_bcc=len(bcc) > 1, B2=any(p[3] > .05 for p in bcc), laves=bool(lav), a15=bool(a15))
    other = [p[0] for p in ph if p not in bcc + lav + a15]
    ok = {q: (None if pd.isna(a[q]) else bool(a[q]) == c[q]) for q in c}
    rows.append(dict(alloy=a.alloy, T_K=a.T_K, seen=a.seen, **ok, other=not other, whole=all(v is not False for v in ok.values()) and not other,
                     measured="".join(f"{q}={int(a[q])} " for q in c if not pd.isna(a[q])) + ("" if pd.isna(a.B2_percent) else f"B2 {a.B2_percent:.0f} %"),
                     calculated=" + ".join(f"{100 * p[1]:.0f} % {'B2' if p[0] == 'B2_BCC' and p[3] > .05 else 'bcc' if p[0] == 'B2_BCC' else p[0]}" for p in sorted(ph, key=lambda p: -p[1]))))
o = pd.DataFrame(rows)
print(o[["alloy", "T_K", "whole", "measured", "calculated"]].to_string(index=False))
for name, q in (("all rows", o), ("without alloys seen before", o[o.seen == 0])):
    print(f"\n{name}: " + "; ".join(f"{c} {int(sum(v is True for v in q[c]))} of {int(sum(v is not None for v in q[c]))}" for c in ("two_bcc", "B2", "laves", "a15", "other", "whole")))
c = pd.read_csv(os.path.join(HERE, "compositions_measured.csv"))
E = ["Ta", "Mo", "Cr", "Ti", "Al"]
print("\nE3, at.%")
for (al, T), g in c.groupby(["alloy", "T_K"]):
    k = m[(m.alloy == al) & (m.T_K == T)].index[0]
    bcc = sorted([p for p in json.loads(r.phases[k]) if p[0] == "B2_BCC" and p[1] >= .01], key=lambda p: p[2]["Al"])
    for _, q in g.iterrows():
        p = (bcc[0] if q.phase == "A2" else bcc[-1]) if len(bcc) > 1 else None
        print(al, T, q.phase, "measured", {e: q[e] for e in E}, "calculated", p and {e: round(p[2][e], 1) for e in E}, "" if p is None else f"mean abs. difference {sum(abs(p[2][e] - q[e]) for e in E) / 5:.1f}")
