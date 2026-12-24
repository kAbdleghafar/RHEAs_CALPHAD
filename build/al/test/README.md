# Test of the ten-element database on measured alloys

Rules written before any calculation with RHEA10 on these alloys. No parameter is fitted to them, and the choice of the binaries (Al–Ta) is made before the first run.

## A. Al–Ti–Nb–Zr–Ta at 1673 K (Kozlík et al. 2026), the main test

J. Kozlík et al., J. Mater. Sci. (2026), doi:10.1007/s10853-026-13083-2, arXiv:2604.09204, CC BY 4.0. 42 alloys annealed for 168 h: 19 quinary (S1), 7 Al–Nb–Zr–Ta (S2) and 16 Ti–Nb–Zr–Ta (S3, no
Al, so also a new test of RHEA9). `kozlik2026_measured.csv` holds the measured phases and compositions, `kozlik2026_tchea.csv` the predictions with the commercial databases TCHEA4 and TCHEA8 that the
authors list. Both are extracted from supplementary material A by `extract_kozlik.py`; changes: layout only.

- Calculation: overall composition measured by EDS (rows "valid"), 1673 K, all phases, B2_BCC in place of BCC_A2.
- **bcc and B2 count as one phase** ("bcc"). The authors attribute the fine bcc/B2 mixtures to decomposition; they do not separate them by EDS.
- Scored for each alloy: (1) single-phase bcc or not; (2) sigma present or not; (3) an Al–Zr-rich compound present or not (measured: Al3Zr5 type; calculated: any compound with Al and Zr as main elements,
  including C14 Al2Zr); a calculated phase counts from 1 mol% on.
- For phases found in both: mean absolute difference of the phase compositions (EDS rows P0, P1, ...).
- The same scoring is applied to TCHEA4 and TCHEA8 without O and N, because RHEA10 has no O and N. The authors find that O and N help to form the Al–Zr compound; this limits part (3) for every database.

## B. AlNbTiZr at 1473 K

5 h at 1473 K: B2 and a Zr5Al3-type phase; as cast only B2 (doi:10.1080/02670836.2018.1446267, abstract).

## C. Al alloys of Borg et al. (2020)

44 alloys, 59 entries. As-cast: single bcc if the bcc window below the solidus is at least 100 K wide, as for RHEA9. Heat-treated: at the annealing temperature where a source gives it (AlNbTiV–Cr and AlNbTiV–Zr
series: 1473 K, 24 h); entries without a known temperature are not scored. An alloy that is only B2 counts as single-phase; B2 is scored on its own.

## D. Refractory superalloys (added on 2026-12-23, before any calculation with these alloys)

`superalloys_measured.csv`, all sources CC BY 4.0. The most important test, because B2 + bcc is the structure these alloys are made for.

- AlMo0.5NbTa0.5TiZr, 1000 h at 1473, 1273 and 1073 K, water-quenched, with phase compositions, and 24 h at 1673 K (T.E. Whitfield et al., Entropy 23 (2021) 80, doi:10.3390/e23010080; amount of the Al–Zr phase at
  1673 K: P. Suárez Ocaño et al., Data in Brief 46 (2023) 108858, doi:10.1016/j.dib.2022.108858). AlMo0.5NbTa0.5TiZr0.5 at 1473 and 1073 K as described in the text of the first paper (nominal composition).
- Al0.5NbTa0.8Ti1.5V0.2Zr at 1673 K (20 min, single bcc) and 873 K (120 h, bcc + B2) (V. Soni et al., Sci. Rep. 8 (2018) 8816, doi:10.1038/s41598-018-27144-3).
- Calculation: measured overall composition where given, at the annealing temperature. Scored: (1) hexagonal Al–Zr phase present or not (AL3M5_D88 or any Al–Zr compound, reported separately); (2) B2 present or not
  (site-fraction difference > 0.05 in a bcc phase of at least 1 mol%); (3) disordered bcc present or not; (4) whole phase set; (5) mean absolute difference of the phase compositions.
- At 1673 K the structure at temperature is bcc + Al–Zr phase (the authors: B2 forms on cooling); AlMo0.5NbTa0.5TiZr0.5 at 1473 K: only the Al–Zr phase is scored, because the order at temperature is not known.

Scoring of test C, details fixed on the same day: "single" = B2_BCC as the only phase at 10, 50 and 100 K below the solidus (as cast), or at the annealing temperature. Annealing temperatures: 1473 K for the
Al–Cr–Nb–Ti–V and Al–Nb–Ti–V–Zr series; AlCrMoTi 1473 K, AlCrMoNbTi 1573 K, AlMoNbTi 1773 K. Labels: BCC, B2 and BCC+B2 count as single, everything else as not single; "Other" is not scored. If two sources of one
alloy disagree, the alloy is scored as both and listed. List: `borg_al.csv` (Borg et al. 2020, doi:10.1038/s41597-020-00768-9, CC BY 4.0; formulas converted to at.%, states and temperatures added).
Al0.25Cr0.5Nb0.5TiV0.25 (annealed) is not scored because no temperature was found.

# Results

## A, first run (database frozen in commit d2874d1, nothing adjusted)

`kozlik_trial1.csv`, `kozlik_trial1_score.txt`. Correct decisions:

| | TCHEA4 | TCHEA8 | RHEA10 trial 1 |
|---|---|---|---|
| S1, 19 alloys: single bcc or not | 11 | 18 | 11 |
| S2, 7 alloys: single bcc or not | 7 | 7 | 2 |
| S3, 16 alloys without Al | 16 | 16 | 16 |

**The first trial fails for alloys with Al:** it gives bcc almost everywhere, no sigma phase and no Al–Zr compound. Everything done after this point is no longer blind for test A. Test C (Borg et al.)
has not been run and stays blind.

### Cause 1: sigma with several metals (error of the build script, corrected)

The build script gave sigma endmembers with Nb and Ta together +10 kJ/mol, although Nb2Al and Ta2Al are both stable sigma phases (−28 and −22 kJ/mol). Along Nb2Al–Ta2Al sigma lost its stability in the
middle, which is not physical. Now these endmembers are the site-weighted mean of the binary ones, and endmembers with Ti follow Al–Nb–Ti with Ta in place of Nb. No measured alloy enters the rule.
Trial 2 (`kozlik_trial2.csv`): sigma is right in the three quinary alloys that have it, and wrongly predicted in three others (S1_C11, C12, C13), the same ones as with TCHEA4 and TCHEA8.

### Cause 2 (open): bcc Al–Zr and Al–Hf too stable?

AlZr-20Lon and AlHf-02Wan have −38.6 and −36.2 kJ/mol for disordered bcc at x = 1/2; the random DFT cells give −24.6 and −22.8 (unrelaxed). That would suppress the Al–Zr compounds in the alloys.
Relaxed cells are running. The decision will be made on the binary evidence (DFT, binary phase diagram), not on the score.

### B2 in test A (`b2_kozlik.py`)

XRD shows B2 in 9 of the 19 quinary alloys, all but one of them with 22–41 at.% Zr. Trial 2 gives no ordered phase in any of them (at 1673 K; the XRD is from cooled samples, so part of the order may form on
cooling). The Zr-rich alloys need Al–Zr ordering, which RHEA10 does not have. This points to the same cause as the missing Al–Zr compounds: the assessments put the energy of B2 into the *disordered* bcc phase.

**Planned change for Al–Zr and Al–Hf, tried and rejected.** Idea: give the disordered interaction the DFT energy of the random cell and move the rest into an ordering parameter. Check on the binaries only:
in Al–Zr 19–23 of 150 points and in Al–Hf 43 of 150 change, and the measured bcc field with 6–24 at.% Al at 1600 K disappears. The assessed bcc energy is needed by the binary diagram.

### Cause 2: Al3Zr5 without solubility

In the alloys the Al–Zr compounds miss stability by only 0.7–5 kJ/mol of atoms (1673 K). In the database they are pure Al + Zr, but the measured Al3Zr5 always contains 36–37 at.% Al and **15–27 at.% Nb + Ta + Ti
in place of Zr**. Kozlik et al. identify the hexagonal form (D8_8, P6_3/mcm); the binary assessment has the tetragonal form (D8_m). The energies of Al3Zr5 with Nb, Ta and Ti on the two metal sites are being
calculated (`../dft/make_al3m5.py`, `al3m5_eval.py`). The need was seen in the test alloys; the values come from DFT alone and are not adjusted to them.

### Cause 3: no Al–Zr and Al–Hf ordering

B2 parameters are added on top of the assessed bcc phases, limited by the binaries: the largest value (steps of 2 kJ/mol) that leaves every point of the binary diagram unchanged, −18 kJ/mol for both
(`../check_b2_limit.py`; DFT alone −25 and −20). The rule was fixed before the alloys were recalculated.

### Al3M5 with solubility: rule, fixed before the Ta, Ti and Hf results

New phase AL3M5_D88 = (Al)3(M)2(M)3, M = Hf, Nb, Ta, Ti, Zr. Endmembers from DFT; pairs without a calculation are additive. The assessed Al3Zr5 (D8_m) is more negative than its DFT energy; that difference and
the entropy term of the assessment belong to Al–Zr and enter with the share of Zr on the metal sites. No interaction parameters. First results (kJ/mol of atoms, fcc Al and bcc metals): Al3Zr5 D8_m −40.7,
D8_8 −38.4 (so the tetragonal form is the stable one in the binary, as measured); Nb on 4d −37.1, Nb on 6g −13.2. Nb fits on the 4d site (25 at.%) and not on 6g; the highest measured Nb content is 22.7 at.%.

### Trial 3: Al3M5 with solubility and Al–Zr/Al–Hf ordering (`kozlik_trial3.csv`, **not blind**: the causes were found on these alloys, the values are from DFT and the binaries)

The binaries stay unchanged. Correct decisions:

| | TCHEA4 | TCHEA8 | trial 1 | trial 2 | trial 3 |
|---|---|---|---|---|---|
| S1 (19): single bcc or not | 11 | 18 | 11 | 17 | 17 |
| S1: Al–Zr compound or not | 16 | 14 | 13 | 13 | 16 |
| S1: whole phase set | 7 | 14 | 10 | 13 | 14 |
| S2 (7): single bcc or not | 7 | 7 | 2 | 2 | 5 |
| S2: Al–Zr compound or not | 7 | 7 | 0 | 0 | 5 |
| S2: whole phase set | 1 | 1 | 0 | 0 | 2 |

"Al–Zr compound" counts any of them (rule of this file); TCHEA8 gives C14 Al2Zr in S2, where Al3Zr5 was measured. TCHEA4/8 have no Nb or Ta in the Al–Zr compounds, as the authors note.
Composition of Al3Zr5 (`al3zr5_kozlik.py`), 8 of 12 alloys predicted, none wrongly: mean absolute difference Al 0.8, Ti 1.3, Zr 2.7, Nb 1.3, Ta 4.5 at.% (Ta too high).
**Misses:** S1_C13 (0.1 % measured) and S1_C21; the two S2 alloys without Ta (C24, C33); sigma in S2; S1_C20 has too much Al3Zr5 (40 mol% against 21 vol%).

**B2:** at 1673 K no alloy is ordered; on cooling the bcc phase splits into ordered and disordered bcc at 900–1300 K in the Zr-rich alloys (`kozlik_trial3_ordering.txt`), the structure of the refractory
superalloys. XRD was done after cooling, so this agrees with the B2 + bcc seen there, but ordering is also predicted at 900–1100 K for alloys where XRD shows only bcc; these data cannot separate the two cases.

**Freeze for the blind tests C and D:** `database/RHEA10-SGTE_trial.tdb` of this commit (1069 parameters). Checks: binaries (1 point of 1944 differs, as before), 90 random alloys without Al identical to RHEA9.

## Blind results (database of commit 49f0fac, nothing adjusted)

**D, superalloys** (`blind_superalloys.csv`, `blind_superalloys_score.txt`): Al–Zr phase 4 of 8, B2 4 of 7, disordered bcc 7 of 7, whole phase set **1 of 7**. The hexagonal Al3Zr5-type phase is predicted at 1273 and
1073 K, as measured, but it dissolves 200 K or more too low: at 1473 K (about 50 % measured) and 1673 K (13 %) only bcc is calculated. At 1073 K the bcc phase splits into Al–Ti–Zr-rich and Mo–Nb–Ta-rich bcc as
measured, but the first one is not ordered. Al0.5NbTa0.8Ti1.5V0.2Zr: right at 1673 K; B2 + bcc at 873 K as measured, with 15 % AlZr2 that is not reported.

**C, annealed alloys of Borg et al.** (`blind_annealed.csv`, `blind_annealed_score.txt`): **9 of 18**. All 9 single-phase entries are right, all 9 with a second phase are wrong (Laves phases with Cr, Al–Zr compounds and
Laves phases with Zr). This is no better than always answering "single phase".

Both tests show one systematic error: **bcc is too stable against the compounds at high temperature.**

### After the blind tests: what is improved, and how (rule written before the results)

At 1473 K the Al3M5 phase misses stability in AlMo0.5NbTa0.5TiZr by 1.2 kJ/mol, the Laves phase in AlCrNbTiV by 6.4 kJ/mol. Two known shortcuts are replaced by proper values:
1. Al3M5: the DFT cells had the fixed positions of the prototype; now they are relaxed (all cells with Zr on 6g, and the D8_m reference).
2. Al on the small site of the Laves phases was a convention (+20 kJ/mol of atoms); now DFT of Al2X and of half-filled (Cr,Al)2X and (V,Al)2X (`../dft/make_laves_al.py`).
The values are used as they come out. Tests A, C and D are no longer blind for the next version; the blind results above stay the reported ones, and a new blind set is needed for the next version.

**C, as-cast alloys** (blind, same frozen database; `blind_ascast.csv`, `blind_ascast_score.txt`): see the last line of the score file. Only one of the 22 entries is not single-phase, so this part can only show
that the database does not invent second phases.

## Version 2 (relaxed Al3M5, Al in Laves phases from DFT), written before the recalculation

- Relaxation lowers Al3M5 by 0.2 (Zr), 0.6 (Nb), 0.8 (Ta), 0.3 (Ti) and 0.1 (Hf) kJ/mol, the reference Al3Zr5 (D8_m) by 0.4.
- Al2X as Laves phase: Nb −26.3, Ta −17.1, Ti −31.6, V +1.3 kJ/mol of atoms (convention before: +20). With these 0 K values alone, Laves phases appear in Al–Nb (18 points) and Al–Ti (104 points), which is wrong.
  The assessed Al compounds have an entropy term; Al2X gets that of Al3X with the same X (Nb 9.0, Ta 6.6, Ti 8.8, V 5.2 J/mol/K). Then all binaries are unchanged.
- Interactions on the small site (J/mol of formula): Cr–Al with Nb +3600, Ti +82500, Zr +82200; V–Al with Nb −36900, Zr −28700.

## Correction of the calculations (2026-12-24): local minima

The first scores above used one equilibrium calculation per alloy (`pdens` 200). For alloys with an ordered bcc phase and six elements this often ends in a local minimum: for AlMo0.5NbTa0.5TiZr at 1273 K the result was
126 J/mol above the true minimum of **the same frozen database**. `robust.py` now solves with 8–14 samplings, keeps the lowest Gibbs energy (a criterion that does not use any measurement) and tests all other phases
against the chemical potentials. No parameter was changed. The old files stay in the repository; the corrected ones end in `_robust`.

| Test D (superalloys), blind database 49f0fac | Al–Zr phase | B2 | disordered bcc | whole phase set |
|---|---|---|---|---|
| first calculation, local minima | 4 of 8 | 4 of 7 | 7 of 7 | 1 of 7 |
| **corrected** | **4 of 8** | **7 of 7** | **7 of 7** | **3 of 7** |

AlMo0.5NbTa0.5TiZr has the measured three phases at 1273 and 1073 K; B2 at 1273 K differs from the measured composition by 2.9 at.% on average, the Al–Zr phase by 4.2, bcc by 5.4. Still wrong: no Al–Zr phase at 1473
and 1673 K; sigma (10 %) in AlMo0.5NbTa0.5TiZr0.5 at 1073 K; AlZr2 (15 %) in Al0.5NbTa0.8Ti1.5V0.2Zr at 873 K.
Test C, annealed: 9 of 18, unchanged (all runs agree; these errors are real). Version 2 gives the same scores as the blind version in D and in C (annealed).

**Stricter phase test:** the phase test of `robust.py` was too loose at first (20 J/mol; it missed hcp in HfNbTaTiZr by 17 J/mol). It now adds every phase within 200 J/mol of stability. All Al tests were repeated:
no Gibbs energy changed by more than 1 J/mol, so the table above is final. In every calculation at least three independent runs reach the lowest energy.

Test A with version 2 (`kozlik_v2_robust*`, not blind): single bcc or not 17 of 19 (S1) and 5 of 7 (S2), whole phase set 14 and 2, the same as trial 3; no liquid is predicted any more.
Test C as cast, blind database: 18 of 22, unchanged.

## Why the Laves phase is missed (diagnosis after the tests, nothing adopted)

- The gap grows with Al: C14 in CrNbTiV misses stability at 1473 K by 1.5 kJ/mol of atoms, with one part of Al by 6.4.
- The error is already present in the ternary Al–Cr–Nb. Measured: C14 Nb(Cr,Al)2 dissolves up to 45 at.% Al, with sections at 1423, 1573 and 1723 K (Prymak and Stein, MRS Proc.; He and Stein, doi:10.3139/146.110420;
  read as abstracts only). Calculated: about 1 at.% Al at 1573 K, and NbCrAl is a single bcc phase.
- `laves_gap.py`: NbCrAl as Laves phase is 3–4 kJ/mol more stable than bcc at 300 K, but 9 kJ/mol less stable at 1473 K. Of this change, 5.3 is the assumed entropy term of Al2Nb (half of 9.0 J/mol/K; needed to
  keep binary Al–Nb right) and 6.2 the ideal mixing entropy, larger in bcc.
- Trials: without the entropy terms C15 dissolves 5 at.% Al at 1573 K; a C14 interaction of −60 or −110 kJ/mol of formula gives 7 and at least 12 at.%. NbCrAl stays bcc in all of them, and so do AlCrNbTiV and AlCrMoNbTi.
- The assessed bcc Al–Cr is another suspect: −14 kJ/mol at x = 1/2 against +1 to −2 in DFT. It cannot be changed without damaging binary Al–Cr, so a correction has to be ternary.

## Version 3 (Al–Cr–Nb and Al–Cr–Ti added), written before the recalculation

Published ternary assessments of Al–Cr–Nb and Al–Cr–Ti, with calculated corrections for the different binaries (`../alcrnb/README.md`, `../alcrti/README.md`). No test alloy was calculated while they were chosen.
All nine Al binaries, 50 random alloys without Al and 45 Cr–Nb alloys without Al are unchanged. Tests A, C and D are no longer blind for this version. Expected: a change only in alloys with Al and Cr.

### Results of version 3 (not blind)

| | blind version (49f0fac) | version 3 |
|---|---|---|
| D, superalloys: B2 / Al–Zr / whole phase set | 7 of 7 / 4 of 8 / 3 of 7 | the same |
| C, annealed: single phase or not | 9 of 18 | 10 of 18 (AlCr1.5NbTiV: C14 now found, 2 %; measured bcc + Laves) |

Distance of the Laves phase from stability at 1473 K (kJ/mol of atoms, `driving_forces.py`): AlCrNbTiV 6.4 before, 1.7 now; Al0.25CrNbTiV and Al0.5CrNbTiV 1.8 and 2.5; CrNbTiV without Al 1.5 (RHEA9, unchanged);
AlNbTiVZr 6.5, unchanged, because nothing was added for Al–V–Zr. No parameter was changed after seeing these numbers.

Tests A and C as cast with version 3: A 17 of 19 and 5 of 7 (single bcc or not), whole phase set 14 and 2, the same as before; C as cast 18 of 22, the same (`kozlik_v3*`, `v3_ascast*`).

## Version 4 (Al–Mo–Ti and Al–Ta–Ti added), not blind

Frozen and committed (0278bdf) before the recalculation; published parameters only (`../almoti_altati/README.md`). Files `v4_*`, `kozlik_v4*`.

| | version 3 | version 4 |
|---|---|---|
| D, superalloys: B2 / Al–Zr / whole phase set | 7 of 7 / 4 of 8 / 3 of 7 | 6 of 7 / 4 of 8 / 3 of 7 |
| C, annealed | 10 of 18 | 10 of 18 |
| C, as cast | 18 of 22 | **21 of 22** |
| A, S1 (Al–Ti–Nb–Zr–Ta): single bcc or not / whole | 17 / 14 of 19 | **13 / 13 of 19** |
| A, S2 (Al–Nb–Zr–Ta): single bcc or not / whole | 5 / 2 of 7 | 5 / 2 of 7 |
| A, S3 without Al | 16 of 16 | 16 of 16 |

- Better: sigma no longer appears in three as-cast alloys, and sigma (10 %) is gone in AlMo0.5NbTa0.5TiZr0.5 at 1073 K, which now has the three measured phases.
- Worse: B2 in AlMo0.5NbTa0.5TiZr at 1273 K (bcc is there twice, but not ordered). In S1 small amounts of a second phase are lost.
- Cause in S1 (`../almoti_altati/bcc_term_kozlik.txt`): bcc is about 1 kJ/mol more stable than before in Ta-rich alloys. The published ternary bcc term belongs to an Al–Ta interaction near zero; ours is −60 kJ/mol
  (DFT), and the correction for it is exact only at the equimolar composition and near Ti. With the published bcc values S1 has 15, without the ternary bcc term 16 of 19.
- The term is **not** removed for that reason: the measured ternary Al–Ta–Ti alloys need it (12 of 32 states right with it, 6 without; without it five alloys measured as solid bcc at 1873–2073 K come out as liquid,
  `../almoti_altati/measured_ta_no_bcc_term.txt`). Ternary measurements decide, not these test alloys.

# Version 5 (Al–Cr–Ta of Xia et al. 2024; not blind)

`kozlik_v5*`, `v5_*`. All scores are those of version 4: Kozlík S1 13 of 19, S2 5 and 2 of 7, S3 16 of 16; superalloys Al–Zr 4 of 8, B2 6 of 7, bcc 7 of 7, whole 3 of 7; annealed 10 of 18; as cast 21 of 22. Expected, because
none of these alloys has Cr and Ta together with Al. The new blind test of version 5 is `../test3/`.

# Versions 6 and 7 (Al–Nb–Zr and Al–Ti–Zr added; not blind)

Frozen before the runs (12f0b65, 7a5d93b). Version 6 contained an error in Al–Nb–Zr and is withdrawn (`../alnbzr_altizr/README.md`). Files `v6_*`, `v7_*`, `kozlik_v6*`, `kozlik_v7*`.

| | version 5 | version 6 (withdrawn) | version 7 |
|---|---|---|---|
| D, superalloys: Al–Zr / B2 / bcc / whole | 4 of 8 / 6 of 7 / 7 of 7 / 3 of 7 | 7 / 4 / 7 / 3 | **6 of 8 / 4 of 7 / 7 of 7 / 3 of 7** |
| C, annealed | 10 of 18 | 14 of 18 | 11 of 18 |
| C, as cast | 21 of 22 | 20 of 22 | 21 of 22 |
| A, S1 (Al–Ti–Nb–Zr–Ta): single bcc or not / whole | 13 / 13 of 19 | 7 / 7 | **10 / 10 of 19** (TCHEA4 11 / 7, TCHEA8 18 / 14) |
| A, S2 (Al–Nb–Zr–Ta): single bcc or not / whole | 5 / 2 of 7 | 7 / 1 | 7 / 2 of 7 |
| A, S3 without Al | 16 of 16 | 16 | 16 of 16 |

- Worse in S1: three Zr-rich alloys (35 to 50 % Zr) contain some liquid, measured solid. Likely cause, not tested: the liquid and bcc terms of Al–Ti–Zr were fitted at 20–47 % Al and 5–17 % Zr, and are extrapolated here.
- Version 6 has the better score for the annealed alloys, but it rests on a wrongly rebuilt source. It is not chosen for that.
- B2: see `../test3/README.md`.

## Version 8 (2026-12-24, not blind; frozen in 23fb7b6 before these calculations; `v8_*`, `kozlik_v8*`, `../test2/v8_*`, `../test3/v8_*`)

Version 8 completes Al–Nb–Ti (`../b2_order/README.md`). `robust.py` was repaired before (it could miss a stable ordered phase). Scores against version 7:

| Test | Version 7 | Version 8 |
|---|---|---|
| Superalloys: Al–Zr / B2 / bcc / whole | 6 of 8 / 4 of 7 / 7 of 7 / 3 of 7 | the same |
| Annealed | 11 of 18 | 10 of 18 (Al0.667CrNb0.667Ti0.667V0.667 at 1473 K: 0.7 % instead of 1.7 % Laves phase, limit 1 %) |
| As cast | 21 of 22 | 21 of 22 |
| Kozlík | S1 10 of 19, S2 7 of 7, S3 16 of 16 single bcc or not | the same |
| Second test, whole | 15 of 28 (new alloys) | the same |
| Ordering temperature | mean −132 K, absolute 170 K | the same |
| Third test: Al–Zr / B2 / bcc / whole | 9 of 9 / 2 of 7 / 3 of 7 / 2 of 9 | the same |

The completed terms matter above about 30 at.% Al; these alloys have less. Version 7 was calculated again with the repaired `robust.py`: every score and every listed phase set is the same as before, so the error of the tool did not affect these tests.

## Version 10 (2026-12-24, not blind; frozen in 5bcc7c7 before these calculations; `v10_*`, `kozlik_v10*`, `../test2/v10_*`, `../test3/v10_*`)

| Test | Version 8 | Version 10 |
|---|---|---|
| Superalloys: Al–Zr / B2 / bcc / whole | 6 of 8 / 4 of 7 / 7 of 7 / 3 of 7 | the same |
| Annealed; as cast; Kozlík | 10 of 18; 21 of 22; S1 10 of 19, S2 7 of 7, S3 16 of 16 | the same |
| Second test, all rows: B2 / whole | 5 of 13 / 15 of 30 | **4** of 13 / 15 of 30 |
| Ordering temperature: mean / absolute / within 100 K | −132 K / 170 K / 6 of 10 | **−153 K / 192 K / 5 of 10** |
| Third test: Al–Zr / B2 / bcc / whole | 9 of 9 / 2 of 7 / 3 of 7 / 2 of 9 | 9 of 9 / **3** of 7 / 3 of 7 / **4** of 9 |

- The two alloys gained in the third test are small amounts of a second bcc phase (12 % B2 at 1073 K, 5 % at 873 K; both temperatures are below the range of the fit, 1173 K).
- The ordering temperature gets worse in NbMoTiAl (−262 to −339 K) and NbMoCrTiAl (−84 to −225 K). Al–Nb–Ti was too strongly ordered in version 8 and hid a part of an order that is too weak in these alloys; the correction of the ternary removes this
  compensation. What is missing is order in the Mo-rich and Ta-rich alloys, not in Al–Nb–Ti.
- Version 10 was adopted on Al–Nb–Ti data by rules written before, not on these scores, and stays.

## Version 11 (Laves phases of Al-Mo-Zr and Al-V-Zr; frozen 29c6dbd, then calculated)

Every score is the same as with version 10: heat-treated 10 of 18, as cast 21 of 22, superalloys B2 4 of 7, Al-Zr phase 6 of 8, whole 3 of 7, test A 10, 2 and 16 right, second test 15 of 28, third test and ordering temperatures unchanged.
So the change does no harm and brings nothing for these alloys. Its gain is in the ternary systems (`../alvzr_almozr/README.md`). Blind test of version 11: `../test5/README.md` (7 of 12, not passed).
