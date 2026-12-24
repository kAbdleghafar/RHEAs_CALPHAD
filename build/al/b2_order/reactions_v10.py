"""
Exact temperatures of the three four-phase reactions with liquid of 09Wit: T and the three chemical potentials are solved from min(G - sum mu x) = 0 for the four phases.
    python reactions_v10.py DB.tdb [SEED [REACTION]]
"""
import sys, warnings
import numpy as np
from pycalphad import Database, calculate
warnings.filterwarnings("ignore")
C = ["AL", "NB", "TI", "VA"]; EL = ["AL", "NB", "TI"]; db = Database(sys.argv[1]); rng = np.random.default_rng(int(sys.argv[2]) if len(sys.argv) > 2 else 1)
# name, phases with (x_Al, x_Nb) of the paper, T of the paper
REAC = {"U1": (2203, {"LIQUID": (.322, .589), "ALM3_A15": (.262, .661), "BCC_A2": (.237, .705), "SIGMA_D8B": (.300, .635)}),
        "P1": (2012, {"LIQUID": (.415, .338), "BCC_A2": (.378, .374), "SIGMA_D8B": (.360, .438), "ALTI_L10": (.39, .37)}),
        "E": (1831, {"LIQUID": (.564, .387), "ALTI_L10": (.529, .385), "AL3M_D022": (.733, .252), "SIGMA_D8B": (.400, .515)})}
PH = lambda p: "B2_BCC" if p == "BCC_A2" else p


def shape(p):
    """sublattices as lists of the elements on them"""
    return [sorted(s.name for s in q if s.name in C) for q in db.phases[p].constituents]


def lowest(p, T, mu, start):
    """min over site fractions of G - mu.x near the best sampled point; returns value, x, site fractions"""
    sh = shape(p); n = [len(s) for s in sh]; off = np.cumsum([0] + n)
    def ev(Y):
        r = calculate(db, C, p, T=T, P=101325, N=1, points=Y, output="GM"); x = r.X.values.reshape(-1, len(r.component)); g = r.GM.values.ravel()
        x = x[:, [list(r.component.values).index(e) for e in EL]]; f = g - x @ mu; k = np.nanargmin(f); return f[k], x[k], Y[k]
    Y = np.hstack([rng.dirichlet(np.full(k, .5), 20000) if k > 1 else np.ones((20000, 1)) for k in n]) if start is None else start[None]
    best = ev(Y)
    for w in np.geomspace(.1 if start is None else .02, 1e-5, 16):
        Y = np.abs(best[2] + w * rng.normal(size=(600, off[-1])) * np.sqrt(np.maximum(best[2], 1e-6))); Y[0] = best[2]
        for a, b in zip(off[:-1], off[1:]): Y[:, a:b] /= Y[:, a:b].sum(1, keepdims=True)
        q = ev(Y); best = q if q[0] < best[0] else best
    return best


for name, (T, ph) in REAC.items():
    if len(sys.argv) > 3 and name != sys.argv[3]: continue
    # start: potentials from the plane through the three phases of the paper with the least G at their compositions
    P = [PH(p) for p in ph]; X = np.array([[a, b, 1 - a - b] for a, b in ph.values()]); g = []
    for p, x in zip(P, X):
        n = [len(s) for s in shape(p)]; Y = np.hstack([rng.dirichlet(np.full(k, .5), 60000) if k > 1 else np.ones((60000, 1)) for k in n])
        r = calculate(db, C, p, T=T, P=101325, N=1, points=Y, output="GM"); q = r.X.values.reshape(-1, len(r.component))[:, [list(r.component.values).index(e) for e in EL]]
        near = np.abs(q - x).max(1) < .03; g.append(np.nanmin(np.where(near, r.GM.values.ravel(), np.inf)))
    mu = np.linalg.lstsq(X, np.array(g), rcond=None)[0]; T = float(T); st = [None] * 4
    for it in range(25):
        r = [lowest(p, T, mu, None if it < 4 else s) for p, s in zip(P, st)]; st = [q[2] for q in r]
        f = np.array([q[0] for q in r]); f2 = np.array([lowest(p, T + 1, mu, q[2])[0] for p, q in zip(P, r)])
        J = np.column_stack([-np.array([q[1] for q in r]), f2 - f]); d = np.linalg.solve(J, -f); k = min(1, 60 / max(abs(d[3]), 1e-9))
        mu, T = mu + k * d[:3], T + k * d[3]
        if abs(d[3]) < .01 and abs(f).max() < .02: break
    print(name, f"T {T:.2f} K (paper {REAC[name][0]}), steps {it + 1}, residual {abs(f).max():.2f} J/mol;", ", ".join(f"{p} {q[1][0]:.3f} {q[1][1]:.3f}" for p, q in zip(ph, r)), flush=True)
