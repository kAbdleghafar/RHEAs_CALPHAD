# RHEA9 against RAPTOR on heat-treated alloys

RAPTOR (Omprakash et al., arXiv:2609.06627 and arXiv:2611.26866; MIT licence, commit 17b5795) is the other open set of databases for these
nine elements. It is built from DFT energies: bcc, hcp and fcc solutions, and ordered compounds at 0 K. It has no liquid and no
high-temperature hexagonal Laves phases. Its files are not copied here.

Both were run on `../annealed/annealed_benchmark.csv` with the same solver and the same rule: single bcc or more than one phase.

| | RHEA9 | RAPTOR |
|---|---|---|
| all scored entries (92) | **81** (0.88) | 73 (0.79) |
| first 45 (42 scored) | 33 (0.79) | **35** (0.83) |
| later 58 (50 scored) | **48** (0.96) | 38 (0.76) |
| single bcc kept | **49/51** | 35/51 |
| multiphase found | 32/41 | **38/41** |

- **RHEA9 is right more often, but not significantly:** right alone in 19 entries, RAPTOR in 11 (exact McNemar test, p = 0.20). 8 of the 19 are Nb–Ti–Zr alloys.
- **They fail in different places.** RAPTOR predicts a second phase too often, RHEA9 misses V-containing second phases. No entry is wrong with both.
- **Check of the procedure:** with the labels of their paper, this run gives the 24 of 29 the authors report, and the same phase fractions where they quote them.
- **Not compared:** the type of the second phase, because RAPTOR's compounds are defined differently.

```
python run_raptor.py <RAPTor clone>/external/Rapid_Phase_Field_Prediction/input/tdb annealed_raptor.csv
python score_raptor.py annealed_raptor.csv comparison.md
```
