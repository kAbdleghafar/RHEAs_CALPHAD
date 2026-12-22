"""
V-W against measured melting data: Rudy, AFML-TR-65-2 Part V (1969, DTIC AD0689843), Fig. III.A.26.2 (printed page 122).

    python rudy_vw.py > rudy_vw.txt

Points read from the figure (reading error about 5 K). "Incipient melting" = solidus. "Specimen collapsed" lies between solidus and liquidus, so it is only a
lower limit of the liquidus; Rudy draws the liquidus (dashed) above most of these points, along the points of Baron et al. 1960.
Readings of the liquidus: points = collapse taken as liquidus; drawn = Rudy's two curves; limit = solidus points, collapse only as lower limit.
"""
from multiprocessing import Pool

import numpy as np
from scipy.optimize import least_squares

import compare_vw as c

XP = np.array([5, 10, 20, 30, 50, 60, 80]) / 100
SP = np.array([1975, 2013, 2106, 2189, 2366, 2456, 2734]) + 273.
CP = np.array([2009, 2170, 2226, 2293, 2507, 2605, 2949]) + 273.
DS = np.array([(13, 2019), (18, 2055), (25, 2109), (34, 2179), (42, 2252), (57, 2401), (64, 2488), (70, 2567), (77, 2687), (84, 2830), (92, 3079)], float)
DL = np.array([(18, 2242), (25, 2352), (34, 2485), (42, 2604), (57, 2808), (66, 2936), (77, 3088), (84, 3187), (92, 3308)], float)
XD = np.arange(.2, .95, .1)
CS, CL = (np.interp(XD, d[:, 0] / 100, d[:, 1]) + 273 for d in (DS, DL))
OFF = 2199 - 2183.                               # Rudy's V melts 16 K higher than the SGTE value


def calc(x, b, l):
    c.X = x
    return c.boundaries(b, l)


def resid(mode, b, l, off=0.):
    if mode == "drawn":
        s, q = calc(XD, b, l)
        return s - CS + off * (1 - XD), q - CL + off * (1 - XD)
    s, q = calc(XP, b, l)
    ds, dl = s - SP + off * (1 - XP), q - CP + off * (1 - XP)
    return ds, np.minimum(dl, 0) if mode == "limit" else dl


def rms(v):
    return np.sqrt((v ** 2).mean())


def fit(a):
    mode, h, B, off = a
    lin = lambda p: (lambda T: (h + (p[2] if B is None else B) * T, 0), lambda T: (1e3 * p[0], 1e3 * p[1]))  # noqa: E731
    r = least_squares(lambda p: np.concatenate(resid(mode, *lin(p), off)), [-5, -8] + ([12] if B is None else []), diff_step=.03, x_scale=[10, 5, 5][:3 if B is None else 2], max_nfev=12)
    s, q = resid(mode, *lin(r.x), off)
    b = r.x[2] if B is None else B
    return (f"{mode:6s} H {h / 1e3:6.1f}{' V offset' if off else '         '} B = {b:5.2f}{'' if B is None else ' fixed'}; liquid {1e3 * r.x[0]:.0f}, {1e3 * r.x[1]:.0f}; rms solidus {rms(s):3.0f} K, liquidus {rms(q):3.0f} K; "
            f"mixing entropy left {c.R * np.log(2) - b / 4:4.1f} J/mol/K; Gex(0.5) at 1473 K {(h + b * 1473) / 4e3:.1f} kJ/mol")


SETS = {"VW-05Bra (RHEA9)": (lambda T: (17828, 0), lambda T: (3972, 0)),
        "VW-05Hua": (lambda T: (-38917.1908 + 19.2225 * T, 0), lambda T: (-45516.6308 + 16.8611 * T, 0)),
        "trial (fit_vw.py)": (lambda T: (-24900 + 11.94 * T, 0), lambda T: (-4932, -7923)),
        "trial, liquid refitted to Rudy's solidus": (lambda T: (-24900 + 11.94 * T, 0), lambda T: (-8200, 6470))}


def judge(n):
    out = [n]
    for m in ("points", "drawn"):
        s, q = resid(m, *SETS[n])
        out.append(f"  against {m:6s}: solidus rms {rms(s):3.0f} K (mean {s.mean():+4.0f}) {s.round().astype(int).tolist()}, liquidus rms {rms(q):3.0f} K (mean {q.mean():+4.0f}) {q.round().astype(int).tolist()}")
    return "\n".join(out)


if __name__ == "__main__":
    print("x(W) points ", XP.tolist(), "\nsolidus (K) ", SP.tolist(), "\ncollapse (K)", CP.tolist())
    print("x(W) drawn  ", XD.round(1).tolist(), "\nsolidus (K) ", CS.round().tolist(), "\nliquidus (K)", CL.round().tolist(), "\n")
    jobs = [(m, h, None, 0.) for m in ("points", "drawn", "limit") for h in (-24900, -20000, -30000)] + [(m, -24900, None, OFF) for m in ("points", "drawn", "limit")]
    jobs += [(m, -24900, B, 0.) for m in ("points", "drawn", "limit") for B in (0., 6., 12., 18.)]
    with Pool(4) as p:
        print("\n".join(p.map(judge, SETS)), "\n\nfits, L0(bcc) = H + B T")
        print("\n".join(p.map(fit, jobs, chunksize=1)))
