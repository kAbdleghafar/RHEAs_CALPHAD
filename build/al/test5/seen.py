"""Which alloys of alloys.csv were calculated before? (README.md, rule 4; the measured and the nominal composition are compared)     python seen.py    writes the columns seen, related into seen.csv"""
import os, re
import numpy as np, pandas as pd
H = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(H, ".."); E = ["Al", "Cr", "Hf", "Mo", "Nb", "Ta", "Ti", "V", "W", "Zr"]
rd = lambda p: pd.read_csv(os.path.join(D, p)); L = []
b = rd("test/borg_al.csv"); L.append(b.assign(set="borg " + b.state))
s = rd("test/superalloys_measured.csv"); L.append(s[s.phase == "overall"].assign(set="superalloys"))
k = rd("test/kozlik2026_measured.csv"); L.append(k[k.row == "valid"].assign(set="kozlik 2026", T_K=1673))
L.append(rd("test2/phases_measured.csv").assign(set="test2")); L.append(rd("test3/alloys.csv").assign(set="test3")); L.append(rd("test2/ordering_measured.csv").assign(set="ordering", T_K=np.nan))
L.append(rd("test4/alloys.csv").rename(columns={"id": "alloy"}).assign(set="test4"))
o = pd.concat(L, ignore_index=True).reindex(columns=["set", "alloy", "T_K"] + E); o[E] = o[E].fillna(0); o[E] = o[E].div(o[E].sum(axis=1), axis=0) * 100
a = pd.read_csv(os.path.join(H, "alloys.csv")).reindex(columns=["id", "T_K"] + E).fillna(0); a[E] = a[E].div(a[E].sum(axis=1), axis=0) * 100; r = []
def nominal(n):
    p = re.findall(r"([A-Z][a-z]?)([0-9.]*)", n)
    if n[0].isdigit() or any(e not in E for e, _ in p): return None
    d = {e: float(x or 1) for e, x in p}; return np.array([100 * d.get(e, 0) / sum(d.values()) for e in E])


for q in a.itertuples():
    k = [np.array([getattr(q, e) for e in E])] + ([nominal(q.id)] if nominal(q.id) is not None else [])
    m = o[np.any([np.abs(o[E].values - x).max(1) <= 1 for x in k], axis=0)]; same = m[(m.T_K - q.T_K).abs() < 100]
    r.append(dict(id=q.id, T_K=q.T_K, seen=int(len(same) > 0), related=int(len(m) > 0 and len(same) == 0), where="; ".join(f"{x.set} {x.T_K:.0f}" for x in m.itertuples())))
r = pd.DataFrame(r); r.to_csv(os.path.join(H, "seen.csv"), index=False); print(r.to_string(index=False))
