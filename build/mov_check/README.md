# Mo–V: assessments compared, and the refit used in RHEA9

**Result:** RHEA9 uses **MoV-26fit** (this folder): bcc enthalpy from DFT, bcc entropy and liquid fitted to the measured solidus and liquidus. It has no bcc miscibility gap.

- First version: MoV-02Bra-LB (Bratberg & Frisk, Calphad 26 (2002) 459).
- Second version: MoV-21Yan (Yang et al., J. Alloys Compd. 857 (2021) 157509), the best published set. Its bcc gap is doubtful (below).
- The choice rests on Mo–V binary evidence only. The check started because RHEA9 split CrMoNbV into two bcc phases at 1673 K, where it is measured as single bcc.
- **Main weakness:** the bcc excess entropy is large and depends on the measured width of the freezing range alone (see "How firm is the entropy term?").

## Evidence

| | MoV-02Bra (first) | MoV-99Zhe | MoV-21Yan (second) | **MoV-26fit (now)** | reference |
|---|---|---|---|---|---|
| bcc mixing enthalpy at x = 0.5 (kJ/mol) | **+4.8** | −1.0 | −3.7 | −9.4 | DFT, random bcc: −9.1 and −9.7 (RAPTOR sets), −9.8 (arXiv:2203.16002) |
| solidus / liquidus, rms against Rudy 1969 (K) | 20 / 21 | 16 / 37 | 17 / 14 | 12 / 12 | points read from Fig. 12 of Yang et al. (about 5 K) |
| bcc gap closes at | 1157 K | no gap | 1124 K | no gap | Yang et al.: 1124 K, **doubtful** |
| gap at 1023 K (at.% V) | 22–78 | none | 40–60 | none | Yang et al.: 43–44 to 56–58 |
| gap at 873 K (at.% V) | 12–88 | none | 36–64 | none | Yang et al.: 38–40 to 62–63 |

- **Against 02Bra:** its mixing enthalpy has the wrong sign against DFT. Its gap was not measured: only Rudy's melting data were fitted (Yang et al.; Hu et al., J. Min. Metall. B 53 (2017) 95).
- **Against 99Zhe:** it has the largest liquidus error (36 K too low on average).
- **For 21Yan:** it has the best enthalpy of the three and the best liquidus, but it needs five bcc parameters to make the gap.
- **Mo–V was one of the largest outliers** of the 36 binaries against DFT (`survey_dft.py`): 14.5 kJ/mol with 02Bra, 6.0 with 21Yan, 0.3 now (the enthalpy is taken from DFT, so this is not a test).

## Why the measured gap is doubtful

Yang et al. annealed arc-melted Mo–V alloys for 70 days at 1023 and 873 K, and report two bcc phases.

1. **The alloys had no time to separate.** Their own Mo/V diffusion couple shows mixing over only 1–2 µm after 70 days at 1023 K (Fig. 6). That gives D of about 5 × 10⁻²⁰ m²/s, an upper limit because the probe itself blurs about 1 µm.
   The light and dark areas in their alloys are about 50–100 µm wide (Figs. 3 and 4). Separating over 25 µm would take centuries at 1023 K, and far longer at 873 K.
2. **The micrographs look like casting segregation:** blurred bands without phase boundaries. No homogenising anneal is described for these samples (the abstract calls them homogenised). Solidus and liquidus are about 115 K apart, so segregation of this size is expected.
3. **Alloys outside the gap also show two compositions.** For example, 30 at.% V gives 27 and 35 at.% V. The paper explains this by decomposition during the ice-water quench, for which there is no time either.
4. **The DSC signals** are small kinks on cooling at 10 K/min, a rate at which diffusion covers only nanometres.
5. **DFT gives a clearly negative mixing enthalpy,** which favours mixing or ordering (B2: −11.7 kJ/mol in OQMD).

This is our reading of the paper, not a disproof. TEM satellites after 1 h at 873 K are not explained by it. The Mo–Nb–V tie-lines of the same paper (873 and 1023 K, 70 days) were made in the same way and are **not used** as test data.

## The refit (`melting_and_refit.py`)

- **Trial A,** DFT enthalpy without excess entropy, fails: the freezing range comes out about 65 K too narrow.
- **Trial B, adopted as `MoV-26fit.tdb`:** L0(bcc) = −37600 + 21.02 T, L0(liquid) = 15200, L1(liquid) = 4700 J/mol. One fitted bcc parameter instead of five. The excess entropy is large (−5.3 J/mol/K at x = 0.5) and rests only on the melting data.

### How firm is the entropy term? (`fit_sensitivity.py`, `entropy_profile.py`)

- **It is stable within the fit:** with the DFT enthalpy varied from −30 to −42 kJ/mol, or with half of the melting points, the bcc excess Gibbs energy at 1473 K changes by at most 1 kJ/mol.
- **But it is suspiciously large.** At x = 0.5 it cancels most of the ideal mixing entropy (5.76 J/mol/K) and leaves only 0.5. For Mo–Ta this project treated excess entropies of −6 to −9 J/mol/K as unphysical, and this one is close to that.
- **It hangs on one quantity, the freezing range** (97 K on average in Rudy's data):

| entropy term B (J/mol/K) | mixing entropy left at x = 0.5 | rms solidus / liquidus (K) | freezing range (K) | bcc excess Gibbs energy, 1473 K (kJ/mol) |
|---|---|---|---|---|
| 10 | 3.3 | 28 / 26 | 47 | −5.7 |
| 14 | 2.3 | 22 / 21 | 59 | −4.2 |
| 18 | 1.3 | 15 / 15 | 75 | −2.8 |
| **21.02 (used)** | **0.5** | **12 / 12** | **91** | **−1.7** |
| 24 | −0.2 | 18 / 18 | 109 | −0.6 |

- **Neutron data do not settle it.** Delaire & Fultz, Phys. Rev. Lett. 97 (2006) 245701, measured the vibrational entropy of V with 6 % of other metals, but not Mo. Their electronegativity trend would give Mo an entropy term of about 23 J/mol/K, close to the fit;
  their trend with the number of d electrons gives about zero (measured for Cr: small).
- **Rudy's original figure does not remove the doubt** (`rudy_curves.py`; AFML-TR-65-2 Part V, DTIC AD0689843, Fig. III.A.25.2). It confirms the points read from Yang et al. (within 10 K). But the "liquidus" points are temperatures at which the specimen collapsed,
  a lower limit of the liquidus. Rudy's own curves run outside the points: freezing range 154 K on average instead of 84 K. Fitted to them, B is 24.8 and the mixing entropy left is **−0.4 J/mol/K**, which is not physical; with collapse as a lower limit only, B is 22.2 (0.2 left).
  So the melting data ask for a large entropy term in every reading, and they cannot show whether it is real or comes from the way the freezing range was measured.
- Segregation makes a measured solidus come out too low, and so the freezing range too wide. The real entropy term may therefore be smaller, and the bcc more stable, than used here.
- With B = 14, CrMoNbV would be single bcc at 1473 K and C15 still 3.8 kJ/mol short (`crmonbv.txt`). The error of this choice is about 2–3 kJ/mol at x = 0.5 in the binary.

## Limits

- Brewer & Lamoreaux (1980, excess Gibbs energies) was not reachable. Rudy (1969) is a figure without text on Mo–V: no alloy preparation or error of the freezing range is given.
- No measured mixing enthalpy, heat capacity or activity is known here. An activity measurement, or phonon calculations of the bcc alloy, would test the entropy term.
- fcc and hcp Mo–V interactions are zero, as in the published sets.

## Effect on RHEA9

| check | MoV-02Bra | MoV-21Yan | **MoV-26fit (now)** |
|---|---|---|---|
| 36 binaries reproduced | 36/36 | 36/36 | 36/36 |
| annealed benchmark, class accuracy (92 entries) | 0.88 | 0.89 | 0.89 |
| CrMoNbV bcc solvus (measured: single bcc at 1673 K) | 1685 K | 1602 K | **1508 K** |
| CrMoNbV, C15 short of stable at 1473 K (measured: C15 present) | 6.3 kJ/mol | 5.4 | **4.5** |
| as-cast accuracy / AUC (62 alloys) | 0.85 / 0.72 | 0.85 / 0.73 | 0.85 / 0.72 |

- **62 alloys of the as-cast and ML sets contain Mo and V.** None changes its predicted class in either step. From 21Yan to 26fit the bcc solvus moves by −136 to +128 K, the solidus by −9 to +16 K.
- **The benchmarks cannot tell 21Yan from 26fit.** The reason for the refit is the binary evidence, not a better score.
- **CrMoNbV at 1373 and 1473 K is still wrong** (bcc + bcc instead of bcc + C15), so Mo–V was not the main cause.

## Other outliers against DFT

| pair | RHEA9 | DFT | comment |
|---|---|---|---|
| **V–W** | +4.5 | −6.2 | same pattern as the first Mo–V: VW-05Bra also has a calculated bcc gap (below about 1070 K). The other open assessment, VW-05Hua, gives −9.7 and no gap. Checked in `../vw_check/`. |
| Cr–Zr | +4.1 | +26 | little mutual solubility, so the value is weakly constrained by experiment; bcc Zr is unstable at 0 K, so the DFT reference is uncertain too |
| V–Zr | +4.5 | +15 | fitted to the measured eutectoid and Laves equilibria (`../vzr_ternary/`); same caveat for bcc Zr |
| Ti–W | +1.1, now −3.6 | −7.7 | checked in `../tiw_check/`: DFT is about −5 with a corrected bcc-Ti reference; replaced by a 2025 assessment that fits both DFT and the measured gap |

## Files

- `MoV-26fit.tdb`: the refit, on the file of Yang et al. (SGTE collection).
- `compare_assessments.py`, `MoV-*.txt`: gap, mixing enthalpy and melting for each assessment, inside RHEA9.
- `survey_dft.py`, `survey_dft.txt`: all 36 binaries against two DFT sets (with the refitted Mo–V and V–W).
- `melting_and_refit.py`, `.txt`: the assessments and two trial descriptions against Rudy's melting data.
- `fit_sensitivity.py`, `entropy_profile.py`, `.txt`: how firm the refit is.
- `crmonbv.py`, `crmonbv.txt`: phases and C15 shortfall of CrMoNbV in each version.
- `build_variant.py`: RHEA9 with another assessment of one pair.
