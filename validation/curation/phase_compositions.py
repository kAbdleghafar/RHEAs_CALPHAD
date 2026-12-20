"""
Compare the compositions of the two bcc phases measured in as-cast (and annealed) alloys with
the RHEA9 equilibrium tie-line at the same overall composition.

Measured: dendrite (bcc1) and interdendrite (bcc2) compositions, at.%, from
  Todai et al., Scripta Mater. 129 (2017) 65, 10.1016/j.scriptamat.2016.10.028 (EPMA-WDS, as cast;
      "similar" after 168 h at 1273 K);
  Wang & Xu, Mater. Sci. Eng. C 73 (2017) 80, 10.1016/j.msec.2016.12.057 (EDX, as cast);
  Wang et al., J. Alloys Compd. 803 (2019) 778, 10.1016/j.jallcom.2019.06.138, Table 2 (EDX, as cast).
Calculated: RHEA9 equilibrium at the nominal composition, at several temperatures.

    python phase_compositions.py          -> out/phase_compositions.csv, printed table
"""
import os
import sys

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..", "..")
sys.path.insert(0, ROOT)
import calphad_screen as cs  # noqa: E402

TDB = os.path.join(ROOT, "database", "RHEA9-SGTE.tdb")

# alloy, source, state, phase, composition (at.%)
MEASURED = [
    ("MoNbTaTiZr", "Todai 2017", "as cast", "dendrite", dict(Ti=15.5, Nb=22.4, Ta=30.8, Zr=8.4, Mo=22.9)),
    ("MoNbTaTiZr", "Todai 2017", "as cast", "interdendrite", dict(Ti=24.7, Nb=13.6, Ta=7.7, Zr=40.9, Mo=13.1)),
    ("MoNbTaTiZr", "Wang & Xu 2017", "as cast", "dendrite", dict(Ti=15, Zr=10, Nb=20, Ta=31, Mo=24)),
    ("MoNbTaTiZr", "Wang & Xu 2017", "as cast", "interdendrite", dict(Ti=24, Zr=43, Nb=12, Ta=8, Mo=13)),
    ("HfNbTaTiWZr", "Wang 2019", "as cast", "dendrite", dict(W=29.05, Ta=25.18, Nb=24.51, Hf=7.68, Zr=4.30, Ti=9.28)),
    ("HfNbTaTiWZr", "Wang 2019", "as cast", "interdendrite", dict(W=8.07, Ta=14.32, Nb=13.86, Hf=20.08, Zr=21.03, Ti=22.64)),
    ("HfMoNbTaTiWZr", "Wang 2019", "as cast", "dendrite", dict(W=22.94, Ta=18.02, Mo=16.2, Nb=17.04, Hf=9.1, Zr=6.15, Ti=10.55)),
    ("HfMoNbTaTiWZr", "Wang 2019", "as cast", "interdendrite", dict(W=7.22, Ta=12.95, Mo=15.44, Nb=13.12, Hf=16.05, Zr=19.52, Ti=15.7)),
]
ALLOYS = {"MoNbTaTiZr": "Mo Nb Ta Ti Zr", "HfNbTaTiWZr": "Hf Nb Ta Ti W Zr", "HfMoNbTaTiWZr": "Hf Mo Nb Ta Ti W Zr"}
TEMPS = [1273.0, 1473.0, 1673.0, 1873.0]


def calc(name):
    els = ALLOYS[name].split()
    x = {e: 1.0 / len(els) for e in els}
    cs._use_system(x)
    res = cs._robust(x, TEMPS, {})
    rows = []
    for T, (_, phs) in zip(TEMPS, res):
        bcc = [p for p in phs if p[0].startswith("BCC")]
        others = [p[0] for p in phs if not p[0].startswith("BCC")]
        # order the bcc phases by their (Zr + Hf + Ti) content: first = refractory-rich (dendrite-like)
        comps = cs._W["comps"][:-1]
        low_tm = [comps.index(e) for e in ("TI", "ZR", "HF") if e in comps]
        bcc.sort(key=lambda p: p[2][low_tm].sum())
        labels = ["dendrite-like", "interdendrite-like"] if len(bcc) == 2 else ["bcc"] * len(bcc)
        for lab, p in zip(labels, bcc):
            comp = {c.capitalize(): 100 * float(v) for c, v in zip(comps, p[2])}
            rows.append(dict(alloy=name, source="RHEA9", state=f"{T:.0f} K", phase=lab, fraction=round(p[1], 3),
                             others="+".join(others), **{k: round(v, 1) for k, v in comp.items()}))
    return rows


def main():
    cs._init(TDB)
    rows = [dict(alloy=a, source=s, state=st, phase=ph, **c) for a, s, st, ph, c in MEASURED]
    for name in ALLOYS:
        rows += calc(name)
    d = pd.DataFrame(rows)
    order = ["alloy", "source", "state", "phase", "fraction", "others", "Ti", "Zr", "Hf", "Nb", "Ta", "Mo", "W"]
    d = d[[c for c in order if c in d]]
    os.makedirs(os.path.join(HERE, "out"), exist_ok=True)
    d.to_csv(os.path.join(HERE, "out", "phase_compositions.csv"), index=False)
    with pd.option_context("display.width", 200, "display.max_rows", 200):
        print(d.to_string(index=False))


if __name__ == "__main__":
    main()
