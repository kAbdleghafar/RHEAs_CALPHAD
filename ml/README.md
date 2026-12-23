# As-cast phase classifier: single BCC vs multiphase (TASKS item 11)

Can a model trained on composition, empirical descriptors and RHEA9 output predict whether a
refractory alloy is single BCC as cast? It is compared with CALPHAD used directly, without
training.

## Data (`build_dataset.py`, `tierB_review.csv`, `sheet_review.csv`)

| tier | source | alloys | multiphase | element systems | labels |
|---|---|---|---|---|---|
| A | MPEA dataset, as cast, curated (`../validation/curation/`) | 60 | 12 | 37 | route and DOI known; checked against papers where possible |
| B | Peivaste et al. 2023 compilation, alloys not in tier A | 118 | 11 | 55 | no route and no DOI per record; majority over records |
| C | user-supplied spreadsheet of as-cast RHEAs, 2010–2025; new alloys only | 22 | 14 | 4 | four papers (2024–2025), each label checked in the open-access full text |

- All tiers are inside Cr–Hf–Mo–Nb–Ta–Ti–V–W–Zr. The LLM-extracted set is not used for
  labels (`../feasibility/README.md`).
- **Unreliable alloys are dropped** (18 of 218; list and reasons in `data/dropped.csv`):
  - 4 Cr–Ta–V–W(–Ti) alloys that were spark-plasma sintered, not cast (Waseem et al. 2018), or
    whose records mix the two routes. Arc-melted CrTaVW is reported single bcc in several
    2021–2023 papers (LLM-extracted leads, not verified).
  - 5 tier-B labels that contradict the physics and cannot be traced to a paper: Ti0.5Zr0.5
    and four Ti-92 % Nb–Ta–Zr alloys. They are labelled single bcc, but T0(bcc/hcp) is
    870–1020 K, and such alloys are normally hcp (α/α′) at room temperature.
  - 9 alloys whose own records disagree: 7 in tier B and 2 in tier A. For NbTaTiZr two papers
    find a single bcc and one finds two; for CrNbTaTi one finds a single bcc and another
    bcc + bcc + Laves.
  - Ti35Zr27.5Hf27.5Nb5Ta5 is kept. Its T0 is 815 K, but three arc-melting papers report bcc:
    a metastable β (the TRIP alloy).
- The multiphase alloys of the tiers are of different kinds:
  - **Tier B:** 10 of 11 contain Cr, V or W, and are mostly bcc + Laves or other
    intermetallics.
  - **Tier A:** most are martensitic hcp or segregation bcc + bcc in Hf–Nb–Ta–Ti–Zr alloys.
  - **Tier C:** 5 bcc + bcc + C15 (HfMoTaTiZrCr_x), 4 bcc + bcc, and 5 V–Ti–Cr–Nb–Mo alloys
    reported as bcc + hcp (+ C14).

### Tier C: how the spreadsheet was used (`sheet_review.csv`)

The spreadsheet has 204 records, 122 of them inside the nine elements.
- **72 repeat the MPEA dataset** with its uncorrected labels, so they add nothing to tier A.
- **50 come from the primary literature.** All 19 DOIs exist and match the cited titles
  (Crossref). Each record has a verdict in `sheet_review.csv`:

| verdict | records | meaning |
|---|---|---|
| new | 22 | alloy not in tiers A or B; label confirmed in the full text → tier C |
| agrees | 23 | alloy already in A or B with the same label |
| ambiguous | 2 | Glowka 2024, Zr0 and Zr5: "two bcc phases" with identical refined lattice parameters, so XRD does not resolve them; not used |
| conflict | 2 | CrNbTaTi (Gupta 2024): bcc + bcc + C15 as cast, as the spreadsheet says, against single bcc in tier A. NbTaTiZr (Nguyen 2018): single bcc, as the spreadsheet says; the alloy now has two papers for single bcc and one for two bcc. Both were added to the curation, and both alloys stay out of the ML set because their papers disagree |
| rejected | 1 | NbTiVZr (Yurchenko 2016): the spreadsheet says as-cast bcc + minor C14, but the paper does not describe the as-cast structure and has single bcc after 24 h at 1473 K. Xie 2025 and 11 tier-B records say single bcc |

- **The five V–Ti–Cr–Nb–Mo alloys are marked doubtful** (Liang et al. 2025). XRD and electron
  diffraction show more than one phase, so the label stays multiphase. The phase identities do not
  fit: hcp in alloys with a Mo-equivalent of 41–46 wt.%, some of it still there after 8 h at
  1473 K, and a bcc lattice parameter of 3.05 Å against about 3.21 Å by Vegard. Scores are given
  with and without them.

## Features (`features.py`, `t0.py`, `scheil.py`)

- **composition:** the nine atomic fractions.
- **empirical:** S_mix, VEC, H_mix (Takeuchi–Inoue), log Ω, δ_r, average T_m,
  electronegativity mean and mismatch, Mo_eq. These use the definitions and element data of
  ML_RHEAs `VEC.py`.
- **calphad:** from the RHEA9 screen:
  - the single-bcc window below the solidus;
  - T_solvus/T_solidus;
  - the freezing range and the solidus;
  - the first second phase (Laves, hcp or bcc#2);
  - the phase fractions at 1273 K;
  - **T0(bcc/hcp)**.
- **T0(bcc/hcp)** (`t0.py`) is the highest temperature below the solidus at which hcp has a
  lower Gibbs energy than bcc at the alloy's own composition. Below it a diffusionless
  (martensitic) bcc → hcp transformation is possible.
  - It reproduces the α/β transus of pure Ti, Zr and Hf to within the 5 K grid (1150, 1135
    and 2015 K).
  - For Ti0.5Zr0.5 it gives 870 K; the measured minimum is about 878 K.
- **scheil** (`scheil.py`): a Scheil simulation, i.e. no diffusion in the solid and a fully
  mixed liquid, in 10 K steps. It uses the seeded equilibria of `../calphad_screen.py`, so a
  bcc gap during solidification would be found. Four features:
  - the Scheil freezing range;
  - the fraction of non-bcc solid;
  - the fraction of a second bcc formed from the liquid;
  - the Vegard lattice-parameter spread of the bcc solid, (a_p90 − a_p10)/ā. This is the XRD
    peak splitting that coring alone would give. The element lattice parameters are from
    Wang & Xu 2017 (Table 2) and Fazakas et al. 2014 (Table 1).

## Method (`train_eval.py`)

- **Models:** L2 logistic regression (standardised, C = 0.3) and a random forest (200 trees,
  minimum leaf 2). Both are class-balanced.
- **Cross-validation:** 5-fold StratifiedGroupKFold with the element system as the group, so
  that no system is in both the training and the test fold. 20 random repeats.
- **Training sets:** tiers A + B + C, or A + C only.
- **Scores:** out-of-fold ROC AUC, balanced accuracy and MCC. The headline is A + C, the checked
  labels; tier A alone, A + C without the doubtful alloys, and all alloys are also given.
- **External test:** models fitted on A + B, without the element systems of tier C, applied to
  tier C.
- **Baselines without training:**
  - T_solvus/T_solidus as a score;
  - the rule "multiphase if the single-bcc window < 100 K";
  - the same rule extended by "or T0 > 600 K";
  - T0 and the Scheil spread as single scores.
- **Paired bootstrap:** AUC of each model minus the AUC of T_solvus/T_solidus on A + C and on
  tier A, with 2000 resamples of the alloys.

## Results (`results/RESULTS.md`)

All numbers are for the current RHEA9, which includes the ternary Laves parameter for Cr–Nb–V (`../build/crnbv_ternary/`; it changed the trained models by at most 0.06 and no rule). Six earlier database changes since the first version left the rules' hits on the checked alloys as they
were, but moved the ranking score T_solvus/T_solidus:

| AUC of T_solvus/T_solidus | first version | after V–Zr (`../build/vzr_ternary/`) | after Hf–Nb (`../build/hfnbtatizr_split/`) | after Mo–V Yang 2021 (`../build/mov_check/`) | after the Mo–V refit | after the V–W refit (`../build/vw_check/`) | after Ti–W (`../build/tiw_check/`), now |
|---|---|---|---|---|---|---|---|
| tiers A + C (82) | 0.74 | 0.67 | 0.68 | 0.68 | 0.67 | 0.68 | 0.68 |
| tier A (60) | 0.73 | 0.69 | 0.70 | 0.71 | 0.70 | 0.70 | 0.70 |
| tier C (22) | 0.96 | 0.59 | 0.56 | 0.55 | 0.55 | 0.55 | 0.55 |
| tier C without the five doubtful alloys (17) | 0.94 | 0.90 | 0.86 | 0.86 | 0.86 | 0.86 | 0.86 |

The large drop came with V–Zr: the bcc separation that now appears in Nb–Ti–V–Zr is measured after anneals, but as-cast alloys do not have time to
form it. The eight single-bcc Nb–Ti–V–Zr alloys of tier C moved from 0.40–0.41 to 0.51–0.68, above the five doubtful V–Ti–Cr–Nb–Mo alloys
(0.45–0.50 now). The high tier-C AUC of the old database was therefore partly luck.

Checked labels, tiers A + C (82 alloys, 26 multiphase), and tier A alone (60, 12 multiphase):

| method | A + C: ROC AUC | balanced accuracy | MCC | tier A: ROC AUC | balanced accuracy | MCC |
|---|---|---|---|---|---|---|
| CALPHAD alone: window rule (T_solvus/T_solidus for AUC) | 0.68 | 0.65 | 0.48 | 0.70 | 0.62 | 0.46 |
| **CALPHAD alone + T0: window rule or T0 > 600 K** | – | **0.73** | **0.61** | – | **0.79** | **0.73** |
| Scheil lattice-parameter spread (score only) | 0.54 | – | – | 0.44 | – | – |
| logistic, CALPHAD features incl. T0 and Scheil | 0.79 | 0.66 | 0.34 | 0.74 | 0.68 | 0.33 |
| logistic, all feature groups but Scheil | 0.75 | 0.66 | 0.34 | 0.72 | 0.67 | 0.32 |
| logistic, CALPHAD features incl. T0 | 0.78 | 0.65 | 0.34 | 0.74 | 0.66 | 0.31 |
| random forest, CALPHAD features incl. T0 | 0.71 | 0.65 | 0.44 | 0.70 | 0.63 | 0.39 |
| logistic, composition only | 0.59 | 0.61 | 0.23 | 0.70 | 0.65 | 0.27 |
| logistic, empirical descriptors | 0.42 | 0.44 | −0.11 | 0.45 | 0.46 | −0.07 |

Trained models: training on A + B + C, mean over 20 grouped cross-validation repeats.

| alloys | window rule: multiphase found | false alarms | with T0: found | false alarms |
|---|---|---|---|---|
| tier A | 3/12 | 0/48 | 7/12 | 0/48 |
| tiers A + C | 8/26 | 0/56 | 12/26 | 0/56 |
| A + C without the five doubtful alloys | 8/21 | 0/56 | 12/21 | 0/56 |
| all 200 | 14/37 | 8/163 | 18/37 | 9/163 |

**Tier C as an external test** (17 alloys without the doubtful ones, 9 multiphase; the rule
thresholds were fixed before these alloys were added; the models were fitted on A + B without the
element systems of tier C):

| predictor | ROC AUC | multiphase found | false alarms | MCC |
|---|---|---|---|---|
| window rule, no training (T_solvus/T_solidus for AUC) | 0.86 | 5/9 | 0/8 | 0.61 |
| logistic, CALPHAD features | 0.79 | 5/9 | 0/8 | 0.61 |
| logistic, CALPHAD features without T0 | 0.62 | 5/9 | 5/8 | −0.07 |
| logistic, composition only | 0.87 | 5/9 | 0/8 | 0.61 |
| logistic, empirical descriptors | 0.60 | 6/9 | 8/8 | −0.44 |

With the five doubtful alloys included, the window rule finds 5/14 and the AUC is 0.55.

1. **No trained model beats CALPHAD used directly.**
   - **Ranking (AUC): an apparent gain that does not hold up.** On A + C the best models score up to +0.14 (95 % interval +0.03 to +0.26); with the first
     Mo–V binary it was +0.04 (−0.04 to +0.13). On tier A the best is +0.08 (−0.10 to +0.25), not significant.
   - The gain comes from the yes/no features "first second phase is Laves / hcp / bcc" (`ablation_mov.py`, `results/ablation_mov.txt`).
     They flipped in 12 checked alloys over the two Mo–V changes, for example from Laves to bcc in five Mo–Nb–Ti–V–Zr alloys; three of the 12 have doubtful labels.
     Without these features the logistic model has AUC 0.70, 0.70 and 0.65 with the three Mo–V versions, 0.66 after V–W and 0.67 now. Without the doubtful alloys the full model has 0.81, 0.84 and 0.80, and 0.81 now: no gain.
     The Ti–W change flipped the flags of three more checked alloys and took the full model from 0.84 to 0.81.
   - Such flags describe which phase comes first far below the solidus, and small energy changes flip them. A result that depends on them should not be relied on.
   - **The trained models are fragile in general:** the Mo–V refit took the logistic CALPHAD model from AUC 0.93 to 0.74 on the external test, while the rules did not change. The V–W refit left it at 0.74 (12 of the 200 alloys contain V and W), and the Ti–W change moved it to 0.79 (23 alloys with Ti and W).
   - The rule with T0 has the best MCC on every set of alloys; on tier C most models find the same five alloys as the rule. With the previous Mo–V some found two or three more.
2. **The window rule works on tier C; the ranking does not.**
   - It finds all five HfMoTaTiZrCr_x alloys, with the right phase: C15 is stable from the
     solidus, and the paper identifies C15 by electron diffraction.
   - It gives no false alarm on the eight single-bcc Nb–Ti–V–Zr alloys.
   - It misses the bcc + bcc alloys: the three Hf–Mo–Nb–Ta–Ti–Zr alloys (window 630–860 K) and
     Nb(TiV)5Zr. It also misses the five doubtful V–Ti–Cr–Nb–Mo alloys.
3. **The empirical descriptors do not transfer.** Tier B teaches "negative H_mix, high δ →
   multiphase" (Laves in Cr/V/W alloys). On the checked labels the logistic model is no better than
   chance (AUC 0.42), and on tier C it calls all eight single-bcc alloys multiphase.
4. **T0 adds information for martensitic alloys only.** It is a CALPHAD quantity for a
   non-equilibrium path:
   - It separates the four hcp-containing tier-A alloys (T0 = 675–1165 K) from all 48 single-bcc
     tier-A alloys (≤ 445 K). Any threshold from 450 to 670 K gives the same tier-A result. The
     600 K threshold was chosen after looking at the data, but the gap is wide.
   - In Huang et al.'s Hf–Ta–Ti–Zr series, T0 falls with Ta (810 → 740 → 675 K), and the
     25 % Ta alloy, which is single bcc, has 445 K.
   - No tier-C alloy has hcp stable against bcc at its own composition above 300 K, so T0
     changes nothing there. It does not explain the hcp reported in the V–Ti–Cr–Nb–Mo alloys.
   - Its single extra false alarm in all 200 alloys is the TRIP alloy, whose β is metastable.
5. **Scheil explains the segregation but does not predict the "two bcc" label.**
   - The Scheil compositions match the measured MoNbTaTiZr partitioning. The last 30 % of
     solid is Ti 30, Zr 44, Nb 10, Ta 6, Mo 10 at.%, against the measured interdendrite
     Ti 24–25, Zr 41–43, Nb 12–14, Ta 8, Mo 13. The first solid is Ti 11, Zr 6, Nb 26, Ta 31,
     Mo 26, against the dendrite Ti 15, Zr 8–10, Nb 20–22, Ta 31, Mo 23–24.
   - In the W alloys the direction is right, but Scheil, with no back-diffusion, overstates the
     segregation: W 2.8 at.% in the last solid against 8 measured.
   - A second bcc forms from the liquid only in small amounts: at most 12 % of the solid (4 % before the V–Zr change), in V-rich
     Mo–Nb–Ti–V–Zr and Nb–Ti–V–Zr alloys. All eight alloys above 5 % are reported single bcc. An earlier version of this file said
     that none forms in any alloy; that was wrong.
   - The lattice-parameter spread does not separate the reported bcc + bcc alloys from the
     single-bcc ones (AUC 0.44 on tier A, 0.54 on A + C). MoNbTaTiZr has 4.3 %, but alloys
     reported single bcc (the Mo–Nb–Ti–Zr(–V) series, HfMoNbTaZr) reach 3.5–6.2 %. Whether a
     paper reports two bcc phases depends on how the alloy was characterised (XRD resolution,
     EPMA) as much as on the alloy.
6. **What remains missed** is mostly that bcc + bcc label, and HfNbTiVZr's metastable phase. The
   data cannot settle these without the same characterisation for all alloys.

**Limits.** Tier C is 22 alloys but only four composition series from four papers, so its alloys are
not independent. Its AUC went from 0.96 to 0.59 with one change of the database (0.55 now), which shows how little it can be relied on.

## Reproduce

```
python build_dataset.py
cd .. && python calphad_screen.py ml/data/tierB_screen_input.csv ml/data/tierB_calphad.csv \
    --tdb database/RHEA9-SGTE.tdb --workers 4                   # about 40 min
python calphad_screen.py ml/data/tierC_screen_input.csv ml/data/tierC_calphad.csv \
    --tdb database/RHEA9-SGTE.tdb --workers 4 && cd ml        # about 6 min
python t0.py && python scheil.py --workers 4                    # about 20 min
python features.py && python train_eval.py                       # about 30 min
```

## Licence of the data files

The files in `data/` come from third-party datasets: the MPEA dataset (Borg et al. 2020,
Apache-2.0) and the Peivaste et al. 2023 compilation (CC BY 4.0). They keep those licences and
need attribution to those sources. Tier C holds compositions and labels taken from the papers cited in
`sheet_review.csv`. The changes: compositions were normalised, labels collapsed to
single BCC vs multiphase (tier A after curation), unreliable alloys dropped, and RHEA9,
empirical, T0 and Scheil features added.
