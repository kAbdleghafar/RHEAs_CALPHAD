"""
Combine the CALPHAD screening with the ML / Maresca-Curtin screening of
ML_RHEAs (data/pareto_updated.xlsx) and re-rank the candidates.

Phase-stability criterion (CALPHAD-feasible):
    bcc_window_K >= MIN_WINDOW_K
i.e. the alloy has a single disordered BCC field at least MIN_WINDOW_K wide
directly below its solidus, so it can be homogenised as one BCC phase and
quenched. Long-term stability at service temperature is reported separately
(single_bcc_1073K / 1273K), because most RHEAs are metastable there.

The Pareto fronts and the shortlist are recomputed exactly as in sigma_y.py
(maximise E, minimise Pugh ratio G/B, maximise sigma_y; shortlist = 3-objective
front with sigma_y > 1200 MPa and G/B < 0.35), once on all alloys and once on
the CALPHAD-feasible alloys only.

Usage: python analyse_screening.py results/calphad_screening_1000.csv results/
"""
import os
import sys

import numpy as np
import pandas as pd

MIN_WINDOW_K = 100.0
SY_MIN, PUGH_MAX = 1200.0, 0.35


def pareto(objs):
    """objs oriented so that larger is better; returns a boolean mask."""
    n = len(objs)
    keep = np.ones(n, bool)
    for i in range(n):
        if not keep[i]:
            continue
        dom = np.all(objs >= objs[i], axis=1) & np.any(objs > objs[i], axis=1)
        if dom.any():
            keep[i] = False
    return keep


def fronts(d):
    E, pugh, sy = d["E_GPa"].to_numpy(), d["Pugh"].to_numpy(), d["sigma_y_MPa"].to_numpy()
    two = pareto(np.column_stack([E, -pugh]))
    three = pareto(np.column_stack([E, -pugh, sy]))
    short = three & (sy > SY_MIN) & (pugh < PUGH_MAX)
    return two, three, short


def _fmt(t):
    t = t.copy()
    for c in t.columns:
        if c == "Pugh":
            t[c] = t[c].map(lambda v: f"{v:.3f}")
        elif t[c].dtype.kind == "f":
            t[c] = t[c].map(lambda v: f"{v:.0f}")
    return t.to_markdown(index=False)


def phase_class(r):
    if r["bcc_window_K"] >= MIN_WINDOW_K:
        return "single BCC window >= %d K" % MIN_WINDOW_K
    if "LAVES" in str(r["first_second_phase"]):
        return "Laves below solidus"
    return "other second phase below solidus"


def main(path, outdir):
    d = pd.read_csv(path)
    # a run started from an input with a threshold-only "shortlist" column (used to
    # order the run) must not be confused with the sigma_y.py shortlist below
    d = d.drop(columns=["shortlist"], errors="ignore")
    d = d[d["status"] == "ok"].copy()
    d["calphad_feasible"] = d["bcc_window_K"] >= MIN_WINDOW_K
    d["phase_class"] = d.apply(phase_class, axis=1)
    d["two_all"], d["three_all"], d["short_all"] = fronts(d)
    f = d[d["calphad_feasible"]].copy()
    two, three, short = fronts(f)
    d["two_feasible"] = False
    d["three_feasible"] = False
    d["short_feasible"] = False
    d.loc[f.index, "two_feasible"] = two
    d.loc[f.index, "three_feasible"] = three
    d.loc[f.index, "short_feasible"] = short

    os.makedirs(outdir, exist_ok=True)
    d.to_csv(os.path.join(outdir, "calphad_screening_ranked.csv"), index=False)

    L = []
    L.append("# CALPHAD screening of the 1000 ML_RHEAs compositions\n")
    L.append(f"Database: RHEA6-SGTE (open, SGTE binary collection). Feasible = single BCC "
             f"field at least {MIN_WINDOW_K:.0f} K wide directly below the solidus.\n")
    L.append("| set | alloys | feasible | Laves below solidus | other 2nd phase | "
             "single BCC 1073 K | single BCC 1273 K | single BCC 1473 K |")
    L.append("|---|---:|---:|---:|---:|---:|---:|---:|")
    sets = [("all screened", np.ones(len(d), bool)),
            ("2-objective front (E, G/B)", d["two_all"]),
            ("3-objective front (E, G/B, sigma_y)", d["three_all"]),
            ("shortlist (3-obj, sigma_y>1200, G/B<0.35)", d["short_all"])]
    for name, m in sets:
        s = d[np.asarray(m, bool)]
        L.append(f"| {name} | {len(s)} | {int(s.calphad_feasible.sum())} | "
                 f"{int((s.phase_class == 'Laves below solidus').sum())} | "
                 f"{int((s.phase_class == 'other second phase below solidus').sum())} | "
                 f"{int(s.single_bcc_1073K.sum())} | {int(s.single_bcc_1273K.sum())} | "
                 f"{int(s.single_bcc_1473K.sum())} |")
    L.append("")
    L.append(f"After removing CALPHAD-infeasible alloys and recomputing the fronts: "
             f"2-objective front {int(d.two_feasible.sum())}, 3-objective front "
             f"{int(d.three_feasible.sum())}, shortlist {int(d.short_feasible.sum())}.\n")

    cols = ["Alloy", "sigma_y_MPa", "E_GPa", "Pugh", "T_solidus_K", "freezing_range_K",
            "T_solvus_K", "bcc_window_K", "first_second_phase", "phases_1273K", "phases_1073K"]
    L.append("## Original shortlist, highest sigma_y first\n")
    s = d[d.short_all].sort_values("sigma_y_MPa", ascending=False)
    L.append(_fmt(s[cols + ["calphad_feasible"]]))
    L.append("\n## CALPHAD-feasible shortlist, highest sigma_y first\n")
    s = d[d.short_feasible].sort_values("sigma_y_MPa", ascending=False)
    L.append(_fmt(s[cols]))
    L.append("\n## Shortlist alloys that are single BCC at 1000 C (1273 K), highest sigma_y first\n")
    L.append("Stricter than the feasibility criterion: these need no second phase at 1000 C in "
             "equilibrium.\n")
    s = d[d.short_all & d.single_bcc_1273K].sort_values("sigma_y_MPa", ascending=False)
    L.append(_fmt(s[cols + ["single_bcc_1073K"]]))
    sh = d[d.short_all]
    L.append(f"\nOf the {len(sh)} shortlist alloys, {int((sh.laves_frac_1273K > 0).sum())} contain Laves "
             f"at 1000 C and {int((sh.laves_frac_1073K > 0).sum())} at 800 C; "
             f"{int((sh.hcp_frac_1073K > 0).sum())} contain HCP at 800 C.\n")
    L.append("\n## Phase that ends the single-BCC field, all alloys\n")
    L.append(d["first_second_phase"].value_counts().to_frame("alloys").to_markdown())
    flagged = d[d["single_bcc_points_below_solvus"] > 0]
    L.append(f"\n{len(flagged)} alloys have single-BCC grid points below their solvus "
             f"(re-entrant single phase); see column single_bcc_points_below_solvus.\n")
    open(os.path.join(outdir, "SUMMARY.md"), "w").write("\n".join(L) + "\n")
    print("\n".join(L[:12]))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
