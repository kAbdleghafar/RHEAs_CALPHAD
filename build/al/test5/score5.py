"""Scores of the fifth test (as ../test4/score4.py; rows with extra = 1 are not counted), rules in README.md.   python score5.py OUT.csv"""
import os, sys
import pandas as pd
H = os.path.dirname(os.path.abspath(__file__)); E = ["Al", "Cr", "Mo", "Nb", "Ta", "Ti", "V", "Zr"]; Q = ["single", "B2", "AlZr", "sigma", "Laves", "A15", "bcc_pair"]
a = pd.read_csv(os.path.join(H, "alloys.csv")).merge(pd.read_csv(os.path.join(H, "seen.csv")), on=["id", "T_K"]); m = pd.read_csv(os.path.join(H, "phases.csv"))
c = pd.read_csv(sys.argv[1]); c[E] = c[E].fillna(0); c = c[c.mole_percent >= 1]


def kind(p):
    if p == "B2_BCC": return "bcc"
    if p == "SIGMA_D8B": return "sigma"
    if "LAVES" in p: return "Laves"
    if "A15" in p: return "A15"
    # compounds with Al and Zr as main elements, as in ../test3, and the Al-Nb-Zr phase tau1 (Al + Zr about 85 at.%)
    if p == "ALMO4ZR9": return p
    if p == "AL3M5_D88" or "ZR" in p or p in ("AL3M2", "AL2M3", "AL3M4", "ALM_B33", "TAU1"): return "AlZr"
    return p


c["kind"] = c.phase.map(kind); rows, comp = [], []
for r in a.itertuples():
    q = c[(c.id == r.id) & (c.T_K == r.T_K)]; assert len(q), r.id
    b = q[q.kind == "bcc"]; k = set(q.kind)
    cal = dict(single=len(q) == 1 and len(b) == 1, B2=(b.order > .05).any(), AlZr="AlZr" in k, sigma="sigma" in k, Laves="Laves" in k, A15="A15" in k, bcc_pair=len(b) > 1)
    ok = {n: None if pd.isna(getattr(r, n)) else bool(getattr(r, n)) == bool(cal[n]) for n in Q}; other = k - {"bcc", "sigma", "Laves", "A15", "AlZr"}
    miss = [] if len(b) else ["no bcc"]
    # order in slowly cooled samples does not count for "whole" (reported on its own)
    w = all(v is not False for n, v in ok.items() if not (n == "B2" and r.cooled)) and not other and not miss
    rows.append(dict(id=r.id, T_K=r.T_K, extra=r.extra, seen=r.seen, related=r.related, cooled=r.cooled, **ok, whole=w, measured=("bcc" if r.single == 1 else "bcc + " + " + ".join(n for n in ("AlZr", "sigma", "Laves", "A15") if getattr(r, n) == 1)) + (" (B2)" if r.B2 == 1 else ""),
                     calculated=" + ".join(f"{p.mole_percent:.0f} % {('B2' if p.order > .05 else 'bcc') if p.kind == 'bcc' else p.phase}" for p in q.sort_values("mole_percent", ascending=False).itertuples())))
    for s in m[(m.id == r.id) & (m.T_K == r.T_K)].itertuples():
        z = q[q.kind == s.phase]; e = [i for i in E if getattr(r, i) > 0]; x = pd.Series({i: getattr(s, i) for i in e})
        if len(z):
            d = (z[e] - x).abs().mean(axis=1); y = z.loc[d.idxmin()]; comp.append(dict(id=r.id, T_K=r.T_K, phase=s.phase, diff=d.min(), measured_percent=s.percent, calculated_percent=z.mole_percent.sum(), measured=x.to_dict(), calculated={i: round(float(y[i]), 1) for i in e}))
        else: comp.append(dict(id=r.id, T_K=r.T_K, phase=s.phase, diff=None, measured_percent=s.percent))
o = pd.DataFrame(rows); print(o[["id", "T_K", "whole", "measured", "calculated"]].to_string(index=False)); n = lambda v: sum(x is True or x == True for x in v if x is not None)
new = (o.seen == 0) & (o.related == 0) & (o.extra == 0)
for name, q in (("new alloys (the blind test)", o[new]), ("related", o[(o.related == 1) & (o.extra == 0)]), ("seen", o[(o.seen == 1) & (o.extra == 0)]), ("extra, not counted", o[o.extra == 1])):
    print(f"\n{name}, {len(q)} rows: " + "; ".join(f"{k} {n(q[k])} of {q[k].notna().sum()}" for k in Q if q[k].notna().any()) + f"; whole {q.whole.sum()} of {len(q)}")
t = a[new.values]; print("\nalways the most frequent answer (new alloys): " + "; ".join(f"{k} {int(t[k].value_counts().max())} of {t[k].notna().sum()}" for k in Q if t[k].notna().any()))
p = pd.DataFrame(comp); print("\nphase compositions, mean absolute difference per element, at.%:"); print(p.groupby("phase")["diff"].agg(["mean", "max", "count", "size"]).round(1).to_string()); print(p.drop(columns=["measured", "calculated"]).round(1).to_string(index=False))
p.to_csv(sys.argv[1].replace(".csv", "_compositions.csv"), index=False)
