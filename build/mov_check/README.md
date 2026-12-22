# Mo–V: which assessment?

**Result:** RHEA9 now uses **MoV-21Yan** (Yang et al., J. Alloys Compd. 857 (2021) 157509) instead of MoV-02Bra-LB (Bratberg & Frisk, Calphad 26 (2002) 459).
The choice rests on Mo–V binary evidence only. The check started because RHEA9 split CrMoNbV into two bcc phases at 1673 K, where it is measured as single bcc.

## Evidence

| | MoV-02Bra (old) | MoV-99Zhe | **MoV-21Yan (new)** | reference |
|---|---|---|---|---|
| bcc mixing enthalpy at x = 0.5 (kJ/mol) | **+4.8** | −1.0 | −3.7 | DFT, random bcc: −9.1 and −9.7 (RAPTOR sets), −9.8 (arXiv:2203.16002) |
| bcc gap closes at | 1157 K | no gap | **1124 K** | **measured: 1124 K (851 °C)** |
| gap at 1023 K (at.% V) | 22–78 | none | 40–60 | two bcc phases found after 30–70 days |
| gap at 873 K (at.% V) | 12–88 | none | 36–64 | two bcc phases found after 30–70 days |
| solidus / liquidus at x = 0.5 (K) | 2500 / 2616 | 2526 / 2582 | 2500 / 2636 | not reachable (Rudy 1969) |

- **Why 21Yan:** it is the only one fitted to a measured gap. The gap of 02Bra was calculated without experimental evidence (Hu et al., J. Min. Metall. B 53 (2017) 95), and its mixing enthalpy has the wrong sign against DFT.
- **Why not 99Zhe:** it has no gap at all.
- **Melting:** the three solidus curves agree within about 30 K, so melting does not decide.
- **Mo–V was one of the largest outliers** of the 36 binaries against DFT (`survey_dft.py`): 14.5 kJ/mol before, 6.0 now.

## Limits

- **The full texts of the three assessments could not be opened.** The parameters come from the SGTE files (checked against the papers by their author). The gap temperature comes from the abstract of Yang et al., and the anneal times
  from a later paper that cites it. The measured phase compositions are not known here, so the gap *width* is not checked independently.
- **DFT and experiment pull in opposite directions:** a mixing enthalpy of −9 kJ/mol favours mixing or ordering (B2 is −11.7 kJ/mol in OQMD), not demixing. 21Yan is a compromise: its enthalpy is less negative than DFT, and a
  negative excess entropy with a large L2 term makes the gap.
- One experimental group reported the gap. If it were refuted, a refit to DFT would be the better choice.

## Effect on RHEA9

| check | before | now |
|---|---|---|
| 36 binaries reproduced | 36/36 | 36/36 |
| annealed benchmark, class accuracy (92 entries) | 0.88 | **0.89** |
| CrMoNbV bcc solvus (measured: single bcc at 1673 K) | 1685 K | **1602 K** |
| as-cast accuracy / AUC (62 alloys) | 0.85 / 0.72 | 0.85 / 0.73 |

- **62 alloys of the as-cast and ML sets contain Mo and V.** None changes its predicted class. The bcc solvus moves by −355 to +100 K (median −66 K in the as-cast set), the solidus by −28 to +44 K.
- **One annealed entry changes: CrMoNbV at 1673 K is now right.** It prompted this check, so it is not an independent confirmation.
- **CrMoNbV at 1373 and 1473 K is still wrong** (bcc + bcc instead of bcc + C15). C15 is 5 kJ/mol short of stable (`crmonbv.py`), so Mo–V was not the cause.

## Other outliers against DFT

| pair | RHEA9 | DFT | comment |
|---|---|---|---|
| **V–W** | +4.5 | −6.2 | same pattern as Mo–V: VW-05Bra also has a calculated bcc gap (below about 1070 K). The other open assessment, VW-05Hua, gives −9.7 and no gap. **Next check.** |
| Cr–Zr | +4.1 | +26 | little mutual solubility, so the value is weakly constrained by experiment; bcc Zr is unstable at 0 K, so the DFT reference is uncertain too |
| V–Zr | +4.5 | +15 | fitted to the measured eutectoid and Laves equilibria (`../vzr_ternary/`); same caveat for bcc Zr |
| Ti–W | +1.1 | −7.7 | same caveat for bcc Ti |

## Files

- `compare_assessments.py`, `MoV-*.txt`: gap, mixing enthalpy and melting for each assessment, inside RHEA9.
- `survey_dft.py`, `survey_dft.txt`: all 36 binaries against two DFT sets (with the new Mo–V).
- `crmonbv.py`, `crmonbv.txt`: phases and C15 shortfall of CrMoNbV before and after.
- `build_variant.py`: RHEA9 with another assessment of one pair.
