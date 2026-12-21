"""
Features for the as-cast phase classifier.

  composition  the nine atomic fractions;
  empirical    Hume-Rothery-type descriptors, with the definitions and element data of
               ML_RHEAs VEC.py (github.com/kAbdleghafar/ML_RHEAs, MIT): S_mix, VEC, H_mix
               (Takeuchi-Inoue pair values, 4 sum c_i c_j H_ij), log10 Omega, delta_r, average Tm,
               electronegativity mean and mismatch, Mo_eq (wt.%, Bania);
  calphad      from the RHEA9 screen: single-bcc window below the solidus, T_solvus/T_solidus,
               freezing range, solidus, the type of the first second phase (Laves / hcp / bcc#2)
               and the phase fractions at 1273 K; T0(bcc/hcp) from t0.py (martensite tendency).

Unreliable alloys are dropped (list in data/dropped.csv): the tier-B rows of tierB_review.csv (not cast,
or labels that contradict the physics with no traceable source) and every alloy whose own records
disagree (tier-B mixed records, the tier-A curation conflict).
Scheil features (scheil.py -> data/scheil.csv) are added when that file exists.

    python features.py      -> data/features.csv (tiers A, B and C)
"""
import os

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
ELEMENTS = ["Cr", "Hf", "Mo", "Nb", "Ta", "Ti", "V", "W", "Zr"]
R = 8.314462618

# element data as in ML_RHEAs VEC.py
VEC = dict(Ti=4, Zr=4, Nb=5, Mo=6, Ta=5, Hf=4, V=5, W=6, Cr=6)
RADIUS = dict(Ti=1.47, Zr=1.60, Nb=1.46, Mo=1.39, Ta=1.46, Hf=1.59, V=1.34, W=1.41, Cr=1.28)
CHI = dict(Ti=1.54, Zr=1.33, Nb=1.60, Mo=2.16, Ta=1.50, Hf=1.30, V=1.63, W=2.36, Cr=1.66)
TM = dict(Ti=1941, Zr=2128, Nb=2750, Mo=2896, Ta=3290, Hf=2506, V=2183, W=3695, Cr=2180)
MASS = dict(Ti=47.87, Zr=91.22, Nb=92.91, Mo=95.95, Ta=180.95, Hf=178.49, V=50.94, W=183.84, Cr=52.00)
H_PAIR = {
    "Ti_Zr": 0, "Ti_Nb": 2, "Ti_Mo": -4, "Ti_Ta": 1, "Ti_Hf": 0,
    "Zr_Nb": 4, "Zr_Mo": -6, "Zr_Ta": 3, "Zr_Hf": 0,
    "Nb_Mo": -6, "Nb_Ta": 0, "Nb_Hf": 4, "Mo_Ta": -5, "Mo_Hf": -4, "Ta_Hf": 3,
    "V_Ti": -2, "V_Zr": -4, "V_Nb": -1, "V_Mo": -5, "V_Ta": -1, "V_Hf": -2,
    "W_Ti": -7, "W_Zr": -9, "W_Nb": -7, "W_Mo": 0, "W_Ta": -7, "W_Hf": -9, "W_V": -7,
    "Cr_Ti": -7, "Cr_Zr": -12, "Cr_Nb": -7, "Cr_Mo": 0, "Cr_Ta": -7, "Cr_Hf": -9, "Cr_V": -2, "Cr_W": 1,
}
MO_EQ = dict(Mo=1.0, Nb=0.28, Ta=0.22, V=0.67, W=0.44, Cr=1.6)

EMPIRICAL = ["S_mix", "VEC", "H_mix", "log_Omega", "delta_r", "Tm_avg", "chi_avg", "delta_chi", "Mo_eq"]
CALPHAD = ["bcc_window_K", "solvus_over_solidus", "freezing_range_K", "T_solidus_K",
           "first_laves", "first_hcp", "first_bcc2", "laves_frac_1273K", "hcp_frac_1273K", "bcc2_1273K",
           "T0_bcc_hcp_K"]
SCHEIL = ["scheil_range_K", "scheil_da_rel", "scheil_nonbcc_frac", "scheil_bcc2_frac"]


def empirical(x):
    c = np.array([x[e] for e in ELEMENTS])
    v = lambda d: np.array([d[e] for e in ELEMENTS], float)
    s = -R * np.sum(c * np.log(c + 1e-15))
    h = 0.0
    for i, a in enumerate(ELEMENTS):
        for j in range(i + 1, len(ELEMENTS)):
            b = ELEMENTS[j]
            h += 4 * c[i] * c[j] * H_PAIR.get(f"{a}_{b}", H_PAIR.get(f"{b}_{a}"))
    r = v(RADIUS); rbar = c @ r
    chi = v(CHI); chibar = c @ chi
    tm = c @ v(TM)
    omega = tm * s / 1000 / abs(h) if abs(h) > 1e-9 else 1e6
    wt = c * v(MASS); wt = 100 * wt / wt.sum()
    return dict(S_mix=s, VEC=c @ v(VEC), H_mix=h, log_Omega=np.log10(omega),
                delta_r=100 * np.sqrt(np.sum(c * (1 - r / rbar) ** 2)), Tm_avg=tm, chi_avg=chibar,
                delta_chi=np.sqrt(np.sum(c * (chi - chibar) ** 2)),
                Mo_eq=sum(MO_EQ.get(e, 0) * w for e, w in zip(ELEMENTS, wt)))


def calphad(r):
    f = str(r.first_second_phase)
    p = str(r.phases_1273K)
    return dict(bcc_window_K=r.bcc_window_K, solvus_over_solidus=r.T_solvus_K / r.T_solidus_K,
                freezing_range_K=r.freezing_range_K, T_solidus_K=r.T_solidus_K,
                first_laves=int("LAVES" in f), first_hcp=int("HCP" in f), first_bcc2=int("BCC_A2#2" in f),
                laves_frac_1273K=r.laves_frac_1273K, hcp_frac_1273K=r.hcp_frac_1273K,
                bcc2_1273K=int("BCC_A2#2" in p))


def main():
    a = pd.read_csv(os.path.join(HERE, "data", "tierA.csv"))
    b = pd.read_csv(os.path.join(HERE, "data", "tierB_labels.csv"))
    bc = pd.read_csv(os.path.join(HERE, "data", "tierB_calphad.csv"))
    assert len(bc) == len(b) and (bc.composition.values == b.composition.values).all()
    bc["multiphase"], bc["tier"], bc["mixed"], bc["key"] = b.multiphase.values, "B", b.mixed.values, b.key.values
    a["mixed"] = a.conflict.astype(bool)
    c = pd.read_csv(os.path.join(HERE, "data", "tierC_labels.csv"))
    cc = pd.read_csv(os.path.join(HERE, "data", "tierC_calphad.csv"))
    assert len(cc) == len(c) and (cc.composition.values == c.composition.values).all()
    for col in ("multiphase", "tier", "mixed", "key", "doubtful"):
        cc[col] = c[col].values
    a["doubtful"] = bc["doubtful"] = False
    rows = []
    for _, r in pd.concat([a, bc, cc], ignore_index=True).iterrows():
        x = {e: float(r[e]) for e in ELEMENTS}
        s = sum(x.values()); x = {e: v / s for e, v in x.items()}
        rows.append(dict(key=r.key, tier=r.tier, multiphase=int(r.multiphase), mixed=bool(r.mixed), doubtful=bool(r.doubtful),
                         system="-".join(e for e in ELEMENTS if x[e] > 0), status=r.status,
                         **x, **empirical(x), **calphad(r)))
    d = pd.DataFrame(rows).merge(pd.read_csv(os.path.join(HERE, "data", "t0.csv"))[["key", "T0_bcc_hcp_K"]],
                                 on="key", how="left", validate="1:1")
    # drop unreliable alloys: tier-B rows reviewed as not cast or with doubtful labels (tierB_review.csv),
    # and every alloy whose own records disagree (tier B mixed records, tier A 'conflict')
    rev = pd.read_csv(os.path.join(HERE, "tierB_review.csv"))
    drop = d.key.isin(rev.key) | d.mixed
    print(f"dropped as unreliable: {int(drop.sum())} alloys "
          f"({int((drop & (d.tier == 'A')).sum())} tier A, {int((drop & (d.tier == 'B')).sum())} tier B)")
    pd.concat([rev, pd.DataFrame({"key": d.key[d.mixed & ~d.key.isin(rev.key)], "action": "drop",
                                  "reason": "records disagree"})]).to_csv(
        os.path.join(HERE, "data", "dropped.csv"), index=False)
    d = d[~drop].reset_index(drop=True)
    sp = os.path.join(HERE, "data", "scheil.csv")
    if os.path.exists(sp):
        d = d.merge(pd.read_csv(sp)[["key"] + SCHEIL], on="key", how="left", validate="1:1")
    d.to_csv(os.path.join(HERE, "data", "features.csv"), index=False)
    print(d.groupby("tier").agg(n=("multiphase", "size"), multiphase=("multiphase", "sum"),
                                systems=("system", "nunique")).to_string())
    print("screen status:", d.status.value_counts().to_dict())


if __name__ == "__main__":
    main()
