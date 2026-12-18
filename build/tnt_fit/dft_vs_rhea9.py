"""
Ternary that the RHEA9 binaries need to match the DFT Ti-X-Y enthalpies (here Ti-Nb-Ta).

dft_ternary.py measures the ternary excess on the DFT's own binaries. Here the CALPHAD bcc
enthalpy of mixing of RHEA9 without ternary (300 K, relative to the bcc elements) is
subtracted from each DFT point, and the remainder is fitted as

    E_DFT - dH_RHEA9 = x_Ti e_Ti + [sum_{i<j} x_i x_j dW_ij] + T x_Ti x_X x_Y

  A: e_Ti and T only (RHEA9 binaries taken as they are)
  B: e_Ti, the regular binary corrections dW_ij, and T (as in ../dft_sqs/)
If A and B agree with dft_ternary.py, the CALPHAD binaries do not bias T. B has five
parameters, which the 13 Marker points (3 ternary) do not determine; only A is used for Marker.

Usage: python dft_vs_rhea9.py DESCRIPTORS_CSV PURE_ML_CSV PURE_NBTA_CSV MARKER_CSV OUT_TXT
"""
import sys

import numpy as np
from pycalphad import calculate

from common import TERN, db
from dft_ternary import EL3, PAIRS, X, Y, load_marker, load_mlrheas


def hmix(dbf, df):
    """bcc enthalpy of mixing (kJ/mol) at 300 K relative to the bcc elements; site fractions in
    TDB (alphabetical) order"""
    order = [e.capitalize() for e in TERN]

    def hm(x):
        pts = np.array([[max(x[e], 1e-12) for e in order] + [1.0]])
        return float(calculate(dbf, list(TERN) + ["VA"], "BCC_A2", T=300, P=101325, N=1,
                               points=pts, output="HM").HM.values.squeeze())
    refs = {e: hm({k: float(k == e) for k in order}) for e in order}
    out = []
    for _, r in df.iterrows():
        x = {e: r[e] for e in order}
        out.append(hm(x) - sum(x[e] * refs[e] for e in order))
    return np.array(out) / 1000.0


def main(desc, pure_ml, pure_nbta, marker, out_txt):
    dbf = db(L0=0.0)
    L = []
    for name, df in (("ML_RHEAs (PBEsol)", load_mlrheas(desc, pure_ml, pure_nbta)), ("Marker 2018 (PBE)", load_marker(marker))):
        y = df["E"].values - hmix(dbf, df)
        p = df["Ti"].values * df[X].values * df[Y].values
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
