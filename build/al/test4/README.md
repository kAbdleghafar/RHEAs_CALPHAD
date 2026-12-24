# Fourth test: blind test of version 10

Rules written before the search for the alloys. The database is frozen (version 10, commit 5bcc7c7) and is not changed because of this test, whatever the result. The study first planned for it (Al-Ti-Nb-Zr-Ta, 2026) turned out to be
test A of `../test`, already used, and is not part of it.

## Which alloys

All alloys found that fulfil every point; none is left out because of its result. Alloys that are found but left out are listed in `left_out.csv` with the reason.

1. Al (at least 2 at.%) and at least three of Cr, Hf, Mo, Nb, Ta, Ti, V, W, Zr; other elements together not more than 0.5 at.% (O, N, C as impurities allowed, reported if given).
2. Annealed at a known temperature of at least 1073 K for at least 5 h. As-cast states are not used.
3. Phases found with diffraction (XRD, TEM or EBSD), in an open source or an abstract that gives the phases, the composition, the temperature and the time.
4. Never calculated with any version of RHEA10 and not used for a parameter: a composition within 1 at.% of every element of an alloy in `../test`, `../test2`, `../test3` counts as seen, unless the annealing temperature differs by 100 K or more; such rows are marked `related` and reported on their own.

## Questions, scored for each alloy and temperature (a calculated phase counts from 1 mol% on)

1. **single**: only one phase of bcc type (bcc or B2) or more than that.
2. **B2**: B2 (site-fraction difference > 0.05) present or not. Scored only if the authors examined order (superlattice reflections by XRD, TEM or APT). If the sample was not quenched, the row is marked `cooled` and B2 is reported on its own, because order can form on cooling.
3. **AlZr** (compound with Al and Zr as main elements), 4. **sigma**, 5. **Laves** (any type), 6. **A15**: present or not.
7. **bcc_pair**: two phases of bcc type or not; scored only if the authors examined it by TEM or if two bcc phases are seen by XRD or SEM.
8. **whole**: all scored questions right and no other calculated phase; a measured phase that is not covered by 3 to 6 has to be calculated too (named in `alloys.csv`, column `other`).

Questions the source does not answer stay empty and are not counted. Also reported: the scores of a "always the most frequent answer" guess for each question, and the difference of phase compositions where they are measured.

Calculation: nominal composition unless a measured one is given; `run4.py` (as `../test3/run3.py`), database file of commit 5bcc7c7. One run; no parameter, limit or rule is changed after it.

## The alloys (chosen, entered and committed before the calculation)

19 rows, `alloys.csv` (answers), `phases.csv` (phase compositions), `seen.csv` (from `seen.py`: 14 new, 4 related, 1 seen), `left_out.csv`.

| Key | Source | Rows |
|---|---|---|
| Yur16 | N.Yu. Yurchenko et al., Metals 6 (2016) 298, doi:10.3390/met6120298, CC BY 4.0 | AlxNbTiVZr, x = 0.5, 1, 1.5; 24 h at 1473 K, then 100 h at 1273 or 1073 K |
| Cas25 | M. Casas-Luna et al., J. Mater. Res. Technol. 39 (2025) 1679, arXiv:2510.08417 | four Al-Mo-Nb-Ti-Zr alloys, 24 h at 1473 K, water quench |
| Koz24 | J. Kozlík et al., Metall. Mater. Trans. A (2024), doi:10.1007/s11661-024-07368-x, arXiv:2409.20119 | AlMoNbTiV, AlNbTaTiZr, AlCrMoNbTi, 168 h at 1673 K, furnace cooled |
| Man23 | A.E. Mann et al., Adv. Eng. Mater. (2023) 2201614, doi:10.1002/adem.202201614 (OSTI 1962467) | three AlxCrMoTayTi alloys, 24 h at 1573 K, cooled at 30 K/min |

Details fixed before the run, where the rules above leave room: phases that the authors assign to the cooling are not counted; the "Zr2Al type" phase of Yur16 (17-39 at.% Al, 32-41 at.% Zr) counts as AlZr and "AlNb2 type" as sigma; AlZr is
left empty for alloys without Zr; the Al-Nb-Zr phase tau1 counts as AlZr; B2 is scored in only two rows, because the other authors did not examine order; bcc_pair is empty in all rows.

The blindness is that of the database (frozen before the search) and of the alloys (never calculated). The measured phases were read when the table was made, before the run.

# Result (one run, database of 5bcc7c7, nothing adjusted)

`v10_result.csv`, `v10_score.txt`, `v10_result_compositions.csv`.

| | single | B2 | AlZr | sigma | Laves | A15 | **whole** |
|---|---|---|---|---|---|---|---|
| **new alloys (the blind test), 14** | 9 of 14 | 0 of 1 | 6 of 11 | 12 of 14 | 5 of 14 | 13 of 14 | **2 of 14** |
| always the most frequent answer | 12 of 14 | 1 of 1 | 9 of 11 | 12 of 14 | 10 of 14 | 14 of 14 | |
| related, 4 | 4 of 4 | 0 of 1 | 2 of 2 | 4 of 4 | 2 of 4 | 4 of 4 | 2 of 4 |
| seen, 1 | 0 of 1 | | 0 of 1 | 1 of 1 | 0 of 1 | 1 of 1 | 0 of 1 |

- **The blind test is not passed.** For no question is version 10 better than always giving the most frequent answer.
- **By alloy family (all 19 rows):** without Zr 4 of 5 whole phase sets right (Al-Mo-Nb-Ti-V, Al-Cr-Mo-Nb-Ti, two of three Al-Cr-Mo-Ta-Ti); with Zr 0 of 14.
- **Main error:** the Laves phase in alloys with Al, Zr and V or Mo, measured in 11 rows and calculated in none.
- The phases that are found have the right kind of composition: bcc 4.0 at.% (10 of 10), Al-Zr phase 5.3 at.% (6 of 10), mean absolute difference per element.
- One B2 question for quenched material: 10Al15Mo10Nb35Ti30Zr is B2 at 1473 K by TEM, calculated as disordered. One row says little; the test does not answer how good B2 is.

Diagnosis after the scores (`gap4.py`, `v10_gap.txt`; nothing was changed): distance of the missing phases from stability, J/mol of atoms.

| Phase | Distance |
|---|---|
| Laves, Al-Nb-Ti-V-Zr (9 rows) | 1000 to 3900 |
| Laves, Al-Mo-Nb-Ti-Zr (2 rows) | 3900 and 4700; there is no parameter for Al and Mo together on the Laves sites next to Zr |
| Al-Zr phase | 0, 90, 170, 580 and 4000 |
| sigma, Al1.5NbTiVZr | 820 and 850 |

So the misses are gaps of the database, not of the search for the equilibrium. The Laves phase of Al-V-Zr was already listed as a known gap (`../test/README.md`); the one of Al-Mo-Zr is new. Any later version that changes them makes this test not blind.

Limits: 9 of the 19 rows are one alloy series of one paper, so the rows are not independent; the four papers are those with full text that could be reached; oxygen (0.8 to 1.4 at.% in the alloys of Cas25) helps the Al-Zr phase and is not in the database.

# Version 11 on the same alloys (not blind; run after the freeze, commit 29c6dbd)

`v11_result.csv`, `v11_score.txt`, `v11_gap.txt`. **All scores are the same as with version 10: 2 of 14.** The Laves phase is closer to stability in all 11 rows, but in none stable. Distance, J/mol of atoms:

| Alloy | version 10 | version 11 |
|---|---|---|
| Al0.5NbTiVZr, 1073 / 1273 / 1473 K | 985 / 1794 / 3891 | 439 / 1195 / 2976 |
| AlNbTiVZr | 2786 / 2220 / 1767 | 2177 / 1584 / 1165 |
| Al1.5NbTiVZr | 1614 / 1452 / 1293 | 1299 / 724 / 453 |
| 20Al15Mo15Nb25Ti25Zr, 1473 K | 3946 | 2524 |
| 20Al20Mo10Nb20Ti30Zr, 1473 K | 4733 | 1824 |

The ternary terms were a part of the gap and not all of it. What is left comes from the phases with Nb and Ti (bcc against Laves) and is not fitted to these alloys.
