"""
Compare the bcc mixing enthalpy of a TDB with the 252 SQS DFT energies of ML_RHEAs.

The DFT cells (PBEsol, PAW, 32-40 atoms, relaxed) span Hf-Mo-Nb-Ta-Ti-Zr: 22 binaries,
101 ternaries, 99 quaternaries, 30 quinary/senary alloys. Every pair occurs in 44-128 of
them. The DFT reference states are not needed: the bcc element energies are fitted.

For each alloy the CALPHAD bcc enthalpy of mixing (BCC_A2, 300 K, relative to the bcc
elements) is subtracted from the DFT total energy. The difference is then fitted as

    E_DFT - dH_CALPHAD = sum_i x_i e_i + sum_{i<j} x_i x_j dW_ij

dW_ij is the change in the regular interaction of pair i-j that DFT asks for (dW/4 = change
of the mixing enthalpy at x = 0.5). If the TDB agreed with DFT, every dW would be zero
within its standard error and the SQS scatter (about 1 kJ/mol between two SQS cells of the
same alloy).

    python compare_sqs.py DESCRIPTORS_CSV TDB [TDB ...] OUT_DIR [--pure CSV ...] [--fix Mo,Nb,Ta]

With --pure, the bcc energies of the elements computed in ML_RHEAs (data/pure_elements.csv:
Hf, Mo, Ti, Zr) are held fixed instead of fitted. Hf and Zr never exceed 50 at.% in the SQS
set, so the fitted references, and with them the pair interactions, depend on this choice;
only conclusions that hold both ways are robust.

DESCRIPTORS_CSV: data/C44_extended_2NN_network_descriptors.csv of ML_RHEAs (branch
revision), with Hf/Mo/Nb/Ta/Ti/Zr_at% and E_total_eV_per_atom.
"""
import itertools
import os
import sys

import numpy as np
import pandas as pd
from pycalphad import Database, Model, calculate, variables as v

EV = 96485.33212  # J/mol per eV/atom
ELS = ["HF", "MO", "NB", "TA", "TI", "ZR"]
PAIRS = list(itertools.combinations(range(6), 2))
PAIR_NAMES = [f"{ELS[i].title()}-{ELS[j].title()}" for i, j in PAIRS]


def load(path):
    d = pd.read_csv(path)
    X = d[[e.title() + "_at%" for e in ELS]].to_numpy(float)
    X /= X.sum(axis=1, keepdims=True)
    return d, X, d["E_total_eV_per_atom"].to_numpy() * EV


def calphad_hmix(tdb, X, T=300.0):
    """bcc enthalpy of mixing (J/mol) at T relative to the bcc elements."""
    db = Database(tdb)
    comps = ELS + ["VA"]
    mod = Model(db, comps, "BCC_A2")
    pts = np.full((len(X), len(mod.site_fractions)), 1e-12)
    for k, y in enumerate(mod.site_fractions):  # BCC_A2 sublattices: (elements)(VA)
        if y.sublattice_index == 0:
            pts[:, k] = np.maximum(X[:, ELS.index(y.species.name)], 1e-12)
        else:
            pts[:, k] = 1.0
    res = calculate(db, comps, "BCC_A2", T=T, P=101325, N=1, points=pts, output="HM",
                    model={"BCC_A2": mod})
    h = res.HM.values.squeeze()
    ref = []
    for e in ELS:
        r = calculate(db, [e, "VA"], "BCC_A2", T=T, P=101325, N=1, output="HM")
        ref.append(float(r.HM.values.squeeze().ravel()[0]))
    return h - X @ np.array(ref)


def fit(X, y, fixed=None):
    """Regular fit. fixed: {element index: bcc reference energy (J/mol)} held fixed."""
    fixed = fixed or {}
    free = [i for i in range(6) if i not in fixed]
    y = y - sum(X[:, i] * e for i, e in fixed.items())
    F = np.column_stack([X[:, free]] + [X[:, i] * X[:, j] for i, j in PAIRS])
    c, *_ = np.linalg.lstsq(F, y, rcond=None)
    r = y - F @ c
    s2 = r @ r / (len(y) - F.shape[1])
    s = np.sqrt(np.diag(s2 * np.linalg.inv(F.T @ F)))
    coef, se = np.zeros(21), np.zeros(21)
    coef[free], se[free] = c[:len(free)], s[:len(free)]
    for i, e in fixed.items():
        coef[i] = e
    coef[6:], se[6:] = c[len(free):], s[len(free):]
    return coef, se, r


def fixed_refs(pure_csvs, only=None):
    """bcc energies from ML_RHEAs data/pure_elements.csv-style files (same settings, 1-atom
    cells). only: element symbols to fix (default: every bcc entry found)."""
    p = pd.concat([pd.read_csv(f) for f in pure_csvs])
    p = p[p.structure == "bcc"].drop_duplicates("element").set_index("element")["E_eV_per_atom"] * EV
    keep = {e.upper() for e in only} if only else set(ELS)
    return {ELS.index(e.upper()): val for e, val in p.items() if e.upper() in keep and e.upper() in ELS}


def main(desc, tdbs, out, pure=None, only=None):
    os.makedirs(out, exist_ok=True)
    d, X, E = load(desc)
    fixed = fixed_refs(pure, only) if pure else None
    count = [int(((X[:, i] > 0) & (X[:, j] > 0)).sum()) for i, j in PAIRS]
    binary = (X > 0).sum(axis=1) == 2

    coef0, se0, r0 = fit(X, E, fixed)
    tab = pd.DataFrame({"pair": PAIR_NAMES, "n_alloys": count,
                        "W_DFT_kJ": coef0[6:] / 1e3, "W_DFT_se": se0[6:] / 1e3})
    hmix_dft = E - X @ coef0[:6]
    alloys = pd.DataFrame({"alloy": d["alloy"], "formula": d["formula"],
                           "n_el": (X > 0).sum(axis=1), "dHmix_DFT_kJ": hmix_dft / 1e3})
    lines = [("bcc references: " + ("fixed to " + ", ".join(ELS[i] for i in fixed) + " from " + " + ".join(pure)
                                     if fixed else "all fitted")),
             f"DFT regular-solution fit: residual rms {np.sqrt(np.mean(r0**2))/1e3:.2f} kJ/mol"]

    for tdb in tdbs:
        name = os.path.splitext(os.path.basename(tdb))[0]
        h = calphad_hmix(tdb, X)
        coef, se, r = fit(X, E - h, fixed)
        tab[f"dW_{name}_kJ"] = coef[6:] / 1e3
        tab[f"dW_{name}_se"] = se[6:] / 1e3
        # CALPHAD mixing enthalpy vs DFT mixing enthalpy, both relative to the DFT-fitted bcc elements
        e_ref = coef[:6]
        dft_mix = E - X @ e_ref
        err = h - dft_mix
        alloys[f"dHmix_{name}_kJ"] = h / 1e3
        alloys[f"err_{name}_kJ"] = err / 1e3
        lines.append(f"{name}: CALPHAD - DFT mixing enthalpy over 252 alloys: mean {err.mean()/1e3:+.2f}, "
                     f"rms {np.sqrt(np.mean(err**2))/1e3:.2f}, max |{np.abs(err).max()/1e3:.2f}| kJ/mol; "
                     f"binaries only rms {np.sqrt(np.mean(err[binary]**2))/1e3:.2f}; "
                     f"after pair correction rms {np.sqrt(np.mean(r**2))/1e3:.2f} kJ/mol")
    tab.round(2).to_csv(os.path.join(out, "pair_corrections.csv"), index=False)
    alloys.round(3).to_csv(os.path.join(out, "alloy_errors.csv"), index=False)
    with open(os.path.join(out, "summary.txt"), "w") as f:
        f.write("\n".join(lines) + "\n\n" + tab.round(1).to_string(index=False) + "\n")
    print("\n".join(lines))
    print(tab.round(1).to_string(index=False))


if __name__ == "__main__":
    args = sys.argv[1:]
    pure, only = [], None
    while "--pure" in args:
        k = args.index("--pure")
        pure.append(args[k + 1])
        del args[k:k + 2]
    if "--fix" in args:
        k = args.index("--fix")
        only = args[k + 1].split(",")
        del args[k:k + 2]
    main(args[0], args[1:-1], args[-1], pure or None, only)
