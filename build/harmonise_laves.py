"""
Bring the Laves-phase descriptions of two SGTE binaries onto the convention
used by the SGTE Landolt-Boernstein (LB) datasets, so that they can share one
Laves phase with the other binaries of RHEA9:

    G(LAVES, i:i) = 3*GHSER_i + 15000                     (pure endmembers)
    G(LAVES, j:i) = G(i:i) + G(j:j) - G(i:j)              (zero reciprocal energy)

* Cr-Hf (Pavlu, Vrestal, Sob, Calphad 34 (2010) 215): pure and antisite
  endmembers are DFT-based in the source. They are replaced by the convention;
  G(CR:HF), the energy of stoichiometric HfCr2, is kept as assessed. The
  antisite interactions L(CR,HF:HF;0) and L(CR:CR,HF;0) of each Laves phase are
  refitted so that the Gibbs energy of the phase (minimised over its internal
  degrees of freedom) matches the source at x(Hf) = 0.28-0.40, T = 800-2200 K.
* Cr-Ti (Flores, Chatain, Fossati, Stein, Joubert, JPED 45 (2024) 417): C14, C15 and C36 with
  fitted pure endmembers (+70 to +86 kJ/mol) and antisite interactions on both sublattices.
  Treated as Cr-Hf: the pure endmembers follow the convention, G(CR:TI) is kept, TI:CR follows
  the zero-reciprocal rule, the four antisite interactions are removed, and L(CR,TI:TI;0) and
  L(CR:CR,TI;0) of each phase are refitted to the source G at x(Ti) = 0.28-0.40, 800-2200 K
  (build/crti_check/README.md).
* W-Zr (Chevalier 2005, LB): ZrW2 is a stoichiometric phase W2ZR_C15 (W)2(Zr)1.
  It becomes the W:ZR endmember of C15_LAVES (W,ZR)2(W,ZR)1; W:W and ZR:ZR
  follow the convention and ZR:W the zero-reciprocal rule. Without further
  terms the cheap antisite endmembers make ZrW2 far too wide (x(Zr) 0.24-0.70 at
  2000 K), so antisite interactions L(W,ZR:ZR;0) = L(W:W,ZR;0) = p are added,
  with p chosen so that the C15 composition range at 2000 K is
  1/3 +- 0.005 (the source treats ZrW2 as a line compound).

The results are compared with the source binary phase diagram by
validation/compare_binary.py.

Usage: python harmonise_laves.py <SGTE dataset dir> <output dir>
"""
import os
import sys
import warnings

import numpy as np
import symengine
from scipy.optimize import minimize
from pycalphad import Database, calculate, equilibrium, variables as v
from pycalphad.variables import Species

warnings.filterwarnings("ignore")
T = v.T
RANGE = symengine.And(T >= 298.15, T < 6000)
X_FIT = np.linspace(0.28, 0.40, 25)
T_FIT = np.arange(800.0, 2201.0, 100.0)


def ghser(el):
    return symengine.Symbol("GHSER" + (el if len(el) == 2 else el + el))


def pw(expr):
    return symengine.Piecewise((expr, RANGE), (0, True))


def set_param(db, phase, cons, expr, ptype="G", order=0, ref="HARM"):
    """Replace (or add) one parameter. cons: list of lists of species names."""
    sp = {s.name: s for s in db.species}
    arr = tuple(tuple(sp[c] for c in sub) for sub in cons)
    key = lambda r: (r["phase_name"] == phase and r["parameter_type"] == ptype
                     and r["parameter_order"] == order
                     and tuple(tuple(sorted(s.name for s in sub)) for sub in r["constituent_array"])
                     == tuple(tuple(sorted(c)) for c in cons))
    db._parameters.remove(key)
    if expr is not None:
        db._parameters.insert({"phase_name": phase, "constituent_array": arr,
                               "parameter_type": ptype, "parameter_order": order,
                               "parameter": pw(expr), "diffusing_species": Species(None),
                               "reference": ref})


def get_param(db, phase, cons, ptype="G", order=0):
    for r in db._parameters.all():
        if (r["phase_name"] == phase and r["parameter_type"] == ptype and r["parameter_order"] == order
                and tuple(tuple(sorted(s.name for s in sub)) for sub in r["constituent_array"])
                == tuple(tuple(sorted(c)) for c in cons)):
            return r["parameter"]
    return None


def first_branch(expr):
    """Expression of the first branch of a Piecewise (the source parameters
    here have one temperature range)."""
    return expr.args[0] if isinstance(expr, symengine.Piecewise) else expr


# ----------------------------------------------------------------- Cr-Hf, Cr-Ti
def laves_grid(x_grid, ny=201):
    """Site fractions (y_Cr', y_X', y_Cr'', y_X'') for (CR,X)2(CR,X)1 at the
    given overall x(X); one internal degree of freedom, sampled on y_X'."""
    pts, idx = [], []
    for i, x in enumerate(x_grid):
        y1 = np.linspace(0, 1, ny)
        y2 = 3 * x - 2 * y1
        ok = (y2 >= 0) & (y2 <= 1)
        for a, b in zip(y1[ok], y2[ok]):
            pts.append([1 - a, a, 1 - b, b]); idx.append(i)
    return np.array(pts), np.array(idx)


def gm_points(db, phase, pts, el="HF"):
    r = calculate(db, ["CR", el, "VA"], phase, T=T_FIT, P=101325, N=1, points=pts)
    return np.squeeze(r.GM.values)          # (nT, npts)


def lower_envelope(gm, idx, n):
    out = np.full((gm.shape[0], n), np.inf)
    for i in range(n):
        out[:, i] = gm[:, idx == i].min(axis=1)
    return out


def harmonise_cr_x(src, out, name, el, phases, outname, starts):
    """Cr-X Laves phases (CR,X)2(CR,X)1 onto the convention; returns (path, report)."""
    orig = Database(os.path.join(src, name + ".tdb"))
    new = Database(os.path.join(src, name + ".tdb"))
    pts, idx = laves_grid(X_FIT)
    y = pts
    # basis functions of the two fitted interactions, per mole of atoms
    f_xside = y[:, 0] * y[:, 1] * y[:, 3] / 3.0       # L(CR,X:X;0)
    f_crside = y[:, 0] * y[:, 2] * y[:, 3] / 3.0      # L(CR:CR,X;0)
    report = []
    for phase in phases:
        g_crx = first_branch(get_param(orig, phase, [["CR"], [el]]))
        d_crx = symengine.expand(g_crx - 2 * ghser("CR") - ghser(el))
        set_param(new, phase, [["CR"], ["CR"]], 3 * ghser("CR") + 15000)
        set_param(new, phase, [[el], [el]], 3 * ghser(el) + 15000)
        set_param(new, phase, [[el], ["CR"]], 2 * ghser(el) + ghser("CR") + 30000 - d_crx)
        for cons in ([["CR", el], [el]], [["CR"], ["CR", el]], [["CR", el], ["CR"]], [[el], ["CR", el]]):
            set_param(new, phase, cons, None, "L", 0)
        target = lower_envelope(gm_points(orig, phase, pts, el), idx, len(X_FIT))
        base = gm_points(new, phase, pts, el)

        def loss(p):
            g = base + p[0] * f_xside + p[1] * f_crside
            env = lower_envelope(g, idx, len(X_FIT))
            return float(np.mean((env - target) ** 2))

        best = None
        for start in starts:
            r = minimize(loss, start, method="Nelder-Mead",
                         options={"xatol": 1, "fatol": 1e-3, "maxiter": 4000})
            if best is None or r.fun < best.fun:
                best = r
        a, b = [float(round(p)) for p in best.x]
        set_param(new, phase, [["CR", el], [el]], symengine.Integer(int(a)), "L", 0)
        set_param(new, phase, [["CR"], ["CR", el]], symengine.Integer(int(b)), "L", 0)
        chk = lower_envelope(gm_points(new, phase, pts, el), idx, len(X_FIT))
        rms = float(np.sqrt(np.mean((chk - target) ** 2)))
        mx = float(np.max(np.abs(chk - target)))
        report.append(f"{phase}: L(CR,{el}:{el};0) = {a:.0f}, L(CR:CR,{el};0) = {b:.0f}; "
                      f"G(x) match over x({el.capitalize()}) 0.28-0.40, 800-2200 K: rms {rms:.0f}, max {mx:.0f} J/mol")
    path = os.path.join(out, outname)
    new.to_file(path, fmt="tdb", if_exists="overwrite")
    return path, report


def harmonise_crhf(src, out):
    return harmonise_cr_x(src, out, "CrHf-10Pav", "HF", ("C15_LAVES", "C14_LAVES"), "CrHf-10Pav-LBconv.tdb",
                          ([0, 0], [-2e4, 2e4], [-4e4, 4e4], [2e4, 6e4]))


def harmonise_crti(src, out):
    return harmonise_cr_x(src, out, "CrTi-24Flo", "TI", ("C14_LAVES", "C15_LAVES", "C36_LAVES"),
                          "CrTi-24Flo-LBconv.tdb", ([0, 0], [-2e4, 2e4], [-4e4, 4e4], [2e4, 6e4], [6e4, 6e4]))


# ----------------------------------------------------------------- W-Zr
def harmonise_wzr(src, out):
    db = Database(os.path.join(src, "WZr-05Che-LB.tdb"))
    g_wzr = first_branch(get_param(db, "W2ZR_C15", [["W"], ["ZR"]]))
    db._parameters.remove(lambda r: r["phase_name"] == "W2ZR_C15")
    from pycalphad.io.database import Phase
    old = db.phases.pop("W2ZR_C15")
    ph = Phase()
    ph.name = "C15_LAVES"
    sp = {s.name: s for s in db.species}
    ph.constituents = (frozenset({sp["W"], sp["ZR"]}), frozenset({sp["W"], sp["ZR"]}))
    ph.sublattices = tuple(old.sublattices)
    ph.model_hints = dict(old.model_hints)
    db.phases["C15_LAVES"] = ph
    g_ww = 3 * ghser("W") + 15000
    g_zz = 3 * ghser("ZR") + 15000
    set_param(db, "C15_LAVES", [["W"], ["ZR"]], g_wzr)
    set_param(db, "C15_LAVES", [["W"], ["W"]], g_ww, ref="REFLAV")
    set_param(db, "C15_LAVES", [["ZR"], ["ZR"]], g_zz, ref="REFLAV")
    set_param(db, "C15_LAVES", [["ZR"], ["W"]], symengine.expand(g_ww + g_zz - g_wzr))

    def halfwidth(p):
        set_param(db, "C15_LAVES", [["W", "ZR"], ["ZR"]], symengine.Integer(int(p)), "L", 0)
        set_param(db, "C15_LAVES", [["W"], ["W", "ZR"]], symengine.Integer(int(p)), "L", 0)
        eq = equilibrium(db, ["W", "ZR", "VA"], list(db.phases),
                         {v.T: 2000.0, v.X("ZR"): [0.20, 0.50], v.P: 101325, v.N: 1},
                         calc_opts={"pdens": 3000})
        ph = eq.Phase.values.squeeze(); x = eq.X.sel(component="ZR").values.squeeze()
        w = [abs(xx - 1 / 3) for row_p, row_x in zip(ph, x) for n, xx in zip(row_p, row_x)
             if n == "C15_LAVES"]
        return max(w) if w else 0.0

    lo, hi = 0.0, 200000.0
    for _ in range(18):
        mid = 0.5 * (lo + hi)
        if halfwidth(mid) > 0.005:
            lo = mid
        else:
            hi = mid
    p = float(round(hi, -2))
    hw = halfwidth(p)
    path = os.path.join(out, "WZr-05Che-LB-C15.tdb")
    db.to_file(path, fmt="tdb", if_exists="overwrite")
    return path, ["W2ZR_C15 (W)2(ZR)1 -> C15_LAVES (W,ZR)2(W,ZR)1; ZR:W by zero reciprocal energy",
                  f"L(W,ZR:ZR;0) = L(W:W,ZR;0) = {p:.0f} J/mol; C15 half-width at 2000 K: {hw:.4f}"]


def main(src, out):
    os.makedirs(out, exist_ok=True)
    lines = []
    for fn in (harmonise_crhf, harmonise_crti, harmonise_wzr):
        path, rep = fn(src, out)
        lines.append(os.path.basename(path))
        lines += ["  " + r for r in rep]
    open(os.path.join(out, "HARMONISATION.txt"), "w").write("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
