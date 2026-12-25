"""
Recompute the headline numbers of the manuscript from the result files of the repository.

    python paper/check_numbers.py > paper/numbers.txt

Every score quoted in manuscript.md, sections 3.1-3.5, should appear here or in the file named beside it.
"""
import os
import re
import sys

import numpy as np
import pandas as pd
from sklearn.metrics import balanced_accuracy_score as bacc, matthews_corrcoef as mcc, roc_auc_score as auc

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
sys.path.insert(0, os.path.join(ROOT, "validation", "annealed"))
from score_annealed import obs_types, pred_types, system  # noqa: E402


def path(*p):
    return os.path.join(ROOT, *p)


def wilson(k, n, z=1.96):
    p, d = k / n, 1 + z * z / n
    c, h = (p + z * z / (2 * n)) / d, z * np.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return f"{k}/{n} = {p:.2f} (95 % interval {c - h:.2f}-{c + h:.2f})"


print("## Database")
tdb = open(path("database", "RHEA9-SGTE.tdb")).read()
prov = pd.read_csv(path("database", "RHEA9-SGTE_provenance.csv"))
print("parameters:", len(re.findall(r"^PARAMETER", tdb, re.M)), "| phases:", len(re.findall(r"^PHASE", tdb, re.M)))
print("estimated Laves endmembers:", int((prov.source_dataset == "estimate (convention)").sum()))
print("from ternary systems:", int(prov.source_dataset.isin(["Sun2024", "RHEA9-vzr_ternary", "RHEA9-tmt_fit", "RHEA9-crnbv_ternary"]).sum()))
b = pd.read_csv(path("validation", "binary_reproduction9.csv"))
print(f"binaries: {len(b)}, grid points {b.points.sum()}, phase-set mismatches {b.phase_set_mismatches.sum()}, max |dG| {b.max_abs_dGM_J_per_mol.max()} J/mol")

print("\n## DFT comparison (build/mov_check/survey_dft.txt), bcc mixing enthalpy at x = 0.5, kJ/mol")
s = pd.read_csv(path("build", "mov_check", "survey_dft.txt"), sep=r"\s+").set_index("pair")
before = {"Mo-Ti": 0.5, "Mo-Ta": -4.75, "Mo-V": 4.8, "V-W": 4.5, "Ti-W": 1.1}
old = s.RHEA9.copy()
old.update(pd.Series(before))
for name, x in (("RHEA9", s.RHEA9), ("before the five changes", old)):
    d = x - s.Bokas
    print(f"{name}: rms {np.sqrt((d ** 2).mean()):.1f}, without Cr-Zr and V-Zr {np.sqrt((d.drop(['Cr-Zr', 'V-Zr']) ** 2).mean()):.1f}, "
          f"median |difference| {d.abs().median():.1f}")

print("\n## As-cast alloys (62)")
a = pd.read_csv(path("validation", "mpea_ascast_9el_calphad.csv"))
y = (a.observed_class != "single BCC").values
w = (a.bcc_window_K < 100).values
t0 = pd.read_csv(path("ml", "data", "t0.csv"))
key = "key" if "key" in t0 else "composition"
T = a.composition.map(dict(zip(t0[key], t0.T0_bcc_hcp_K)))
print("T0 known for", int(T.notna().sum()), "of", len(a))
r = w | (T.fillna(300).values > 600)
print("always single bcc:", wilson(int((~y).sum()), len(y)))
for n, p in (("window rule", w), ("window or T0 rule", r)):
    print(f"{n}: accuracy {wilson(int((p == y).sum()), len(y))}, multiphase found {(p & y).sum()}/{y.sum()}, "
          f"false alarms {(p & ~y).sum()}/{(~y).sum()}, balanced accuracy {bacc(y, p):.2f}, MCC {mcc(y, p):.2f}")
print(f"AUC of T_solvus/T_solidus: {auc(y, a.T_solvus_K / a.T_solidus_K):.2f}")

print("\n## Annealed alloys")
d = pd.read_csv(path("validation", "annealed", "annealed_rhea9.csv"))
d["first"] = np.arange(len(d)) < 45
u = d[~d.exclude].copy()
u["single"] = u.observed.str.strip() == "BCC"
u["ps"] = u.predicted == "BCC_A2"
u["ok"] = u.single == u.ps
u["type"] = [not q and obs_types(o) <= pred_types(p) for q, o, p in zip(u.ps, u.observed, u.predicted)]
print(f"entries {len(d)}, scored {len(u)}, distinct alloys scored {u.alloy.nunique()}, systems {u.alloy.map(system).nunique()}, "
      f"T {u.T_K.min():.0f}-{u.T_K.max():.0f} K")
for n, g in (("all", u), ("first 45", u[u["first"]]), ("later, labels fixed first", u[~u["first"]])):
    m = g[~g.single]
    print(f"{n}: accuracy {wilson(int(g.ok.sum()), len(g))}; always single bcc {g.single.mean():.2f}; single kept {int((g.single & g.ps).sum())}/{int(g.single.sum())}; "
          f"multiphase found {int((~m.ps).sum())}/{len(m)}; type right {int(m.type.sum())}/{len(m)}; MCC {mcc(~g.single, ~g.ps):.2f}")
print(f"each alloy system counted once: {u.groupby(u.alloy.map(system)).ok.mean().mean():.2f}")
miss = u[~u.ok]
print("wrong class:", "; ".join(f"{r.alloy} {r.T_K:.0f} K (solvus {r.T_solvus_K:.0f})" for r in miss.itertuples()))
near = u[(u.T_K - u.T_solvus_K).abs() <= 100]
print(f"within 100 K of the calculated solvus: {len(near)} entries, {int(near.ok.sum())} right; further away: {len(u) - len(near)}, {int(u.ok.sum() - near.ok.sum())} right")

print("alloys whose solvus is bracketed by anneals at several temperatures:")
for al, g in u.groupby("alloy", sort=False):
    lo, hi, c = g[~g.single].T_K.max(), g[g.single].T_K.min(), g.T_solvus_K.iloc[0]
    if lo < hi:
        print(f"  {al}: measured {lo:.0f}-{hi:.0f} K, calculated {c:.0f} K, outside by {max(c - hi, 0) + min(c - lo, 0):+.0f} K")
r = pd.read_csv(path("validation", "raptor_comparison", "annealed_raptor.csv"))
assert (r.alloy == d.alloy).all() and (r.T_K == d.T_K).all()
u["raptor_ok"] = (r.predicted[u.index] == "BCC_A2") == u.single
only = u[u.ok & ~u.raptor_ok]
print(f"RAPTOR: accuracy {wilson(int(u.raptor_ok.sum()), len(u))}; false second phase {int((u.single & ~u.raptor_ok).sum())}/{int(u.single.sum())}; "
      f"right only with RHEA9 {len(only)} (Nb-Ti-Zr {int((only.alloy.map(system) == 'Nb-Ti-Zr').sum())}), only with RAPTOR {int((~u.ok & u.raptor_ok).sum())}")

u["sys"] = u.alloy.map(system)
A = u.assign(one=1).groupby("sys")[["one", "ok", "raptor_ok", "single"]].sum().to_numpy()
B = A[np.random.default_rng(0).integers(0, len(A), (20000, len(A)))].sum(1)
for name, q in (("accuracy", B[:, 1]), ("minus always bcc", B[:, 1] - B[:, 3]), ("minus RAPTOR", B[:, 1] - B[:, 2])):
    lo, hi = np.percentile(q / B[:, 0], [2.5, 97.5])
    print(f"bootstrap over {len(A)} systems, {name}: {lo:+.2f} to {hi:+.2f}")
both = u[(u.predicted == "BCC_A2") & (r.predicted[u.index] == "BCC_A2")]
print(f"both predict single bcc: {len(both)} entries, {both.alloy.nunique()} alloys, observed single bcc {int(both.single.sum())}")

print("\n## Melting temperatures, calculated minus measured (K)")
f = pd.read_csv(path("validation", "melting", "calculated.csv"))
f["dS"], f["dL"] = f.T_solidus_K - f.T_meas_K, f.T_liquidus_K - f.T_meas_K
t, c = f[(f.source == "Nb-Ti-Zr map") & (f.kind == "ternary")], f[f.kind == "commercial alloy"]
cm = f[f.source == "Cr-Mo-Nb map"]
for name, v in (("Nb-Ti-Zr edges, solidus", f[(f.source == "Nb-Ti-Zr map") & (f.kind == "binary edge")].dS),
                ("Nb-Ti-Zr ternary, solidus", t.dS), ("  Nb < 15 %", t[t.Nb < 0.15].dS),
                ("  Nb 15-50 %", t[t.Nb.between(0.15, 0.5)].dS), ("  Nb > 50 %", t[t.Nb > 0.5].dS),
                ("commercial, solidus", c.dS), ("commercial without D-36, solidus", c[~c.alloy.str.contains("D-36")].dS),
                ("Cr-Nb edge of the Cr-Mo-Nb map, liquidus", cm[(cm.kind == "binary edge") & (cm.Mo == 0)].dL),
                ("Cr-Mo-Nb ternary, liquidus", cm[cm.kind == "ternary"].dL), ("Cr-Mo-Nb ternary, solidus", cm[cm.kind == "ternary"].dS),
                ("HfNbTiVZr, solidus", f[f.alloy == "HfNbTiVZr"].dS), ("MoNbTaWZr, liquidus", f[f.alloy == "MoNbTaWZr"].dL)):
    print(f"{name}: n = {len(v)}, mean {v.mean():+.0f}, rms {np.sqrt((v ** 2).mean()):.0f}, lowest {v.min():+.0f}, highest {v.max():+.0f}")

print("\n## First phase to solidify: validation/primary_phase/comparison.txt")
print(open(path("validation", "primary_phase", "comparison.txt")).read().split("\nWrong:")[0])

print("\n## As-cast classifier, tiers A + C (82 alloys): ml/results/RESULTS.md")
f = pd.read_csv(path("ml", "data", "features.csv"))
f = f[f.tier.isin(["A", "C"])]
p1 = f.bcc_window_K < 100
p2 = p1 | (f.T0_bcc_hcp_K > 600)
print(f"window rule MCC {mcc(f.multiphase, p1):.2f}, with T0 {mcc(f.multiphase, p2):.2f}, AUC of T_solvus/T_solidus {auc(f.multiphase, f.solvus_over_solidus):.2f}")

print("\n## Alloys with Al (RHEA10, version 11): build/al")
al = lambda *p: path("build", "al", *p)
print("parameters:", len(re.findall(r"^PARAMETER", open(path("database", "RHEA10-SGTE_trial.tdb")).read(), re.M)))
t = pd.read_csv(al("ternary", "summary.csv"))
print(t[["system", "states", "without_ternary", "version11", "authors_database"]].to_string(index=False))
print("sum:", *t[["states", "without_ternary", "version11"]].sum())
for v in ("first", "v11"):
    print(f"-- class score, {'first calculation of every set' if v == 'first' else 'version 11'} (pooled_{v}.txt)")
    print("".join(l for l in open(al(f"pooled_{v}.txt")) if " states, " in l and "limit" not in l), end="")
print("-- how certain is it, and what do the ternary terms add (pooled_stats.txt)")
print(open(al("pooled_stats.txt")).read(), end="")
print("".join(l for l in open(al("pooled_v11.txt")) if "limit" in l), end="")
print("-- whole phase set, always 'one disordered bcc phase' (whole_baseline.txt)")
print(open(al("whole_baseline.txt")).read(), end="")
print("-- as-cast alloys with Al:", open(al("test", "v11_ascast_score.txt")).read().strip().splitlines()[-1])
p = pd.read_csv(path("database", "RHEA10-SGTE_trial_provenance.csv")); n = p[p.source != "RHEA9-SGTE"]; e = n[n.source.str.contains("estimate")]
print(f"-- provenance: {len(p) - len(n) - 521} copies of RHEA9 parameters for B2, {len(e)} estimates, of these {(e.phase == 'SIGMA_D8B').sum()} of sigma")
print("-- B2 present or not (b2_v11.txt)")
print("".join(l for l in open(al("b2_v11.txt")) if ": right " in l), end="")
o = pd.read_csv(al("b2_order", "v11.csv"))
o = o[o.kind.isin(["exact", "range"])]
for name, v in o.groupby("system")["diff"]:
    print(f"ordering temperature {name}: n = {len(v)}, mean {v.mean():+.0f} K, mean absolute {v.abs().mean():.0f} K")
q = pd.read_csv(al("test2", "v11_ordering_result.csv"))
q = q[(q.certain == 1) & q.measured_K.notna()]
v = q.calculated_K - q.measured_K
print(f"ordering temperature, Al and three or four metals: n = {len(v)}, mean {v.mean():+.0f} K, mean absolute {v.abs().mean():.0f} K, lowest {v.min():+.0f} K, rank correlation {q.measured_K.corr(q.calculated_K, method='spearman'):+.2f}")
print("-- 26 Al alloys of Kozlik et al. (test/kozlik_v11_score.txt)")
print("".join(l for l in open(al("test", "kozlik_v11_score.txt")) if re.search(r"S[12] Al|database", l)), end="")
