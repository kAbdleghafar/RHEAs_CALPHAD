"""
How firmly do the melting data fix the bcc excess entropy of Mo-V?   python entropy_profile.py B [B ...]

L0(bcc) = -37600 + B*T with B fixed; only the two liquid terms are fitted to Rudy's solidus and liquidus (see melting_and_refit.py).
S_mix = ideal + excess entropy of the bcc at x = 0.5 (ideal 5.76 J/mol/K).
"""
import sys

import numpy as np
from scipy.optimize import least_squares

from melting_and_refit import LIQ, SOL, boundaries

for B in map(float, sys.argv[1:]):
    def res(p):
        s, q = boundaries(lambda T: (-37600 + B * T, 0, 0), lambda T: (1e3 * p[0], 1e3 * p[1], 0))
        return np.r_[s - SOL, q - LIQ]
    r = least_squares(res, [-38.7 + 2.56 * B, .3 * B - 1.5], diff_step=.02, x_scale=[10, 5], max_nfev=6)
    s, q = r.fun[:8], r.fun[8:]
    print(f"B = {B:4.1f}: S_mix {5.76 - B / 4:4.1f} J/mol/K; solidus rms {np.sqrt((s ** 2).mean()):3.0f} K (mean {s.mean():+4.0f}), liquidus rms {np.sqrt((q ** 2).mean()):3.0f} K (mean {q.mean():+4.0f}); "
          f"freezing range {(q - s).mean() + (LIQ - SOL).mean():3.0f} K (Rudy {(LIQ - SOL).mean():.0f}); Gex(0.5) at 1473 K {(-37600 + B * 1473) / 4e3:5.1f} kJ/mol")
