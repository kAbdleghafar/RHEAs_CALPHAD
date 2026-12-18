# Effect of the Mo–Ta refit on RHEA9

The Mo–Ta refit is in `build/mota_refit/`. All files here use the refitted Mo–Ti.

| file | contents |
|---|---|
| `equiatomic_after_refit.csv` | Six equiatomic Hf–Mo–Nb–Ta–Ti–Zr alloys, released RHEA9 (refitted Mo–Ta). |
| `equiatomic_KaufmanMoTa.csv` | The same alloys with Kaufman 1991 Mo–Ta. |
| `mpea_ascast_9el_calphad_TurchiMoTa.csv` | The 62 as-cast alloys with Turchi 2005 Mo–Ta (the version before this refit). |

The Turchi equiatomic results are in `../timo_refit/equiatomic_after_refit.csv`. The released
as-cast results are `../mpea_ascast_9el_calphad.csv` and `../ascast_validation.md`.

BCC solvus (K), Turchi / refit / Kaufman Mo–Ta:
- HfMoNbTaTiZr: 1733 / 1481 / 1336
- HfMoTaTiZr: 1989 / 1523 / 1288
- HfMoNbTaZr: 2008 / 1745 / 1592
- HfMoNbTaTi: 1305 / 1155 / 1095

As-cast results:
- Single-BCC recall: 47/50 with Turchi, 49/50 with the refit.
- Multiphase recall: 3/12 for both.
- ROC AUC of the solvus/solidus ratio: 0.69 → 0.72 overall, 0.48 → 0.52 within six elements.
