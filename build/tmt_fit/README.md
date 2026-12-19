# Ti–Mo–Ta: bcc ternary parameter fitted on the RHEA9 binaries

**Result: adopted `L(BCC_A2,MO,TA,TI;0) = +20000` J/mol.** It has no temperature term and
is the first ternary parameter in RHEA9. Marker et al.'s −154 731 J/mol is **rejected** on
these binaries.

The rule of `build/ternary/README.md` applies: a ternary must not compensate for binary
errors, so this one is fitted on the binaries RHEA9 actually uses. Those are the Mo–Ti refit
(`../timo_refit/`), the Mo–Ta refit (`../mota_refit/`) and Ta–Ti (SGTE). DFT proposes a value;
the phase equilibria decide whether it is kept.

![fit](fig_tmt_fit.png)

## Evidence

### 1. DFT ternary excess (`dft_ternary.py` → `dft/`)

For each DFT set, every Ti–Mo–Ta point is fitted at once. The model has:
- a fitted Ti reference, while the bcc Mo and Ta references are fixed (as in `../dft_sqs/`);
- Redlich–Kister L0 and L1 terms for each of the three binaries;
- one ternary term, `T · x_Ti x_Mo x_Ta`.

Because the binaries are fitted to the DFT itself, T is the excess DFT puts on top of its own
binaries. It does not depend on the CALPHAD binaries.

| DFT set | points (ternary) | T (kJ/mol) | notes |
|---|---|---|---|
| ML_RHEAs SQS, PBEsol | 26 (12) | **+20.9 ± 8.6** | leave-one-out +16.8 to +21.8; rms falls from 0.44 to 0.35 kJ/mol |
| same, with L2 on Ti–Mo | 26 (12) | +39.7 ± 8.3 | the Ti–Mo binary shape moves T |
| Marker 2018 SQS, PBE | 13 (3) | +61.3 ± 3.3 | the Mo–Ta binary has a single SQS |
| joint (each set keeps its own binaries) | 39 (15) | +37.2 ± 7.1 | |
| joint, with L2 on Ti–Mo | 39 (15) | +50.4 ± 5.7 | |

- Every estimate is **positive**. Marker's CALPHAD value has the opposite sign.
- At the equiatomic composition the excess is small: T/27 gives +0.8 to +2.3 kJ/mol.
- In ML_RHEAs the excess of each individual cell is under 1 kJ/mol (`dft/implied_ternary.csv`). That is about the scatter between SQS cells.
- A composition-dependent ternary (Muggianu, three parameters) is not resolved by the data: each parameter's error is larger than the parameter.

**Cross-check on the CALPHAD binaries** (`dft_vs_rhea9.py` → `dft/dft_vs_rhea9.txt`). Here the
RHEA9 bcc enthalpy of mixing (300 K, no ternary) is subtracted from each DFT point. The
remainder is fitted with a Ti reference term and T:

| DFT set | T needed by the RHEA9 binaries as they are | with regular binary corrections too |
|---|---|---|
| ML_RHEAs | +26 ± 16 kJ/mol | +16 ± 23 (dW: Ti–Mo −1.9, Ti–Ta +4.1, Mo–Ta +0.8 kJ/mol) |
| Marker | −4 ± 39 (three ternary points do not resolve T) | not determined (5 parameters, 13 points) |

Both are consistent with +20 kJ/mol, so the CALPHAD binaries do not bias the estimate.

`build/ternary/candidates_report.md` gives a different-looking number: the mean |error| at
Marker's three points rises from 0.27 to 0.81 kJ/mol with +20. That comparison holds bcc Ti
at the SGTE lattice stability, relative to hcp Ti. Once the Ti reference is fitted, as in
`../dft_sqs/`, those three points carry almost no information on T (±39 kJ/mol).

### 2. Phase equilibria at 873 K (`scan_T0.py`, `gap_threshold.py`, `gap_tmax.py` → `scan/`)

**Data.** Nikitin & Mikheyev (Russ. Metall. 1971, 144) studied the Ti corner at 873 K:
- 7 two-phase bcc+hcp samples;
- 3 points on the hcp solvus.

Marker et al. reported that the experiments show no bcc miscibility gap and no tie-triangle.
The points were read off Marker et al.'s Fig. 9b (`nikitin1971_873K.csv`). That figure is vector
art, so the marker centres could be located on a 600 dpi render, to about ±0.001 in mole
fraction.

**Scan of L0 on RHEA9.** Gaps are counted at grid points (step 0.025):

| L0 (kJ/mol) | samples in bcc+hcp | bcc gap points at 873 / 1073 / 1273 K | hcp solvus rms (mole fraction) |
|---|---|---|---|
| −154.7 (Marker) | 7/7 | 0 / **37** / **2** | 0.019 |
| −60 | 7/7 | 0 / 0 / 0 | 0.017 |
| 0 (binaries only) | 7/7 | 0 / 0 / 0 | 0.016 |
| **+20** | **7/7** | **0 / 0 / 0** | 0.015 |
| +24 | – | 0 at 873 K | – |
| +26 | – | **10** at 873 K | – |
| +40 | 6/7 | **148** / 0 / 0 | 0.015 |
| +60 | 6/7 | 375 / 219 / 0 | 0.015 |

- **The data set an upper bound.** Above about +25 kJ/mol the gap opens at 873 K, between a Ti-rich bcc (Mo 0.12, Ta 0.15) and a Ta-rich bcc (Mo 0.22, Ta 0.56). It is driven by the repulsive Ta–Ti bcc binary: its L0 of +12 kJ/mol puts the binary's critical point near 720 K.
- **Above about +40 kJ/mol a Nikitin sample leaves bcc+hcp.** At that point the gap contradicts the data directly.
- **The adopted +20 kJ/mol keeps 873 K free of a gap.** Its first stable gap appears at 673 K; with the binaries alone there is none down to 648 K. No data exist there.
- **Marker's −154.7 kJ/mol fails on these binaries.** It opens a gap at 1073–1273 K, which panel (d) shows.
- **Nikitin's hcp solvus is not reproduced, with or without the ternary.** The data put it at 1.5–3 at.% solute; the model gives 0.4–0.7 at.%, and the bcc ternary moves it by less than 0.001. This is a property of the hcp phase: the Ti–Mo hcp binary, or an hcp ternary. A bcc parameter must not be used to fix it. Marker et al. also left these points unfitted, because solid-state boundaries at 873 K are uncertain. Follow-up in `../hcp_check/`: both hcp binaries match the binary α-Ti data, the three solvus points disagree with each other, and an hcp ternary cannot move the corner. No hcp parameter is changed.

### 3. Decision

Two kinds of evidence bound the value:
- **DFT:** +21 to +61 kJ/mol, depending on the set and the binary form.
- **Phase equilibria:** at most about +25 kJ/mol.

The value **+20 kJ/mol** satisfies both:
- it is within 1σ of the ML_RHEAs estimate (the larger DFT set, and the functional used for every other DFT check in this repository);
- it sits inside the phase-equilibrium window, with a margin of about 5 kJ/mol to the gap.

The parameter is pure enthalpy (no temperature term). An entropy term large enough to fit the
higher DFT estimates while suppressing the gap would be the same kind of compensation that
`../hfzr_check/` rejected.

## Effect on RHEA9

- **Multicomponent alloys.** Contributions are small: x_Ti x_Mo x_Ta is 1/216 in a six-element equiatomic alloy, which gives +0.09 kJ/mol.
- **As-cast set.** The 17 of 62 alloys that contain Ti, Mo and Ta were rerun (`../../validation/tmt_fit/`). Their BCC solvus moves by −55 to +36 K (the bisection tolerance is 5 K), and no prediction changes class. Accuracy, recalls and AUC in `validation/ascast_validation.md` are unchanged. The previous results are kept in `validation/tmt_fit/mpea_ascast_9el_calphad_noTMT.csv`.
- **Equiatomic HfMoNbTaTiZr family** (`validation/tmt_fit/equiatomic_after_tmt.csv`, compared with `validation/mota_refit/equiatomic_after_refit.csv`). BCC solvus: HfMoNbTaTiZr 1481 → 1475 K, HfMoTaTiZr 1523 → 1542 K, HfMoNbTaTi 1155 → 1145 K. The three alloys without all of Ti, Mo and Ta are unchanged.
- **Binaries.** None is touched: the parameter acts only where all three elements are present.

## Files

- `tmt_common.py`: the RHEA9 TDB with a chosen bcc Ti–Mo–Ta L0, and equilibrium helpers.
- `nikitin1971_873K.csv`: the digitized Nikitin points.
- `dft_ternary.py` → `dft/dft_ternary.txt`, `dft/dft_ternary.json`, `dft/implied_ternary.csv`.
  These hold derived values only; no DFT energies are copied. Run it with:

      python dft_ternary.py ML_RHEAs/data/C44_extended_2NN_network_descriptors.csv \
          ML_RHEAs/data/pure_elements.csv ../dft_sqs/kmesh_test/pure_elements_NbTa.csv \
          ../ternary/marker2018_dft_bcc.csv dft

- `dft_vs_rhea9.py` → `dft/dft_vs_rhea9.txt` (same arguments as `dft_ternary.py`, last one the output file).
- `scan_T0.py` → `scan/scan_T0.csv`, `scan/scan_hcp_solvus.csv`, `scan/scan_bcc_gap.csv`.
- `gap_threshold.py` → `scan/gap_threshold_873K.csv`; `gap_tmax.py` → `scan/gap_tmax.csv`.
- `plot_tmt.py` → `fig_tmt_fit.png` and `sections/*.csv` (the grids behind the sections).

## Limitations

- Nikitin's data cover only the Ti corner (≤ 5 at.% solute) at one temperature, and were read
  from a figure. No ternary data were found at higher temperatures or in the centre of the
  system. The upper bound therefore rests on the reported absence of a gap at 873 K.
- The DFT value depends on the binary form used in the DFT fit (L2 on Ti–Mo moves it by about
  +19 kJ/mol). The adopted value is the lower end of the DFT range; the phase data exclude the upper end.
