# Hf/Zr binaries: DFT vs phase diagrams

The ML_RHEAs SQS energies (`../dft_sqs/`, after the Mo–Ti and Mo–Ta refits:
`../mota_refit/dft_sqs_after/`) make the pairs that contain Hf or Zr 5–23 kJ/mol *more
repulsive* (regular W) in bcc than RHEA9. This folder checks whether the phase diagrams allow
that, for the nine binaries Hf–Mo, Hf–Nb, Hf–Ta, Hf–Ti, Hf–Zr, Mo–Zr, Nb–Zr, Ta–Zr and
Ti–Zr.

> **Update:** Hf–Nb was later changed to Ghosh 2002 on phase-diagram data (`../hfnbtatizr_split/`), and Krug et al. (1975) settle the Hf–Ta gap in favour of RHEA9.
> The numbers below are for the Hf–Nb of 1996.

**Result: no change.** Where the phase diagram is known, it rules out the DFT shift, or it
fixes the high-temperature bcc Gibbs energy so that the shift would not matter. All nine
RHEA9 binaries stay as they are.

## 1. The DFT signal is not robust for these pairs

dW is the change in the bcc pair parameter W that DFT asks for, in kJ/mol (regular solution,
x(1−x)·W).

| pair | dW, Ti/Zr/Hf refs fitted (used here) | dW, all refs computed | dW from Marker 2018 (PBE, x = 0.5) |
|---|---|---|---|
| Hf–Mo | +22.9 ± 4.5 | +3.8 | — |
| Hf–Nb | +5.3 ± 5.6 | −17.8 | — |
| Hf–Ta | +20.2 ± 5.0 | −10.6 | — |
| Hf–Ti | +12.3 ± 4.4 | −21.3 | — |
| Hf–Zr | +5.2 ± 6.8 | −27.4 | — |
| Mo–Zr | +11.9 ± 4.6 | +15.2 | +7.0 |
| Nb–Zr | +19.2 ± 4.7 | +21.2 | −7.4 |
| Ta–Zr | +12.8 ± 4.7 | +8.4 | −22.9 |
| Ti–Zr | +19.6 ± 5.3 | −8.0 | −18.8 |

("All refs computed" is from `../dft_sqs/verdict.csv`, before the refits. Marker:
W_Marker − 4·ΔH_RHEA9(0.5).)

bcc Ti, Zr and Hf are mechanically unstable at 0 K. Their bcc reference energy is therefore
not a well-defined DFT quantity, and every pair that contains them depends on that choice:
- **Hf pairs:** all five change sign when the computed reference replaces the fitted one.
- **Mo–Zr:** the only pair with the same sign in all three columns.
- **Nb–Zr, Ta–Zr, Ti–Zr:** Marker's PBE data point the other way.

## 2. Phase-diagram test (`survey_binaries.py`, `make_variant.py`, `summarize.py`)

All 21 SGTE assessments of these binaries were mapped with pycalphad: x step 0.02,
700–3200 K step 10 K (`survey/features.csv`, `survey/maps/`). Two variants of each RHEA9
binary were mapped the same way (`variants/`):
- **+DFT:** bcc L0 enthalpy shifted by dW, temperature dependence unchanged.
- **+DFT_S:** the same shift, plus an excess entropy −dW/T* that keeps L0 unchanged at the
  temperature T* of the feature that fixes it. This is the most favourable case for DFT: its
  0 K enthalpy is reconciled with the phase diagram through entropy.

The reference values are:
- **experiment where found:**
  - Nb–Zr: monotectoid 620 °C; gap up to about 1250 K.
  - Ta–Zr: monotectoid 785–800 °C; gap top 1775–1780 °C; solidus minimum 1820–1875 °C
    (Trans. AIME 1963, and Williams et al. as cited there).
- **otherwise the median of the SGTE assessments.** These agree within 10–40 K wherever
  there are several.

| pair | feature | reference (K) | RHEA9 | +DFT | +DFT_S | S_ex needed (J/mol/K) |
|---|---|---|---|---|---|---|
| Nb–Zr | bcc gap top | 1250 (exp.) | 1240 | **1710** | 1240 | 3.9 |
| Nb–Zr | monotectoid | 893 (exp.) | 900 | **1140** | 970 | |
| Nb–Zr | liquidus minimum | 2035 | 2020 | **1720** | **2140** | |
| Ta–Zr | bcc gap top | 2050 (exp.) | 2050 | 1940 (gap reaches the solidus) | 2050 | 1.6 |
| Ta–Zr | monotectoid | 1065 (exp.) | 1080 | 1140 | 1120 | |
| Ta–Zr | solidus minimum | 2120 (exp.) | 2130 | **1950** | 2130 | |
| Ti–Zr | β transus minimum | 880 (exp. ~878) | 880 | **1420** | 880 | 5.6 |
| Ti–Zr | liquidus minimum | 1820 | 1830 | **1670** | **2030** | |
| Mo–Zr | Zr-rich eutectic | 1840 | 1830 | 1730 | 1830 | 1.6 |
| Mo–Zr | β eutectoid | 1050 | 1060 | **1210** | 1100 | |
| Mo–Zr | Mo₂Zr peritectic | 2185 | 2190 | 2210 | 2180 | |
| Hf–Mo | Hf-rich eutectic | 2150 | 2150 | **1890** | 2140 | 2.7 |
| Hf–Mo | β eutectoid | 1470 | 1460 | **1800** | 1570 | |
| Hf–Mo | HfMo₂ melting | 2430 | 2420 | 2460 | 2380 | |
| Hf–Nb | liquidus minimum | 2345 | 2340 | 2220 | 2340 | 0.6 |
| Hf–Nb | stable bcc gap | none (β-isomorphous) | none | **up to 1680** | none | |
| Hf–Ta | solidus minimum | 2390 (one assessment) | 2390 | **2020** | 2510 | 3.5 |
| Hf–Ta | bcc gap top | disputed | 1440 | 2010 | 1440 | |
| Hf–Ti | liquidus minimum | 1930 (one assessment) | 1930 | **1700** | 1930 | 1.6 |
| Hf–Ti | β transus minimum | 1070 (one assessment) | 1070 | 1240 | 1170 | |
| Hf–Zr | β transus (Zr end) | 1160 | 1160 | 1210 | 1180 | 0.6 |

Bold: more than 100 K off.

![Hf/Zr check](fig_hfzr_check.png)

## 3. Reading

- **+DFT fails for every pair with a significant dW.** Gap tops move by +460 K (Nb–Zr), the
  Ti–Zr β-transus minimum by +540 K, and eutectics and solidus minima by −100 to −370 K.
- **+DFT_S needs implausibly large entropies for four pairs.** Ti–Zr (5.6 J/mol/K, almost the
  ideal mixing entropy), Nb–Zr (3.9), Hf–Ta (3.5) and Hf–Mo (2.7) would still miss the
  measured or agreed monotectoid, eutectoid or liquidus by 70–210 K.
- **For Ta–Zr, Mo–Zr and Hf–Ti, +DFT_S is roughly compatible (within 50–100 K),** but by
  construction it leaves the bcc interaction at the relevant temperatures essentially where
  RHEA9 has it. For example, Ta–Zr G_ex(0.5) at 1800 K goes from 8.6 to 9.0 kJ/mol and Mo–Zr
  from 5.9 to 5.9 (`survey/features_DFT_S.csv`). It would change the 0 K enthalpy but not the
  RHEA predictions at 1000–2000 K.
- **Hf–Nb and Hf–Zr:** dW is within one standard error of zero.

The contrast with Mo–Ti and Mo–Ta is the point. There, the phase diagram did not fix the bcc
interaction: Mo–Ta is isomorphous, and the Mo–Ti region below 1100 K is disputed. DFT, with
stable bcc Mo and Ta as references, could fill the gap. For the Hf/Zr pairs, bcc miscibility
gaps, monotectoids, eutectoids and β-transus minima fix the interaction at high temperature,
and the DFT reference for bcc Hf/Zr/Ti is uncertain. "DFT proposes, phase equilibria decide":
here the phase equilibria decide against.

## Limits

- Hf–Ta, Hf–Ti and Ta–Zr have a single assessment in the collection. For Ta–Zr, experimental
  invariants exist and RHEA9 matches them.
- **Hf–Ta:** whether the bcc gap exists is disputed. Okamoto's review draws one with its
  critical point at 50 at.% Ta; Carpenter et al. (1971) argue for a β-isomorphous diagram.
  RHEA9's gap (top 1440 K) is kept, as published.
- The test uses the regular-solution dW (one parameter per pair). A composition-dependent
  correction was not tested.
