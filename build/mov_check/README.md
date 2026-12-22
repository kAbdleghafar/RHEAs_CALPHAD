# Mo–V: which assessment?

**Result:** RHEA9 now uses **MoV-21Yan** (Yang et al., J. Alloys Compd. 857 (2021) 157509) instead of MoV-02Bra-LB (Bratberg & Frisk, Calphad 26 (2002) 459).
The choice rests on Mo–V binary evidence only (DFT enthalpy and melting data). The check started because RHEA9 split CrMoNbV into two bcc phases at 1673 K, where it is measured as single bcc.

**Update after reading the full text of Yang et al. (2021):** their parameters are used correctly here, and they are still the best of the three published sets. But their evidence for a bcc miscibility gap is weak (below).
A description from DFT and the melting data alone, without the gap (trial B), is at least as good. It is **not yet adopted**.

## Evidence

| | MoV-02Bra (old) | MoV-99Zhe | **MoV-21Yan (now)** | trial B (not adopted) | reference |
|---|---|---|---|---|---|
| bcc mixing enthalpy at x = 0.5 (kJ/mol) | **+4.8** | −1.0 | −3.7 | −9.4 | DFT, random bcc: −9.1 and −9.7 (RAPTOR sets), −9.8 (arXiv:2203.16002) |
| solidus / liquidus, rms against Rudy 1969 (K) | 20 / 21 | 16 / 37 | 17 / 14 | 12 / 12 | points read from Fig. 12 of Yang et al. (about 5 K) |
| bcc gap closes at | 1157 K | no gap | 1124 K | no gap | Yang et al.: 1124 K, **doubtful** |
| gap at 1023 K (at.% V) | 22–78 | none | 40–60 | none | Yang et al.: 43–44 to 56–58 |
| gap at 873 K (at.% V) | 12–88 | none | 36–64 | none | Yang et al.: 38–40 to 62–63 |

- **Against 02Bra:** its mixing enthalpy has the wrong sign against DFT. Its gap was not measured: only Rudy's melting data were fitted (Yang et al.; Hu et al., J. Min. Metall. B 53 (2017) 95).
- **Against 99Zhe:** it has the largest liquidus error (36 K too low on average).
- **For 21Yan:** it has the best enthalpy of the three and the best liquidus. This does not need the gap.
- **Mo–V was one of the largest outliers** of the 36 binaries against DFT (`survey_dft.py`): 14.5 kJ/mol before, 6.0 now.

## Why the measured gap is doubtful

Yang et al. annealed arc-melted Mo–V alloys for 70 days at 1023 and 873 K, and report two bcc phases.

1. **The alloys had no time to separate.** Their own Mo/V diffusion couple shows mixing over only 1–2 µm after 70 days at 1023 K (Fig. 6). That gives D of about 5 × 10⁻²⁰ m²/s, an upper limit because the probe itself blurs about 1 µm.
   The light and dark areas in their alloys are about 50–100 µm wide (Figs. 3 and 4). Separating over 25 µm would take centuries at 1023 K, and far longer at 873 K.
2. **The micrographs look like casting segregation:** blurred bands without phase boundaries. No homogenising anneal is described for these samples (the abstract calls them homogenised). Solidus and liquidus are about 115 K apart, so segregation of this size is expected.
3. **Alloys outside the gap show the same two compositions.** For example, 30 at.% V gives 27 and 35 at.% V. The paper explains this by decomposition during the ice-water quench, for which there is no time either.
4. **The DSC signals** are small kinks on cooling at 10 K/min, a rate at which diffusion covers only nanometres.
5. **DFT gives a clearly negative mixing enthalpy,** which favours mixing or ordering (B2: −11.7 kJ/mol in OQMD).

This is our reading of the paper, not a disproof. TEM satellites after 1 h at 873 K are not explained by it. The Mo–Nb–V tie-lines of the same paper (873 and 1023 K, 70 days) were made in the same way and are **not used** as test data.

## Trial descriptions (`melting_and_refit.py`)

- **Trial A,** DFT enthalpy without excess entropy, fails: the freezing range comes out about 65 K too narrow.
- **Trial B:** L0(bcc) = −37600 + 21.02 T, L0(liquid) = 15200, L1(liquid) = 4700 J/mol. One fitted bcc parameter instead of six. The excess entropy is large (−5.3 J/mol/K at x = 0.5) and rests only on the melting data.
- **Effect:** at 1473 K the bcc is 2.8 kJ/mol more stable at x = 0.5 than with 21Yan. In CrMoNbV the false bcc split at 1473 K becomes much weaker, and the C15 shortfall falls from 5.4 to 4.5 kJ/mol.
  MoNbTaVW becomes single bcc at 1000 K.

## Limits

- The experimental papers of Rudy (1969) and Brewer & Lamoreaux (1980, excess Gibbs energies) were not reachable; Rudy's points come from a figure.
- No measured mixing enthalpy or activity is known here. One would decide between 21Yan and trial B.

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
- `melting_and_refit.py`, `.txt`: the assessments and two trial descriptions against Rudy's melting data.
- `crmonbv.py`, `crmonbv.txt`: phases and C15 shortfall of CrMoNbV before and after.
- `build_variant.py`: RHEA9 with another assessment of one pair.
