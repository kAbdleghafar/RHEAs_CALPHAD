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
- **It is firm.** With either assessment as target, the DFT enthalpy varied by 20 %, or the solidus and liquidus shifted by up to 100 K, the bcc excess Gibbs energy at 1473 K stays between −0.9 and −2.6 kJ/mol, and the
  mixing entropy left between 2.2 and 3.2 J/mol/K. The present +4.5 is far outside.
- Without an excess entropy the melting range cannot be reproduced (74 K rms, `compare_vw.txt`).

## Effect on RHEA9 (test copies only)

- **18 alloys** of the as-cast and ML screens contain V and W (`alloys_vw.csv`). The solidus moves by −13 to +56 K, the solvus by −417 to +50 K.
- **No scored class changes.** Four sintered Cr–Ta–V–W(–Ti) alloys get a single-bcc window of 190–250 K, but they are not in the as-cast or ML sets.
- **Annealed benchmark** (4 entries): the predictions stay the same. The three Cr–Ta–V–W alloys are still bcc + bcc at 1773 K instead of bcc + Laves. C15 is 3.2–4.0 kJ/mol short of stable (3.3–4.6 now, `crtavw.txt`), so V–W is not the cause of these misses.
- **As for Mo–V, the benchmarks cannot decide.** The reason to change would be the binary evidence.

## Limits

- **No measured solidus or liquidus point was seen.** The target is two calculations. Okamoto, J. Phase Equilib. Diffus. 31 (2010) 324, notes that three versions in an older compilation differ by up to 200 K in the solidus at 50 % W.
  Rudy (1969), AFML-TR-65-2 Part V (DTIC AD0689843), lists V–W and probably has the data; DTIC does not allow automated access.
- The bcc excess entropy is not measured. Neutron data on V with 6 % solute (Delaire & Fultz, Phys. Rev. Lett. 97 (2006) 245701) do not include Mo or W, and the two trends in that paper disagree for them: electronegativity suggests a large
  negative vibrational entropy, the number of d electrons almost none.

## Files

- `compare_vw.py`, `.txt`: the two assessments, and fits with a fixed entropy term.
- `fit_vw.py`, `.txt`: the trial description and how firm it is.
- `crtavw.py`, `.txt`: V + W alloys of the annealed benchmark in the three versions.
- `alloys_vw.csv`: solidus, solvus and first second phase of the 18 alloys in the three versions (trial computed with the fcc and hcp terms of 05Bra).
