# As-cast phase classifier: single BCC vs multiphase (TASKS item 11)

Can a model trained on composition, empirical descriptors and RHEA9 output predict whether a
refractory alloy is single BCC as cast? It is compared with CALPHAD used directly, without
training.

## Data (`build_dataset.py`, `tierB_review.csv`)

| tier | source | alloys | multiphase | element systems | labels |
|---|---|---|---|---|---|
| A | MPEA dataset, as cast, curated (`../validation/curation/`) | 61 | 12 | 38 | route and DOI known; checked against papers where possible |
| B | Peivaste et al. 2023 compilation, alloys not in tier A | 118 | 11 | 55 | no route and no DOI per record; majority over records |

- Both tiers are inside Cr–Hf–Mo–Nb–Ta–Ti–V–W–Zr. The LLM-extracted set is not used for
  labels (`../feasibility/README.md`).
- **Unreliable alloys are dropped** (17 of 196; list and reasons in `data/dropped.csv`):
  - 4 Cr–Ta–V–W(–Ti) alloys that were spark-plasma sintered, not cast (Waseem et al. 2018), or
    whose records mix the two routes. Arc-melted CrTaVW is reported single bcc in several
    2021–2023 papers (LLM-extracted leads, not verified).
  - 5 tier-B labels that contradict the physics and cannot be traced to a paper: Ti0.5Zr0.5
    and four Ti-92 % Nb–Ta–Zr alloys. They are labelled single bcc, but T0(bcc/hcp) is
    870–1020 K, and such alloys are normally hcp (α/α′) at room temperature.
  - 8 alloys whose own records disagree: 7 in tier B and, in tier A, NbTaTiZr, where one paper
    finds two bcc phases and another finds one.
  - Ti35Zr27.5Hf27.5Nb5Ta5 is kept. Its T0 is 815 K, but three arc-melting papers report bcc:
    a metastable β (the TRIP alloy).
- The multiphase alloys of the two tiers are of different kinds:
  - **Tier B:** 10 of 11 contain Cr, V or W, and are mostly bcc + Laves or other
    intermetallics.
  - **Tier A:** most are martensitic hcp or segregation bcc + bcc in Hf–Nb–Ta–Ti–Zr alloys.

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
- **Training sets:** tiers A + B, or tier A only.
- **Scores:** out-of-fold ROC AUC, balanced accuracy and MCC. The headline is tier A, the
  curated labels.
- **Baselines without training:**
  - T_solvus/T_solidus as a score;
  - the rule "multiphase if the single-bcc window < 100 K";
  - the same rule extended by "or T0 > 600 K";
  - T0 and the Scheil spread as single scores.
- **Paired bootstrap:** AUC of each model minus the AUC of T_solvus/T_solidus on tier A, with
  2000 resamples of the tier-A alloys.

## Results (`results/RESULTS.md`)

Tier A (61 curated alloys, 12 multiphase):

| method | ROC AUC | balanced accuracy | MCC | multiphase found | single-bcc alloys called multiphase |
|---|---|---|---|---|---|
| CALPHAD alone: window rule (T_solvus/T_solidus for AUC) | 0.72 | 0.61 | 0.37 | 3/12 | 1/49 |
| **CALPHAD alone + T0: window rule or T0 > 600 K** | – | **0.78** | **0.66** | **7/12** | **1/49** |
| Scheil lattice-parameter spread (score only) | 0.46 | – | – | | |
| best trained model: logistic, CALPHAD features incl. T0, A + B | 0.76 (0.50–0.81) | 0.68 | 0.31 | | |
| logistic, CALPHAD + Scheil features, A + B | 0.72 (0.47–0.79) | 0.66 | 0.28 | | |
| logistic, composition only, A + B | 0.74 (0.69–0.78) | 0.71 | 0.36 | | |
| logistic, empirical descriptors, A + B | 0.41 | 0.44 | −0.10 | | |

All 179 alloys:
- The window rule finds 9/23 multiphase, with 8/156 false alarms; the AUC of
  T_solvus/T_solidus is 0.77.
- With T0 it finds 13/23, with 9/156 false alarms (balanced accuracy 0.75, MCC 0.52).
- The best trained models reach MCC 0.31 at most.

1. **No trained model beats CALPHAD used directly.** On tier A the largest AUC gain over
   T_solvus/T_solidus is +0.07 (95 % interval −0.07 to +0.22; better in 84 % of resamples).
   That model is the logistic regression on the CALPHAD features, which include T0, and it
   still loses to the T0 rule in MCC (0.31 vs 0.66). About 180 alloys with 23 multiphase in
   81 element systems is too few for a learned model to add to CALPHAD.
2. **The empirical descriptors do not transfer between tiers.** Tier B teaches "negative H_mix,
   high δ → multiphase" (Laves in Cr/V/W alloys). On tier A that rule is inverted (AUC 0.41),
   because its multiphase alloys are Hf–Ta–Ti–Zr alloys with H_mix ≥ 0.
3. **T0 is the one feature that adds information.** It is a CALPHAD quantity for a
   non-equilibrium path:
   - It separates the four hcp-containing tier-A alloys (T0 = 675–1165 K) from all 49 single-bcc
     tier-A alloys (≤ 445 K). Any threshold from 450 to 670 K gives the same tier-A result. The
     600 K threshold was chosen after looking at the data, but the gap is wide.
   - In Huang et al.'s Hf–Ta–Ti–Zr series, T0 falls with Ta (810 → 740 → 675 K), and the
     25 % Ta alloy, which is single bcc, has 445 K.
   - Adding T0 raises the logistic CALPHAD-feature AUC on tier A from 0.64 to 0.76.
   - With the unreliable labels dropped, T0 adds a single false alarm over the window rule in
     both tiers together: the TRIP alloy, whose β is metastable.
4. **Scheil explains the segregation but does not predict the "two bcc" label.**
   - The Scheil compositions match the measured MoNbTaTiZr partitioning. The last 30 % of
     solid is Ti 30, Zr 44, Nb 10, Ta 6, Mo 10 at.%, against the measured interdendrite
     Ti 24–25, Zr 41–43, Nb 12–14, Ta 8, Mo 13. The first solid is Ti 11, Zr 6, Nb 26, Ta 31,
     Mo 26, against the dendrite Ti 15, Zr 8–10, Nb 20–22, Ta 31, Mo 23–24.
   - In the W alloys the direction is right, but Scheil, with no back-diffusion, overstates the
     segregation: W 2.8 at.% in the last solid against 8 measured.
   - No second bcc forms from the liquid in any alloy.
   - The lattice-parameter spread does not separate the reported bcc + bcc alloys from the
     single-bcc ones (AUC 0.46). MoNbTaTiZr has 4.3 %, but alloys reported single bcc (the
     Mo–Nb–Ti–Zr(–V) series, HfMoNbTaZr) reach 3.3–5.0 %. Whether a paper reports two bcc
     phases depends on how the alloy was characterised (XRD resolution, EPMA) as much as on
     the alloy.
5. **What remains missed on tier A** is that bcc + bcc label (MoNbTaTiZr, TaTiZr and two
   variants) and HfNbTiVZr's metastable phase. The data cannot settle these without the same
   characterisation for all alloys.

## Reproduce

```
python build_dataset.py
cd .. && python calphad_screen.py ml/data/tierB_screen_input.csv ml/data/tierB_calphad.csv \
    --tdb database/RHEA9-SGTE.tdb --workers 4 && cd ml        # about 40 min
python t0.py && python scheil.py --workers 4                    # about 20 min
python features.py && python train_eval.py                       # about 20 min
```

## Licence of the data files

The files in `data/` come from third-party datasets: the MPEA dataset (Borg et al. 2020,
Apache-2.0) and the Peivaste et al. 2023 compilation (CC BY 4.0). They keep those licences and
need attribution to those sources. The changes: compositions were normalised, labels collapsed to
single BCC vs multiphase (tier A after curation), unreliable alloys dropped, and RHEA9,
empirical, T0 and Scheil features added.
