"""
Is tau2 of Ye et al. (J. Alloys Compd. 1080 (2026) 190801) the Mn5Si3 type (D8_8, P6_3/mcm)?  Peak positions of tau2 read from their Fig. 5b (alloy 14, 800 C, Cu K-alpha, +-0.15 deg).
Two cells are compared: the best D8_8 cell, and the cell of the paper (P6/mmm, a = 5.288, c = 6.748 A).
"""
import numpy as np
from scipy.optimize import minimize

W = 1.5418
PEAKS = [21.8, 25.2, 27.2, 33.6, 35.1, 36.2, 37.5, 39.6, 40.2, 44.5, 46.5, 47.7, 52.0, 56.5, 57.0, 60.3, 61.7, 62.8, 66.5, 71.0, 71.9]
STRONG = {33.6, 37.5, 60.3, 25.2, 21.8}


def lines(a, c, d88):
    out = []
    for h in range(8):
        for k in range(h + 1):
            for l in range(8):
                if h == k == l == 0 or (d88 and k == 0 and l % 2):      # P6_3/mcm: h0l only with l even
                    continue
                s = 4 / 3 * (h * h + h * k + k * k) / a**2 + l * l / c**2
                q = W / 2 * np.sqrt(s)
                if q < .62:
                    out.append((2 * np.degrees(np.arcsin(q)), f"{h}{k}{l}"))
    return sorted(out)


def dev(a, c, d88):
    ls = lines(a, c, d88)
    return [(p, *min(ls, key=lambda q: abs(q[0] - p))) for p in PEAKS]


best = min(((np.mean([min(abs(q[1] - q[0]), .5)**2 for q in dev(a, c, True)]), a, c) for a in np.arange(7.8, 8.4, .01) for c in np.arange(5.3, 5.9, .01)))
for name, a, c, d in (("D8_8 cell", best[1], best[2], True), ("cell of the paper", 5.288, 6.748, False)):
    r = dev(a, c, d)
    n = len([q for q in lines(a, c, d) if 20 < q[0] < 73])
    print(f"{name}: a = {a:.2f}, c = {c:.2f} A, {n} possible lines at 20-73 deg; peaks explained within 0.3 deg: {sum(abs(q[1] - q[0]) < .3 for q in r)}/{len(r)}; mean deviation {np.mean([abs(q[1] - q[0]) for q in r]):.2f} deg")
    print("  " + "  ".join(f"{p}{'*' if p in STRONG else ''}:{h}({t - p:+.1f})" for p, t, h in r))
