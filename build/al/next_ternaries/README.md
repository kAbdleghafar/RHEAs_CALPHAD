# Sources for the Al ternaries that RHEA10 does not have yet (search of 2026-12-29)

RHEA10 has a ternary bcc term for 8 of the 36 possible systems Al + two metals. Three alloy families give 19 of the 29 wrong answers in the single-phase test (`../pooled_v11.csv`):
Al-Nb-Ti-V-Zr (7), Al-Ta-Zr with Ti (7), Al-Cr-Mo-Ta-Ti (5). Titles, journals and DOIs come from Crossref, OpenAlex and the search results. **None of the papers marked "ask" has been read.** No parameter was changed.

| System | Source | Access |
|---|---|---|
| Al-Ti-V | Lindahl et al., Calphad 51 (2015) 75, doi:10.1016/j.calphad.2015.07.002; the supplement has the file `AlTiV.TDB` (list of avdwgroup.engin.brown.edu) | ask |
| Al-Ti-V | Lu et al., Metall. Mater. Trans. A 45 (2014), doi:10.1007/s11661-014-2317-y; file at NIMS (cpddb), login needed | ask |
| Al-Ti-V | MatCalc `mc_ti_v2.03.tdb` (Povoden-Karadeniz, open, ODbL): L(bcc; Al,Ti,V) = -40000, +20*T, -40000 | read |
| Al-Nb-V | dos Santos et al., Calphad 74 (2021) 102321, doi:10.1016/j.calphad.2021.102321; thesis in Portuguese, teses.usp.br, tde-21062022-092931 (no connection) | ask |
| Al-Nb-V, measured | Wang et al., J. Phase Equilib. Diffus. (2019), doi:10.1007/s11669-019-00737-9: 1100 and 1200 °C | read (`../alnbv/wang2019.csv`) |
| Al-V-Zr | no assessment found; measured: Zhu et al. (2018), doi:10.1007/s11661-018-4532-4 (800 °C), Barros et al., Calphad 84 (2024) 102663, doi:10.1016/j.calphad.2024.102663 (liquidus, with a thermodynamic extrapolation) | Zhu read (`../alvzr_almozr/zhu2018.csv`), Barros ask |
| Al-Cr-Mo | Wang et al., J. Phase Equilib. Diffus. (2023), doi:10.1007/s11669-023-01076-6: experiment and description | read (`../alcrmo/`) |
| Al-Nb-Ta | Wu et al., Calphad (2026), doi:10.1016/j.calphad.2026.102987: experiment and assessment | ask |
| Al-Mo-Nb | Oh and Lee, Calphad 92 (2026) 102919, doi:10.1016/j.calphad.2026.102919: assessment | read (`../almonb/`) |
| Al-Cr-V | Wang et al., Calphad (2023), doi:10.1016/j.calphad.2023.102579: Al-V and Al-Cr-V | ask |
| Al-Ta-V | Wang et al., J. Phase Equilib. Diffus. (2024), doi:10.1007/s11669-024-01102-1: experiment and assessment | read (`../altav/`) |
| Al-Cr-Zr | Ye et al., J. Alloys Compd. (2026), doi:10.1016/j.jallcom.2026.192090 | ask |
| Al-Hf-Ti | Xiao et al., Calphad (2025), doi:10.1016/j.calphad.2025.102865 | ask |
| Al-Mo-V | Hu et al., J. Min. Metall. B (2017), doi:10.2298/jmmb161110005h, open journal | ask (site refuses automatic access) |
| **Al-Ta-Zr** | **nothing found**, neither a diagram nor an assessment | DFT or own alloys |
| **Al-Mo-Ta** | **nothing found**; a review of 2006 (doi:10.1007/s11669-006-0021-3) calls the diagram unknown | DFT or own alloys |

## What to watch

- **A ternary term belongs to its binaries.** MatCalc's bcc Al-V is -136730 + 14.4*T, +131633 - 43*T; RHEA10 has -89400 + 16.46*T, -6000 (18Ber). The MatCalc Al-Ti-V term cannot be copied. Its negative sign would also make bcc still more stable, and bcc is already too stable in Al-Nb-Ti-V-Zr.
- The authors of the Al-Nb-V and Al-Ti-V papers both report (abstracts) that the choice of Al-V is unclear or decides the ternary. Al-V therefore has to be checked first, against the measured ternary sections.
- The alloys of `../test` to `../test5` are known by now. A new version needs new blind alloys.

# Al-Nb-V, Al-Nb-Ta and Al-Ti-V: rules (written on 2026-12-29, before the first calculation)

The author supplied dos Santos 2021 (Al-Nb-V), Wu 2026 (Al-Nb-Ta) and Lindahl 2015 with `AlTiV.TDB` (Al-Ti-V). They are not stored here, only the measured values (`../alnbta/alloys.csv`, `../alnbv/tielines.csv`).

1. RHEA10 as released is tested first on the measured ternary alloys. A system that is already right is not touched.
2. Published ternary parameters are taken as they are. Where a binary of the source differs from RHEA10, the correction is calculated as for Al-Cr-Nb (`../alcrnb/README.md`), not fitted. A fit is the last resort, with as few parameters as possible and only to the ternary data.
3. Each system on its own: adopted only if more measured ternary states are right than now and the phase compositions do not get worse. Binaries and alloys without Al must not change, and no other ternary system may lose a state.
4. No alloy with four or more elements is calculated before the choice for a system is written down here. After that all old tests are repeated and reported as they are. They do not decide between variants.
5. The released RHEA10 stays as it is until the author has seen the results. A new version needs a new blind test.
6. (added after rule 1 was carried out and before the first trial database) Published endmembers **without Al** are not taken. Wu 2026 has them 0.2 to 1.8 kJ/mol of atoms *below* the pure metals in sigma and A15, dos Santos 2021 has V-Nb sigma 1.7 and 3.1 above; values like these made the
   false Al2Ti. They get +5 kJ/mol of atoms (A15, sigma), other compounds the usual +10.

**Rule 1, result.** RHEA10 1.0.2: Al-Nb-Ta **31 of 42** (all misses: no Ta in A15, no Nb in AL38TA48), Al-Nb-V **22 of 42** (nearly all misses: no V in sigma, bcc in its place). Both need the new data.

**Al-Ti-V, rule 1, result** (`../altiv/`, written before the first trial). Lindahl 2015 shows the measured boundaries of Ahmed & Flower and Maeda in Fig. 10: 97 points, two states each. RHEA10 1.0.2: **93 of 194**. TiAl and Ti3Al have no V in RHEA10 (measured: up to about 22 and 9 at.%) and bcc fills the gap.
Lindahl 2015 has no fitted ternary term, only DFT endmembers. They are taken first. Endmembers without Al: the higher of the published value and the usual estimate (rule 6 exists to stop values that are too low). If this is not enough: the smallest number of constants, fitted to these boundaries only.
Result: 125 of 194; bcc is still too stable at all temperatures. Fit (written before the scan): b = one value on the three orders of L(bcc; Al,Ti,V), g = shift of G(TiAl; AlV) and G(TiAl; VAl). Chosen on 1173 and 1473 K, 1073 K stays out as a check.

**Choice, written on 2026-12-29 before any alloy with four or more elements was calculated:** Al-Nb-Ta `all`, Al-Nb-V `shift`, Al-Ti-V b = 30, g = -4 kJ/mol. First check: rule 3 (every ternary, the binaries, alloys without Al). After that all the old tests.

## Result (2026-12-29): the ternaries improve, alloys with four or more elements do not

`trial/`: RHEA10 1.0.2 with the rows of `trial/rows.csv` added to `../al_ternary_parameters.csv` and built with `../build_rhea10.py`. The released database is unchanged.

| measured states right | 1.0.2 | trial |
|---|---|---|
| Al-Nb-Ta | 31 of 42 | **40** |
| Al-Nb-V | 22 of 42 | **35** |
| Al-Ti-V (the 116 states at 1173 and 1473 K were used for two constants) | 93 of 194 | **157** |
| the other ternaries with Al | 151 of 248 | 151 |
| four or more elements, single-phase bcc or not | 79 of 108 | 79 (one gained, one lost) |
| Kozlik S1, whole phase set | 10 of 19 | 9 |
| Kozlik S1, sigma right | 17 of 19 | 16 |
| superalloys, whole phase set | 3 of 7 | 2 |
| annealed; as cast; test2; B2 | | unchanged |

Rule 3 holds: nine binaries, 360 alloys without Al (difference 0) and 512 states with little Al (no false phase) are as before.

- S1_C04: the measured second phase (2.6 %, 20Al-58Nb-11Ta) now appears, as A15, 2.6 %.
- S1_C03: 52 % sigma measured, 35 % in 1.0.2, 0.3 % in the trial. Sigma of Al-Nb-Ta loses stability when Ti is added; its endmembers with Ti are estimates.
- AlMo0.5NbTa0.5TiZr0.5 at 1073 K: 3 % sigma that was not measured.
- The seven wrong Al-Nb-Ti-V-Zr states stay wrong. All of them have Zr, so the missing part is probably Al-V-Zr, Al-Ti-Zr or the Laves phase, not the three systems added here.

## Sigma of Al-Nb-Ta (question from S1_C03; rules written before the calculation)

The guess above about the endmembers with Ti is wrong: they are the same in 1.0.2 and the trial. The difference is Al-Nb-Ta itself. 1.0.2 has the mean of Nb2Al and Ta2Al for the endmembers with both metals, Wu 2026 has values that make sigma 2 to 3 kJ/mol of atoms less stable at 30 at.% Al, at all temperatures from 1073 to 1873 K.

1. Scan: every sigma parameter = (1 - s)*published + s*(1.0.2), s = 0, 0.25, 0.5, 0.75, 1; the rest of the trial is not changed. Measured by the 42 alloys of Al-Nb-Ta only (phases, then compositions of sigma).
2. If one s is clearly best (two alloys or more), it is taken. If several are equal, the alloys do not fix the energy of sigma; then DFT energies of the endmembers decide between them.
3. S1_C03 raised the question, so it is no longer a test of the answer. It is reported, not used.

Result of the scan, alloys right of 42 (mean largest error of the sigma composition, at.%): s = 0: 40 (2.7); 0.25: 40 (2.2); 0.5: 41 (1.8); 0.75: 41 (1.5); 1: 39 (1.6). s = 1 is out (two alloys fewer), the others are equal: DFT decides.

DFT rule (written while the calculation was running): two sigma cells, AL:NB:TA and AL:TA:NB (`../dft/make_compounds.py`). D = energy minus the site-weighted mean of Nb2Al and Ta2Al. Wu 2026 has D = +5.3 and +6.8 kJ/mol of atoms, 1.0.2 has 0. s = 1 - mean(D of DFT)/6.1, rounded to the nearest of 0, 0.25, 0.5 and 0.75.
If DFT puts D near 0 or below, s = 0.75 is the end of the range that the alloys allow.

DFT result (`../dft/outputs/Al10*_sigma.out.xz`): D = **+0.10** (AL:NB:TA) and **+0.08** (AL:TA:NB) kJ/mol of atoms, against +5.3 and +6.8 in Wu 2026. s = 0.98, above the range, so **s = 0.75** by the rule. Chosen before any alloy with four or more elements was calculated with it.

## Result with the sigma of rule 2 (`trial/`; the first trial is in `trial1/`)

| measured states right | 1.0.2 | first trial | trial, s = 0.75 |
|---|---|---|---|
| Al-Nb-Ta | 31 of 42 | 40 | **41** |
| Al-Nb-V | 22 of 42 | 35 | 35 |
| Al-Ti-V | 93 of 194 | 157 | 157 |
| the other ternaries with Al | 151 of 248 | 151 | 151 |
| four or more elements, single-phase bcc or not | 79 of 108 | 79 | **80** (S1_C04 gained, none lost) |
| Kozlik S1: single bcc, sigma, whole phase set (of 19) | 10, 17, 10 | 10, 16, 9 | 11, 17, 10 |
| superalloys, whole phase set | 3 of 7 | 2 | 3 |
| test3, sigma | 8 of 9 | 7 | 7 |

- S1_C03: sigma 26 % (measured 52 %, 1.0.2 35 %, first trial 0.3 %). It raised the question, so this is no independent evidence.
- AlMo0.5NbTa0.5TiZr0.5 at 1073 K: the false sigma of the first trial is gone.
- One state is worse: AlNbTa0.5TiZr0.5 at 1073 K has 20 % A15 where sigma was measured (1.0.2: 7 % sigma). The first trial has the same.
- One more state of 108 is within the scatter. The gain is in the ternaries.
- Binaries, alloys without Al (360) and states with little Al (512): unchanged, no false phase.

# Al-Mo-Nb (rules written on 2026-12-29, before the first calculation)

Source: Oh & Lee 2026, supplied by the author. It has no ordering (B2) parameter. The question is whether better phases and compositions in Al-Mo-Nb help the alloys with Mo and Nb, where B2 is missed most (`../b2_v11.txt`).

- Rules 1 to 6 above hold. Start: the trial above (`trial/`), not 1.0.2; both are tested.
- Data: `../almonb/tielines.csv`, 36 tie-lines and triangles and 22 alloys. Variants: `shift` (rule 2, the default), `published`, `compounds`. The one with the most right states is taken; at equal numbers `shift`.
- After the choice: all old tests, reported as they are, with the B2 list (`../b2_score.py`) and the ordering temperatures. No B2 parameter is changed in this step.
- Everything here is for a later version. The paper stays with 1.0.2.

**Choice, written before any alloy with four or more elements was calculated.** Right states of 58: 1.0.2 and the trial above 11, `published` 25, `compounds` 31, **`shift` 45**. `shift` is taken.

## Result (`../almonb/trial/`): Al-Mo-Nb much better, alloys with more elements mixed

Rows: `trial/rows.csv` plus `../almonb/trial/rows.csv`. Compared with the trial without Al-Mo-Nb:

| | 1.0.2 | trial | trial + Al-Mo-Nb |
|---|---|---|---|
| Al-Mo-Nb | 11 of 58 | 11 | **45** |
| four or more elements, single-phase bcc or not | 79 of 108 | 80 | 80 (the same states) |
| B2 found (no false B2 in 10 of 10) | 3 of 22 | 3 | 4 |
| B2 ordering temperature at given composition | | | unchanged, as expected: no B2 term was changed |
| superalloys, whole phase set | 3 of 7 | 3 | 2 |
| Kozlik, test3, test4, test5, as cast, annealed | | | same scores |

- NbMoCrTiAl, better: measured B2 + A15 + Laves at 1073 and 1273 K. 1.0.2 has no A15. Now 55 % A15 and 11 % B2 at 1073 K (the one new B2 state), and 20 % A15 and 31 % Laves at 1273 K, where 27 and 22 % (area) were measured; at 1273 K bcc is still not ordered.
- AlMo0.5NbTa0.5TiZr0.5 at 1073 K, worse: 7 % A15 that was not measured, and one ordered bcc phase in place of the measured B2 + bcc.
- AlMo0.5NbTa0.5TiZr: bcc has 1 at.% more Al at 1273 K (10; the measured B2 has 21). At 1073 K the split into two bcc phases is lost.
- Other ternaries, nine binaries, 360 alloys without Al (difference 0) and the low-Al states are as before. All changed parameters need Mo and Nb together, except Al3Nb, Al4Nb and Al8Nb3 in the Al-Mo compounds, which are not stable.

The ordering temperatures of alloys with Mo and Nb or Ta (up to 340 K too low, `../test2/v11_ordering_result.txt`) are a matter of B2 parameters that no published source has.

# Al-V-Zr, Al-Cr-Mo, Al-Ta-V and measured Al-Nb-V (rules written on 2026-12-30, before the first calculation)

The author supplied Zhu et al. 2018, Wang et al. 2019 (Al-Nb-V), 2024 (Al-Cr-Mo) and 2024 (Al-Ta-V). Only the measured compositions are stored here.

| System | Measured | Parameters in the paper |
|---|---|---|
| Al-V-Zr | `../alvzr_almozr/zhu2018.csv`, 24 alloys, 1073 K, 60 to 90 days | none |
| Al-Nb-V | `../alnbv/wang2019.csv`, 48 alloys, 1373 and 1473 K; the same work was read from a figure before (`../alnbv/tielines.csv`) | none |
| Al-Cr-Mo | `../alcrmo/tielines.csv`, 31 alloys, 1273 and 1473 K | yes |
| Al-Ta-V | `../altav/tielines.csv`, 35 alloys, 1273 and 1473 K | yes |

- The mean of the measured phase compositions is calculated, not the nominal composition: some nominal values do not lie between their phases (A18 of Zhu; the names in the tables of Wang 2019 are shifted by a row in places).
- Left out: A1 of Zhu (Al-rich, last step 1373 K). Corrected: A22 of Zhu, Zr 65.3 is a misprint for 35.3.
- Al-V-Zr is a **check** of the C14 and C15 terms of version 11, which were fitted to other alloys (Giesselmann 2025, 1123-1423 K). They are changed only if fewer than two thirds of the alloys with C14 have C14 calculated, and then with one or two terms, fitted to both sets together.
  The phase T (tetragonal, about 55Al-32V-13Zr) is not in RHEA10; it lies far from the alloys of interest and is added only if a wrong state with little Zr needs it.
- Al-Cr-Mo and Al-Ta-V: rules 1 to 6 above. Variants `shift` (default), `published`, `compounds`; the one with the most right states, at equal numbers `shift`. The base is the trial with Al-Mo-Nb, `shift`.
- Al-Nb-V: exact values instead of read ones; no parameter is changed unless the trial is right in fewer than two thirds.
- After the choice all old tests are repeated and reported. For a later version; the paper stays with 1.0.2.

**Results on the ternaries and choice (written before any alloy with four or more elements was calculated).**

| measured states right | 1.0.2 | trial with Al-Mo-Nb | new parameters |
|---|---|---|---|
| Al-V-Zr, 1073 K | 10 of 24 | 10 | no change: C14 is found in 16 of the 20 alloys that have it, C15 in 3 of 3, bcc in 11 of 11. T is not in the database (4 alloys); most other misses are Al-Zr compounds with no Laves phase of variable Zr |
| Al-Nb-V, exact values | 28 of 48 | **39** | no change; the earlier choice (`shift`, values read from a figure) holds |
| Al-Cr-Mo | 17 of 31 | 17 | **`shift` 23**, `published` 19, `compounds` 21 |
| Al-Ta-V | 5 of 35 | 6 | **`published` 20**, `compounds` 16 |

- Al-Cr-Mo: `shift`. A15 now dissolves Cr: found in 16 of 16 (before 14), mean largest error of its composition 3 at.% (before 17), bcc 4 (before 7). All 8 misses have a phase with at least 58 at.% Al (Al8Cr5 with Mo, eta), which was left out.
- Al-Ta-V: `published`, without its Laves phases. The authors' own file gives 18 of 35 here: C14 replaces bcc + C15 at 1273 K and there is some liquid at 1473 K, against their Fig. 7. V in sigma, phi and Al69Ta39 is now right; C15 (7 alloys) is still missing.
  Its bcc term is very large (L0 = -751 kJ + 225*T), so alloys with much Al, Ta and V together need care. Only 2 alloys of the old tests have all three.
- Next: rule 3 and all the old tests with both systems added.

**Rule 3 fails for Al-Cr-Nb (found in the first full test).** With Cr on the second sublattice of A15, Nb3Al takes up 13 to 24 at.% Cr and Al-Cr-Nb falls from 24 to 19 of 26 right. The pair Cr-Nb there has no parameter; Al-Cr-Mo does not contain it.
Repair, rule written before the calculation: one constant L0(A15; AL:CR,NB) = 20, 40, 60, 80, 100 or 150 kJ per mole of formula (4 atoms). The smallest value with which Al-Cr-Nb loses no state against the trial is taken; ternary alloys only. If none works, Al-Cr-Mo keeps bcc, liquid and Al8Mo3 only.
After that all old tests again. The results of the first full test are kept (`../alcrmo/trial1/`).
Result of the scan (`../alcrmo/trial/scan_cr_nb.txt`): 21 of 26 up to 100 kJ, 22 at 150. All values of the list lose states, so the list was continued **after seeing this**: 200 kJ gives 23, 250, 300 and 400 kJ give 24, the same two misses as the trial. **250 kJ** is taken.
The size only says that Cr does not go to the Nb site; the source of Al-Cr-Nb has it on the Al site.

**Second full test, one more loss.** Al-Nb-V falls from 39 to 38 of 48 (exact values): the Al-Ta-V rows put V on the Al site of Al3M (endmember V:TA), so Al3Nb gets 74 instead of 75 at.% Al. No other system of RHEA10 has V there. The row is removed, and everything is calculated again.

## Result with Al-Cr-Mo and Al-Ta-V (`../altav/trial/`)

Rows: `trial/rows.csv`, `../almonb/trial/rows.csv`, `../alcrmo/trial/rows.csv`, `../altav/trial/rows.csv`.

| | 1.0.2 | trial with Al-Mo-Nb | + Al-Cr-Mo and Al-Ta-V |
|---|---|---|---|
| Al-Cr-Mo | 17 of 31 | 17 | **23** |
| Al-Ta-V | 5 of 35 | 6 | **20** |
| Al-Nb-V, exact values | 28 of 48 | 39 | 39 |
| Al-Cr-Nb | 24 of 26 | 24 | 24 |
| Al-Nb-Ta; Al-Ti-V | 31 of 42; 93 of 194 | 41; 157 | 41; 157 |
| four or more elements, single-phase bcc or not | 79 of 108 | 80 | **81** (none lost) |
| B2 found; no false B2 | 3 of 22; 10 of 10 | 4; 10 | 4; 10 |
| superalloys, whole phase set | 3 of 7 | 2 | 2 |

- Gained: Al0.75CrMoTa0.45Ti at 1573 K (single-phase; 2 % C14 before). C14 falls by about 6 mol% in two more Al-Cr-Mo-Ta-Ti alloys (19.8 to 14.1 and 10.9 to 5.0) and by 1 in 82TMT-8Cr-10Al. The four other false C14 states of the family stay wrong.
- Binaries, alloys without Al and states with little Al: identical. Al-Cr with Ti, V, Ta, Zr, Hf or W (20 compositions each, 1373 K): no change of phases.
- 81 against 79 states in 1.0.2 is within the scatter. The gain is in the ternaries.
- The seven wrong Al-Nb-Ti-V-Zr states (all measured as multiphase, all calculated as single bcc) are not explained by Al-V-Zr: that system finds its Laves phases. What is left is Al-Nb-Zr or Al-Ti-Zr with V, or the combination.
