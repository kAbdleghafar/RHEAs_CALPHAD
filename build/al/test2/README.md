# Second blind test of RHEA10: Ta–Nb–Mo–Cr–Ti–Al alloys

Rules and measured data written and committed before the first calculation. Database: version 3 (commit 29ce4e3), unchanged. None of these alloys was used to choose a parameter; no parameter will be changed
for the scores reported here.
Known limits of the database, written down beforehand: Al–Mo, Al–Ta and Al–V have no B2 ordering energy of their own (order comes from Al–Ti, Al–Nb and Al–Cr); Al–Cr–Mo, Al–Mo–Ti, Al–Cr–Ta and Al–Mo–Ta have no
ternary parameters. The ordering temperatures are therefore expected to be too low.

## Sources

| Key | Source | Alloys |
|---|---|---|
| Lau21 | S. Laube et al., Acta Mater. 218 (2021) 117217, doi:10.1016/j.actamat.2021.117217 (KITopen 1000137021) | 82(TaMoTi)-8Cr-10Al, 77(TaMoTi)-8Cr-15Al |
| Lau22 | S. Laube et al., Sci. Technol. Adv. Mater. 23 (2022) 692, doi:10.1080/14686996.2022.2132118, CC BY 4.0 | 82(TaMoTi)-8Cr-10Al |
| KIT26 | Doctoral thesis, Karlsruhe, 2026, doi:10.5445/IR/1000197642 | 82(TaMoTi)-8Cr-10Al |
| Rad26 | A. Radi et al., Scr. Mater. 289 (2027) 117681, doi:10.1016/j.scriptamat.2026.117681, CC BY 4.0 | (50-x)Ti-20Mo-15Ta-15Cr-xAl |
| Mue20 | F. Müller et al., J. Alloys Compd. 842 (2020) 155726, doi:10.1016/j.jallcom.2020.155726 (KITopen 1000119918) | TaMoCrTiAl, NbMoCrTiAl |
| Man22 | A.E. Mann, J.W. Newkirk, Adv. Eng. Mater. (2022) 2201449, doi:10.1002/adem.202201449 (OSTI 1925158) | AlCrMoTaTi, Al0.75CrMoTaTi, AlCrMoTa0.75Ti |
| Lau20 | S. Laube et al., J. Alloys Compd. 823 (2020) 153805, doi:10.1016/j.jallcom.2020.153805 (KITopen 1000104833) | MoCrTi-xAl |
| Che19 | H. Chen et al., Acta Mater. 176 (2019) 123, doi:10.1016/j.actamat.2019.07.001 (KITopen 1000096283) | MoCrTiAl, NbMoCrTiAl, NbMoTiAl, TaMoCrTiAl |
| Kha25 | K. Khanchych et al., Adv. Eng. Mater. (2025) 2500527, doi:10.1002/adem.202500527, CC BY 4.0 | four Ta–Mo–Ti–5Cr–Al alloys |

MoCrTiAl, NbMoCrTiAl and NbMoTiAl were calculated before at one other temperature each (test C: 1473, 1573, 1773 K; single phase or not). They are marked `seen` and the scores are also given without them.

## E1. Phases after annealing (`phases_measured.csv`)

- Measured composition of the paper, annealing temperature, all phases, `robust_eq` of `../test/robust.py`. A phase counts from 1 mol% on.
- Scored: (1) `two_bcc`: two bcc phases (ordered or not) or one; (2) `B2`: a bcc phase with a site-fraction difference > 0.05; (3) `laves`: C14, C15 or C36; (4) `a15`; (5) any other phase must be absent;
  whole = all scored entries of the row and no other phase.
- Empty = not scored. `B2` is left empty where the temperature is above or near the ordering temperature or where order could have formed on cooling. `laves` is left empty where only traces at grain boundaries
  are mentioned without an amount, or where the annealing lasted 30 min. Laves phase reported as below 1 vol.% counts as absent. TiN is ignored (no N in the database).
- Rows at 973 K are left out (small amounts after 800 h, not in equilibrium).
- Reported without a score: amount of B2 (vol.% against mol%).

## E2. Ordering temperature (`ordering_measured.csv`)

- Measured: lambda-shaped DSC peak. Calculated: temperature at which the disordered bcc phase **at the composition of the alloy** becomes unstable against B2 order (`ordering.py`: lowest eigenvalue of the second
  derivative of G with respect to the ordering variables = 0).
- Reported: mean difference, mean absolute difference, number within 100 K, and whether the order of the alloys is right (rank correlation). Rows with `certain` = 0 (single peaks that the authors cannot assign)
  are reported but not counted. Alloys without a transition above 573 K count as right if the calculated value is below 873 K.

## E3. Compositions of bcc and B2 (`phases_measured.csv`, atom probe, 1073 K, 1000 h)

- 8Al and 10Al of Rad26: mean absolute difference of the compositions of A2 and B2, if both are found.

# Results (blind; database version 3, commit 29ce4e3; rules commit d619da7)

`phases_result.csv`, `phases_score.txt`, `ordering_result.csv`, `ordering_result.txt`. Nothing was changed after the first run.

| E1, 30 rows | right | answer "always one disordered bcc phase" |
|---|---|---|
| one or two bcc phases | 16 of 23 | 15 of 23 |
| B2 present or not | 5 of 13 | 3 of 13 |
| Laves phase present or not | 11 of 21 | 14 of 21 |
| A15 present or not | 28 of 30 | 28 of 30 |
| no other phase | 30 of 30 | 30 of 30 |
| **whole phase set** | **12 of 30** | **15 of 30** |

Without the alloys seen before: 12 of 28. 11 of the 12 correct rows are single-phase bcc at 1343 K and above. **For this alloy family the database is not better than the trivial answer.**

| E2, ordering temperature | measured, K | calculated, K |
|---|---|---|
| MoCrTiAl | 1263 | 1322 |
| MoCrTi-15Al | 1238 | 1227 |
| MoCrTi-10Al | 1133 | 1161 |
| NbMoCrTiAl | 1303 | 1202 |
| NbMoTiAl | 1537 | 1222 |
| TaMoCrTiAl | 1382 | 1130 |
| 40Ti-20Mo-15Ta-15Cr-10Al | 1238 | 1094 |
| 16Ta-33Mo-33Ti-5Cr-13Al | 1445 | 947 |
| 82TMT-5Cr-13Al | 1457 | 908 |
| 77TMT-8Cr-15Al | 1428 | 888 |

Mean difference −233 K, mean absolute 250 K, 3 of 10 within 100 K, rank correlation −0.36; 1 of 2 alloys without a transition right. **The three Mo–Cr–Ti–Al alloys without Nb and Ta are within 60 K; with Nb
and above all with Ta the values are 100 to 550 K too low.** E3 cannot be evaluated: at 1073 K the calculation gives Laves phase in place of B2 in both alloys.

## Causes (found afterwards, by calculation only)

1. **Order.** In 77TMT-8Cr-15Al the replacement of Ta by Mo leaves the calculated ordering temperature unchanged (888 K); replacing Ta by Cr or Ti gives 1216 and 1178 K. Mo and Ta only dilute the order.
   Measured B2 is Ti(Al,Cr,Mo): Mo shares the site of Al (Rad26). The terms for this, L(B2; Al,Mo:Ti) and L(B2; Al,Ta:Ti), are missing. The same term for Cr exists (Al–Cr–Ti, 2015), and there the values are right.
   Our earlier conclusion "Mo, Ta: B2 is not favoured in DFT, no parameter" looked only at the pairs Al–Mo and Al–Ta and missed the ternary B2.
2. **Laves phase with Ta.** Missing at 1573 K (AlCrMoTaTi and variants), too much at 1073 K in the Ti-rich alloys (18 to 20 % against below 1 %). Al–Cr–Ta has no ternary term; the same gap in Al–Cr–Nb was closed in
   version 3. The alloys with little Al show that a part of the excess at 1073 K does not come from Al.
3. **A15** in NbMoCrTiAl (27 % at 1273 K) is missing; Al–Mo–Nb has no ternary term.

This test is now used: a later version that corrects these points needs other alloys for a blind score.

# Version 4 (Al–Mo–Ti and Al–Ta–Ti with their ordering terms), **not blind**

Database of commit 0278bdf, frozen before the recalculation; parameters are published values (`../almoti_altati/README.md`), nothing was adjusted to these alloys. Files `v4_*`.

| Ordering temperature, 10 alloys | version 3 | version 4 |
|---|---|---|
| mean difference | −233 K | −132 K |
| mean absolute difference | 250 K | 170 K |
| within 100 K | 3 | 6 |
| rank correlation | −0.36 | −0.21 |

| Phases, 30 rows | version 3 | version 4 |
|---|---|---|
| one or two bcc phases | 16 of 23 | 15 of 23 |
| B2 | 5 of 13 | 6 of 13 |
| Laves | 11 of 21 | 11 of 21 |
| A15 | 28 of 30 | 28 of 30 |
| whole phase set | 12 of 30 | 12 of 30 |

- Ta now orders on the Ti side instead of only diluting: TaMoCrTiAl 1130 → 1286 K (measured 1382), 40Ti-20Mo-15Ta-15Cr-10Al 1094 → 1183 K (1238).
- The (TaMoTi)-rich alloys with 5–8 % Cr stay about 340 K too low, and NbMoTiAl 262 K. The order of the alloys is still not right. The two alloys without a transition (3 and 5 % Al) are now both calculated above 873 K.
- Phases do not improve: cause 2 (Laves phases with Ta, no Al–Cr–Ta term) is untouched and now the main error at 1073 K.

# Version 5 (Al–Cr–Ta of Xia et al. 2024; not blind)

`v5_phases_result.csv`, `v5_phases_score.txt`, `v5_ordering_result.*`.

| | version 4 | version 5 |
|---|---|---|
| Laves phase present or not | 11 of 21 | **15 of 21** |
| two bcc phases | 15 of 23 | 15 of 23 |
| B2 | 6 of 13 | 5 of 13 |
| A15 | 28 of 30 | 28 of 30 |
| whole | 12 of 30 | 15 of 30 |
| ordering temperature, mean / mean absolute difference | −132 / 170 K | −132 / 170 K (it does not depend on Al–Cr–Ta) |

- Right now: the Laves phase in AlCrMoTaTi, Al0.75CrMoTaTi and AlCrMoTa0.75Ti at 1573 K and in TaMoCrTiAl at 1273 K. The Laves phase is now the measured hexagonal type (C14) in place of C15.
- **Not visible in the score:** in 82TMT-8Cr-10Al and 77TMT-8Cr-15Al version 5 gives 2 to 13 % Laves at 1073–1473 K (version 4: 0 to 8 %). The source does not say whether a Laves phase was present, so this question is not scored. If there was none,
  the states at 1343 and 1473 K that count as right (three rows) are wrong, and "whole" is 12 of 30, no better than version 4.
- Still too much Laves phase at 1073 and 1273 K in the alloys with 15 at.% Cr and 15 at.% Ta (six rows), slightly more than in version 4.

# Versions 6 and 7 (not blind)

All scores and ordering temperatures are those of version 5 (`v6_*`, `v7_*`). None of these alloys contains Zr.
