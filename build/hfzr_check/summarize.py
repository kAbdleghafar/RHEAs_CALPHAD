"""
Summarise the Hf/Zr binary check: for each pair, the phase-diagram features that fix the bcc
interaction, their reference value (experiment where available, else the median of the SGTE
assessments), and the values of
  RHEA9   the binary as in RHEA9,
  +DFT    RHEA9 with the bcc L0 enthalpy shifted by the DFT pair correction dW,
  +DFT_S  the same, with an excess entropy that keeps L0 unchanged at T* (make_variant.py).

    python summarize.py survey/features.csv survey/features_DFT_S.csv checks.csv fig_hfzr_check.png
"""
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

RHEA9 = {"Hf-Mo": "HfMo-02Sha-LB", "Hf-Nb": "HfNb-96Fer-LB", "Hf-Ta": "HfTa-95Fer-LB", "Hf-Ti": "HfTi-97Bit-LB",
         "Hf-Zr": "HfZr-02Bit", "Mo-Zr": "MoZr-03Jer-LB", "Nb-Zr": "NbZr-91Fer-LB", "Ta-Zr": "TaZr-95Fer-LB",
         "Ti-Zr": "TiZr-94Har-LB"}
# DFT pair corrections (kJ/mol, regular W): ML_RHEAs SQS with Mo/Nb/Ta references fixed and Ti/Zr/Hf
# fitted (../mota_refit/dft_sqs_after/), and T* used for +DFT_S
DW = {"Hf-Mo": 22.9, "Hf-Nb": 5.32, "Hf-Ta": 20.2, "Hf-Ti": 12.26, "Hf-Zr": 5.21, "Mo-Zr": 11.89, "Nb-Zr": 19.17,
      "Ta-Zr": 12.84, "Ti-Zr": 19.63}
TSTAR = {"Hf-Mo": 2150, "Hf-Nb": 2340, "Hf-Ta": 1440, "Hf-Ti": 1930, "Hf-Zr": 2140, "Mo-Zr": 1830, "Nb-Zr": 1240,
         "Ta-Zr": 2050, "Ti-Zr": 880}
# (pair, feature column, label, reference value K, source); "assessments" = median of the SGTE assessments
TARGETS = [
    ("Nb-Zr", "gap_Tmax", "bcc gap top", 1250, "experiment (~977 °C; Nb-Zr reviews)"),
    ("Nb-Zr", "gap_Tmin", "monotectoid", 893, "experiment (620 °C)"),
    ("Nb-Zr", "TL_min", "liquidus minimum", None, "assessments"),
    ("Ta-Zr", "gap_Tmax", "bcc gap top", 2050, "experiment (1775-1780 °C)"),
    ("Ta-Zr", "gap_Tmin", "monotectoid", 1065, "experiment (785-800 °C)"),
    ("Ta-Zr", "TS_min", "solidus minimum", 2120, "experiment (1820-1875 °C)"),
    ("Ti-Zr", "beta_Tmin", "beta transus minimum", None, "assessments (experiment ~605 °C)"),
    ("Ti-Zr", "TL_min", "liquidus minimum", None, "assessments"),
    ("Mo-Zr", "TL_min", "Zr-rich eutectic", None, "assessments"),
    ("Mo-Zr", "beta_Tmin", "beta eutectoid", None, "assessments"),
    ("Mo-Zr", "laves_Tmax", "Mo2Zr peritectic", None, "assessments"),
    ("Hf-Mo", "TL_min", "Hf-rich eutectic", None, "assessments"),
    ("Hf-Mo", "beta_Tmin", "beta eutectoid", None, "assessments"),
    ("Hf-Mo", "laves_Tmax", "HfMo2 melting", None, "assessments"),
    ("Hf-Nb", "TL_min", "liquidus minimum", None, "assessments"),
    ("Hf-Nb", "gap_Tmax", "bcc gap top (none stable)", None, "experiment: beta-isomorphous"),
    ("Hf-Ta", "TS_min", "solidus minimum", None, "single assessment"),
    ("Hf-Ta", "gap_Tmax", "bcc gap top (disputed)", None, "single assessment"),
    ("Hf-Ti", "TL_min", "liquidus minimum", None, "single assessment"),
    ("Hf-Ti", "beta_Tmin", "beta transus minimum", None, "single assessment"),
    ("Hf-Zr", "beta_Tmin", "beta transus (Zr end)", None, "assessments"),
]


def main(feat_csv, feat_s_csv, out_csv, out_png):
    f = pd.read_csv(feat_csv).set_index("tdb")
    fs = pd.read_csv(feat_s_csv).set_index("tdb")
    rows = []
    for pair, col, label, ref, src in TARGETS:
        base = RHEA9[pair]
        assessments = [t for t in f.index if f.loc[t, "system"] == pair and "+DFT" not in t]
        vals = f.loc[assessments, col].astype(float)
        if ref is None and src.startswith(("assessments", "single")):
            ref = float(vals.median()) if vals.notna().any() else np.nan
        rows.append({"pair": pair, "feature": label, "reference_K": ref, "reference_source": src,
                     "assessments_min": vals.min(), "assessments_max": vals.max(), "n_assessments": len(assessments),
                     "RHEA9": f.loc[base, col], "+DFT": f.loc[base + "+DFT", col], "+DFT_S": fs.loc[base + "+DFT_S", col],
                     "dW_kJ": DW[pair], "Sex_needed_J_molK": round(DW[pair] * 1000 / (4 * TSTAR[pair]), 2)})
    d = pd.DataFrame(rows)
    d.to_csv(out_csv, index=False)
    print(d.to_string(index=False))

    # figure: deviation of each variant from the reference value
    q = d[d.reference_K.notna()].reset_index(drop=True)
    fig, ax = plt.subplots(figsize=(8.6, 0.36 * len(q) + 1.4))
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color("#e7e7e7")
    ax.tick_params(colors="#666666", labelsize=9, length=0)
    ax.grid(axis="x", color="#e7e7e7", lw=0.8)
    ax.set_axisbelow(True)
    y = np.arange(len(q))[::-1]
    ax.axvline(0, color="#666666", lw=1)
    for (col, lab, c, mk, dy) in (("RHEA9", "RHEA9 as is", "#257de0", "o", 0.2), ("+DFT", "+ DFT enthalpy", "#f47230", "s", 0.0),
                                  ("+DFT_S", "+ DFT enthalpy, entropy-compensated", "#00b894", "D", -0.2)):
        dev = q[col] - q.reference_K
        dev = dev.where(q[col].notna(), np.nan)
        ax.scatter(dev.clip(-400, 600), y + dy, s=40, color=c, marker=mk, edgecolor="white", linewidth=1.2, zorder=3, label=lab)
    for i, r in q.iterrows():
        if pd.isna(r["+DFT"]) != pd.isna(r["RHEA9"]):
            ax.text(600, y[i], "appears" if pd.isna(r["RHEA9"]) else "vanishes", fontsize=7.5, color="#666666", va="center")
    ax.set_yticks(y)
    ax.set_yticklabels([f"{r.pair}: {r.feature}" for r in q.itertuples()], color="#191919", fontsize=8.5)
    ax.set_xlabel("deviation from reference (K): experiment, or median of the SGTE assessments", color="#191919", fontsize=9)
    ax.set_xlim(-400, 650)
    leg = ax.legend(frameon=False, fontsize=8.5, loc="lower right")
    ax.set_title("Hf/Zr binaries: what the DFT pair corrections would do to the phase diagrams", loc="left",
                 color="#191919", fontsize=10.5)
    fig.tight_layout()
    fig.savefig(out_png, dpi=200, facecolor="white")


if __name__ == "__main__":
    main(*sys.argv[1:5])
