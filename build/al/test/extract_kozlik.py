"""
Extract the tables of supplementary material A of
  J. Kozlik et al., Phase equilibria of the Al-Ti-Nb-Zr-Ta system, J. Mater. Sci. (2026), doi:10.1007/s10853-026-13083-2 (arXiv:2604.09204), CC BY 4.0
(1673 K, 168 h): overall ("valid") and phase compositions by EDS, phases by XRD/EDS, and the predictions with TCHEA4 and TCHEA8 that the authors list.

    pdftotext -layout paper.pdf paper.txt;  python extract_kozlik.py paper.txt      -> kozlik2026_measured.csv, kozlik2026_tchea.csv
"""
import os
import re
import sys

import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
LABELS = r"(?<![\w-])(BCC2|BCC|B2|Sigma|Al3Zr5|Al4Zr5|C14|HCP|porosity)(?![\w-])"
TC = r"\b(LIQUID|BCC_B2|HCP_A3|SIGMA|C14_LAVES|AL3ZR5_D8M|AL3ZR2|AL4ZR5|AL3TI_D022|FCC_L12|TA1AL1|ZRO2_TETR|BCC_A2)\b((?:\s+-?\d+\.\d+)*)"
pages = [p for p in open(sys.argv[1]).read().split("\f") if re.search(r"^ *S\d_C\d\d_valid", p, re.M) and "ThermoCalc" in p]
meas, calc = [], []
for p in pages:
    lines = p.split("\n")
    head = next(l for l in lines if "ThermoCalc" in l)
    col = [m.start() for m in re.finditer("ThermoCalc", head)]
    h2 = next(l for l in lines if re.search(r"Al\s+U\(Al\)|Ti\s+U\(Ti\)", l))
    els = re.findall(r"(\w\w)\s+U\(", h2)
    starts = [min(m.start() for l in lines for m in re.finditer(TC, l) if abs(m.start() - c) < 45) for c in col] if col else []
    cur = None
    for l in lines:
        m = re.match(r"\s*(S\d_C\d\d)_(valid|P\d)\s+(.*)", l)
        tcs = [(k.start(), k.group(1), [float(q) for q in k.group(2).split()]) for k in re.finditer(TC, l)]
        left = l[:min([t[0] for t in tcs] + [len(l)])]
        if m:
            cur, what = m.group(1), m.group(2)
            v = [float(q) for q in re.findall(r"\d+\.\d+|\d+", m.group(3))[:2 * len(els)]]
            row = {"alloy": cur, "row": what, **{e: v[2 * i] for i, e in enumerate(els)}, **{"u_" + e: v[2 * i + 1] for i, e in enumerate(els)}}
            rest = m.group(3)
            f = re.findall(r"(?<![\d.])([01]\.\d{3})(?![\d])", rest)
            row["volume_fraction"] = float(f[0]) if f and what != "valid" else None
        elif cur and re.search(LABELS, left):
            row = {"alloy": cur, "row": "extra"}
        else:
            row = None
        if row is not None and cur:
            row["label"] = " ".join(re.findall(LABELS, left))
            row["note"] = "not visible in XRD" if "not visible" in left else ("overlap" if "overlap" in left else "")
            meas.append(row)
        if cur:
            for x, name, v in tcs:
                b = min(range(len(starts)), key=lambda i: abs(x - starts[i]))
                calc.append({"alloy": cur, "database": ["TCHEA4", "TCHEA8", "TCHEA8+O,N"][b], "phase": name, "mole_percent": v[0] if v else None, "composition": " ".join(map(str, v[1:])), "x": x})
m, c = pd.DataFrame(meas).drop_duplicates(), pd.DataFrame(calc)
c = c.drop_duplicates(["alloy", "database", "phase", "mole_percent", "composition"]).drop(columns="x")
m.to_csv(os.path.join(HERE, "kozlik2026_measured.csv"), index=False)
c.to_csv(os.path.join(HERE, "kozlik2026_tchea.csv"), index=False)
print(m.alloy.nunique(), "alloys;", m.groupby(m.alloy.str[:2]).alloy.nunique().to_dict())
s = c.groupby(["alloy", "database"]).mole_percent.sum().unstack()
print("sums of phase fractions not 100:", s[((s - 100).abs() > .5).any(axis=1)].to_string())
g = m.groupby("alloy").label.agg(lambda q: " ".join(x for x in q if x))
t = c.groupby(["alloy", "database"]).phase.agg(lambda q: "+".join(q)).unstack()
print(pd.concat([g, t], axis=1).to_string())
