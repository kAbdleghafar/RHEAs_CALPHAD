"""
Mo-V: the three assessments and two trial DFT-based descriptions against the melting data of Rudy 1969.

    python melting_and_refit.py > melting_and_refit.txt

Rudy's points were read from Fig. 12 of Yang et al. 2021 (squares; reading error about 5 K). The x(V) = 0.1 pair overlaps there and is left out.
(Written before the refit; the database now contains trial B as MoV-26fit.) Trials: bcc regular with the enthalpy fixed at the DFT enthalpy (mean of two SQS sets, L0 = -37.6 kJ/mol); A has no
excess entropy, B a fitted one. The liquid terms are fitted.
"""
import os
import warnings

import numpy as np
from pycalphad import Database, calculate
from scipy.optimize import least_squares

warnings.filterwarnings("ignore")
R = 8.314462
X = np.arange(.2, .95, .1)
LIQ = np.array([2517, 2480, 2411, 2347, 2277, 2217, 2129, 2063]) + 273.
SOL = np.array([2418, 2376, 2299, 2233, 2190, 2124, 2047, 1981]) + 273.
M = {"MoV-02Bra": (lambda T: (19245, 0, 0), lambda T: (17784, 0, 0)),
     "MoV-99Zhe": (lambda T: (-4011.698 + 1.45502 * T, 187.074 + .20786 * T, 0), lambda T: (-1612.9936 - .187074 * T, -157.9736 - .10393 * T, 0)),
     "MoV-21Yan": (lambda T: (-14800.01 + 13.07112 * T, 9, -33315 + 12.9 * T), lambda T: (17784, 2993.86 + .5 * T, -500))}
db = Database(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "database", "RHEA9-SGTE.tdb"))
TT = np.arange(2000., 3001., 20)
FUS = {}
for e in ("MO", "V"):      # G(liquid) - G(bcc) of the pure elements
    g = {p: calculate(db, [e, "VA"], p, T=TT, P=101325, N=1).GM.values.reshape(len(TT), -1)[:, 0] for p in ("LIQUID", "BCC_A2")}
    FUS[e] = np.polyfit(TT, g["LIQUID"] - g["BCC_A2"], 4)


def mu(L, x, T):
    """excess + ideal chemical potentials (Mo, V); L terms multiply (xMo - xV)^n"""
    def g(x):
        d = 1 - 2 * x
        return x * (1 - x) * (L[0] + L[1] * d + L[2] * d * d) + R * T * (x * np.log(x) + (1 - x) * np.log(1 - x))
    h = 1e-6
    s = (g(x + h) - g(x - h)) / (2 * h)
    return g(x) - x * s, g(x) + (1 - x) * s


def boundaries(b, l):
    """solidus and liquidus temperature at the compositions X"""
    T = np.arange(2150., 2900., 25)
    xs, xl = [], []
    z = (.5, .4)
    for t in T[::-1]:
        fm, fv = np.polyval(FUS["MO"], t), np.polyval(FUS["V"], t)
        best = None
        for z0 in ((z,) if xs else ()) + ((.1, .05), (.3, .2), (.6, .5), (.9, .8)):
            def f(u):
                a, c = 1 / (1 + np.exp(-np.array(u)))
                ml, ms = mu(l(t), a, t), mu(b(t), c, t)
                return [(ml[0] + fm - ms[0]) / 1e3, (ml[1] + fv - ms[1]) / 1e3]
            r = least_squares(f, np.log(np.array(z0) / (1 - np.array(z0))))
            a, c = 1 / (1 + np.exp(-r.x))
            if r.cost < 1e-10 and a - c > 1e-3:
                best = (a, c)
                break
        if best:
            z = best
            xl.append((best[0], t)); xs.append((best[1], t))
    out = []
    for p in (xs, xl):
        p = np.array([(0, 2896)] + p + [(1, 2183)])
        out.append(np.interp(X, p[:, 0], p[:, 1]))
    return out


def report(name, b, l):
    s, q = boundaries(b, l)
    print(f"{name:22s} solidus rms {np.sqrt(((s - SOL) ** 2).mean()):4.0f} K (mean {(s - SOL).mean():+.0f}), liquidus rms {np.sqrt(((q - LIQ) ** 2).mean()):4.0f} K (mean {(q - LIQ).mean():+.0f})")


if __name__ == "__main__":
    for n, (b, l) in M.items():
        report(n, b, l)
    dft = lambda T: (-37600, 0, 0)  # noqa: E731

    def res(p):
        s, q = boundaries(dft, lambda T: (1e3 * p[0], 1e3 * p[1], 0))
        return np.r_[s - SOL, q - LIQ]
    r = least_squares(res, [-37, 0], diff_step=.02, x_scale=[10, 5])
    print(f"\ntrial A, DFT enthalpy, no excess entropy: L0(liquid) = {r.x[0]:.1f}, L1(liquid) = {r.x[1]:.1f} kJ/mol")
    report("trial A", dft, lambda T: (1e3 * r.x[0], 1e3 * r.x[1], 0))

    # trial B: DFT enthalpy and a fitted bcc excess entropy, L0(bcc) = -37600 + b T
    def res_b(p):
        s, q = boundaries(lambda T: (-37600 + p[2] * T, 0, 0), lambda T: (1e3 * p[0], 1e3 * p[1], 0))
        return np.r_[s - SOL, q - LIQ]
    r = least_squares(res_b, [17, 1, 21], diff_step=.02, x_scale=[10, 5, 5], max_nfev=12)
    a, c, b = r.x
    print(f"\ntrial B, DFT enthalpy + entropy term: L0(bcc) = -37600 + {b:.2f} T; L0(liquid) = {a:.1f}, L1(liquid) = {c:.1f} kJ/mol")
    report("trial B", lambda T: (-37600 + b * T, 0, 0), lambda T: (1e3 * a, 1e3 * c, 0))
    print("\nbcc excess Gibbs energy at x = 0.5 (kJ/mol):")
    for T in (873, 1123, 1273, 1473, 1673, 2500):
        print(f"  {T} K: 21Yan {M['MoV-21Yan'][0](T)[0] / 4e3:5.1f}   trial B {(-37600 + b * T) / 4e3:5.1f}   02Bra {19245 / 4e3:5.1f}")
