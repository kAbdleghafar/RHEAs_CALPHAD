# Al–Ti–V

Source: B. Lindahl et al., Calphad 51 (2015) 75–88 and its database AlTiV.TDB (not stored here).

- `digitise.py`, `boundaries.csv`: 97 measured points on the boundaries of the one-phase fields at 1073, 1173 and 1473 K (Ahmed & Flower; Maeda), read by eye from Fig. 10, about 1 at.%.
- `check.py`: each point gives two states, 4 at.% inside the field (must be one phase) and 4 at.% outside (more than one).
- `make_rows.py`: V in TiAl and Ti3Al and Ti in Al8V5 from the source (DFT there). RHEA10 1.0.2 had no V in TiAl and Ti3Al.
- The source has no ternary term in bcc, and its other Al–V and Ti–V are not used here.
- Fitted, two constants (`fitted.csv`, `G_TIAL`): b = L0 = L1 = L2 of bcc (Al,Ti,V); g = shift of G(TiAl; AlV) and G(TiAl; VAl). Chosen on 1173 and 1473 K; 1073 K was kept out.

| b, g (kJ/mol) | 1173 and 1473 K, of 116 | 1073 K (check), of 78 |
|---|---|---|
| RHEA10 1.0.2 | 49 | 44 |
| 0, 0 (published values only) | 69 | 56 |
| 20, 0 | 84 | 61 |
| 20, −4 | 90 | 59 |
| 30, 0 | 88 | 64 |
| **30, −4** | **93** | **64** |
| 40, 0 | 92 | 62 |
| 40, −6 | 90 | 61 |
| 40, −12 | 73 | 57 |
| 80, 0 | 66 | 52 |

Not solved: Al8V5 with 5 to 12 at.% Ti at 1473 K (0 of 3), and at Ti-rich compositions bcc is still too stable by a few at.%.
