"""
Check that the merged RHEA9-SGTE.tdb reproduces each of its 36 source binary
datasets (for Cr-Hf and W-Zr: the harmonised files): same stable phase set and
same Gibbs energy on a (T, x) grid, 500-3500 K in steps of 150 K, x = 0.02-0.98.

Usage: python check_binaries9.py <merged.tdb> <SGTE dir> <harmonised dir> <out.csv>
"""
import os
import sys
import warnings

import numpy as np
import pandas as pd
from pycalphad import Database, equilibrium, variables as v

warnings.filterwarnings("ignore")
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "build"))
from build_rhea9 import SELECTION, DROP_PHASES, REFIT_DIR  # noqa: E402

T_GRID = np.arange(500.0, 3501.0, 150.0)
X_GRID = np.linspace(0.02, 0.98, 25)


def stable(db, comps, xel, drop=()):
    phases = [p for p in db.phases if p not in drop]
    eq = equilibrium(db, comps, phases, {v.X(xel): X_GRID, v.T: T_GRID, v.P: 101325, v.N: 1},
                     calc_opts={"pdens": 2000})
    names = eq.Phase.squeeze().values
    frac = eq.NP.squeeze().values
    gm = eq.GM.squeeze().values
    sets = np.empty(names.shape[:2], dtype=object)
    for i in range(names.shape[0]):
        for j in range(names.shape[1]):
            sets[i, j] = "+".join(sorted({n for n, f in zip(names[i, j], frac[i, j]) if n and f > 1e-4}))
    return sets, gm


def main(merged_path, sgte_dir, harm_dir, out_csv):
    dirs = {"sgte": sgte_dir, "harm": harm_dir, "refit": REFIT_DIR}
    merged = Database(merged_path)
    rows = []
    for system, (dkey, name) in SELECTION.items():
        a, b = system.upper().split("-")
        comps = [a, b, "VA"]
        src = Database(os.path.join(dirs[dkey], name + ".tdb"))
        s_src, g_src = stable(src, comps, b, DROP_PHASES.get(name, ()))
        s_mrg, g_mrg = stable(merged, comps, b)
        mism = int((s_src != s_mrg).sum())
        dg = float(np.nanmax(np.abs(g_src - g_mrg)))
        rows.append({"system": system, "dataset": name, "points": s_src.size,
                     "phase_set_mismatches": mism, "max_abs_dGM_J_per_mol": round(dg, 6)})
        print(f"{system:6s} {name:18s} mismatches {mism:3d}/{s_src.size}  max|dGM| {dg:.3g} J/mol",
              flush=True)
        for i, j in np.argwhere(s_src != s_mrg)[:4]:
            print(f"     T={T_GRID[i]:.0f} x={X_GRID[j]:.2f}: source {s_src[i, j]}  merged {s_mrg[i, j]}")
    pd.DataFrame(rows).to_csv(out_csv, index=False)


if __name__ == "__main__":
    main(*sys.argv[1:5])
