"""
Evaluate every row of ternary_parameters.csv (adopted, candidate or rejected)
against the two kinds of evidence used to decide on it:

  1. DFT: bcc enthalpy of formation at the Marker et al. (2018) ternary SQS
     points, with and without the parameter (marker2018_dft_bcc.csv);
  2. phase equilibria: the isothermal sections at which experimental data
     exist (ANCHORS; as reported by Marker et al. 2018), with and without the
     parameter: how many points of a 0.05 grid change their phase set.

The base database is RHEA9 built without any ternary parameter.

Usage: python evaluate_candidates.py <SGTE dir> <harmonised dir> <out.md>
"""
import csv
import os
import subprocess
import sys
import tempfile

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from compare_hform import main as hform  # noqa: E402
from section_compare import compare, summary  # noqa: E402

# Temperatures with experimental phase-equilibrium data (Marker et al. 2018, Sec. 3.3)
ANCHORS = {
    "MO,TA,TI": [(873, "Nikitin: bcc+hcp at the Ti corner, no bcc miscibility gap")],
    "NB,TA,TI": [(823, "Na et al.: bcc/hcp phase boundaries")],
    "MO,TI,ZR": [(1273, "Kar et al.: bcc + C15 phase boundaries; binary extrapolation agrees")],
    "NB,TI,ZR": [(843, "two-phase and tie-triangle data; binary extrapolation agrees"),
                 (1273, "single bcc across the ternary (beta-Ti alloys)")],
}


def main(sgte, harm, out):
    tmp = tempfile.mkdtemp()
    base = os.path.join(tmp, "base.tdb")
    env = dict(os.environ, RHEA9_NO_TERNARY="1")
    subprocess.run([sys.executable, "-I", os.path.join(HERE, "..", "build_rhea9.py"), sgte, harm, base],
                   check=True, env=env, stdout=subprocess.DEVNULL)
    rows = list(csv.DictReader(open(os.path.join(HERE, "ternary_parameters.csv"))))
    groups = {}
    for r in rows:
        groups.setdefault((r["elements"], r["source"], r["status"]), []).append(r)
    dft = os.path.join(HERE, "marker2018_dft_bcc.csv")
    h0 = hform(base, dft, "base")
    L = ["# Ternary candidates: evidence\n",
         "Base: RHEA9 without ternary parameters. DFT: Marker et al. (2018), bcc SQS, "
         "kJ/mol-atom relative to SER; CALPHAD at 300 K.\n"]
    from section_compare import add_params
    from pycalphad import Database
    for (els, src, status), rs in groups.items():
        params = [(r["phase"], els.split(","), int(r["order"]), float(r["value"])) for r in rs]
        L.append(f"\n## {els.replace(',', '-')} ({src}) - {status}\n")
        L.append("Parameters: " + "; ".join(f"L({p[0]},{els};{p[2]}) = {p[3]:.1f}" for p in params) + "\n")
        L.append(f"Note: {rs[0]['note']}\n")
        # DFT
        db = add_params(Database(base), params)
        tdb = os.path.join(tmp, "cand.tdb")
        db.to_file(tdb, fmt="tdb", if_exists="overwrite")
        h1 = hform(tdb, dft, "cand")
        sel = [e.capitalize() for e in els.split(",")]
        mask = (h0[sel] > 0).all(axis=1) & (h0[[e for e in ["Ti", "Mo", "Nb", "Ta", "Zr"] if e not in sel]] == 0).all(axis=1)
        t = pd.DataFrame({"composition": h0.loc[mask, "composition"],
                          "DFT": h0.loc[mask, "HForm_kJ_per_mol_atom"],
                          "base": h0.loc[mask, "base"], "with parameter": h1.loc[mask, "cand"]})
        L.append(t.to_markdown(index=False))
        L.append(f"\nmean |error|: base {np.mean(np.abs(t.base - t.DFT)):.2f}, "
                 f"with parameter {np.mean(np.abs(t['with parameter'] - t.DFT)):.2f} kJ/mol\n")
        # phase equilibria
        for T, what in ANCHORS.get(els, []):
            b, n, d = compare(base, [e for e in ["TI"] + [x for x in els.split(",") if x != "TI"]], T, params)
            L.append(f"\n{T} K ({what}): {len(d)}/{len(b)} grid points change their phase set.")
            L.append(f"- base: {summary(b)}")
            L.append(f"- with parameter: {summary(n)}")
    open(out, "w").write("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main(*sys.argv[1:4])
