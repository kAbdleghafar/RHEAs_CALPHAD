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
