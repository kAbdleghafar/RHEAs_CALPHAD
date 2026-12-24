# Al–Cr–Ta

Source (**24Xia**): X. Xia, C. Shi, N. Li, W. Wang, G. Han, H. Gong, J. Zhang, W. Zhang, J. Alloys Compd. 980 (2024) 173607, doi:10.1016/j.jallcom.2024.173607. Fitted by its authors to the measured sections at 1273 and
1473 K (C.P. Wang et al., J. Phase Equilib. Diffus. 42 (2021) 107) and to 29 as-cast alloys. The paper is not stored here; `parameters_24xia.csv` is a transcription of its Table 2.

1. `make_source.py` rebuilds the authors' database. It uses the same Cr–Ta and Al–Ta binaries as RHEA10 except bcc Al–Ta (−579 there; −60000 + 26 T here, from our DFT) and Al–Cr (13Hu there, 15Wit here).
   Table 2 leaves out five sigma endmembers. They are set to +60 kJ/mol of atoms: with +10 the sigma phase dissolves 24 at.% Cr, with +60 about 12 at.%, as in Figs. 12 and 13 of the paper. One difference to the figures
   remains: the end of the sigma field below 10 at.% Al is smaller in the rebuilt database.
2. `../almoti_altati/make_rows.py 24Xia` writes the ternary parameters with the rules used for the other ternaries. **Nothing is fitted.** Al–Cr parameters of phases that exist in binary Al–Cr are not taken over.
3. C15 and C36 have no Al in 24Xia and keep the DFT interaction (−24 kJ/mol).

## Checks

| | same phases | phase amounts agree |
|---|---|---|
| against the rebuilt database of the authors, 1273 K (`compare_1273K.txt`) | 41 of 45 | 97 % |
| 1473 K (`compare_1473K.txt`) | 43 of 45 | 97 % |

First solid phase of the 29 as-cast alloys (`ascast_24xia.csv`, `primary.txt`): RHEA10 26 of 29, rebuilt database of the authors 28 of 29.

Unchanged: nine Al binaries, B2 in the binaries, 100 random alloys without Al (difference 0), Al–Nb–Ti, Al–Cr–Nb (24 of 26), Al–Cr–Ti (40, 40, 39, 41 of 44), Al–Mo–Ti and Al–Ta–Ti (all numbers of version 4).

## DFT and assessment

At 1273 K version 4 (interaction +56 kJ/mol, a mean over other metals) dissolved 1.5 at.% Al in Cr2Ta; measured are almost 50. The DFT value for C15 has the right sign (−24 kJ/mol). The assessed value for C14 is −202 kJ/mol,
much more negative. The two numbers are not directly comparable: the assessed Cr2Ta is less stable (−9.8 kJ/mol of formula plus entropy) than the DFT one (−38.9), and the fitted parameter has to make up for it.
Energy of the half-filled phase at 0 K, kJ/mol of atoms: DFT C15 −17.1, assessment C14 −26.4.

C14 cells (`../dft/make_laves_c14.py`, comparison only): Al2Ta −19.1 kJ/mol of atoms (assessment −16 at 0 K); L from the cell with Al on 2a −91 kJ/mol of formula. The sign and the strong preference of Al for a part of the
small sites agree with the assessment (−202 kJ/mol); the cell with Al on 6h is in `../dft/laves_al.csv` once it has finished.
