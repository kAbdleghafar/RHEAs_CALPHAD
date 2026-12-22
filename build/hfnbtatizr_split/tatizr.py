"""Ta-Ti-Zr: RHEA9's bcc gap against Hoch & Butrymowicz (1964), read off Fig. 6 of Gao et al., CMC 85 (2025), doi 10.32604/cmc.2025.067266.
python tatizr.py -> tatizr.csv. For each constant ternary L0: the solvus at the measured compositions (should be 1273 K on the boundary, below
1773 K for 'single', above for 'two') and the Zr content of the boundary at the measured Ta:Ti ratio."""
import csv
import os
import numpy as np
from bcc import HERE, Bcc
E = ["TA", "TI", "ZR"]
K = (("TA", "TI", "ZR"), 0)
Q = ["HF", "NB", "TA", "TI", "ZR"]
D = [(int(r["T_K"]), np.array([float(r[e]) for e in ("Ta", "Ti", "Zr")]), r["observed"]) for r in csv.DictReader(open(os.path.join(HERE, "hoch1964_tatizr.csv")))]


def zr_boundary(b, x, T):
    f = lambda z: b.second([x[0] / (x[0] + x[1]) * (1 - z), x[1] / (x[0] + x[1]) * (1 - z), z], T)[0] < 0
    zs = np.arange(.01, .6, .01)
    i = next((i for i, z in enumerate(zs) if f(z)), None)
    if i is None:
        return np.nan
    lo, hi = zs[i] - .01, zs[i]
    for _ in range(6):
        m = (lo + hi) / 2
        lo, hi = (lo, m) if f(m) else (m, hi)
    return 100 * hi


out = []
for L in (0, -10, -20, -30, -40, -55, -70, 10, 20, 30, 40, 55):
    b = Bcc(E, {K: (L * 1000, 0)})
    s = [b.solvus(x) for _, x, _ in D]
    z = [zr_boundary(b, x, T) - 100 * x[2] / x.sum() for T, x, o in D if o == "boundary"]
    ok = sum((v > T) == (o == "two") for v, (T, _, o) in zip(s, D) if o != "boundary")
    out.append([L] + [round(v) for v in s] + [round(float(np.mean(z)), 1), round(float(np.sqrt(np.mean(np.square(z)))), 1), f"{ok}/3",
               round(Bcc(Q, {K: (L * 1000, 0)}).solvus([1] * 5))])
    print(out[-1], np.round(z, 1), flush=True)
with open(os.path.join(HERE, "tatizr.csv"), "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["L0_kJ"] + [f"solvus {T}K {o} Ta{x[0]} Ti{x[1]} Zr{x[2]}" for T, x, o in D] + ["mean dZr at.%", "rms dZr at.%", "1773 K right", "HfNbTaTiZr solvus K"])
    w.writerows(out)
