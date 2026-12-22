"""
Trial V-W description: DFT bcc enthalpy, one bcc entropy term and two liquid terms, fitted to the calculated melting range of the two assessments.

    python fit_vw.py > fit_vw.txt

Targets: Bratberg 2005, Huang 2005, their mean (used). The DFT enthalpy and the melting range are varied to see how firm the result is.
"""
import numpy as np
from scipy.optimize import least_squares

from compare_vw import R, X, boundaries

BRA = boundaries(lambda T: (17828, 0), lambda T: (3972, 0))
HUA = boundaries(lambda T: (-38917.1908 + 19.2225 * T, 0), lambda T: (-45516.6308 + 16.8611 * T, 0))
MEAN = [(a + b) / 2 for a, b in zip(BRA, HUA)]


def fit(h, target, x0=(-8, -8, 11)):
    def res(p):
        s, q = boundaries(lambda T: (h + p[2] * T, 0), lambda T: (1e3 * p[0], 1e3 * p[1]))
        return np.r_[s - target[0], q - target[1]]
    r = least_squares(res, x0, diff_step=.03, x_scale=[10, 5, 5], max_nfev=12)
    d = r.fun
    return r.x, np.sqrt((d[:9] ** 2).mean()), np.sqrt((d[9:] ** 2).mean())


def shifted(ds, dl):
    w = 4 * X * (1 - X)                          # full shift at x = 0.5, zero at the pure elements
    return [MEAN[0] + ds * w, MEAN[1] + dl * w]


for name, h, t in (("mean of both (used)", -24900, MEAN), ("Bratberg", -24900, BRA), ("Huang", -24900, HUA), ("mean, H -20", -20000, MEAN), ("mean, H -30", -30000, MEAN),
                   ("solidus -100 K", -24900, shifted(-100, 0)), ("solidus -50 K", -24900, shifted(-50, 0)), ("solidus +50 K", -24900, shifted(50, 0)),
                   ("both -100 K", -24900, shifted(-100, -100)), ("both +100 K", -24900, shifted(100, 100))):
    (a, c, b), rs, rl = fit(h, t)
    g = [(h + b * T) / 4e3 for T in (1273, 1473, 1773, 2500)]
    print(f"{name:20s} L0(bcc) = {h} + {b:.2f} T, liquid {1e3 * a:.0f}, {1e3 * c:.0f}; rms solidus {rs:.0f} K, liquidus {rl:.0f} K; "
          f"mixing entropy left {R * np.log(2) - b / 4:.1f} J/mol/K; Gex(0.5) at 1273/1473/1773/2500 K " + " ".join(f"{v:.1f}" for v in g))
