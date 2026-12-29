# Sources for the Al ternaries that RHEA10 does not have yet (search of 2026-12-29)

RHEA10 has a ternary bcc term for 8 of the 36 possible systems Al + two metals. Three alloy families give 19 of the 29 wrong answers in the single-phase test (`../pooled_v11.csv`):
Al-Nb-Ti-V-Zr (7), Al-Ta-Zr with Ti (7), Al-Cr-Mo-Ta-Ti (5). Titles, journals and DOIs come from Crossref, OpenAlex and the search results. **None of the papers marked "ask" has been read.** No parameter was changed.

| System | Source | Access |
|---|---|---|
| Al-Ti-V | Lindahl et al., Calphad 51 (2015) 75, doi:10.1016/j.calphad.2015.07.002; the supplement has the file `AlTiV.TDB` (list of avdwgroup.engin.brown.edu) | ask |
| Al-Ti-V | Lu et al., Metall. Mater. Trans. A 45 (2014), doi:10.1007/s11661-014-2317-y; file at NIMS (cpddb), login needed | ask |
| Al-Ti-V | MatCalc `mc_ti_v2.03.tdb` (Povoden-Karadeniz, open, ODbL): L(bcc; Al,Ti,V) = -40000, +20*T, -40000 | read |
| Al-Nb-V | dos Santos et al., Calphad 74 (2021) 102321, doi:10.1016/j.calphad.2021.102321; thesis in Portuguese, teses.usp.br, tde-21062022-092931 (no connection) | ask |
| Al-Nb-V, measured | Wang et al., J. Phase Equilib. Diffus. (2019), doi:10.1007/s11669-019-00737-9: 1100 and 1200 °C | ask |
| Al-V-Zr | no assessment found; measured: Zhu et al. (2018), doi:10.1007/s11661-018-4532-4 (800 °C), Barros et al., Calphad 84 (2024) 102663, doi:10.1016/j.calphad.2024.102663 (liquidus, with a thermodynamic extrapolation) | ask |
| Al-Cr-Mo | Wang et al., J. Phase Equilib. Diffus. (2023), doi:10.1007/s11669-023-01076-6: experiment and description | ask |
| Al-Nb-Ta | Wu et al., Calphad (2026), doi:10.1016/j.calphad.2026.102987: experiment and assessment | ask |
| Al-Mo-Nb | Oh and Lee, Calphad (2026), doi:10.1016/j.calphad.2026.102919: assessment | ask |
| Al-Cr-V | Wang et al., Calphad (2023), doi:10.1016/j.calphad.2023.102579: Al-V and Al-Cr-V | ask |
| Al-Ta-V | Wang et al., J. Phase Equilib. Diffus. (2024), doi:10.1007/s11669-024-01102-1: experiment and assessment | ask |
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
