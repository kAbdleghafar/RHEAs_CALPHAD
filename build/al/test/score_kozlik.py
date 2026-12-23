"""
Score test A with the rules of README.md.

    python score_kozlik.py CALCULATED.csv LABEL [CALCULATED2.csv LABEL2 ...]     (TCHEA4 and TCHEA8 are always included)
"""
import os
import re
import sys

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
E = ["Al", "Ti", "Zr", "Nb", "Ta"]
m = pd.read_csv(os.path.join(HERE, "kozlik2026_measured.csv"))
t = pd.read_csv(os.path.join(HERE, "kozlik2026_tchea.csv"))
ALZR = re.compile("ZR|AL3M5|AL3M2|AL2M3|AL3M4|ALM_B33|D023|C14|B82")


def kind(p):
    if p in ("BCC_B2", "B2_BCC", "BCC_A2", "BCC", "B2", "BCC2"):
        return "bcc"
    if p.upper().startswith("SIGMA"):
        return "sigma"
    if p == "Al3Zr5" or ALZR.search(p):
        return "AlZr"
    return p.lower()


obs = {}
for a, g in m.groupby("alloy"):
    k = {kind(x) for q in g.label.dropna() for x in q.split() if x != "porosity"}
    comp = {}
    for _, r in g[g.row.str.startswith("P") & g.label.notna()].iterrows():
        k0 = kind(r.label.split()[0])
        comp.setdefault(k0, []).append(r[E].fillna(0).values.astype(float))
    obs[a] = k, {q: np.mean(c, axis=0) for q, c in comp.items()}


def tchea(name):
    out = {}
    for _, r in t[t.database == name].iterrows():
        out.setdefault(r.alloy, []).append((r.phase, r.mole_percent, None if not isinstance(r.composition, str) else [float(q) for q in r.composition.split()]))
    return out


def ours(path):
    out = {}
    for _, r in pd.read_csv(path).iterrows():
        out.setdefault(r.alloy, []).append((r.phase, r.mole_percent, r[E].fillna(0).values.astype(float)))
    return out


runs = {"TCHEA4": tchea("TCHEA4"), "TCHEA8": tchea("TCHEA8"), **{sys.argv[i + 1]: ours(sys.argv[i]) for i in range(1, len(sys.argv), 2)}}
rows = []
for name, r in runs.items():
    for group, sel in (("S1 Al-Ti-Nb-Zr-Ta", "S1"), ("S2 Al-Nb-Zr-Ta", "S2"), ("S3 no Al", "S3")):
        al = [a for a in sorted(obs) if a.startswith(sel)]
        k = {a: {kind(p) for p, f, _ in r[a] if f >= 1} for a in al}
        rows.append({"database": name, "group": group, "n": len(al), "single bcc right": sum((k[a] == {"bcc"}) == (obs[a][0] == {"bcc"}) for a in al),
                     "sigma right": sum(("sigma" in k[a]) == ("sigma" in obs[a][0]) for a in al), "Al-Zr right": sum(("AlZr" in k[a]) == ("AlZr" in obs[a][0]) for a in al),
                     "whole phase set right": sum(k[a] == obs[a][0] for a in al), "liquid predicted": sum("liquid" in k[a] for a in al)})
print(pd.DataFrame(rows).to_string(index=False))
print("\nmeasured: " + "; ".join(f"{s}: single bcc {sum(o[0] == {'bcc'} for a, o in obs.items() if a.startswith(s))}, sigma {sum('sigma' in o[0] for a, o in obs.items() if a.startswith(s))}, Al-Zr {sum('AlZr' in o[0] for a, o in obs.items() if a.startswith(s))}" for s in ("S1", "S2", "S3")))
