# RHEA9 against RAPTOR on heat-treated alloys

RAPTOR (Omprakash et al., arXiv:2609.06627 and arXiv:2611.26866; MIT licence, commit 17b5795) is the other open set of databases for these
nine elements. It is built from DFT energies: bcc, hcp and fcc solutions, and ordered compounds at 0 K. It has no liquid and no
high-temperature hexagonal Laves phases. Its files are not copied here.

Both were run on `../annealed/annealed_benchmark.csv` with the same solver and the same rule: single bcc or more than one phase.

| | RHEA9 | RAPTOR |
|---|---|---|
| all scored entries (92) | **82** (0.89) | 73 (0.79) |
| first 45 (42 scored) | 33 (0.79) | **35** (0.83) |
| later 58 (50 scored) | **49** (0.98) | 38 (0.76) |
| single bcc kept | **49/51** | 35/51 |
| multiphase found | 33/41 | **38/41** |

- **RHEA9 is right more often, but not significantly:** right alone in 19 entries, RAPTOR in 10 (exact McNemar test, p = 0.14). 8 of the 19 are Nb–Ti–Zr alloys.
- **They fail in different places.** RAPTOR predicts a second phase too often, RHEA9 misses V-containing second phases. No entry is wrong with both.
- **Check of the procedure:** on the 29 alloys of their paper this run gets 24 right, as the authors report, and the main phase fraction agrees within 2 % for the five alloys where they quote it. (HfNbTiVZr is run at the temperatures of the original paper, 100 K above their table.)
- **Entries are not independent:** resampling the 30 alloy systems gives a difference in accuracy of −0.06 to +0.23.
- **Not compared:** the type of the second phase, because RAPTOR's compounds are defined differently.

```
python run_raptor.py <RAPTor clone>/external/Rapid_Phase_Field_Prediction/input/tdb annealed_raptor.csv
python score_raptor.py annealed_raptor.csv comparison.md
```
