# Mo–Ta refit

Mo–Ta is a simple isomorphous system: liquid and a continuous bcc solid solution, with a lens
of 5–60 K between 2896 K (Mo) and 3290 K (Ta). No ordered phase has been observed. What
matters for RHEAs is therefore the bcc excess Gibbs energy at the temperatures where the
Mo–Ta-rich / Hf–Zr–Ti-rich bcc splits form (about 1500–2100 K). On that quantity the
published assessments disagree by a factor of four:
- RHEA6 used Kaufman 1991 (the LB set): −4.75 kJ/mol at x = 0.5, at every temperature.
- RHEA9 so far used Turchi et al. 2005: −18 kJ/mol. The switch raised the BCC solvus of
  Mo+Ta alloys by 300–700 K (`../../validation/mota_switch/`).

The ML_RHEAs SQS cells put the random-alloy enthalpy between the two (`../dft_sqs/`). This
folder refits Mo–Ta to DFT, to the 1200 K thermochemistry and to the phase diagram.

## 1. Survey of the published assessments (`survey.py`, `survey/`)

The SGTE collection has six Mo–Ta assessments. All values are for disordered bcc
(BCC_A2). B2 ordering, present in Turchi 2005 and Zhang 2022, is not in RHEA9.

| assessment | ΔH_mix(0.5), 300 K | G_ex(0.5), 1200 K | G_ex(0.5), 1800 K | S_ex(0.5) (J/mol/K) | TL / TS at x = 0.5 (K) |
|---|---|---|---|---|---|
| Kaufman 1991 (RHEA6) | −4.75 | −4.75 | −4.75 | 0 | 3076 / 3063 |
| Cui et al. 1999 | −16.8 | −16.8 | −16.8 | 0 | 2955 / 2948 |
| Xiong et al. 2004 | −18.8 | −9.8 | −5.3 | −7.5 | 3057 / 3018 |
| Turchi et al. 2005 (previous RHEA9) | −19.0 | −18.2 | −17.9 | −0.6 | 3020 / 3013 |
| Rajkumar et al. 2020 | −17.9 | −10.9 | −7.4 | −5.9 | 3154 / 3136 |
| Zhang et al. 2022 | −21.0 | −10.1 | −4.7 | −9.1 | 3076 / 3017 |

(kJ/mol unless stated.) Three observations decide the refit:

1. **The three assessments with a temperature-dependent bcc interaction agree at 1200 K**
   (−9.8 to −10.9 kJ/mol at x = 0.5, and within 1.4 kJ/mol at x = 0.25 and 0.75). 1200 K is
   where the only thermochemical measurements on solid Mo–Ta were made: EMF by Singhal and
   Worrell (1972), which report strongly negative excess Gibbs energies. Turchi et al. (2020)
   also report SRO from X-ray work (Predmore and Arsenault 1970). We could not obtain the EMF
   paper (conference proceedings). The agreement of three independent fits is taken as its
   proxy: G_ex(1200 K) = −10.1 kJ/mol at x = 0.5.
2. **The large enthalpies of those three need an unphysical excess entropy.** To go from
   ΔH ≈ −19 at 0 K to −10 at 1200 K, they use S_ex = −6 to −9 J/mol/K at x = 0.5. That is
   larger than the ideal mixing entropy (5.76 J/mol/K), so the total mixing entropy of the
   disordered solid solution becomes zero or negative. It also makes G_ex fall to −2 to −7
   kJ/mol at 1800 K, close to Kaufman's.
3. **DFT puts the random-alloy enthalpy near −11 kJ/mol** (ML_RHEAs, PBEsol, four binary
   32-atom SQS cells: −9.6, −10.9, −9.2 and −6.8 kJ/mol at x(Ta) = 0.25, 0.5, 0.625 and 0.75).
   Marker et al. 2018 (PBE SQS) give −15.6, and KKR-CPA −17.5 (Turchi et al. 2020).
   ΔH ≈ −11 with a small excess entropy matches the 1200 K value directly. Singhal and Worrell
   found small excess entropies in the analogous Nb–Mo system.
   Ordered B2 MoTa is −18.4 kJ/mol with PBEsol and −18.1 with PBE (`dft_b2/`). The large
   enthalpies of five of the six assessments are close to the ordered compound, not to the
   disordered solution.

The liquidus and solidus agree within ±18–66 K (one standard deviation). Rajkumar et al. (2020) measured them with
fast pyrometry and put the lens about 100 K higher at x = 0.5.

## 2. Fit (`fit_mota.py`, `fits/`)

The bcc and liquid interactions of the LB file (Kaufman 1991, same SGTE unaries as RHEA9)
were refitted:
- bcc: L0 = a + bT and L1;
- liquid: L0 = a + bT and L1.

The targets were:
- **DFT bcc ΔH_mix** (300 K): the four ML_RHEAs binary cells and Marker's x = 0.5 point.
  Uncertainty 2.5 kJ/mol, because the two DFT sets differ by 4.7 kJ/mol at x = 0.5.
- **bcc G_ex at 1200 K** at x(Ta) = 0.25, 0.5 and 0.75: the median of Xiong, Rajkumar and
  Zhang, ±1 kJ/mol.
- **Consensus lens:** the median of the six assessments for the liquidus and solidus at
  x = 0.1–0.9. Uncertainty is their standard deviation, at least 15 K. These are driving-force
  residuals, as in `../timo_refit/`.
- **Temperature coefficients:** prior σ = 5 J/mol/K.

Four variants (`fits/fit_A|B|C|D.json`) differ in the DFT used:

| variant | DFT | bcc L0 | bcc L1 | G_ex(0.5), 1200 / 1800 / 2100 K |
|---|---|---|---|---|
| **A (used)** | both sets, σ 2.5 | −44707 + 3.01·T | +3886 | −10.3 / −9.8 / −9.6 |
| B | ML_RHEAs only, σ 1.5 | −41924 + 1.13·T | −611 | −10.1 / −10.0 / −9.9 |
| C | Marker only, σ 1.5 | −52649 + 8.61·T | +6329 | −10.6 / −9.3 / −8.6 |
| D | none | −40614 + 0.27·T | +6498 | −10.1 / −10.0 / −10.0 |

All four give G_ex(0.5) = −9.3 to −10.6 kJ/mol over 1200–2100 K. The result depends on the
thermochemistry at 1200 K, not on which DFT set is used.

Result (`MoTa-26fit.tdb`, variant A, J/mol, ± 1 s.e.):

| parameter | Kaufman 1991 | Turchi 2005 | refit |
|---|---|---|---|
| L(BCC_A2,Mo,Ta;0) | −19000 | ≈ −76000 (polynomial in T) | −44707 (±3953) + 3.01 (±3.40)·T |
| L(BCC_A2,Mo,Ta;1) | −500 | ≈ −18000 | +3886 (±6682) |
| L(LIQUID,Mo,Ta;0) | −19500 | ≈ −79000 | −39590 (±16541) + 0.63 (±4.85)·T |
| L(LIQUID,Mo,Ta;1) | −500 | ≈ −18000 | +3572 (±6849) |

FCC_A1 and HCP_A3 (−6572 J/mol, Cui 1999) and the unaries are those of the LB file. The
liquid parameters are poorly determined on their own; only their difference from the bcc
matters for the narrow lens.

Refit vs targets:
- **DFT:** rms 2.4 kJ/mol (1.0 against ML_RHEAs alone). ΔH_mix(0.5) = −11.2 kJ/mol.
- **1200 K:** G_ex = −7.3, −10.3 and −8.1 kJ/mol against targets −6.9, −10.1 and −8.2.
- **Lens:** every liquidus and solidus point is within the spread of the assessments
  (rms 13 K from the median).
- **Entropy:** S_ex(0.5) = −0.75 J/mol/K, so the total mixing entropy stays positive.

The pycalphad check of the written TDB (`survey/survey_features_with_refit.csv`) gives the
same values.

![Mo–Ta refit](fig_mota_refit.png)

## 3. In RHEA9

`build_rhea9.py` takes Mo–Ta from this folder (source key `refit_mota`). All 36 binaries are
still reproduced exactly (`validation/binary_reproduction9.csv`).

Against the 252 SQS cells of ML_RHEAs (`dft_sqs_after/`), the Mo–Ta pair correction drops
from +33.4 ± 0.4 to +2.2 ± 0.7 kJ/mol. The overall rms drops from 4.07 to 2.73 kJ/mol (mean
−3.35 → −2.18). The largest remaining errors are the Hf/Zr pairs (Hf–Mo, Hf–Ta, Ti–Zr,
Nb–Zr).

Equiatomic Hf–Mo–Nb–Ta–Ti–Zr alloys with both Mo and Ta (`validation/mota_refit/`, same
refitted Mo–Ti in all three columns):

| alloy | BCC solvus (K): Turchi / refit / Kaufman | single-BCC window below solidus (K): Turchi / refit / Kaufman |
|---|---|---|
| HfMoNbTaTiZr | 1733 / 1481 / 1336 | 350 / 623 / 778 |
| HfMoTaTiZr | 1989 / 1523 / 1288 | 41 / 531 / 776 |
| HfMoNbTaZr | 2008 / 1745 / 1592 | 122 / 409 / 572 |
| HfMoNbTaTi | 1305 / 1155 / 1095 | 969 / 1141 / 1210 |

The refit lies between the two published extremes, nearer Kaufman. HfMoTaTiZr, observed single
BCC as cast, is again predicted to solidify as single BCC.

As-cast alloys (62, `validation/ascast_validation.md`):
- 49 of 50 single-BCC alloys are predicted correctly (47 with Turchi). HfMoTaTiZr and
  CrMoTaTi are recovered; the one miss is CrNbTaTi (C15 at the solidus).
- Multiphase recall is unchanged at 3 of 12.
- ROC AUC of the solvus/solidus ratio: 0.72 overall, 0.52 within the six original elements
  (0.69 and 0.48 with Turchi).
- MoNbTaTiZr (BCC+BCC as cast) now has its second BCC 522 K below the solidus (228 K with
  Turchi). Its two BCC phases are probably dendritic segregation, not an equilibrium split.

## 4. Limits

- **The 1200 K target is indirect:** it is the agreement of three assessments, not the EMF
  data themselves. If the original EMF data become available, they should replace it.
- **No data constrain the bcc between 1300 K and the solidus.** The refit's small excess
  entropy is a physical assumption backed by DFT (random ΔH ≈ G_ex at 1200 K), not a
  measurement. Variant C (PBE) gives the weakest high-T interaction, −8.6 kJ/mol at 2100 K;
  even that is twice Kaufman's.
- **B2 ordering is not modelled.** It is predicted below about 1770–2020 K but has not been
  observed. B2 MoTa is 7.5 kJ/mol below the random alloy in DFT (`dft_b2/`). Its
  short-range-order precursor is absorbed in the regular-solution bcc.
- **The two DFT sets disagree by 4.7 kJ/mol at x = 0.5.** It is not the functional: PBEsol
  and PBE give the same B2 formation energy within 0.4 kJ/mol (`dft_b2/`). The difference
  must come from the SQS cells. The fit does not depend on it (variants B and C).
