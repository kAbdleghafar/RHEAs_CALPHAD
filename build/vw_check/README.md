# V–W: is the assessment in RHEA9 right?

**Result:** probably not. RHEA9 uses VW-05Bra-LB (Bratberg, Z. Metallkd. 96 (2005) 335), a regular solution with a positive bcc mixing enthalpy. All first-principles work says it is negative.
A trial description (DFT enthalpy, entropy and liquid fitted to the melting range) is better supported. **RHEA9 has not been changed.**

## Evidence

| | VW-05Bra (RHEA9) | VW-05Hua | trial | reference |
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
- **V–W is the second largest outlier** of the 36 binaries against DFT (`../mov_check/survey_dft.txt`).

## Trial description (`fit_vw.py`)

L0(bcc) = −24900 + 11.94 T; L0(liquid) = −4930, L1(liquid) = −7920 J/mol. fcc and hcp would take the bcc value, as in 05Bra.

- **Target:** the mean melting range calculated from the two assessments, which agree within 48 K (solidus) and 18 K (liquidus). Fit: 8 and 5 K rms.
- **It is stable against small changes of this target:** with either assessment, the DFT enthalpy varied by 20 %, or the solidus and liquidus shifted by up to 100 K, the bcc excess Gibbs energy at 1473 K stays between −0.9 and −2.6 kJ/mol.
  The measured data allow a wider range (next section).
- Without an excess entropy the melting range cannot be reproduced (74 K rms, `compare_vw.txt`).

## Test against measured data: Rudy 1969 (`rudy_vw.py`)

Rudy, AFML-TR-65-2 Part V (DTIC AD0689843), Fig. III.A.26.2, gives two temperatures for each of 7 alloys: first melting (the solidus) and collapse of the specimen. Collapse happens between solidus and liquidus, so it is only a lower limit of the liquidus.
Rudy draws the liquidus up to about 250 K higher, along the points of Baron et al. (1960). The report gives no text on V–W.

| | solidus, rms against the points (K) | collapse minus calculated liquidus |
|---|---|---|
| VW-05Bra (RHEA9) | 57 | collapse up to 257 K below, but 141 K above at 10 % W |
| VW-05Hua | 39 | similar |
| trial | 45 | similar |
| **trial bcc, liquid refitted to this solidus** (−8200, +6470 J/mol) | **15** | collapse up to 103 K below, 57 K above at 10 % W |

Refit with the DFT enthalpy, for three readings of the liquidus:

| reading of the liquidus | entropy term B | mixing entropy left (J/mol/K) | bcc excess Gibbs energy at 1473 K, x = 0.5 (kJ/mol) |
|---|---|---|---|
| collapse = liquidus (range too narrow) | 6.6 | 4.1 | −3.8 |
| Rudy's drawn curves | 15.7 | 1.8 | −0.4 |
| collapse only as a lower limit | 18.8 | 1.1 | +0.7 |
| **trial** | **11.9** | **2.8** | **−1.8** |

- **The melting data do not fix the entropy term.** The liquidus is not known well enough. The trial lies in the middle; its error is about ±2.5 kJ/mol at 1473 K. The present +4.5 kJ/mol is outside the range in all cases.
- **The sign of the enthalpy rests on DFT,** not on the melting data.
- Baron et al. and Kieffer et al. (1959) show a melting minimum near 1635 °C at about 4 % W, 290 K below pure V. Rudy does not find it. Impure alloys are the likely reason, so Baron's liquidus is weak support for Rudy's dashed curve.

## Effect on RHEA9 (test copies only)

- **18 alloys** of the as-cast and ML screens contain V and W (`alloys_vw.csv`). The solidus moves by −13 to +56 K, the solvus by −417 to +50 K.
- **No scored class changes.** Four sintered Cr–Ta–V–W(–Ti) alloys get a single-bcc window of 190–250 K, but they are not in the as-cast or ML sets.
- **Annealed benchmark** (4 entries): the predictions stay the same. The three Cr–Ta–V–W alloys are still bcc + bcc at 1773 K instead of bcc + Laves. C15 is 3.2–4.0 kJ/mol short of stable (3.3–4.6 now, `crtavw.txt`), so V–W is not the cause of these misses.
- **As for Mo–V, the benchmarks cannot decide.** The reason to change would be the binary evidence.

## Limits

- **The liquidus is uncertain by up to 250 K** (above). Okamoto, J. Phase Equilib. Diffus. 31 (2010) 324, also notes that three versions in an older compilation differ by up to 200 K in the solidus at 50 % W.
- Rudy's points were read from a scanned figure (about 5 K). Rudy's vanadium melts 16 K higher than the SGTE value; correcting for it does not change the result.
- The bcc excess entropy is not measured. Neutron data on V with 6 % solute (Delaire & Fultz, Phys. Rev. Lett. 97 (2006) 245701) do not include Mo or W, and the two trends in that paper disagree for them: electronegativity suggests a large
  negative vibrational entropy, the number of d electrons almost none.

## Files

- `compare_vw.py`, `.txt`: the two assessments, and fits with a fixed entropy term.
- `fit_vw.py`, `.txt`: the trial description and how firm it is.
- `rudy_vw.py`, `.txt`: comparison with, and fits to, the data of Rudy 1969.
- `crtavw.py`, `.txt`: V + W alloys of the annealed benchmark in the three versions.
- `alloys_vw.csv`: solidus, solvus and first second phase of the 18 alloys in the three versions (trial computed with the first liquid terms and the fcc and hcp terms of 05Bra).
