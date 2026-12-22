# Ti–W: the five open assessments against measurement and DFT

**Result:** RHEA9 uses **TiW-25Spi** (Spitaler and Romaner, Calphad 91 (2025) 102872). It replaces TiW-96Jon-LB (Jonsson, Z. Metallkd. 87 (1996) 784).

- Ti–W has a **measured bcc gap**, unlike V–W. Both assessments reproduce it, the solidus and the drawn liquidus about equally well.
- 25Spi also agrees with the DFT enthalpy and with the measured eutectoid temperature. 96Jon has a bcc enthalpy 5 kJ/mol more positive than DFT at x = 0.5, and 7 kJ/mol at 75 % W.
- **Correction:** the first version of this file said that the DFT enthalpy does not fit the experiments. That holds only for bcc entropy terms constant in temperature. 25Spi adds T² terms and fits both.
- **Main weakness of 25Spi:** its mixing entropy is very low, and negative at 75 % W (below).

## Measured data

Rudy, AFML-TR-65-2 Part V (1969, DTIC AD0689843), Figs. III.A.8.1 and 8.2, read from the scan (about 10 K; the dashed liquidus about 30 K). The report has no text on Ti–W.

- **bcc gap:** two bcc phases at 25 and 35 % W (about 1205 °C) and at 25, 35 and 45 % W (about 1125 °C); one phase at 15, 55 and 65 % W (1125 °C), at 25 and 35 % W (about 1290 °C) and at all compositions at 1400 °C. Top drawn at about 1250 °C, 33 % W.
- **Solidus:** 15 points at 2–90 % W. **Liquidus:** collapse of the specimens is only a lower limit; Rudy draws the liquidus up to about 230 K higher.
- **Treatment** (from Spitaler and Romaner, who cite Rudy and Windisch 1968): two hours just below the solidus, then equilibrated at the test temperature and quenched; X-ray diffraction and metallography.
- **Eutectoid** bcc → hcp + (W): 973–998 K, 8–10 % W (Maykuth et al. 1953, quoted by Spitaler and Romaner).

## The assessments (`compare_tiw.py`, `eutectoid.py`)

| | 96Jon (before) | 93Jon | 93Jin | 98Sau | **25Spi (now)** | reference |
|---|---|---|---|---|---|---|
| bcc mixing enthalpy at 1500 K, x = 0.25 / 0.5 / 0.75 (kJ/mol) | +1.7 / +1.1 / −0.1 | +0.4 / −2.7 / −5.3 | +2.1 / +0.5 / −1.9 | +1.7 / +1.0 / −0.3 | −0.7 / −3.6 / −7.1 | DFT, corrected: −2.0 / −4.1 / −7.1 |
| rms against corrected DFT (kJ/mol) | 4.9 | 1.8 | 4.2 | 4.8 | **0.8** | |
| bcc gap closes at (°C) | 1218 | 1250 | 1259 | 1212 | 1245 | about 1250 |
| points around the gap right | 8/10 | 8/10 | 8/10 | 7/10 | 9/10 | |
| solidus rms (K) | 23 | 30 | 35 | 20 | 29 | |
| liquidus, rms against the dashed curve (K) | 79 | 127 | 144 | 116 | 98 | |
| eutectoid (K) | 1015–1020 | 990–995 | 1010–1015 | 1015–1020 | 985–990 | 973–998 |
| bcc excess Gibbs energy, 1473 K, x = 0.5 / 0.75 (kJ/mol) | 5.8 / 3.9 | 2.7 / 0.3 | 4.3 / 2.3 | 5.8 / 4.0 | 4.0 / 1.7 | |
| mixing entropy at 1500 K, x = 0.25 / 0.5 / 0.75 (J/mol/K, ideal 4.7 / 5.8 / 4.7) | 2.6 / 2.6 / 1.9 | 3.0 / 2.1 / 0.9 | 3.5 / 3.1 / 1.9 | 2.7 / 2.5 / 1.8 | 1.6 / 0.6 / −1.3 | |

- Of the four older sets, 93Jon is closest to DFT, but its liquidus is 100–138 K below the dashed curve. Its author replaced it in 1996 for this reason: the new version "gives a higher liquidus which is supported by experimental information in the Ti-W-C system" (abstract; paper not read).

## TiW-25Spi

- Fitted with ESPEI to Rudy's gap and solidus, the eutectoid, and DFT (EMTO–CPA, Bodlos et al., Phys. Rev. Mater. 5 (2021) 043601). bcc L0 = −14352 + 20.507 T; L1 = +47880 − 34.027 T + 0.0061159 T²; L2 = −39433 + 33.438 T − 0.0064954 T²; hcp L0 = +38433; liquid L0 = +27988 J/mol.
- **It works with the SGTE unaries.** The paper uses third-generation unaries. With ours, the gap top (1518 K) and the eutectoid (985–990 K, 8.8 % W) come out as in the paper (1518 K; 989 K, 8.78 %).
- The authors also found that terms linear in T are not enough: the gap then closes too high. This agrees with `scan_tiw.py`.
- **Low entropy.** At 75 % W the mixing entropy is −3.4 J/mol/K at 300 K, −1.3 at 1500 K and −0.4 at 2000 K. The excess of −6 to −8 J/mol/K would need atomic vibrations about 30 % stiffer than the average of the pure metals. Bcc Ti is unusually soft, so some
  stiffening is expected, but this much is doubtful. The paper does not discuss it. At x = 0.5, 0.6 J/mol/K is left, as in the Mo–V refit.
- **The Ti-rich DFT values are uncertain.** The paper chose EMTO–CPA (atoms not relaxed, enthalpy near 0 up to 25 % W) because the cluster expansion and the SQS cells (relaxed, −4 to −5 kJ/mol) could not be fitted together with the experiments. The methods agree on
  the W-rich side: a minimum of −8 to −9 kJ/mol near 80 % W.

## DFT (`dft_tiw.py`)

Ångqvist et al., Phys. Rev. Materials 3 (2019) 073605 (arXiv:1904.04814): cluster expansion on more than 1100 bcc structures, with Monte Carlo.

- **The reference matters.** The DFT values are relative to ideal bcc Ti, which is unstable at 0 K. Molecular dynamics in that paper puts real bcc Ti 56 meV/atom (5.4 kJ/mol) lower. Relative to real bcc Ti, the enthalpy is 2.7 kJ/mol less negative at x = 0.5.
- **Independent support:** the bcc-Ti reference fitted from the ML_RHEAs SQS cells is 5.3 kJ/mol below ideal bcc Ti (`../dft_sqs/`, `stable_refs` against `all_refs`).
- **DFT predicts a gap too**, although its enthalpy is negative: up to 1360 K at 39 % W (paper; Rudy about 1523 K, 33 %). It comes from the asymmetric shape. So the gap and a negative enthalpy do not exclude each other.
- How the correction fades with composition (gone at 50 % W) is an assumption of the authors, and it affects the predicted gap.

## DFT enthalpy with entropy terms constant in T (`scan_tiw.py`)

The bcc enthalpy is moved from 96Jon towards DFT; two bcc entropy terms and two liquid terms are fitted to the gap, the solidus and the liquidus.

| bcc enthalpy | ΔH at x = 0.5 | solidus rms (K) | liquidus rms (K) | gap closes at (°C) | misfit |
|---|---|---|---|---|---|
| 96Jon | +1.1 | 27 | 79 | 1277 | **11** |
| 20 % towards DFT | +0.1 | 43 | 79 | 1647 | 33 |
| 50 % towards DFT | −1.5 | 65 | 205 | 1717 | 106 |
| full corrected DFT | −4.0 | 111 | 321 | 1717 | 302 |
| halfway to 93Jon | −0.8 | 29 | 40 | 1367 | 12 |
| 93Jon | −2.7 | 32 | 36 | 1437 | 17 |

- **The full DFT enthalpy fails** on all three with this simple form (25Spi, with T² terms, does not). With three entropy terms the fit improves (solidus 51 K), but the mixing entropy becomes negative at 75 % W (−0.7 J/mol/K), as in 25Spi.
- **An enthalpy down to about −2.7 kJ/mol is not excluded.** With the shape of 93Jon the melting data fit about as well, but the gap closes 190 K too high and only 0.7 J/mol/K of mixing entropy is left at 75 % W. This is no improvement over 96Jon.

## Effect on RHEA9 (`alloys_tiw.csv`)

Only Ti–W replaced (93Jon: test copy; 25Spi: now in RHEA9). All 36 binaries are reproduced:

| | 93Jon | **25Spi** |
|---|---|---|
| 26 as-cast and ML alloys: solidus | −16 to +12 K | −6 to +22 K |
| liquidus | −72 to −9 K | −3 to +12 K |
| bcc solvus | −256 to +3 K | −186 to +9 K |
| single-bcc window gained or lost | none | none |
| 6 annealed entries: class changes | CrNbTiW | CrNbTiW |
| annealed class accuracy (0.89 before) | 0.88 | 0.88 |

- **CrNbTiW at 1673 K** (observed bcc + second phase) becomes single bcc: its solvus moves from 1678 to 1651 K with 25Spi. It was right with 96Jon by only 5 K, so it does not support 96Jon strongly. The choice rests on the binary evidence.
- **As-cast and ML:** accuracy 0.85 and AUC 0.72 as before. The rule with T0 keeps MCC 0.61; the best trained model has 0.44 (0.47 before).

## Limits

- **The gap rests on one laboratory** and five two-phase points.
- No bcc data exist below about 1120 °C, except the eutectoid. Below that, the W-rich side rests on DFT (25Spi) or on extrapolation (the others).
- The liquidus is uncertain by 100 K or more; Rudy's collapse points are lower limits only.

## Files

- `TiW-25Spi.tdb`: the parameters of Spitaler and Romaner (Table 3, CC BY 4.0) on the SGTE unaries. The fcc value is ours (same as hcp).
- `compare_tiw.py`, `eutectoid.py`, `.txt`: the five assessments against Rudy's data.
- `dft_tiw.py`, `.txt`: DFT enthalpy with the corrected reference, and fits with it.
- `scan_tiw.py`, `.txt`: how much of the DFT enthalpy the phase diagram can take with entropy terms constant in T.
- `alloys_tiw.csv`: melting range, solvus and first second phase of the 26 alloys with 96Jon, 93Jon and 25Spi.
