# Sensitivity to the estimated Laves cross endmembers (EST_CROSS)

The 33 as-cast alloys of `../mpea_ascast_9el.csv` that contain Cr, V or W were screened
with RHEA9 rebuilt with EST_CROSS = 45000 and 90000 J/mol
(`RHEA9_EST_CROSS=45000 python build/build_rhea9.py ...`) and compared with the committed
database (60000, `../mpea_ascast_9el_calphad.csv`).

| EST_CROSS | max change liquidus | solidus | solvus / BCC window | feasibility class changed | phases at 1273 K changed | first second phase changed |
|---|---|---|---|---|---|---|
| 45000 | 0 K | 21.9 K | 53.1 K | 0 / 33 | 0 / 33 | 0 / 33 |
| 90000 | 0 K | 21.9 K | 43.7 K | 0 / 33 | 0 / 33 | 1 / 33 |

7 (45000) and 6 (90000) alloys change by more than 10 K, all Cr- or V-containing
Laves formers. The changes are of the order of the ±35 K numerical uncertainty of the solvus.
