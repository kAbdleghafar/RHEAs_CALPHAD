# Mo–Ti refit

RHEA9 took Mo–Ti from the SGTE/LB dataset of Saunders (1998). Its bcc interaction is nearly
ideal (L0 = +2000, L1 = −2000 J/mol), which puts the bcc enthalpy of mixing at about
+0.5 kJ/mol. Two independent DFT sets put it at −7 to −9 kJ/mol at x = 0.5:
- the ML_RHEAs SQS cells (PBEsol, `../dft_sqs/`);
- Marker et al., Calphad 61 (2018) 72 (PBE).

That makes Ti–Mo the clearest binary error in RHEA9 (`../dft_sqs/README.md`). This folder
refits the description to both the DFT values and the phase diagram.

## 1. Survey of the published assessments (`survey.py`, `survey/`)

The SGTE collection has eight Mo–Ti assessments. Each was mapped with pycalphad
(x(Mo) step 0.02, 700–3000 K step 10 K, `survey/map_*.csv`):

| assessment | bcc ΔH_mix at x = 0.5 (kJ/mol) | rms vs DFT (kJ/mol) | bcc miscibility gap |
|---|---|---|---|
| Jin & Qiu 1993 | +1.1 | 7.3 | no (α phase unrealistic: 3–8% Mo) |
| Shim et al. 1996 | +5.1 | 10.9 | yes, up to 1130 K |
| Saunders 1998 (previous RHEA9) | +0.5 | 6.8 | no |
| Chung et al. 1999 | +0.9 | 9.0 | yes, up to 1070 K |
| Yan & Olson 2016 | +0.5 | 6.8 | no |
| Hu et al. 2018 | +0.5 | 6.8 | no |
| Jiang et al. 2020 | −10.9 | 2.2 | no (adds 8 DFT-predicted compounds) |
| Daclan et al. 2023 | −9.5 | 1.7 | no (very large T-dependence, flagged by the SGTE curator) |

All eight assessments were fitted to experiment. Where they agree, their spread measures how
well the experimental diagram is known:
- the liquidus and solidus at x(Mo) = 0.1–0.9 agree within ±11–26 K (±48 K for the solidus at
  x = 0.5);
- the β transus at x(Mo) ≤ 0.14 agrees within ±11–45 K.

They disagree below about 1100 K, where Terauchi et al. (1977) reported a β miscibility gap
and a monotectoid at 675 °C, and ab initio work (Barzilai et al., Phys. Rev. Mater. 1 (2017)
023604) finds negative bcc mixing and no gap. That region is left to DFT.

## 2. Fit (`fit_timo.py`, `fits/`)

Starting from Saunders 1998 (same SGTE unaries as RHEA9), these interactions were refitted:
- bcc: L0 = a + bT and L1;
- liquid: L0 = a + bT and L1;
- hcp: L0 = a + bT.

The targets were:
- **DFT bcc ΔH_mix** at 300 K: 5 ML_RHEAs binary SQS cells (x = 0.125–0.5) and 3 Marker
  points (x = 0.25, 0.5, 0.75). Uncertainty 1.5 kJ/mol, which covers the SQS scatter and the
  spread between the two sets.
- **Consensus phase boundaries:** the median of the eight assessments for the liquidus and
  solidus at x = 0.1–0.9 and the β transus at x = 0.02–0.14. Uncertainty is their standard
  deviation, at least 15 K.
- **α solvus** (Mo in hcp Ti at 800, 900 and 1000 K): the median of the six assessments
  with a realistic α phase (0.17–0.37 at.%).

The phase-boundary residuals are driving forces, as in ESPEI, so the fit is smooth in the
parameters. Temperature coefficients are penalised (prior σ = 5 J/mol/K). Three variants
(`fits/fit_A|B|C.json`) give the same parameters within one standard error:
- **A:** no bounds;
- **B:** hcp L0 ≥ 0. This is the one used; the bound is not active.
- **C:** only DFT points with x ≥ 0.25, where 0 K bcc is mechanically stable.

Result (`MoTi-26fit.tdb`, J/mol):

| parameter | Saunders 1998 | refit (± 1 s.e.) |
|---|---|---|
| L(BCC_A2,Mo,Ti;0) | +2000 | −32421 (±2707) + 6.99 (±1.77)·T |
| L(BCC_A2,Mo,Ti;1) | −2000 | −12930 (±2494) |
| L(LIQUID,Mo,Ti;0) | −9000 + 2·T | −25800 (±6288) + 2.09 (±3.47)·T |
| L(LIQUID,Mo,Ti;1) | — | −7549 (±2552) |
| L(HCP_A3,Mo,Ti;0) | +22760 − 6·T | +12315 (±3859) − 10.22 (±4.12)·T |

The bcc and liquid interactions become strongly negative together. The solidus is kept
because both phases are stabilised by a similar amount. The same pattern appears in Jiang
et al. (2020), the other DFT-informed assessment (bcc L0 −43424 + 4.0·T, liquid L0
−32611 − 2.8·T).

## 3. Check with full equilibria (`survey/survey_features_with_refit.csv`, `fig_timo_refit.png`)

`MoTi-26fit.tdb` was mapped with pycalphad exactly like the eight assessments:
- **Phase boundaries:** every liquidus, solidus and β-transus point is within the spread of
  the assessments.
- **DFT:** the bcc enthalpy has rms 0.80 kJ/mol against DFT (Saunders 6.8), with
  ΔH_mix(x = 0.5) = −8.1 kJ/mol.
- **Gap:** there is no bcc miscibility gap.

For comparison, Jiang 2020 without its compounds (`MoTi-20Jia-nocomp.tdb`) also reproduces
the boundaries, with rms 2.2 kJ/mol against DFT.

![Mo–Ti refit](fig_timo_refit.png)

## 4. In RHEA9

`build_rhea9.py` takes Mo–Ti from this folder (source key `refit`). All 36 binaries are still
reproduced exactly (`validation/binary_reproduction9.csv`).

Against the 252 SQS cells of ML_RHEAs, the Mo–Ti pair correction DFT asks for drops from
−32.5 ± 1.0 to +0.8 ± 1.0 kJ/mol (regular W). The overall rms is unchanged (4.1 kJ/mol): it
is now dominated by Mo–Ta and the Hf/Zr pairs.

Equiatomic Hf–Mo–Nb–Ta–Ti–Zr alloys: in the alloys with both Ti and Mo, the BCC solvus
drops by 70–210 K, and the single-BCC window grows accordingly. HfMoTaTiZr goes from 0 to
41 K and is still predicted to split near the solidus; that split is driven by Mo–Ta.

As-cast alloys: see the README section "RHEA9 validation".

## Limits

- The consensus targets are calculated boundaries of published assessments, not the raw
  experimental points (those papers are not open). Where the assessments disagree, nothing
  was fitted.
- The DFT targets are 0 K enthalpies. The Ti-rich bcc is mechanically unstable at 0 K, which
  makes the Ti-rich points less certain; variant C, without them, gives the same result.
- The DFT-predicted low-temperature compounds (Jiang 2020) are not included. They have not
  been observed experimentally, and in Jiang's description they are stable only below 860 K
  (MoTi2; the others below 730 K). That is under the temperatures screened here (≥ 1073 K).
