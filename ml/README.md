# As-cast phase classifier: single BCC vs multiphase (TASKS item 11)

Can a model trained on composition, empirical descriptors and RHEA9 output predict whether a
refractory alloy is single BCC as cast? It is compared with CALPHAD used directly, without
training.

## Data (`build_dataset.py`)

| tier | source | alloys | multiphase | element systems | labels |
|---|---|---|---|---|---|
| A | MPEA dataset, as cast, curated (`../validation/curation/`) | 62 | 13 | 38 | route and DOI known; checked against papers where possible |
| B | Peivaste et al. 2023 compilation, alloys not in tier A | 134 | 17 | 59 | no route and no DOI per record; majority over records (ties → multiphase) |

- Both tiers are inside Cr–Hf–Mo–Nb–Ta–Ti–V–W–Zr. The LLM-extracted set is not used for
  labels (`../feasibility/README.md`).
- The multiphase alloys of the two tiers are of different kinds:
  - **Tier B:** 16 of 17 contain Cr, V or W, and are mostly bcc + Laves or other
    intermetallics.
  - **Tier A:** after curation, most are martensitic hcp or segregation bcc + bcc in
    Hf–Nb–Ta–Ti–Zr alloys.
- Tier B contains alloys that were not cast. The CrTaVW family is sintered (Waseem et al.
  2018), and it is labelled as in the compilation.

## Features (`features.py`, `t0.py`)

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
- **T0(bcc/hcp)** is the highest temperature below the solidus at which hcp has a lower Gibbs
  energy than bcc at the alloy's own composition. Below it a diffusionless (martensitic)
  bcc → hcp transformation is possible.
  - It reproduces the α/β transus of pure Ti, Zr and Hf to within the 5 K grid (1150, 1135
    and 2015 K).
  - For Ti0.5Zr0.5 it gives 870 K; the measured minimum is about 878 K.

## Method (`train_eval.py`)

- **Models:** L2 logistic regression (standardised, C = 0.3) and a random forest (200 trees,
  minimum leaf 2). Both are class-balanced.
- **Cross-validation:** 5-fold StratifiedGroupKFold with the element system as the group, so
  that no system is in both the training and the test fold. 20 random repeats.
- **Training sets:** tiers A + B, or tier A only.
- **Scores:** out-of-fold ROC AUC, balanced accuracy and MCC. The headline is tier A, the
  curated labels.
- **Baselines without training:**
  - T_solvus/T_solidus as a score;
  - the rule "multiphase if the single-bcc window < 100 K";
  - the same rule extended by "or T0 > 600 K".
- **Paired bootstrap:** AUC of each model minus the AUC of T_solvus/T_solidus on tier A, with
  2000 resamples of the tier-A alloys.

## Results (`results/RESULTS.md`)

Tier A (62 curated alloys, 13 multiphase):

| method | ROC AUC | balanced accuracy | MCC | multiphase found | single-bcc alloys called multiphase |
|---|---|---|---|---|---|
| CALPHAD alone: window rule (T_solvus/T_solidus for AUC) | 0.70 | 0.61 | 0.35 | 3/13 | 1/49 |
| **CALPHAD alone + T0: window rule or T0 > 600 K** | – | **0.76** | **0.63** | **7/13** | **1/49** |
| best trained model: logistic, CALPHAD features incl. T0, A + B | 0.73 (0.58–0.77) | 0.67 | 0.31 | | |
| logistic, composition only, A + B | 0.74 (0.70–0.78) | 0.71 | 0.39 | | |
| logistic, empirical descriptors, A + B | 0.33 | 0.39 | −0.19 | | |
| random forest, all features, A + B | 0.64 | 0.58 | 0.25 | | |

All 196 alloys: the window rule finds 14/30 multiphase with 8/166 false alarms (AUC of
T_solvus/T_solidus 0.80). With T0 it finds 18/30 with 14/166 (balanced accuracy 0.76,
MCC 0.50). The best trained models reach MCC 0.34–0.41.

1. **No trained model beats CALPHAD used directly.** On tier A the best AUC gain over
   T_solvus/T_solidus is +0.05, with a 95 % interval from −0.13 to +0.22. No model is better in
   more than 74 % of the resamples. Tiers A + B are about 200 alloys and 30 multiphase in 85
   element systems, which is too few for a learned model to add to CALPHAD.
2. **The empirical descriptors do not transfer between tiers.** Tier B teaches "negative H_mix,
   high δ → multiphase" (Laves in Cr/V/W alloys). On tier A that rule is inverted (AUC 0.33),
   because its multiphase alloys are Hf–Ta–Ti–Zr alloys with H_mix ≥ 0.
3. **T0 is the one feature that adds information.** It is a CALPHAD quantity for a
   non-equilibrium path:
   - It separates the four hcp-containing tier-A alloys (T0 = 675–1165 K) from all 49 single-bcc
     tier-A alloys (≤ 445 K). Any threshold from 450 to 670 K gives the same tier-A result. The
     600 K threshold was chosen after looking at the data, but the gap is wide.
   - In Huang et al.'s Hf–Ta–Ti–Zr series, T0 falls with Ta (810 → 740 → 675 K), and the
     25 % Ta alloy, which is single bcc, has 445 K.
   - Adding T0 raises the logistic CALPHAD-feature AUC on tier A from 0.66 to 0.73.
4. **The T0 false alarms in tier B are mostly doubtful labels**, alloys labelled single bcc
   that would normally be hcp as cast:
   - Ti0.5Zr0.5 (T0 870 K);
   - four Ti-92 % Nb–Ta–Zr alloys (960–1020 K);
   - Hf0.275Nb0.05Ta0.05Ti0.35Zr0.275 (815 K). This looks like the TRIP alloy whose
     metastable β is retained by water quenching: a high T0 makes martensite possible, but
     the quench can suppress it.

   These alloys would need checking against their papers before they are used for training.
5. **What remains missed on tier A** is the bcc + bcc from solidification segregation
   (MoNbTaTiZr, NbTaTiZr, TaTiZr and two variants) and HfNbTiVZr's metastable phase. Neither
   equilibrium nor T0 captures these. A Scheil (solidification-path) feature is the natural
   next one: does the interdendritic liquid end inside the bcc miscibility gap? The
   measured dendrite/interdendrite partitioning already follows the RHEA9 tie-lines
   (`../validation/curation/out/phase_compositions.csv`).

## Reproduce

```
python build_dataset.py
cd .. && python calphad_screen.py ml/data/tierB_screen_input.csv ml/data/tierB_calphad.csv \
    --tdb database/RHEA9-SGTE.tdb --workers 4 && cd ml        # about 40 min
python t0.py && python features.py && python train_eval.py      # about 15 min
```

## Licence of the data files

The files in `data/` come from third-party datasets: the MPEA dataset (Borg et al. 2020,
Apache-2.0) and the Peivaste et al. 2023 compilation (CC BY 4.0). They keep those licences and
need attribution to those sources. The changes: compositions were normalised, labels collapsed to
single BCC vs multiphase (tier A after curation), and RHEA9 and empirical features were added.
