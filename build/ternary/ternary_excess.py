"""
Ternary excess implied by DFT, independent of the CALPHAD binaries.

For each Ti-X-Y ternary of Marker et al. (Calphad 61 (2018) 72; data CC BY,
doi:10.17632/96cgg97yc3.1):
  1. the DFT bcc formation enthalpies of the three binaries are fitted with
     Redlich-Kister polynomials, using the pure bcc elements and the SQS points
     only (dilute supercells are left out);
       Ti-X:  L0 + L1 (x_Ti - x_X)   (SQS at x = 0.25, 0.5, 0.75)
       X-Y:   L0                     (only the X0.5Y0.5 SQS exists)
  2. these binaries are extrapolated (Muggianu) to the ternary SQS points;
  3. the remainder, DFT - extrapolation, is the ternary excess. Divided by
     x_Ti x_X x_Y it gives the ternary interaction L0(Ti,X,Y) each point implies.

If the three ternary points imply the same L0 (same sign, similar size), DFT
supports a ternary parameter; if they scatter, the data do not resolve one.

Usage: python ternary_excess.py marker2018_dft_bcc.csv
"""
import itertools
import sys

import numpy as np
import pandas as pd

EL = ["Ti", "Mo", "Nb", "Ta", "Zr"]


def fit_binary(d, a, b):
    """RK fit of the DFT points on the a-b binary (relative to SER); returns
    (H_a, H_b, [L0, L1]) with H_a, H_b the pure bcc values."""
    others = [e for e in EL if e not in (a, b)]
    sub = d[(d[others] == 0).all(axis=1)]
    ha = float(sub[sub[a] == 1]["HForm_kJ_per_mol_atom"].iloc[0]) if (sub[a] == 1).any() else 0.0
    hb = float(sub[sub[b] == 1]["HForm_kJ_per_mol_atom"].iloc[0]) if (sub[b] == 1).any() else 0.0
    sqs = sub[(sub["calc"] == "SQS")]
    xa, xb = sqs[a].values, sqs[b].values
    hex_ = sqs["HForm_kJ_per_mol_atom"].values - xa * ha - xb * hb
    if len(sqs) >= 3:
        A = np.column_stack([xa * xb, xa * xb * (xa - xb)])
        L = np.linalg.lstsq(A, hex_, rcond=None)[0]
    else:
        L = np.array([hex_[0] / (xa[0] * xb[0]), 0.0])
    return ha, hb, L


def main(path):
    d = pd.read_csv(path)
    # pure bcc references (Mo, Nb, Ta are 0 by definition of HForm)
    href = {"Ti": 7.29, "Zr": 8.19, "Mo": 0.0, "Nb": 0.0, "Ta": 0.0}
    bins = {}
    for a, b in itertools.combinations(EL, 2):
        sub = d[(d[[e for e in EL if e not in (a, b)]] == 0).all(axis=1) & (d["calc"] == "SQS")
                & (d[a] > 0) & (d[b] > 0)]
        if len(sub):
            sq = sub.copy()
            xa, xb = sq[a].values, sq[b].values
            hex_ = sq["HForm_kJ_per_mol_atom"].values - xa * href[a] - xb * href[b]
            if len(sq) >= 3:
                A = np.column_stack([xa * xb, xa * xb * (xa - xb)])
                L = np.linalg.lstsq(A, hex_, rcond=None)[0]
                res = hex_ - A @ L
            else:
                L = np.array([hex_[0] / (xa[0] * xb[0]), 0.0])
                res = np.zeros(1)
            bins[(a, b)] = L
            print(f"DFT binary {a}-{b}: L0 = {L[0]*1000:9.0f}  L1 = {L[1]*1000:9.0f} J/mol"
                  f"   (n={len(sq)}, rms residual {np.sqrt(np.mean(res**2)):.2f} kJ/mol)")

    def extrap(x):
        h = sum(x[e] * href[e] for e in EL)
        for (a, b), L in bins.items():
            h += x[a] * x[b] * (L[0] + L[1] * (x[a] - x[b]))
        return h

    rows = []
    tern = d[(d[EL] > 0).sum(axis=1) == 3]
    for _, r in tern.iterrows():
        x = {e: float(r[e]) for e in EL}
        s = sum(x.values()); x = {k: v / s for k, v in x.items()}
        ext = extrap(x)
        prod = np.prod([v for v in x.values() if v > 0])
        rows.append({"system": "-".join(e for e in EL if x[e] > 0), "composition": r["composition"],
                     "DFT": r["HForm_kJ_per_mol_atom"], "binary_extrapolation": round(ext, 2),
                     "ternary_excess": round(r["HForm_kJ_per_mol_atom"] - ext, 2),
                     "implied_L0_J": round((r["HForm_kJ_per_mol_atom"] - ext) / prod * 1000, -2)})
    t = pd.DataFrame(rows)
    print()
    print(t.to_string(index=False))
    print()
    for sysn, g in t.groupby("system", sort=False):
        L = g["implied_L0_J"].values
        same = np.all(np.sign(L) == np.sign(L[0]))
        print(f"{sysn:10s} implied L0: {', '.join(f'{v:9.0f}' for v in L)}   "
              f"mean {L.mean():9.0f}  spread {L.std():8.0f}  same sign: {same}  "
              f"max |excess| {g['ternary_excess'].abs().max():.2f} kJ/mol")
    return t


if __name__ == "__main__":
    main(sys.argv[1])
