"""Deviation of the calculated solidus and liquidus from measured_points.csv.

The sign is calculated minus measured. The baseline is the mole-fraction
average of the melting points of the pure elements in the same database."""
import os

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
TM = dict(Cr=2180, Hf=2506, Mo=2896, Nb=2750, Ta=3290, Ti=1941, V=2183, W=3695, Zr=2128)
d = pd.read_csv(os.path.join(HERE, "calculated.csv"))
m = d.T_meas_K
d["dS"], d["dL"] = d.T_solidus_K - m, d.T_liquidus_K - m
d["dMix"] = sum(d[e] * t for e, t in TM.items()) - m


def line(g, name):
    s = f"{name:34s} n={len(g):3d}"
    for c, l in (("dS", "solidus"), ("dL", "liquidus"), ("dMix", "mixture")):
        v = g[c]
        s += f" | {l} mean {v.mean():+5.0f} mean|d| {v.abs().mean():4.0f} rms {np.sqrt((v**2).mean()):4.0f} max {v.abs().max():4.0f}"
    print(s)


for (src, kind), g in d[d.source.str.contains("map")].groupby(["source", "kind"], sort=False):
    line(g, f"{src}, {kind}")
print("\nBinary edges by system")
for (src, sy), g in d[d.kind == "binary edge"].assign(
        sy=lambda q: q.alloy.str.replace(r"[\d.]", "", regex=True)).groupby(["source", "sy"]):
    line(g, f"{src}: {sy}")
print("\nBy measured temperature, ternary points")
t = d[d.kind == "ternary"]
for src, g in t.groupby("source", sort=False):
    for lo, hi in ((1500, 1900), (1900, 2100), (2100, 2300), (2300, 2500), (2500, 2800)):
        q = g[(g.T_meas_K >= lo) & (g.T_meas_K < hi)]
        if len(q):
            line(q, f"{src}: {lo}-{hi} K")
print("\nCr-Mo-Nb ternary points by calculated primary phase")
for p, g in t[t.source.str.startswith("Cr")].groupby("primary_phase"):
    line(g, p)
print("\nSingle alloys")
s = d[d.kind.isin(["single alloy", "commercial alloy"])]
print(s[["alloy", "quantity", "T_meas_K", "u_K", "T_solidus_K", "T_liquidus_K", "dS", "dL", "dMix"]].to_string(index=False))
c = s[s.kind == "commercial alloy"]
line(c, "commercial alloys")
line(c[~c.alloy.str.contains("D-36")], "commercial alloys without D-36")

print("\nMeasured value inside the calculated melting interval (widened by 20 K)")
for name, g in (("Nb-Ti-Zr map, ternary", t[t.source.str.startswith("Nb")]), ("single and commercial alloys", s)):
    k = ((g.T_meas_K >= g.T_solidus_K - 20) & (g.T_meas_K <= g.T_liquidus_K + 20)).sum()
    print(f"{name}: {k} of {len(g)}")
q = d[(d.source == "Nb-Ti-Zr map") & (d.kind == "ternary")]
print("\nNb-Ti-Zr ternary points, solidus deviation by Nb content (mole fraction)")
for lo, hi in ((0, 0.15), (0.15, 0.3), (0.3, 0.5), (0.5, 1.0)):
    line(q[(q.Nb >= lo) & (q.Nb < hi)], f"Nb {lo:.2f}-{hi:.2f}")
