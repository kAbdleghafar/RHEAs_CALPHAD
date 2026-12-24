# Fifth test: blind test of version 11

Rules written before version 11 is frozen and before the three papers are opened (supplied by the user on 2026-12-24; only titles and abstracts are known):

| Key | Source |
|---|---|
| Wen21 | Metals 11 (2021) 514, doi:10.3390/met11030514 (TiNbTa0.5ZrAlx) |
| Tan22 | Metals 12 (2022) 932, doi:10.3390/met12060932 (AlNbZrTix) |
| Whi20 | Materialia 13 (2020) 100858, doi:10.1016/j.mtla.2020.100858 |

1. Which alloys, which questions, scoring and calculation: as in `../test4/README.md`. All alloys and temperatures of the three papers that fulfil its points 1 to 3 are used; those left out are listed with the reason.
2. "Seen" (point 4 there) is checked against `../test`, `../test2`, `../test3`, `../test4` and the ternary alloys used for fits.
3. If a paper has only as-cast states, they are entered in a table of their own (`ascast`), calculated 10, 50 and 100 K below the solidus as in the earlier as-cast tests (`../test/run_phases.py`; a phase counts if it is there at 50 K), and never mixed with the annealed ones.
4. Order: version 11 frozen and committed; papers read; alloys and answers committed; one run of version 11; result written as it is. No parameter, limit or rule is changed after the run.
5. The same alloys are calculated with version 10 as well, to see what version 11 changed. Compared with both: the "always the most frequent answer" guess.
6. **Passed** means: whole phase sets right in at least half of the new annealed alloys, and no question worse than the most frequent answer. Anything less is reported as not passed.
7. The phase AlMo4Zr9 (new in version 11) counts as "other", not as AlZr.
