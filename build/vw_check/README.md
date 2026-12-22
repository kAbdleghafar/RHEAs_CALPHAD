# V–W: assessments compared, and the refit used in RHEA9

**Result:** RHEA9 uses **VW-26fit** (this folder): bcc enthalpy from DFT, one bcc entropy term, liquid fitted to the solidus measured by Rudy (1969). It has no bcc miscibility gap.

- First version: VW-05Bra-LB (Bratberg, Z. Metallkd. 96 (2005) 335), a regular solution with a positive bcc mixing enthalpy. All first-principles work says it is negative.
- L0(bcc) = −24900 + 11.94 T; L0(liquid) = −8200, L1(liquid) = +6470 J/mol. fcc and hcp take the bcc value, as in 05Bra.
- The choice rests on V–W binary evidence only; no benchmark score changes.
- **Main weakness:** the bcc excess Gibbs energy is uncertain by about ±2.5 kJ/mol at x = 0.5 and 1473 K, because the liquidus is poorly known.

## Evidence

| | VW-05Bra (first) | VW-05Hua | VW-26fit (now) | reference |
|---|---|---|---|---|
| bcc mixing enthalpy, x = 0.5 (kJ/mol) | **+4.5** | −9.7 | −6.2 | DFT, random bcc: −6.2 and −6.2 (two SQS sets in RAPTOR) |
| bcc excess entropy, x = 0.5 (J/mol/K) | 0 | −4.8 | −3.0 | not measured |
| mixing entropy left (ideal 5.8) | 5.8 | 1.0 | **2.8** | must be positive; 0.5 in the Mo–V refit |
| bcc gap closes at | 1070 K | no gap | no gap | none reported |
| bcc excess Gibbs energy at 1473 K, x = 0.5 (kJ/mol) | +4.5 | −2.7 | −1.8 | |

- **DFT agrees in sign everywhere.** Muzyk et al., Phys. Rev. B 84 (2011) 104115: negative for all compositions, ordered structures down to −9.0 kJ/mol, order–disorder below 250 K only. Turchi et al.,
  J. Phase Equilib. Diffus. (2020), LLNL-JRNL-810379: ordering tendency (B32), no separation.
- **Experiment:** Muzyk et al. report full bcc solubility up to the solidus and negative deviations from Vegard's law in the literature, taken as a sign of attraction. They call earlier positive enthalpies "at variance" with this. We have not seen the original data.
- **The gap of 05Bra is an extrapolation.** Its bcc has one constant parameter, set by the melting range. No low-temperature V–W experiment was found.
- **V–W was the second largest outlier** of the 36 binaries against DFT (`../mov_check/survey_dft.py`): 10.7 kJ/mol, now 0 because the enthalpy is taken from DFT.

## The bcc terms (`fit_vw.py`)

This first trial gave L0(bcc) = −24900 + 11.94 T, kept in VW-26fit, and L0(liquid) = −4930, L1(liquid) = −7920 J/mol, replaced below.

- **Target:** the mean melting range calculated from the two assessments, which agree within 48 K (solidus) and 18 K (liquidus). Fit: 8 and 5 K rms.
- **It is stable against small changes of this target:** with either assessment, the DFT enthalpy varied by 20 %, or the solidus and liquidus shifted by up to 100 K, the bcc excess Gibbs energy at 1473 K stays between −0.9 and −2.6 kJ/mol.
  The measured data allow a wider range (next section).
- Without an excess entropy the melting range cannot be reproduced (74 K rms, `compare_vw.txt`).

## Test against measured data: Rudy 1969 (`rudy_vw.py`)

Rudy, AFML-TR-65-2 Part V (DTIC AD0689843), Fig. III.A.26.2, gives two temperatures for each of 7 alloys: first melting (the solidus) and collapse of the specimen. Collapse happens between solidus and liquidus, so it is only a lower limit of the liquidus.
Rudy draws the liquidus up to about 250 K higher, along the points of Baron et al. (1960). The report gives no text on V–W.

| | solidus, rms against the points (K) | collapse minus calculated liquidus |
|---|---|---|
| VW-05Bra (first) | 57 | collapse up to 257 K below, but 141 K above at 10 % W |
| VW-05Hua | 39 | similar |
| first trial | 45 | similar |
| **VW-26fit: same bcc, liquid refitted to this solidus** | **15** | collapse up to 103 K below, 57 K above at 10 % W |

Refit with the DFT enthalpy, for three readings of the liquidus:

| reading of the liquidus | entropy term B | mixing entropy left (J/mol/K) | bcc excess Gibbs energy at 1473 K, x = 0.5 (kJ/mol) |
|---|---|---|---|
| collapse = liquidus (range too narrow) | 6.6 | 4.1 | −3.8 |
| Rudy's drawn curves | 15.7 | 1.8 | −0.4 |
| collapse only as a lower limit | 18.8 | 1.1 | +0.7 |
| **VW-26fit** | **11.9** | **2.8** | **−1.8** |

- **The melting data do not fix the entropy term.** The liquidus is not known well enough. VW-26fit lies in the middle; its error is about ±2.5 kJ/mol at 1473 K. The +4.5 kJ/mol of 05Bra is outside the range in all cases.
- **The sign of the enthalpy rests on DFT,** not on the melting data.
- Baron et al. and Kieffer et al. (1959) show a melting minimum near 1635 °C at about 4 % W, 290 K below pure V. Rudy does not find it. Impure alloys are the likely reason, so Baron's liquidus is weak support for Rudy's dashed curve.

## Effect on RHEA9

- **36/36 binaries reproduced.** In the built database the V–W solidus is within 16 K rms of Rudy's points, with bcc alone from 500 to 1900 K (`VW-26fit.txt`).
- **18 alloys** of the as-cast and ML screens contain V and W (`alloys_vw.csv`). The solidus moves by −12 to +56 K, the liquidus by −53 to −9 K, the bcc solvus by −417 to +50 K. All other alloys are identical.
- **No scored class changes.** As-cast accuracy 0.85, AUC 0.72; annealed class accuracy 0.89, type 18/41, as before.
- Four sintered Cr–Ta–V–W(–Ti) alloys get a single-bcc window of 190–250 K (none before). They are not in the as-cast or ML sets (sintered, bcc + Laves), so this is not scored; as a prediction it would be a miss.
- **Annealed Cr–Ta–V–W alloys:** still bcc + bcc at 1773 K instead of bcc + Laves. C15 is 3.2–4.0 kJ/mol short of stable (3.3–4.6 before, `crtavw.txt`), so V–W is not the cause. The split is now weak (60–160 J/mol gained, 320–520 before).
- **As for Mo–V, the benchmarks cannot decide.** The reason for the change is the binary evidence.

## Limits

- **The liquidus is uncertain by up to 250 K** (above). Okamoto, J. Phase Equilib. Diffus. 31 (2010) 324, also notes that three versions in an older compilation differ by up to 200 K in the solidus at 50 % W.
- Rudy's points were read from a scanned figure (about 5 K). Rudy's vanadium melts 16 K higher than the SGTE value; correcting for it does not change the result.
- The bcc excess entropy is not measured. Neutron data on V with 6 % solute (Delaire & Fultz, Phys. Rev. Lett. 97 (2006) 245701) do not include Mo or W, and the two trends in that paper disagree for them: electronegativity suggests a large
  negative vibrational entropy, the number of d electrons almost none.

## Files

- `compare_vw.py`, `.txt`: the two assessments, and fits with a fixed entropy term. "RHEA9" in these outputs is the first version (05Bra).
- `VW-26fit.tdb`, `VW-26fit.txt`, `check_built.py`: the binary used in RHEA9, and its phases and melting range in the built database.
- `fit_vw.py`, `.txt`: the bcc terms and how firm they are.
- `rudy_vw.py`, `.txt`: comparison with, and fits to, the data of Rudy 1969.
- `crtavw.py`, `.txt`: V + W alloys of the annealed benchmark in the three versions.
- `alloys_vw.csv`: solidus, solvus and first second phase of the 18 alloys in the three versions.
