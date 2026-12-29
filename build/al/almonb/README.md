# Al–Mo–Nb

Source: S.-H. Oh, B.-J. Lee, Calphad 92 (2026) 102919, doi:10.1016/j.calphad.2026.102919, Table 2. It has no ordering (B2) parameter; the authors treat bcc in this system as disordered.

- `digitise.py`, `tielines.csv`: 36 tie-lines and triangles at 1273 and 1473 K (Wu et al. 2023, as corrected by Oh & Lee) and 22 alloys at 1873 and 2073 K (Hashimoto & Hanamura 1999), read by eye from Fig. 1, about 1 at.%.
- `make_rows.py`: rows for `../al_ternary_parameters.csv`. Published values and a calculated correction, nothing fitted.
- The paper builds on other binaries: Al–Mo of Du et al. (2009; here Cupid et al. 2010) and Mo–Nb of Xiong et al. (2004; here Chevalier 1980). bcc Mo–Nb differs by −30.3 + 0.0268 T kJ/mol. `shift` moves the difference into the ternary terms, `published` leaves it out.
  The Mo–Nb values of Xiong are taken from the open MatCalc file `mc_ti.tdb`, not from the original paper. The file does not name its source; that they are Xiong's is an assumption.

| measured states with the right phases (of 58) | all | 1273 K (18) | 1473 K (18) | 1873 K (11) | 2073 K (11) |
|---|---|---|---|---|---|
| RHEA10 1.0.2 | 11 | 3 | 3 | 3 | 2 |
| `published` | 25 | 12 | 9 | 2 | 2 |
| `compounds` (without bcc, liquid, hcp) | 31 | 14 | 12 | 4 | 1 |
| `shift` | **45** | 16 | 15 | 6 | 8 |

RHEA10 1.0.2 makes bcc too stable here: it has no Mo in sigma and no Nb with Mo in A15, and gives bcc where A15 or sigma was measured. Not all 58 can be right: alloys 41 and 42 (and 50 and 54) have the same composition within 1 at.% and different measured phases.

    python digitise.py
    python make_rows.py shift > rows.csv
    python ../next_ternaries/check.py tielines.csv DB.tdb
