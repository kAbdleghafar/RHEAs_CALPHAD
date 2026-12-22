# Ti–W: the four open assessments against measurement and DFT

**Result:** RHEA9 keeps **TiW-96Jon-LB** (Jonsson, Z. Metallkd. 87 (1996) 784). Nothing was changed in the database.

- Unlike V–W, Ti–W has a **measured bcc gap**, and 96Jon reproduces it, the solidus and the drawn liquidus.
- Its bcc enthalpy is about 5 kJ/mol more positive than DFT. More than half of the 8.8 kJ/mol seen in `../mov_check/survey_dft.py` remains after the DFT reference is corrected.
- Taking the full DFT enthalpy, as was done for V–W, destroys the fit to the experiments. No refit is proposed.
- **Main weakness:** the bcc excess Gibbs energy at x = 0.5 and 1473 K is uncertain, about 3 to 6 kJ/mol (96Jon: 5.8).

## Measured data

Rudy, AFML-TR-65-2 Part V (1969, DTIC AD0689843), Figs. III.A.8.1 and 8.2, read from the scan (about 10 K; the dashed liquidus about 30 K). The report has no text on Ti–W.

- **bcc gap:** two bcc phases at 25 and 35 % W (about 1205 °C) and at 25, 35 and 45 % W (about 1125 °C); one phase at 15, 55 and 65 % W (1125 °C), at 25 and 35 % W (about 1290 °C) and at all compositions at 1400 °C. Top drawn at about 1250 °C, 33 % W.
- **Solidus:** 15 points at 2–90 % W. **Liquidus:** collapse of the specimens is only a lower limit; Rudy draws the liquidus up to about 230 K higher.

## The four assessments (`compare_tiw.py`)

| | 96Jon (RHEA9) | 93Jon | 93Jin | 98Sau | reference |
|---|---|---|---|---|---|
| bcc mixing enthalpy, x = 0.25 / 0.5 / 0.75 (kJ/mol) | +1.7 / +1.1 / −0.1 | +0.4 / −2.7 / −5.3 | +2.1 / +0.5 / −1.9 | +1.7 / +1.0 / −0.3 | DFT, corrected: −2.0 / −4.1 / −7.1 |
| rms against corrected DFT (kJ/mol) | 4.9 | **1.8** | 4.2 | 4.8 | |
| bcc gap closes at (°C) | 1218 | 1250 | 1259 | 1212 | about 1250 |
| points around the gap right | 8/10 | 8/10 | 8/10 | 7/10 | |
| solidus rms (K) | 23 | 30 | 35 | 20 | |
| liquidus, rms against the dashed curve (K) | **79** | 127 | 144 | 116 | |
| mixing entropy left, x = 0.5 (J/mol/K, ideal 5.8) | 2.6 | 2.1 | 3.1 | 2.5 | |

- 93Jon is closest to DFT, but its liquidus is 100–138 K below the dashed curve. Its author replaced it in 1996 for this reason: the new version "gives a higher liquidus which is supported by experimental information in the Ti-W-C system" (abstract; paper not read).
- Ti-rich side (`eutectoid.py`): bcc → hcp + (W) at 1010–1020 K in three assessments and 990–995 K in 93Jon. Ångqvist et al. quote 1013 K for experiment.

## DFT (`dft_tiw.py`)

Ångqvist et al., Phys. Rev. Materials 3 (2019) 073605 (arXiv:1904.04814): cluster expansion on more than 1100 bcc structures, with Monte Carlo.

- **The reference matters.** The DFT values are relative to ideal bcc Ti, which is unstable at 0 K. Molecular dynamics in that paper puts real bcc Ti 56 meV/atom (5.4 kJ/mol) lower. Relative to real bcc Ti, the enthalpy is 2.7 kJ/mol less negative at x = 0.5.
- **Independent support:** the bcc-Ti reference fitted from the ML_RHEAs SQS cells is 5.3 kJ/mol below ideal bcc Ti (`../dft_sqs/`, `stable_refs` against `all_refs`).
- **DFT predicts a gap too**, although its enthalpy is negative: up to 1360 K at 39 % W (paper; Rudy about 1523 K, 33 %). It comes from the asymmetric shape. So the gap and a negative enthalpy do not exclude each other.
- How the correction fades with composition (gone at 50 % W) is an assumption of the authors, and it affects the predicted gap.

## Can a refit satisfy both? (`scan_tiw.py`)

The bcc enthalpy is moved from 96Jon towards DFT; two bcc entropy terms and two liquid terms are fitted to the gap, the solidus and the liquidus.

| bcc enthalpy | ΔH at x = 0.5 | solidus rms (K) | liquidus rms (K) | gap closes at (°C) | misfit |
|---|---|---|---|---|---|
| 96Jon | +1.1 | 27 | 79 | 1277 | **11** |
| 20 % towards DFT | +0.1 | 43 | 79 | 1647 | 33 |
| 50 % towards DFT | −1.5 | 65 | 205 | 1717 | 106 |
| full corrected DFT | −4.0 | 111 | 321 | 1717 | 302 |
| halfway to 93Jon | −0.8 | 29 | 40 | 1367 | 12 |
| 93Jon | −2.7 | 32 | 36 | 1437 | 17 |

- **The full DFT enthalpy fails** on all three. With three entropy terms the fit improves (solidus 51 K), but the mixing entropy becomes negative at 75 % W (−0.7 J/mol/K), which is not physical.
- **An enthalpy down to about −2.7 kJ/mol is not excluded.** With the shape of 93Jon the melting data fit about as well, but the gap closes 190 K too high and only 0.7 J/mol/K of mixing entropy is left at 75 % W. This is no improvement over 96Jon.

## What a change would do (`alloys_tiw.csv`)

RHEA9 with 93Jon, test copy only:

- **26 as-cast and ML alloys with Ti and W:** solidus −16 to +12 K, liquidus −72 to −9 K, bcc solvus −256 to +3 K. No alloy gains or loses its single-bcc window.
- **6 annealed entries:** one class changes. CrNbTiW at 1673 K (observed bcc + second phase) becomes single bcc, because its solvus moves from 1678 to 1657 K. Class accuracy 0.89 → 0.88.
- CrNbTiW is right in RHEA9 by only 5 K, so it should not count as strong support for 96Jon. The choice rests on the binary evidence.

## Limits

- **The gap rests on one laboratory** and five two-phase points. How the samples were annealed is not stated in the pages read. Melting ranges of several hundred K cause strong segregation, so leftover segregation cannot be excluded. The single-phase
  results at 1290 and 1400 °C and the DFT gap argue against it.
- No bcc data below about 1120 °C. The gap at lower temperature is an extrapolation in every assessment, and DFT gives a larger solubility of Ti in W there. W-rich Ti alloys below about 1300 K are the most uncertain.
- A new assessment exists: Spitaler and Romaner, Calphad (2025), doi 10.1016/j.calphad.2025.102872, combining measurements above 1373 K with DFT. It could not be read here. Its abstract reports a higher low-temperature solubility of Ti in W, and it is the
  natural replacement if its parameters become available.

## Files

- `compare_tiw.py`, `eutectoid.py`, `.txt`: the four assessments against Rudy's data.
- `dft_tiw.py`, `.txt`: DFT enthalpy with the corrected reference, and fits with it.
- `scan_tiw.py`, `.txt`: how much of the DFT enthalpy the phase diagram can take.
- `alloys_tiw.csv`: melting range, solvus and first second phase of the 26 alloys, 96Jon against 93Jon.
