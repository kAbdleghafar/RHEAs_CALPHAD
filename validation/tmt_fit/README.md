# Effect of the Ti–Mo–Ta ternary (bcc L0 = +20000) on RHEA9

The parameter was fitted in `build/tmt_fit/`.

- `mpea_ascast_9el_calphad_noTMT.csv`: the as-cast screen before the ternary.
- `../mpea_ascast_9el_calphad.csv`: the as-cast screen now. Only the 17 alloys that contain
  Ti, Mo and Ta were rerun; the parameter is zero elsewhere.
  - Their BCC solvus moves by −55 to +36 K (bisection tolerance 5 K).
  - No single-BCC prediction changes.
  - Accuracy, recalls and AUC in `../ascast_validation.md` are unchanged.
- `equiatomic_after_tmt.csv`: the six equiatomic alloys. Compare with
  `../mota_refit/equiatomic_after_refit.csv` (RHEA9 before the ternary).

| alloy | BCC solvus before (K) | after (K) |
|---|---|---|
| HfMoNbTaTiZr | 1481 | 1475 |
| HfMoTaTiZr | 1523 | 1542 |
| HfMoNbTaTi | 1155 | 1145 |
| HfNbTaTiZr, HfMoNbTiZr, HfMoNbTaZr | unchanged (no Ti–Mo–Ta) | |
