"""
How much does the adopted Mo-V description (trial B of melting_and_refit.py) depend on the DFT enthalpy and on single melting points?

    python fit_sensitivity.py DH0      DH0 = L0 enthalpy of bcc in kJ/mol (adopted: -37.6)

Refits the entropy term and the liquid with another enthalpy, and with every second composition left out.
"""
import sys

import numpy as np
from scipy.optimize import least_squares

from melting_and_refit import LIQ, SOL, boundaries

H = float(sys.argv[1]) * 1e3


def fit(use):
    def res(p):
        s, q = boundaries(lambda T: (H + p[2] * T, 0, 0), lambda T: (1e3 * p[0], 1e3 * p[1], 0))
        return np.r_[(s - SOL)[use], (q - LIQ)[use]]
    r = least_squares(res, [15.2, 4.7, (16000 - H) / 2550], diff_step=.02, x_scale=[10, 5, 5], max_nfev=5)
    return r.x, np.sqrt((r.fun ** 2).mean())


n = np.arange(8)
for lab, use in (("all points", n), ("even points", n[::2]), ("odd points", n[1::2])):
    (a, c, b), rms = fit(use)
    g = lambda T: (H + b * T) / 4e3  # noqa: E731
    print(f"H {H / 1e3:6.1f}  {lab:11s} b = {b:5.2f}, liquid {a:5.1f} {c:4.1f}; rms {rms:3.0f} K; Gex(0.5) at 1273/1473/2500 K: {g(1273):.1f} {g(1473):.1f} {g(2500):.1f} kJ/mol")
