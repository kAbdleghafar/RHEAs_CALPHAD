# Al–Nb–V

Source: J.C.P. dos Santos et al., Calphad 74 (2021) 102321, Table 3, version with the Al–V of Kroupa et al. (2017), which is also the Al–V of RHEA10.

- `digitise.py`, `tielines.csv`: 42 measured tie-lines and triangles at 1273, 1373 and 1473 K (Jiao 2005, Wang 2019, dos Santos 2020), read by eye from Fig. 2, about 1 at.%. The middle of each is calculated.
- `make_rows.py`: rows for `../al_ternary_parameters.csv`. Published values, nothing fitted.
- The paper uses other sources for Al–Nb (He, Stein, Palm) and Nb–V (Kumar et al.). Their values are not in the paper (they are in its supplementary file, not available here), so this difference is not corrected.
- `shift`: RHEA10 has a more stable AlV3 in A15; the difference is taken out of the ternary term. `published`: without this.

| tie-lines with the measured phases (of 42) | |
|---|---|
| RHEA10 1.0.2 | 22 |
| `published` | 34 |
| `shift` | **35** |
| `compounds` (without bcc and liquid) | 32 |

The bcc term of the paper makes bcc **more** stable, not less. The gain comes from V in sigma.
