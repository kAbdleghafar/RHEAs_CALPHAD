# Third test: Whitfield et al. (2021) and Soni et al. (2020)

Rules, measured values and scripts were written before any calculation of these alloys with version 5, and before version 5 exists. No parameter is fitted to them.

## Sources

- T.E. Whitfield et al., J. Alloys Compd. 857 (2021) 157583, doi:10.1016/j.jallcom.2020.157583. AlNbTa0.5TiZr0.5 and AlMo0.5NbTa0.5TiZr0.5, 1000 h at 1473, 1273 and 1073 K, ice-water quench, phases by TEM diffraction, compositions by EDX.
- V. Soni et al., Materialia 9 (2020) 100569, doi:10.1016/j.mtla.2019.100569. Al10Nb15Ta5Ti30Zr40, 24 h at 1373 K (water quench), then 24 h at 1023 K or 72 h at 873 K; phases by XRD, TEM and SEM.

`alloys.csv`: composition, temperature and the measured answer to each question (empty = not scored). `phases.csv`: measured phase compositions, at.%.

**Seen before (`seen` = 1):** AlMo0.5NbTa0.5TiZr0.5 was calculated in test D at 1473 and 1073 K with a nominal composition; all three of its rows are marked. AlNbTa0.5TiZr0.5 and Al10Nb15Ta5Ti30Zr40 were
never calculated with RHEA10. The new test is these two alloys, six rows. The scores are given with and without the seen alloy.

## Overall compositions

The papers do not give a measured overall composition for the first two alloys. AlNbTa0.5TiZr0.5: the grains of the annealed alloy (Al–Zr phase below 1 %). AlMo0.5NbTa0.5TiZr0.5: 92 % grains + 8 % Al–Zr phase
(measured amount and compositions of the annealed alloy). Al10Nb15Ta5Ti30Zr40: EPMA of the annealed alloy.

## Questions, for each alloy and temperature (a phase counts from 1 mol% on)

1. **AlZr**: a compound with Al and Zr as main elements present or not (same phase list as test D plus AlZr2).
2. **B2**: a bcc phase with site-fraction difference > 0.05 present or not.
3. **bcc**: a disordered bcc phase present or not.
4. **NbTa_bcc** (alloy of Soni et al.): a second bcc phase rich in Nb + Ta (at least 10 at.% more Nb + Ta than the other bcc phase) present or not.
5. **sigma_like**: sigma phase present or not. The measured phase is orthorhombic with a = 9.96, b = 10.01, c = 5.14 Å, unknown structure; the authors see it as probably related to tetragonal Nb2Al / Ta2Al (sigma).
   RHEA10 has no orthorhombic phase of this kind, so sigma is the closest answer it can give. This assignment is an assumption and is reported as such.
6. **whole**: questions 1–5 all right and no other phase. At 1073 K the authors find a fifth phase in AlNbTa0.5TiZr0.5, hexagonal and rich in Ti and Al, not identified: Ti3Al (D0_19) or Ti3TaAl2 (B8_2)
   is allowed there but not required.

For the alloy of Soni et al. at 1373 and 1023 K the fine mixture of bcc and B2 is not scored (questions 2, 3): whether it exists at temperature or forms on cooling is not known. At 873 K the authors regard the B2
found next to AlZr2 as metastable, so B2 = no.

Also reported: mean absolute difference of the phase compositions (nearest calculated phase of the same kind; for B2/bcc any bcc phase, nearest composition), and the solidus of Al10Nb15Ta5Ti30Zr40, for which no melting
was seen on heating up to 1753 K.

Limits known in advance: 72 h at 873 K is short; the alloys take up O and N, which help the Al–Zr phase and are not in the database.

Scripts: `python run3.py DB.tdb OUT.csv [PART N_PARTS]`, `python score3.py OUT.csv`.

# Result, version 5 (first run, database frozen in commit 41184c5, nothing adjusted)

`v5_result.csv`, `v5_score.txt`. Correct answers:

| | Al–Zr phase | B2 | disordered bcc | second bcc (Nb, Ta) | sigma-like | whole |
|---|---|---|---|---|---|---|
| **new alloys only (the blind test)** | 4 of 6 | 3 of 4 | 2 of 4 | 3 of 3 | 4 of 6 | **2 of 6** |
| all three alloys | 6 of 9 | 4 of 7 | 4 of 7 | 3 of 3 | 7 of 9 | 3 of 9 |

- **Compositions are good where the right phase is found:** Al–Zr phase (D8_8) within 1.7 to 4 at.% (mean absolute difference per element), B2 within 1.4 to 4 at.%.
- **The common error is the temperature:** the phases that should separate from bcc dissolve too early on heating (`solvus3.py`, `v5_solvus.txt`, made after the scores).

| | calculated up to | measured |
|---|---|---|
| Al–Zr phase in AlNbTa0.5TiZr0.5 | 1342 K | 16 % at 1473 K |
| Al–Zr phase in AlMo0.5NbTa0.5TiZr0.5 | 1401 K | 24 % at 1473 K |
| sigma (measured: orthorhombic phase) in AlNbTa0.5TiZr0.5 | 1272 K | present at 1473 K |
| AlZr2 in Al10Nb15Ta5Ti30Zr40 | 938 K | 2 % at 1023 K |

At 1273 K the sigma phase in AlNbTa0.5TiZr0.5 is calculated with 0.5 %, below the limit of 1 %; by the rules this counts as wrong.

- No melting up to 1753 K in Al10Nb15Ta5Ti30Zr40: calculated solidus 1890 K, consistent.
- Possible causes, not tested: bcc with Al slightly too stable (there is no ternary description of Al–Nb–Zr, Al–Ta–Zr and Al–Ti–Zr in the database), metals other than Zr in the Al–Zr phase are estimated, and O and N in the
  real alloys, which stabilise the Al–Zr phase. The measured data must not be used to fit this; these alloys are no longer blind for later versions.

## Diagnosis (after the scores; `gap.py`, `v5_gap.txt`; nothing changed in the database)

Energy distance of the Al–Zr phase (D8_8) from stability against bcc, kJ/mol of atoms (negative: not stable):

| | 1273 K | 1473 K | 1673 K |
|---|---|---|---|
| AlNbTa0.5TiZr0.5 | +0.6 (measured 6 %) | −1.2 (16 %) | −3.3 (below 1 %) |
| AlMo0.5NbTa0.5TiZr0.5 | +1.1 (13 %) | −0.9 (24 %) | −3.3 (8 %) |
| AlMo0.5NbTa0.5TiZr | not calculated | −1.1 (50 %) | −3.2 (13 %) |

The gap is almost the same in the three alloys, so it is one common error of 2 to 3 kJ/mol of atoms, not a scatter. AlZr2 in Al10Nb15Ta5Ti30Zr40 at 1023 K: −1.4 kJ/mol. The energies of the D8_8 endmembers with Nb, Ta, Ti and Hf are from
DFT at 0 K without an entropy term; bcc has no ternary term for Al–Nb–Zr, Al–Ta–Zr and Al–Ti–Zr; O and N are missing. Which of these is responsible has to be decided on the ternary diagrams, **not on these alloys**.

Literature found on 2026-12-24 (none could be downloaded here):

| system | source |
|---|---|
| Al–Nb–Zr | L. Ye et al., J. Alloys Compd. 1080 (2026) 190801, doi:10.1016/j.jallcom.2026.190801: phase equilibria and thermodynamic model |
| Al–Ti–Zr | J. Min. Metall. B (2019), doi:10.2298/JMMB181022039D (open access): assessment; J. Wang et al., Calphad 70 (2020) 101801, doi:10.1016/j.calphad.2020.101801: assessment |
| | Crystals 12 (2022) 1184, doi:10.3390/cryst12091184 (open access): measured sections at 1273–1573 K |
| Al–Ta–Zr | nothing found except handbook data of 1976 |

# Versions 6 and 7 (Al–Nb–Zr and Al–Ti–Zr added; not blind)

Both versions were frozen before these runs (12f0b65, 7a5d93b). Version 6 contained an error in Al–Nb–Zr and is withdrawn (`../alnbzr_altizr/README.md`); its results are kept (`v6_*`). All three alloys, new alloys in brackets:

| | version 5 | version 6 (withdrawn) | version 7 |
|---|---|---|---|
| Al–Zr phase | 6 of 9 (4 of 6) | 9 of 9 (6 of 6) | **9 of 9 (6 of 6)** |
| B2 | 4 of 7 (3 of 4) | 2 of 7 (2 of 4) | **2 of 7 (2 of 4)** |
| disordered bcc | 4 of 7 (2 of 4) | 3 of 7 (1 of 4) | 3 of 7 (1 of 4) |
| second bcc | 3 of 3 | 3 of 3 | 2 of 3 |
| sigma-like | 7 of 9 (4 of 6) | 8 of 9 (5 of 6) | 8 of 9 (5 of 6) |
| whole | 3 of 9 (2 of 6) | 3 of 9 (3 of 6) | 2 of 9 (2 of 6) |

- **The Al–Zr phase no longer dissolves too early.** The gap at 1473 K went from about −1 to +1.0 to +1.7 kJ/mol (`v7_gap.txt`). At 1673 K the phase is still missing in the two alloys with 8 and 13 %, and at 1273 K there is too much of it (21 to 24 %, measured 6 to 13 %).
- **B2 became worse, and version 5 was partly right for the wrong reason** (`b2_matrix.py`, `v7_b2_matrix.txt`). The matrix now loses Al and Zr to the Al–Zr phase, as in the real alloys, and orders only up to 912–1350 K (version 5: 1062–1425 K).
  But at the **measured** B2 compositions of the 1273 and 1473 K states the calculated bcc orders only up to 888–1200 K. So B2 itself is too weak by at least 75 to 385 K, which fits the ordering temperatures of `../test2` (mean −132 K). The missing Al–Zr phase
  had hidden this. Not known: whether the measured B2 existed at 1473 K or formed during the quench.
