# Sensitivity to the estimated Laves cross endmembers (EST_CROSS)

83 of the 155 Laves endmembers of RHEA9 are estimates. Those for pairs without such a Laves phase are set to 60000 J/mol of formula units
above the elements. This test rebuilds the final database with other values and compares the results.

## Binaries: which values are allowed?

| EST_CROSS | binaries with a false Laves phase |
|---|---|
| 15000 | 6: Cr–W, Hf–Nb, Hf–Ta, Hf–V, Ta–Zr, Ti–W |
| 30000 | 4: Cr–W, Hf–Nb, Ta–Zr, Ti–W |
| 45000 | none |
| **60000 (used)** | none |
| 90000 | none |

## Alloys (`comparison.txt`)

| | 45000 | 60000 (used) | 90000 |
|---|---|---|---|
| 33 as-cast Cr/V/W alloys: largest change of solidus / solvus | 19 / 34 K | – | 19 / 25 K |
| as cast: class changed | 0 | – | 0 |
| 92 heat-treated entries: class right | 83 | 81 | 81 |
| 92 heat-treated entries: phase type right (of 41) | 19 | 17 | 17 |
| heat-treated: largest solvus change | 33 K | – | 34 K |

- **The choice matters little.** No boundary moves by more than 34 K, so only alloys close to their solvus are affected.
- **45000 scores slightly better** because CrNbTiW (1673 K) and Ti20.2V19.0Cr20.2Nb19.9Ta20.8 (1473 K), both about 22 K above their solvus, get the reported Laves phase. RHEA9 is not changed for that: the value is set by the binaries, not by the benchmark.

## Run

```
RHEA9_EST_CROSS=45000 python build/build_rhea9.py build/sgte_sources build/harmonised est45000.tdb
python calphad_screen.py <the 33 alloys> crvw_est45000_calphad.csv --tdb est45000.tdb
python validation/annealed/run_annealed.py est45000.tdb annealed_est45000.csv
python compare.py > comparison.txt
```
