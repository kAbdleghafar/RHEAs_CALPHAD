"""
Ti-W: the five open assessments against the measured bcc gap, solidus and collapse temperatures, and against DFT.

    python compare_tiw.py SGTE_DATASET_DIR > compare_tiw.txt

Measured: Rudy, AFML-TR-65-2 Part V (1969, DTIC AD0689843), Fig. III.A.8.2 (printed page 70), read from the figure (about 10 K).
"Incipient melting" = solidus; "specimen collapsed" = lower limit of the liquidus. Two bcc phases or one after equilibration: the points around the gap.
"""
import os
import sys
import warnings

import numpy as np
from pycalphad import Database, calculate, equilibrium, variables as v

warnings.filterwarnings("ignore")
R = 8.314462
SOL = [(2.2, 1720), (9.7, 1795), (14.7, 1833), (20, 1853), (25, 1935), (30, 1920), (35, 1990), (40, 2006), (45, 2020), (50, 2067), (55, 2102), (65, 2157), (70, 2235), (80, 2407), (90, 2870)]
COL = [(10, 1845), (15, 1950), (20, 2003), (25, 2136), (30, 2143), (40, 2405), (50, 2532), (70, 2842), (80, 3042), (90, 3212)]
DRAWN = [(20, 2230), (40, 2600), (60, 2920), (80, 3190)]   # dashed liquidus of Fig. III.A.8.1, about 30 K
TWO = [(25, 1206), (25, 1128), (35, 1204), (35, 1122), (45, 1131)]
ONE = [(25, 1291), (35, 1287), (15, 1124), (55, 1125), (65, 1130)]
X = np.linspace(.001, .999, 999)


SETS = ("TiW-96Jon-LB", "TiW-93Jon", "TiW-93Jin", "TiW-98Sau", "TiW-25Spi")


def path(n):
    """TiW-25Spi (Table 3 of the paper, on SGTE unaries) is in this folder, the others in the SGTE collection"""
    return os.path.join(os.path.dirname(os.path.abspath(__file__)) if n == "TiW-25Spi" else sys.argv[1], n + ".tdb")


def gm(db, T, out="GM"):
    p = np.c_[1 - X, X, np.ones(len(X))]
    return calculate(db, ["TI", "W", "VA"], "BCC_A2", T=T, P=101325, N=1, output=out, points=p)[out].values.squeeze()


def gap(db, T):
    """widest tie line of the lower convex hull, at.% W"""
    g, h = gm(db, T), []
    for i in range(len(X)):
        while len(h) > 1 and (g[h[-1]] - g[h[-2]]) * (X[i] - X[h[-2]]) >= (g[i] - g[h[-2]]) * (X[h[-1]] - X[h[-2]]):
            h.pop()
        h.append(i)
    w = max(zip(h, h[1:]), key=lambda q: q[1] - q[0])
    return (100 * X[w[0]], 100 * X[w[1]]) if w[1] - w[0] > 4 else None


def melting(db):
    """solidus and liquidus over x from common tangents on a grid"""
    out = []
    for T in np.arange(1960., 3690., 15):
        xl = calculate(db, ["TI", "W", "VA"], "LIQUID", T=T, P=101325, N=1, points=np.c_[1 - X, X]).GM.values.squeeze()
        xb = gm(db, T)
        pts = sorted([(x, a, "L") for x, a in zip(X, xl)] + [(x, a, "B") for x, a in zip(X, xb)])
        h = []
        for p in pts:
            if h and h[-1][0] == p[0]:
                if p[1] >= h[-1][1]:
                    continue
                h.pop()
            while len(h) > 1 and (h[-1][1] - h[-2][1]) * (p[0] - h[-2][0]) >= (p[1] - h[-2][1]) * (h[-1][0] - h[-2][0]):
                h.pop()
            h.append(p)
        for a, b in zip(h, h[1:]):
            if a[2] != b[2] and b[0] - a[0] > .002:
                l, s = (a, b) if a[2] == "L" else (b, a)
                out.append((T, l[0], s[0]))
    return np.array(out)


if __name__ == "__main__":
    for n in SETS:
        db = Database(path(n))
        i = [250, 499, 749]
        hm, gx, sx = gm(db, 1500, "HM_MIX"), gm(db, 1500, "GM_MIX"), gm(db, 1500, "SM_MIX")
        print(f"\n{n}{' (RHEA9 before)' if 'LB' in n else ''}: dH at x(W) = .25/.5/.75: " + " ".join(f"{hm[k] / 1e3:.1f}" for k in i) + f" kJ/mol; mixing entropy at x = .5: {sx[499]:.1f} J/mol/K")
        gi = R * 1473 * (X * np.log(X) + (1 - X) * np.log(1 - X))
        print("  Gex at x = .25/.5/.75, 1473 K: " + " ".join(f"{q / 1e3:.1f}" for q in (gm(db, 1473, "GM_MIX") - gi)[i]) + " kJ/mol")
        print("  mixing entropy at x = .25/.5/.75 (ideal 4.7 5.8 4.7): " + "; ".join(f"{T} K " + " ".join(f"{q:.1f}" for q in gm(db, T, "SM_MIX")[i]) for T in (300, 1000, 1500, 2000)))
        print("  bcc gap (at.% W):", {T: (tuple(round(q) for q in gap(db, T + 273.)) if gap(db, T + 273.) else "none") for T in (1000, 1125, 1200, 1250, 1300)}, "deg C")
        lo, hi = 1000., 2200.
        while hi - lo > 2:
            m = (lo + hi) / 2
            lo, hi = (m, hi) if gap(db, m) else (lo, m)
        ok = [((g := gap(db, T + 273.)) is not None and g[0] < x < g[1]) == two for s, two in ((TWO, True), (ONE, False)) for x, T in s]
        print(f"  gap closes at {lo - 273:.0f} C (Rudy: about 1250); {sum(ok)}/{len(ok)} of the points around the gap right")
        m = melting(db)
        s = np.array([np.interp(x / 100, m[:, 2], m[:, 0]) - 273 - T for x, T in SOL])
        q = np.array([np.interp(x / 100, m[:, 1], m[:, 0]) - 273 - T for x, T in COL])
        print(f"  solidus rms {np.sqrt((s ** 2).mean()):.0f} K (mean {s.mean():+.0f}) {s.round().astype(int).tolist()}")
        d = np.array([np.interp(x / 100, m[:, 1], m[:, 0]) - 273 - T for x, T in DRAWN])
        print(f"  liquidus minus Rudy's dashed curve {d.round().astype(int).tolist()} (rms {np.sqrt((d ** 2).mean()):.0f} K)")
        print(f"  liquidus minus collapse {q.round().astype(int).tolist()} (should be >= 0)")
