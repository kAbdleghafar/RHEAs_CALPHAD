"""
Ternary that the RHEA9 binaries need to match the DFT Ti-Mo-Ta enthalpies.

dft_ternary.py measures the ternary excess on the DFT's own binaries. Here the CALPHAD bcc
enthalpy of mixing of RHEA9 without ternary (300 K, relative to the bcc elements) is
subtracted from each DFT point, and the remainder is fitted as

    E_DFT - dH_RHEA9 = x_Ti e_Ti + [sum_{i<j} x_i x_j dW_ij] + T x_Ti x_Mo x_Ta

  A: e_Ti and T only (RHEA9 binaries taken as they are)
  B: e_Ti, the regular binary corrections dW_ij, and T (as in ../dft_sqs/)
If A and B agree with dft_ternary.py, the CALPHAD binaries do not bias T. B has five
parameters, which the 13 Marker points (3 ternary) do not determine; only A is used for Marker.

Usage: python dft_vs_rhea9.py DESCRIPTORS_CSV PURE_ML_CSV PURE_NBTA_CSV MARKER_CSV OUT_TXT
"""
import sys

import numpy as np
from pycalphad import calculate

from dft_ternary import PAIRS, load_marker, load_mlrheas
from tmt_common import db


def hmix(dbf, df):
    out = []
    for _, r in df.iterrows():
        x = np.array([r["Ti"], r["Mo"], r["Ta"]])
        x = np.clip(x, 1e-12, None); x /= x.sum()
        # bcc with one sublattice of metals: site fractions = mole fractions
        res = calculate(dbf, ["TI", "MO", "TA", "VA"], "BCC_A2", T=300, P=101325, N=1,
                        points=np.array([[x[1], x[2], x[0], 1.0]]), output="HM")
        h = float(res.HM.values.squeeze())
        out.append(h)
    refs = {}
    for e, pt in (("Ti", [1e-12, 1e-12, 1.0, 1.0]), ("Mo", [1.0, 1e-12, 1e-12, 1.0]), ("Ta", [1e-12, 1.0, 1e-12, 1.0])):
        refs[e] = float(calculate(dbf, ["TI", "MO", "TA", "VA"], "BCC_A2", T=300, P=101325, N=1,
                                  points=np.array([pt]), output="HM").HM.values.squeeze())
    h = np.array(out) - (df["Ti"].values * refs["Ti"] + df["Mo"].values * refs["Mo"] + df["Ta"].values * refs["Ta"])
    return h / 1000.0


def main(desc, pure_ml, pure_nbta, marker, out_txt):
    dbf = db(T0=0.0)
    # component order in the constituent array is alphabetical: MO, TA, TI
    L = []
    for name, df in (("ML_RHEAs (PBEsol)", load_mlrheas(desc, pure_ml, pure_nbta)), ("Marker 2018 (PBE)", load_marker(marker))):
        y = df["E"].values - hmix(dbf, df)
        p = df["Ti"].values * df["Mo"].values * df["Ta"].values
        tern = p > 0
        for tag, cols in (("A: RHEA9 binaries as is", []), ("B: + regular binary corrections", PAIRS)):
            A = [df["Ti"].values] + [df[a].values * df[b].values for a, b in cols] + [p]
            A = np.column_stack(A)
            c, *_ = np.linalg.lstsq(A, y, rcond=None)
            res = y - A @ c
            s2 = res @ res / max(len(y) - len(c), 1)
            se = np.sqrt(np.diag(s2 * np.linalg.pinv(A.T @ A)))
            A0 = A[:, :-1]
            c0, *_ = np.linalg.lstsq(A0, y, rcond=None)
            r0 = y - A0 @ c0
            L.append(f"{name:18s} {tag:34s} T = {c[-1]*1000:8.0f} +- {se[-1]*1000:6.0f} J/mol;  "
                     f"rms ternary cells {np.sqrt(np.mean(r0[tern]**2)):.2f} -> {np.sqrt(np.mean(res[tern]**2)):.2f} kJ/mol"
                     + ("" if not cols else "  dW (kJ/mol): " + ", ".join(f"{a}-{b} {v:+.1f}" for (a, b), v in zip(cols, c[1:-1]))))
    txt = "\n".join(L)
    print(txt)
    open(out_txt, "w").write(txt + "\n")


if __name__ == "__main__":
    main(*sys.argv[1:6])
