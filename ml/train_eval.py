"""
As-cast phase classifier (single BCC vs multiphase): grouped cross-validation of feature sets
and models, against CALPHAD alone.

- Training data: tiers A + B of data/features.csv (A: curated MPEA as-cast alloys; B: Peivaste
  compilation, weaker labels). Regime "A only" trains on tier A alone.
- Cross-validation: StratifiedGroupKFold (5 folds) with the element system as the group, so that
  no system is in both the training and the test fold; repeated with REPEATS random splits.
- Scores: out-of-fold ROC AUC, balanced accuracy and MCC (threshold 0.5, class-balanced models),
  on the curated tier A (headline) and on all alloys. Mean and the 5-95 % range over repeats.
- CALPHAD alone needs no training: the score T_solvus/T_solidus (AUC) and the rule
  'multiphase if the single-bcc window < 100 K' (balanced accuracy, MCC); and that rule extended by
  'or T0(bcc/hcp) > T0_K' (martensite possible well above room temperature).
- Paired bootstrap on tier A: AUC of each model's repeat-averaged out-of-fold probability minus
  the AUC of T_solvus/T_solidus, resampling tier-A alloys (BOOT times); 95 % interval.

    python train_eval.py       -> results/cv_scores.csv, results/oof_predictions.csv,
                                  results/coefficients.csv, results/RESULTS.md
"""
import os
import warnings

import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import balanced_accuracy_score, matthews_corrcoef, roc_auc_score
from sklearn.model_selection import StratifiedGroupKFold
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

from features import CALPHAD, ELEMENTS, EMPIRICAL, SCHEIL

HERE = os.path.dirname(os.path.abspath(__file__))
REPEATS = 20
BOOT = 2000
WINDOW_K = 100.0
T0_K = 600.0   # any value in 450-670 K gives the same tier-A result (gap between the T0 of single-bcc and hcp alloys)
SETS = {
    "composition": ELEMENTS,
    "empirical": EMPIRICAL,
    "calphad": CALPHAD,
    "calphad without T0": [c for c in CALPHAD if c != "T0_bcc_hcp_K"],
    "empirical+calphad": EMPIRICAL + CALPHAD,
    "composition+empirical+calphad": ELEMENTS + EMPIRICAL + CALPHAD,
    "calphad+scheil": CALPHAD + SCHEIL,
    "empirical+calphad+scheil": EMPIRICAL + CALPHAD + SCHEIL,
}
SMALL = ("empirical", "calphad", "calphad without T0", "empirical+calphad", "calphad+scheil")
MODELS = {
    "logistic": lambda: make_pipeline(StandardScaler(), LogisticRegression(C=0.3, class_weight="balanced",
                                                                           max_iter=5000)),
    "random_forest": lambda: RandomForestClassifier(n_estimators=200, min_samples_leaf=2, max_features="sqrt",
                                                    class_weight="balanced_subsample", random_state=0, n_jobs=4),
}


def scores(y, p, thr=0.5):
    return dict(auc=roc_auc_score(y, p), bal_acc=balanced_accuracy_score(y, p >= thr),
                mcc=matthews_corrcoef(y, p >= thr))


def cv_oof(d, cols, model, train_mask, seed):
    """Out-of-fold probabilities for every alloy; only rows in train_mask are used for training."""
    p = np.full(len(d), np.nan)
    X, y, g = d[cols].values, d.multiphase.values, d.system.values
    for tr, te in StratifiedGroupKFold(5, shuffle=True, random_state=seed).split(X, y, g):
        tr = tr[train_mask[tr]]
        m = MODELS[model]()
        m.fit(X[tr], y[tr])
        p[te] = m.predict_proba(X[te])[:, 1]
    return p


def summarise(rows):
    s = pd.DataFrame(rows)
    out = []
    for k, g in s.groupby(["regime", "features", "model", "evaluated_on"], sort=False):
        r = dict(zip(["regime", "features", "model", "evaluated_on"], k))
        for m in ("auc", "bal_acc", "mcc"):
            r[m] = g[m].mean()
            r[f"{m}_p5"], r[f"{m}_p95"] = np.percentile(g[m], [5, 95])
        out.append(r)
    return pd.DataFrame(out)


def main():
    warnings.filterwarnings("ignore")
    d = pd.read_csv(os.path.join(HERE, "data", "features.csv"))
    d = d[d.status == "ok"].reset_index(drop=True)
    os.makedirs(os.path.join(HERE, "results"), exist_ok=True)
    A = (d.tier == "A").values
    evals = {"tier A (curated)": A, "all": np.ones(len(d), bool)}

    rows, oof = [], {}
    # CALPHAD alone: no training, the same for every repeat
    rule = (d.bcc_window_K < WINDOW_K).astype(float).values
    rule_t0 = ((d.bcc_window_K < WINDOW_K) | (d.T0_bcc_hcp_K > T0_K)).astype(float).values
    for ev, m in evals.items():
        y = d.multiphase.values[m]
        rows.append(dict(regime="none", features="CALPHAD alone", model="T_solvus/T_solidus; window rule",
                         evaluated_on=ev, repeat=0, auc=roc_auc_score(y, d.solvus_over_solidus.values[m]),
                         bal_acc=balanced_accuracy_score(y, rule[m]), mcc=matthews_corrcoef(y, rule[m])))
        rows.append(dict(regime="none", features="CALPHAD alone + T0", model=f"window rule or T0 > {T0_K:.0f} K",
                         evaluated_on=ev, repeat=0, auc=np.nan,
                         bal_acc=balanced_accuracy_score(y, rule_t0[m]), mcc=matthews_corrcoef(y, rule_t0[m])))
        for col, label in (("T0_bcc_hcp_K", "T0(bcc/hcp)"), ("scheil_da_rel", "Scheil lattice-parameter spread")):
            rows.append(dict(regime="none", features=f"CALPHAD score: {label}", model="score only", evaluated_on=ev,
                             repeat=0, auc=roc_auc_score(y, d[col].values[m]), bal_acc=np.nan, mcc=np.nan))
    regimes = {"A+B": np.ones(len(d), bool), "A only": A}
    for regime, train_mask in regimes.items():
        for fs, cols in SETS.items():
            for model in MODELS:
                if regime != "A+B" and fs not in SMALL:
                    continue
                ps = []
                for rep in range(REPEATS):
                    p = cv_oof(d, cols, model, train_mask, seed=rep)
                    ps.append(p)
                    for ev, m in evals.items():
                        if regime == "A only" and ev == "all":
                            continue
                        rows.append(dict(regime=regime, features=fs, model=model, evaluated_on=ev, repeat=rep,
                                         **scores(d.multiphase.values[m], p[m])))
                oof[f"{regime}|{fs}|{model}"] = np.mean(ps, axis=0)
    s = summarise(rows)
    s.round(3).to_csv(os.path.join(HERE, "results", "cv_scores.csv"), index=False)
    o = d[["key", "tier", "system", "multiphase", "bcc_window_K", "solvus_over_solidus"]].copy()
    for k, v in oof.items():
        o[k] = np.round(v, 3)
    o.to_csv(os.path.join(HERE, "results", "oof_predictions.csv"), index=False)

    # paired bootstrap on tier A: model AUC - CALPHAD-alone AUC
    rng = np.random.default_rng(0)
    yA, cA = d.multiphase.values[A], d.solvus_over_solidus.values[A]
    idx = [i for i in (rng.integers(0, A.sum(), A.sum()) for _ in range(BOOT)) if 0 < yA[i].sum() < len(i)]
    boot = []
    for k, v in oof.items():
        pA = v[A]
        diff = [roc_auc_score(yA[i], pA[i]) - roc_auc_score(yA[i], cA[i]) for i in idx]
        regime, fs, model = k.split("|")
        boot.append(dict(regime=regime, features=fs, model=model,
                         auc_model=roc_auc_score(yA, pA), auc_calphad_alone=roc_auc_score(yA, cA),
                         diff=np.mean(diff), diff_lo=np.percentile(diff, 2.5), diff_hi=np.percentile(diff, 97.5),
                         p_better=np.mean(np.array(diff) > 0)))
    boot = pd.DataFrame(boot)
    boot.round(3).to_csv(os.path.join(HERE, "results", "bootstrap_vs_calphad.csv"), index=False)

    # standardised logistic coefficients, fitted on all of A + B
    coef = {}
    for fs in ("empirical", "calphad", "empirical+calphad"):
        m = MODELS["logistic"]().fit(d[SETS[fs]].values, d.multiphase.values)
        coef[fs] = pd.Series(m[-1].coef_[0], index=SETS[fs])
    c = pd.DataFrame(coef).round(3)
    c.to_csv(os.path.join(HERE, "results", "coefficients.csv"))

    fmt = lambda r, m: ("–" if pd.isna(r[m]) else f"{r[m]:.2f}") if r.regime == "none" else f"{r[m]:.2f} ({r[m + '_p5']:.2f}–{r[m + '_p95']:.2f})"
    L = ["# As-cast phase classifier: grouped cross-validation\n",
         f"{len(d)} alloys ({int(A.sum())} tier A, {int((~A).sum())} tier B), "
         f"{int(d.multiphase.sum())} multiphase ({int(d.multiphase[A].sum())} in tier A), "
         f"{d.system.nunique()} element systems. {REPEATS} repeats of 5-fold StratifiedGroupKFold by element system; "
         "mean (5–95 % over repeats).\n"]
    for ev in evals:
        L += [f"## Evaluated on {ev}\n", "| training | features | model | ROC AUC | balanced accuracy | MCC |",
              "|---|---|---|---|---|---|"]
        for _, r in s[s.evaluated_on == ev].iterrows():
            L.append(f"| {r.regime} | {r.features} | {r.model} | {fmt(r, 'auc')} | {fmt(r, 'bal_acc')} | {fmt(r, 'mcc')} |")
        L.append("")
    L += ["## Tier A: AUC difference to CALPHAD alone (paired bootstrap)\n",
          "AUC of the repeat-averaged out-of-fold probability, minus the AUC of T_solvus/T_solidus "
          f"({boot.auc_calphad_alone.iloc[0]:.2f}); {len(idx)} bootstrap resamples of the tier-A alloys.\n",
          "| training | features | model | AUC | difference (95 % interval) | share of resamples better |",
          "|---|---|---|---|---|---|"]
    for _, r in boot.iterrows():
        L.append(f"| {r.regime} | {r.features} | {r.model} | {r.auc_model:.2f} | "
                 f"{r['diff']:+.2f} ({r.diff_lo:+.2f} to {r.diff_hi:+.2f}) | {r.p_better:.2f} |")
    L.append("")
    L += ["## Standardised logistic coefficients (fit on all alloys; positive = more likely multiphase)\n",
          c.fillna("").to_markdown(), ""]
    open(os.path.join(HERE, "results", "RESULTS.md"), "w").write("\n".join(L))
    print("\n".join(L))


if __name__ == "__main__":
    main()
