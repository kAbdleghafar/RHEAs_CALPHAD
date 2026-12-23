"""
Strength and hardness models with and without RHEA9 features; rules in README.md.

    python train.py        -> results/scores.csv, results/predictions.csv, results/external.csv, results/RESULTS.txt
"""
import os
import sys
from concurrent.futures import ProcessPoolExecutor

import numpy as np
import pandas as pd
from sklearn.ensemble import ExtraTreesRegressor
from sklearn.linear_model import RidgeCV
from sklearn.model_selection import GroupKFold
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "ml"))
sys.path.insert(0, HERE)
from calphad_features import comp  # noqa: E402
from features import ELEMENTS, EMPIRICAL, empirical  # noqa: E402

REPEATS, BOOT = 20, 5000
ROUTES = ["cast", "anneal", "wrought", "powder"]          # "other" is the reference
STATIC = ["T_solidus_K", "T_liquidus_K", "freezing_range_K", "bcc_window_K", "solvus_over_solidus", "first_laves", "first_hcp", "first_bcc2", "T0_bcc_hcp_K",
          "laves_frac_1273K", "hcp_frac_1273K", "bcc2_1273K", "scheil_range_K", "scheil_da_rel", "scheil_nonbcc_frac", "scheil_bcc2_frac"]
HOT = ["T_over_solidus", "T_minus_solvus", "laves_at_T", "hcp_at_T", "bcc2_at_T"]
# room-temperature lattice parameter of the bcc metal (A; Ti, Zr, Hf extrapolated from bcc alloys), shear modulus (GPa) and Poisson ratio of the elements (handbook values)
A = dict(Cr=2.885, Hf=3.559, Mo=3.147, Nb=3.301, Ta=3.303, Ti=3.276, V=3.024, W=3.165, Zr=3.580)
G = dict(Cr=115, Hf=30, Mo=120, Nb=38, Ta=69, Ti=44, V=47, W=161, Zr=33)
NU = dict(Cr=0.21, Hf=0.37, Mo=0.31, Nb=0.40, Ta=0.34, Ti=0.32, V=0.37, W=0.28, Zr=0.34)


def maresca_curtin(x, T, rate=1e-3):
    """Edge-dislocation strengthening of a random bcc alloy, MPa (Maresca and Curtin 2020, as in ML_RHEAs sigma_y.py; element data by the rule of mixtures)."""
    V = {e: A[e] ** 3 / 2 for e in x}
    Vm, mu, nu = (sum(x[e] * q[e] for e in x) for q in (V, G, NU))
    b = np.sqrt(3) / 2 * (2 * Vm) ** (1 / 3)
    m = sum(x[e] * (V[e] - Vm) ** 2 for e in x) / b ** 6
    f, alpha = (1 + nu) / (1 - nu), 1 / 12
    tau0 = 0.040 * alpha ** (-1 / 3) * mu * f ** (4 / 3) * m ** (2 / 3)
    dE = 2.00 * alpha ** (1 / 3) * mu * b ** 3 * f ** (2 / 3) * m ** (1 / 3) * 1e-21 / 1.602176634e-19
    k = 8.617333e-5 * T * np.log(1e4 / rate) / dE
    hi = tau0 * max(1 - k, 0) ** (2 / 3)
    return 3.06 * 1000 * (hi if hi >= 0.5 * tau0 else tau0 * np.exp(-k / 0.51))


def table(name):
    d = pd.read_csv(os.path.join(HERE, "data", name + ".csv"))
    c = pd.read_csv(os.path.join(HERE, "data", "calphad.csv"))
    h = pd.read_csv(os.path.join(HERE, "data", "at_T.csv"))
    assert set(d.alloy) <= set(c.alloy) and (c.status == "ok").all()
    rows = []
    for a, T in zip(d.alloy, d.T_K):
        x = comp(a)
        s = sum(x.values())
        x = {e: v / s for e, v in x.items()}
        full = {e: x.get(e, 0.0) for e in ELEMENTS}
        rows.append({**full, **empirical(full), "MC_MPa": maresca_curtin(x, T)})
    d = pd.concat([d, pd.DataFrame(rows)], axis=1)
    d["T_over_Tm"] = d.T_K / d.Tm_avg
    for r in ROUTES:
        d["route_" + r] = (d.route == r).astype(int)
    d["T_eq_K"] = d.T_K.round().clip(lower=1273).astype(int)
    d = d.merge(c, on="alloy", how="left", validate="m:1")
    d = d.merge(h.rename(columns={"laves_frac": "laves_at_T", "hcp_frac": "hcp_at_T", "bcc2": "bcc2_at_T"})[["alloy", "T_eq_K", "laves_at_T", "hcp_at_T", "bcc2_at_T"]],
                on=["alloy", "T_eq_K"], how="left", validate="m:1")
    d["T_over_solidus"], d["T_minus_solvus"] = d.T_K / d.T_solidus_K, d.T_K - d.T_solvus_K
    d["scheil_da_rel"] = d.scheil_da_rel.fillna(0)
    assert d[STATIC + HOT].notna().all().all(), d[STATIC + HOT].isna().sum()
    return d


TR = ["T_K"] + ["route_" + r for r in ROUTES]
BASE = EMPIRICAL + ["MC_MPa", "T_over_Tm"] + TR
SETS = {"temperature": TR, "composition": ELEMENTS + TR, "base": BASE, "base + RHEA9": BASE + STATIC + HOT}


def predict(X, y, Z, seed):
    r = make_pipeline(StandardScaler(), RidgeCV(np.logspace(-1, 3, 17))).fit(X, y).predict(Z)
    e = ExtraTreesRegressor(300, min_samples_leaf=2, max_features=0.5, random_state=seed, n_jobs=1).fit(X, y).predict(Z)
    lo = y.min() / 2
    r, e = np.maximum(r, lo), np.maximum(e, lo)
    return np.column_stack([(r + e) / 2, r, e])


def cv(a):
    X, y, g, s = a
    p = np.empty((len(y), 3))
    for tr, te in GroupKFold(5, shuffle=True, random_state=s).split(X, y, g):
        p[te] = predict(X[tr], y[tr], X[te], s)
    return p


def interval(gain, system, rng):
    u = np.unique(system)
    ix = [np.flatnonzero(system == k) for k in u]
    b = [gain[np.concatenate([ix[k] for k in rng.integers(0, len(u), len(u))])].mean() for _ in range(BOOT)]
    return np.percentile(b, [2.5, 97.5])


def main():
    out, rows, preds, rng = [], [], [], np.random.default_rng(0)
    say = lambda s="": (print(s, flush=True), out.append(s))
    t = table("train")
    t = t[t.T_K > 288].reset_index(drop=True)
    h, e, eh = table("train_hardness"), table("external"), table("external_hardness")
    with ProcessPoolExecutor(4) as pool:
        for what, d, col, unit in (("strength, all temperatures", t, "YS_MPa", "MPa"), ("strength, room temperature only", t[t.T_K < 303].reset_index(drop=True), "YS_MPa", "MPa"),
                                   ("hardness", h, "HV", "HV")):
            y, g = d[col].values, d.system.values
            P = {k: np.mean(list(pool.map(cv, [(d[c].values.astype(float), y, g, s) for s in range(REPEATS)])), axis=0) for k, c in SETS.items()}
            parts = [("all", np.ones(len(d), bool))]
            if "all" in what:
                parts += [("room temperature", (d.T_K < 303).values), ("303-1073 K", d.T_K.between(303, 1072).values), ("1073 K and above", (d.T_K >= 1073).values)]
            for pn, m in parts:
                say(f"\n## {what}, {pn}: {m.sum()} values, {d[m].alloy.nunique()} alloys, {d[m].system.nunique()} systems; mean {y[m].mean():.0f} {unit}, "
                    f"error of guessing the mean {np.abs(y[m] - y[m].mean()).mean():.0f}")
                if col == "YS_MPa":
                    q = d.MC_MPa.values
                    say(f"   {'Maresca-Curtin, no fit':24s} MAE {np.abs(q - y)[m].mean():6.1f}   R2 {1 - ((q - y)[m] ** 2).sum() / ((y[m] - y[m].mean()) ** 2).sum():+.2f}")
                for k, p in P.items():
                    er = np.abs(p - y[:, None])[m]
                    r2 = 1 - ((p - y[:, None])[m] ** 2).sum(0) / ((y[m] - y[m].mean()) ** 2).sum()
                    say(f"   {k:24s} MAE {er[:, 0].mean():6.1f}   R2 {r2[0]:+.2f}   (ridge {er[:, 1].mean():.1f}, trees {er[:, 2].mean():.1f})")
                    rows.append(dict(test=what, part=pn, n=int(m.sum()), features=k, MAE=er[:, 0].mean(), R2=r2[0], MAE_ridge=er[:, 1].mean(), MAE_trees=er[:, 2].mean()))
                for j, mn in enumerate(("mean of both", "ridge", "trees")):
                    gain = (np.abs(P["base"][:, j] - y) - np.abs(P["base + RHEA9"][:, j] - y))[m]
                    lo, hi = interval(gain, g[m], rng)
                    say(f"   gain by RHEA9, {mn:13s} {gain.mean():+.1f} {unit} (95 % interval {lo:+.1f} to {hi:+.1f})")
            preds.append(d[["alloy", "system", "T_K", "route"]].assign(test=what, measured=y, **{k: p[:, 0] for k, p in P.items()}))
    pd.concat(preds).round(1).to_csv(os.path.join(HERE, "results", "predictions.csv"), index=False)
    pd.DataFrame(rows).round(3).to_csv(os.path.join(HERE, "results", "scores.csv"), index=False)

    ext = []
    for what, d, q, col in (("strength", t, e, "YS_MPa"), ("hardness", h, eh, "HV")):
        for k, c in SETS.items():
            q[k] = np.mean([predict(d[c].values.astype(float), d[col].values, q[c].values.astype(float), s)[:, 0] for s in range(10)], axis=0)
        q["known"] = q.alloy_in_training if "alloy_in_training" in q else q.alloy.isin(d.alloy)
        q["test_type"] = q.test if "test" in q else "HV"
        parts = [("compression", (q.test_type == "C")), ("compression, new alloys", (q.test_type == "C") & ~q.known), ("tension (listed only)", q.test_type == "T")] \
            if what == "strength" else [("new alloys", ~q.known)]
        for pn, m in parts:
            z = q[m]
            say(f"\n## External {what}, {pn}: {len(z)} values, {z.alloy.nunique()} alloys, mean {z[col].mean():.0f}; error of the training mean {np.abs(z[col] - d[col].mean()).mean():.0f}")
            if col == "YS_MPa":
                say(f"   {'Maresca-Curtin, no fit':24s} MAE {np.abs(z.MC_MPa - z[col]).mean():6.1f}")
            for k in SETS:
                say(f"   {k:24s} MAE {np.abs(z[k] - z[col]).mean():6.1f}   bias {(z[k] - z[col]).mean():+7.1f}")
        ext.append(q[["alloy", "T_K", "route", "test_type", "known", col] + (["MC_MPa"] if col == "YS_MPa" else []) + list(SETS)].rename(columns={col: "measured"}).assign(quantity=what))
    x = pd.concat(ext)
    x.round(1).to_csv(os.path.join(HERE, "results", "external.csv"), index=False)
    say()
    say(x[["alloy", "T_K", "test_type", "known", "measured", "MC_MPa", "base", "base + RHEA9"]].round(0).to_string(index=False))
    open(os.path.join(HERE, "results", "RESULTS.txt"), "w").write("\n".join(out).strip() + "\n")


if __name__ == "__main__":
    os.makedirs(os.path.join(HERE, "results"), exist_ok=True)
    main()
