"""
Mo-V entropy term against the original figure: Rudy, AFML-TR-65-2 Part V (1969, DTIC AD0689843), Fig. III.A.25.2 (printed page 119).

    python rudy_curves.py > rudy_curves.txt

The refit (MoV-26fit) used "incipient melting" as solidus and "specimen collapsed" as liquidus, read from Yang et al. 2021. Collapse is only a lower limit of the
liquidus, and Rudy's own curves run outside the points. Fits as in melting_and_refit.py, trial B: points = as used; drawn = Rudy's curves; limit = collapse only as lower limit.
"""
from multiprocessing import Pool

import numpy as np
from scipy.optimize import least_squares

import melting_and_refit as m

X = np.arange(.1, .95, .1)                       # x(V)
SP = np.array([2498, 2416, 2369, 2297, 2228, 2193, 2124, 2054, 1991]) + 273.
CP = np.array([2544, 2507, 2475, 2412, 2346, 2272, 2224, 2132, 2017]) + 273.
DS = np.array([(7, 1965), (13, 1994), (24, 2051), (35, 2110), (45, 2167), (55, 2228), (64, 2288), (74, 2360), (85, 2453), (93, 2533)], float)     # at.% Mo, deg C
DL = np.array([(0, 1926), (35, 2288), (47, 2368), (57, 2427), (64, 2464), (74, 2514), (87, 2571), (93, 2597)], float)
XD = np.arange(.1, .65, .1)                      # the dashed liquidus was traced for x(Mo) >= 0.35
CS, CL = (np.interp(1 - XD, d[:, 0] / 100, d[:, 1]) + 273 for d in (DS, DL))


def resid(mode, b, l):
    m.X = XD if mode == "drawn" else X
    s, q = m.boundaries(b, l)
    if mode == "drawn":
        return s - CS, q - CL
    return s - SP, np.minimum(q - CP, 0) if mode == "limit" else q - CP


def rms(v):
    return np.sqrt((v ** 2).mean())


def fit(a):
    mode, B = a
    b = lambda p: (lambda T: (-37600 + (p[2] if B is None else B) * T, 0, 0))  # noqa: E731
    l = lambda p: (lambda T: (1e3 * p[0], 1e3 * p[1], 0))  # noqa: E731, E741
    x0 = [15 if B is None else 15 - 2.5 * (21 - B), 2] + ([21] if B is None else [])
    r = least_squares(lambda p: np.concatenate(resid(mode, b(p), l(p))), x0, diff_step=.02, x_scale=[10, 5, 5][:len(x0)], max_nfev=12)
    s, q = resid(mode, b(r.x), l(r.x))
    B1 = r.x[2] if B is None else B
    return (f"{mode:6s} B = {B1:5.2f}{'' if B is None else ' fixed'}; liquid {r.x[0]:.1f}, {r.x[1]:.1f} kJ/mol; rms solidus {rms(s):3.0f} K, liquidus {rms(q):3.0f} K; "
            f"mixing entropy left {m.R * np.log(2) - B1 / 4:4.1f} J/mol/K; Gex(0.5) at 1473 K {(-37600 + B1 * 1473) / 4e3:.1f} kJ/mol")


if __name__ == "__main__":
    print("solidus / collapse points (K), x(V) 0.1-0.9:", SP.tolist(), CP.tolist())
    print("drawn curves (K), x(V) 0.1-0.6:", CS.round().tolist(), CL.round().tolist(), " mean freezing range: points", round((CP - SP).mean()), " drawn", round((CL - CS).mean()), "\n")
    with Pool(4) as p:
        print("\n".join(p.map(fit, [(k, B) for B in (None, 8., 14., 21.02) for k in ("points", "drawn", "limit")], chunksize=1)))
