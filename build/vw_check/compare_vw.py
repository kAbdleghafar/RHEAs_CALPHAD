"""
V-W: the two open assessments and DFT-based variants. Mixing enthalpy, excess entropy, bcc gap, solidus and liquidus.

    python compare_vw.py > compare_vw.txt

No measured solidus/liquidus point is available here (see README.md). The variants with a DFT enthalpy (mean of two SQS sets, L0 = -24.9 kJ/mol)
are therefore fitted to the CALCULATED melting range of Bratberg 2005, for fixed values of the bcc entropy term B:  L0(bcc) = -24900 + B*T.
"""
import os
import warnings

import numpy as np
from pycalphad import Database, calculate
from scipy.optimize import least_squares

warnings.filterwarnings("ignore")
R = 8.314462
X = np.arange(.1, .95, .1)                       # x(W)
H = -24900.
db = Database(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "database", "RHEA9-SGTE.tdb"))
TT = np.arange(2000., 3801., 20)
FUS = {}
for e in ("V", "W"):                             # G(liquid) - G(bcc) of the pure elements
    g = {p: calculate(db, [e, "VA"], p, T=TT, P=101325, N=1).GM.values.reshape(len(TT), -1)[:, 0] for p in ("LIQUID", "BCC_A2")}
    FUS[e] = np.polyfit(TT / 1e3, g["LIQUID"] - g["BCC_A2"], 6)
TM = {e: TT[np.argmin(abs(np.polyval(FUS[e], TT / 1e3)))] for e in FUS}


def mu(L, x, T):
    """(V, W) chemical potentials, ideal + excess, L terms multiply (xV - xW)^n"""
    d = 1 - 2 * x
    w = x * (1 - x)
    g = w * (L[0] + L[1] * d)
    s = d * (L[0] + L[1] * d) - 2 * w * L[1]
    return g - x * s + R * T * np.log(1 - x), g + (1 - x) * s + R * T * np.log(x)


def boundaries(b, l):
    xs, xl = [(0., TM["V"])], [(0., TM["V"])]
    z = (.02, .05)
    for t in np.arange(TM["V"] + 15, TM["W"] - 5, 30):
        fv, fw = (np.polyval(FUS[e], t / 1e3) for e in ("V", "W"))

        def f(u):
            a, c = 1 / (1 + np.exp(-np.asarray(u)))
            ml, ms = mu(l(t), a, t), mu(b(t), c, t)
            return [(ml[0] + fv - ms[0]) / 1e3, (ml[1] + fw - ms[1]) / 1e3]
        for z0 in (z, (.05, .1), (.2, .4), (.5, .7), (.8, .9)):
            r = least_squares(f, np.log(np.array(z0) / (1 - np.array(z0))))
            a, c = 1 / (1 + np.exp(-r.x))
            if r.cost < 1e-10 and c - a > 1e-4:
                z = (a, c)
                xl.append((a, t)); xs.append((c, t))
                break
    out = []
    for p in (xs, xl):
        p = np.array(p + [(1., TM["W"])])
        out.append(np.interp(X, p[:, 0], p[:, 1]))
    return out


def gap_top(b):
    """critical temperature of the bcc gap for a regular solution"""
    T = np.arange(300., 3000., 5)
    m = np.array([b(t)[0] for t in T]) > 2 * R * T
    return f"{T[m].max():.0f} K" if m.any() else "none"


def show(name, b, l):
    s, q = boundaries(b, l)
    h = (b(1.)[0] - (b(2.)[0] - b(1.)[0])) / 4e3
    se = -(b(2.)[0] - b(1.)[0]) / 4
    print(f"\n{name}: dH(0.5) {h:.1f} kJ/mol, excess entropy {se:.1f} J/mol/K (mixing entropy left {R * np.log(2) + se:.1f}), bcc gap closes at {gap_top(b)}")
    print("  Gex(0.5) at 1273/1473/1773/2500 K: " + " ".join(f"{b(t)[0] / 4e3:.1f}" for t in (1273, 1473, 1773, 2500)))
    print("  solidus  " + " ".join(f"{v:.0f}" for v in s) + "\n  liquidus " + " ".join(f"{v:.0f}" for v in q))
    return s, q


if __name__ == "__main__":
    print("x(W)      " + "  ".join(f"{x:.1f} " for x in X))
    s0, q0 = show("VW-05Bra (RHEA9)", lambda T: (17828, 0), lambda T: (3972, 0))
    s1, q1 = show("VW-05Hua", lambda T: (-38917.1908 + 19.2225 * T, 0), lambda T: (-45516.6308 + 16.8611 * T, 0))
    print(f"\n05Hua minus 05Bra: solidus {(s1 - s0).round().astype(int).tolist()}, liquidus {(q1 - q0).round().astype(int).tolist()}")
    print("\nDFT enthalpy, liquid (two terms) fitted to the melting range of 05Bra for fixed B")
    p = [-28, 0]
    for B in (0, 5, 10, 15, 17.5, 20):
        def res(p):
            s, q = boundaries(lambda T: (H + B * T, 0), lambda T: (1e3 * p[0], 1e3 * p[1]))
            return np.r_[s - s0, q - q0]
        r = least_squares(res, p, diff_step=.03, x_scale=[10, 5], max_nfev=6)
        p = r.x + [12, 0]
        d = r.fun
        print(f"B = {B:4.1f}: mixing entropy left {R * np.log(2) - B / 4:.1f} J/mol/K; liquid {r.x[0]:.1f}, {r.x[1]:.1f} kJ/mol; "
              f"solidus rms {np.sqrt((d[:9] ** 2).mean()):.0f} K, liquidus rms {np.sqrt((d[9:] ** 2).mean()):.0f} K; Gex(0.5) at 1473 K {(H + B * 1473) / 4e3:.1f} kJ/mol")
