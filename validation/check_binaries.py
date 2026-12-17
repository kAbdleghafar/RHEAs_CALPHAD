"""
Check that the merged RHEA6-SGTE.tdb reproduces each of the 15 source binary
assessments: same stable phase set and same Gibbs energy on a (T, x) grid.

Usage: python check_binaries.py <merged.tdb> <dir with SGTE binary tdb files> <out.csv>
"""
import os
import sys
import warnings
import numpy as np
import pandas as pd
from pycalphad import Database, equilibrium, variables as v

warnings.filterwarnings("ignore")
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "build"))
from build_tdb import SELECTION  # noqa: E402

T_GRID = np.arange(500.0, 3501.0, 150.0)
X_GRID = np.linspace(0.02, 0.98, 25)


def stable(db, comps, xel, T):
    phases = list(db.phases)
    eq = equilibrium(db, comps, phases, {v.X(xel): X_GRID, v.T: T_GRID, v.P: 101325, v.N: 1})
    names = eq.Phase.squeeze().values           # (T, x, vertex)
    frac = eq.NP.squeeze().values
    gm = eq.GM.squeeze().values
    sets = np.empty(names.shape[:2], dtype=object)
    for i in range(names.shape[0]):
        for j in range(names.shape[1]):
            s = sorted({n for n, f in zip(names[i, j], frac[i, j]) if n and f > 1e-4})
            sets[i, j] = "+".join(s)
    return sets, gm


def main(merged_path, src_dir, out_csv):
    merged = Database(merged_path)
    rows = []
    for system, name in SELECTION.items():
        a, b = system.upper().split("-")
        comps = [a, b, "VA"]
        src = Database(os.path.join(src_dir, name + ".tdb"))
        s_src, g_src = stable(src, comps, b, T_GRID)
        s_mrg, g_mrg = stable(merged, comps, b, T_GRID)
        mism = int((s_src != s_mrg).sum())
        dg = float(np.nanmax(np.abs(g_src - g_mrg)))
        rows.append({"system": system, "dataset": name, "points": s_src.size,
                     "phase_set_mismatches": mism, "max_abs_dGM_J_per_mol": round(dg, 6)})
        print(f"{system:6s} {name:15s} mismatches {mism:3d}/{s_src.size}  max|dGM| {dg:.3g} J/mol",
              flush=True)
        if mism:
            idx = np.argwhere(s_src != s_mrg)[:5]
            for i, j in idx:
                print(f"     T={T_GRID[i]:.0f} x={X_GRID[j]:.2f}: source {s_src[i, j]}  merged {s_mrg[i, j]}")
    pd.DataFrame(rows).to_csv(out_csv, index=False)


if __name__ == "__main__":
    main(*sys.argv[1:4])
