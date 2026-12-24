"""
Scores of the third test, rules in README.md.   python score3.py CALCULATED.csv
"""
import os
import sys

import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
E = ["Al", "Mo", "Nb", "Ta", "Ti", "Zr"]
Q = ["AlZr", "B2", "bcc", "NbTa_bcc", "sigma_like"]
ALLOWED = {"hexagonal Ti-Al phase": {"ALTI3_D019", "TI3TAAL2_B82"}}
a = pd.read_csv(os.path.join(HERE, "alloys.csv"))
m = pd.read_csv(os.path.join(HERE, "phases.csv"))


def alzr(p):
    return p == "AL3M5_D88" or "ZR" in p or p in ("AL3M2", "AL2M3", "AL3M4", "ALM_B33")


if __name__ == "__main__":
    c = pd.read_csv(sys.argv[1])
    c[E] = c[E].fillna(0)
    c = c[c.mole_percent >= 1]
    rows, comp = [], []
    for r in a.itertuples():
        q = c[(c.alloy == r.alloy) & (c.T_K == r.T_K)]
        b = q[q.phase == "B2_BCC"]
        nt = b.Nb + b.Ta
        cal = dict(AlZr=q.phase.map(alzr).any(), B2=(b.order > .05).any(), bcc=(b.order <= .05).any(), NbTa_bcc=len(b) > 1 and nt.max() - nt.min() >= 10, sigma_like=(q.phase == "SIGMA_D8B").any())
        other = {p for p in q.phase if p not in ("B2_BCC", "SIGMA_D8B") and not alzr(p)} - ALLOWED.get(r.extra_allowed, set())
        ok = {k: None if pd.isna(getattr(r, k)) else bool(getattr(r, k)) == bool(cal[k]) for k in Q}
        rows.append(dict(alloy=r.alloy, T_K=r.T_K, seen=r.seen, **ok, whole=all(v is not False for v in ok.values()) and not other,
                         measured=" + ".join(k for k in Q if getattr(r, k) == 1) or "single bcc/B2",
                         calculated=" + ".join(f"{p.mole_percent:.0f} % {('B2' if p.order > .05 else 'bcc') if p.phase == 'B2_BCC' else p.phase}" for p in q.sort_values("mole_percent", ascending=False).itertuples())))
        for s in m[(m.alloy == r.alloy) & (m.T_K == r.T_K)].itertuples():
            k = q[q.phase.map(alzr)] if s.phase == "AlZr" else q[q.phase == "SIGMA_D8B"] if s.phase == "sigma_like" else b if s.phase in ("B2", "bcc", "matrix", "NbTa_bcc") else q[q.phase.isin(ALLOWED["hexagonal Ti-Al phase"])]
            els = [e for e in E if getattr(r, e) > 0]
            x = pd.Series({e: getattr(s, e) for e in els})
            if len(k):
                d = (k[els] - x).abs().mean(axis=1)
                k = k.loc[d.idxmin()]
                comp.append(f"{r.alloy} {r.T_K} K {s.phase}: measured {x.to_dict()} calculated {k.phase} { {e: round(float(k[e]), 1) for e in els} }, mean abs. difference {d.min():.1f}")
            else:
                comp.append(f"{r.alloy} {r.T_K} K {s.phase}: not calculated")
    o = pd.DataFrame(rows)
    print(o[["alloy", "T_K", "whole", "measured", "calculated"]].to_string(index=False))
    for name, q in (("all rows", o), ("new alloys only", o[o.seen == 0])):
        print(f"\n{name}: " + "; ".join(f"{k} {sum(v is True for v in q[k])} of {sum(v is not None for v in q[k])}" for k in Q + ["whole"]))
    print("\n" + "\n".join(comp))
