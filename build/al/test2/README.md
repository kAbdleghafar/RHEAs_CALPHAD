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
