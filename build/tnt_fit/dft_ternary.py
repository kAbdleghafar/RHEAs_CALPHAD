"""
Ternary bcc excess of Ti-X-Y implied by DFT (here Ti-Nb-Ta; set X, Y below), independent of the CALPHAD binaries.

Two DFT sets are fitted separately:

  ML_RHEAs  PBEsol SQS, 32 atoms: the Ti-X-Y ternary cells, plus the Ti-X, Ti-Y and
            X-Y binary cells and the bcc elements (X, Y computed with the same
            settings, build/dft_sqs/kmesh_test/pure_elements_NbTa.csv)
  Marker    PBE SQS (Marker et al., Calphad 61 (2018) 72): 3 ternary SQS, binary SQS
            (dilute supercells left out), relative to the stable elements

Model, fitted to all points of a set at once (energies in kJ/mol of atoms):

    E = x_Ti e_Ti + x_X e_X + x_Y e_Y
        + sum_{i<j} x_i x_j [L0_ij + L1_ij (x_i - x_j)]
        + x_Ti x_X x_Y * T

The bcc X and Y energies are fixed at the computed elements. The Ti term e_Ti is fitted,
as in build/dft_sqs/ (stable_refs): ideal bcc Ti is mechanically unstable and relaxes in
the alloys, and CALPHAD's bcc Ti is an effective state. T is the ternary interaction that
DFT implies; it does not depend on the CALPHAD binaries. Variants: L2 on Ti-X, and a
Muggianu composition-dependent ternary (T_Ti, T_X, T_Y multiplying x_i + (1 - sum x)/3).

Leave-one-out over the ternary cells gives the spread of T.

Usage:
  python dft_ternary.py DESCRIPTORS_CSV PURE_ML_CSV PURE_NBTA_CSV MARKER_CSV OUT_DIR
"""
import json
import os
import sys

import numpy as np
import pandas as pd

EV = 96.485332  # kJ/mol per eV
X, Y = "Nb", "Ta"            # the two stable bcc elements of the ternary (references fixed)
EL3 = ("Ti", X, Y)
PAIRS = [("Ti", X), ("Ti", Y), (X, Y)]


def load_mlrheas(desc_csv, pure_ml, pure_nbta):
    d = pd.read_csv(desc_csv)
    el = [c for c in d.columns if c.endswith("_at%")]
    x = d[el].fillna(0.0)
    keep = x[[f"{e}_at%" for e in EL3]].sum(axis=1) > 99.9
    d = d[keep]
    p = pd.concat([pd.read_csv(pure_ml), pd.read_csv(pure_nbta)])
    p = p[p["structure"] == "bcc"].drop_duplicates("element").set_index("element")["E_eV_per_atom"]
    rows = []
    for _, r in d.iterrows():
        xs = {e: r[f"{e}_at%"] / 100.0 for e in EL3}
        # energy relative to bcc Ti, Mo, Ta (Ti term is refitted below)
        e = (r["E_total_eV_per_atom"] - sum(xs[k] * p[k] for k in xs)) * EV
        rows.append({"label": r["alloy"], **xs, "E": e})
    for k in (X, Y):
        rows.append({"label": f"bcc {k}", "Ti": 0.0, X: float(k == X), Y: float(k == Y), "E": 0.0})
    return pd.DataFrame(rows)


def load_marker(path):
    d = pd.read_csv(path)
    others = [e for e in ("Ti", "Mo", "Nb", "Ta", "Zr") if e not in EL3]
    d = d[(d[others] == 0).all(axis=1)]
    d = d[d["calc"].isin(["SQS", "element"]) | ((d[list(EL3)] == 1).any(axis=1))]
    rows = []
    for _, r in d.iterrows():
        s = sum(r[e] for e in EL3)
        xs = {e: r[e] / s for e in EL3}
        rows.append({"label": r["composition"], **xs, "E": r["HForm_kJ_per_mol_atom"]})
    have = {tuple(round(r[e]) for e in EL3) for r in rows if max(r[e] for e in EL3) == 1}
    for k in (X, Y):
        if (0, int(k == X), int(k == Y)) not in have:
            rows.append({"label": f"bcc {k}", "Ti": 0.0, X: float(k == X), Y: float(k == Y), "E": 0.0})
    return pd.DataFrame(rows)


def design(df, l2_timo=False, tern="T0"):
    cols, names = [df["Ti"].values], ["e_Ti"]
    for a, b in PAIRS:
        xa, xb = df[a].values, df[b].values
        cols += [xa * xb, xa * xb * (xa - xb)]
        names += [f"L0_{a}{b}", f"L1_{a}{b}"]
        if l2_timo and (a, b) == ("Ti", X):
            cols.append(xa * xb * (xa - xb) ** 2)
            names.append(f"L2_Ti{X}")
    p = df["Ti"].values * df[X].values * df[Y].values
    if tern == "T0":
        cols.append(p); names.append("T")
    elif tern == "T3":
        rest = (1 - df[list(EL3)].sum(axis=1).values) / 3.0
        for e in EL3:
            cols.append(p * (df[e].values + rest)); names.append(f"T_{e}")
    return np.column_stack(cols), names


def fit(df, **kw):
    A, names = design(df, **kw)
    y = df["E"].values
    c, *_ = np.linalg.lstsq(A, y, rcond=None)
    res = y - A @ c
    dof = max(len(y) - len(c), 1)
    s2 = res @ res / dof
    cov = s2 * np.linalg.pinv(A.T @ A)
    return dict(zip(names, c)), dict(zip(names, np.sqrt(np.diag(cov)))), res


def main(desc, pure_ml, pure_nbta, marker, out):
    os.makedirs(out, exist_ok=True)
    sets = {"ML_RHEAs (PBEsol)": load_mlrheas(desc, pure_ml, pure_nbta), "Marker 2018 (PBE)": load_marker(marker)}
    lines, summary, rows = [], {}, []
    for name, df in sets.items():
        tern = (df[list(EL3)] > 0).all(axis=1)
        lines.append(f"== {name}: {len(df)} points, {int(tern.sum())} ternary")
        summary[name] = {}
        for var in [dict(tern=None), dict(tern="T0"), dict(tern="T0", l2_timo=True), dict(tern="T3")]:
            if name.startswith("Marker") and var.get("tern") == "T3":
                continue  # three ternary points, three parameters: no residual left
            c, se, res = fit(df, **var)
            tag = f"tern={var['tern']}" + (f" +L2(Ti-{X})" if var.get("l2_timo") else "")
            rms_t = np.sqrt(np.mean(res[tern.values] ** 2))
            lines.append(f"  {tag:22s} rms all {np.sqrt(np.mean(res**2)):.2f}  rms ternary {rms_t:.2f} kJ/mol")
            for k in c:
                if k.startswith("T"):
                    lines.append(f"      {k:6s} = {c[k]*1000:9.0f} +- {se[k]*1000:7.0f} J/mol")
            summary[name][tag] = {k: round(v * 1000) for k, v in c.items()}
            summary[name][tag]["rms_ternary_kJ"] = round(float(rms_t), 3)
        # leave-one-out on the ternary cells, main variant (T0)
        loo = []
        for i in np.where(tern.values)[0]:
            c, _, _ = fit(df.drop(df.index[i]), tern="T0")
            loo.append(c["T"] * 1000)
        lines.append(f"  leave-one-out T (T0): min {min(loo):.0f}  max {max(loo):.0f}  J/mol")
        summary[name]["loo_T_range"] = [round(min(loo)), round(max(loo))]
        # per-point implied T: fit binaries with no ternary term on binary points only
        bdf = df[~tern]
        cb, _, _ = fit(bdf, tern=None)
        Ab, nb = design(df[tern], tern=None)
        pred = Ab @ np.array([cb[k] for k in nb])
        for (_, r), pr in zip(df[tern].iterrows(), pred):
            prod = r["Ti"] * r[X] * r[Y]
            rows.append({"set": name, "label": r["label"], "x_Ti": round(r["Ti"], 4), f"x_{X}": round(r[X], 4),
                         f"x_{Y}": round(r[Y], 4), "excess_kJ": round(r["E"] - pr, 2),
                         "implied_T_J": round((r["E"] - pr) / prod * 1000, -2)})
        lines.append("")
    # joint fit: each set keeps its own Ti term and binaries, one shared ternary T
    for l2 in (False, True):
        blocks, ys, names_all = [], [], None
        sets_l = list(sets.values())
        for k, df in enumerate(sets_l):
            A, names = design(df, l2_timo=l2, tern=None)
            ys.append(df["E"].values)
            blocks.append((A, df["Ti"].values * df[X].values * df[Y].values))
        ncol = sum(b[0].shape[1] for b in blocks) + 1
        M = np.zeros((sum(len(y) for y in ys), ncol)); r0 = c0 = 0
        for A, p in blocks:
            M[r0:r0 + len(A), c0:c0 + A.shape[1]] = A; M[r0:r0 + len(A), -1] = p
            r0 += len(A); c0 += A.shape[1]
        y = np.concatenate(ys)
        c, *_ = np.linalg.lstsq(M, y, rcond=None)
        res = y - M @ c
        s2 = res @ res / (len(y) - ncol)
        se = np.sqrt(np.diag(s2 * np.linalg.pinv(M.T @ M)))
        tag = "joint" + (f" +L2(Ti-{X})" if l2 else "")
        lines.append(f"== {tag}: T = {c[-1]*1000:9.0f} +- {se[-1]*1000:7.0f} J/mol  (rms {np.sqrt(s2):.2f} kJ/mol)")
        summary[tag] = {"T": round(c[-1] * 1000), "se": round(se[-1] * 1000)}
    lines.append("")
    t = pd.DataFrame(rows)
    t.to_csv(os.path.join(out, "implied_ternary.csv"), index=False)
    with open(os.path.join(out, "dft_ternary.json"), "w") as f:
        json.dump(summary, f, indent=1)
    lines.append("Per-cell ternary excess (binaries fitted on binary cells only):")
    lines.append(t.to_string(index=False))
    txt = "\n".join(lines)
    print(txt)
    with open(os.path.join(out, "dft_ternary.txt"), "w") as f:
        f.write(txt + "\n")


if __name__ == "__main__":
    main(*sys.argv[1:6])
