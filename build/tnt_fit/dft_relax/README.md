# Ti0.5Nb0.5 in PBE: why the two DFT sets disagree on Ti–Nb–Ta

The two DFT sets give different Ti–Nb–Ta ternary excesses: ML_RHEAs (PBEsol) about 0, Marker
et al. 2018 (PBE) −52 kJ/mol (`../README.md`). Marker's Ti–Nb binary has a hump: relative to bcc
Ti it is +2.1, **+4.9** and −0.7 kJ/mol at x_Ti = 0.75, 0.5 and 0.25. ML_RHEAs's Ti–Nb curve is
smooth. Leaving out Marker's Ti0.5Nb0.5 point alone moves their ternary from −52 ± 36 to
−24 ± 5 kJ/mol.

Marker et al. relaxed each cell with one of three schemes, keeping whichever stayed bcc:
volume only; volume and shape; or volume, shape and ions. A cell whose ions were not relaxed
would sit too high in energy. Their per-cell schemes are in a supplementary file that could not
be downloaded here. Instead, Ti0.5Nb0.5 was recomputed in **PBE with Marker's cell size (16 atoms)
under all three schemes**.

## Setup (`make_sqs16.py`, `inputs/`)

- **Cell.** Ti8Nb8 SQS in a 2×2×2 conventional bcc cell, found by exhaustive search. Its pair correlations of the first three shells are exactly 0, as for a random alloy (`inputs/sqs16_TiNb.csv`).
- **Electronic settings.** Quantum ESPRESSO 7.6; PBE PAW (PSlibrary 1.0.0: Ti.pbe-spn, Nb.pbe-spn); 55/580 Ry; Marzari–Vanderbilt smearing 0.01 Ry; 4×4×4 k-points.
- **References.** Pure bcc Ti and bcc Nb in the same 16-atom cell with the same k-points.
- **bcc − hcp Ti.** Computed separately (1-atom bcc with 20³ k; 2-atom hcp with 16×16×10 k). The 16-atom cell gives the same value to 0.01 kJ/mol, so 4×4×4 is adequate.
- **Raw outputs.** `outputs/*.out.xz`; `collect.py` → `results.csv`.

## Results

| Ti8Nb8, relaxation | ΔH_mix vs bcc Ti, bcc Nb (kJ/mol) | vs hcp Ti, bcc Nb (Marker's scale) |
|---|---|---|
| volume only (Marker scheme 1) | −0.78 | +4.55 |
| volume + shape (scheme 2) | −0.78 | +4.55 |
| volume + shape + ions (scheme 3) | **−1.31** | **+4.02** |
| Marker et al. 2018, Table 2 | +4.9 (with their bcc Ti, +7.29) | **8.54** |
| ML_RHEAs, PBEsol, 32 atoms (interpolated, x_Ti = 0.4375 and 0.5625) | about −1.4 | – |

- **Marker's Ti0.5Nb0.5 is 4.0–4.5 kJ/mol too high** on their own scale. This holds under every relaxation scheme, including the most constrained one, so neither the relaxation scheme nor the functional explains it. The fully relaxed PBE value agrees with ML_RHEAs's PBEsol value to 0.1 kJ/mol.
- **PBE bcc − hcp Ti is 10.67 kJ/mol here**, against 7.29 in Marker's table. This value does not enter their formation enthalpies, which are relative to hcp Ti. It is listed because it also differs.

## Effect on the ternary (`../marker_corrected.py` → `../dft/marker_corrected.txt`)

| Marker set, Ti0.5Nb0.5 point | T (kJ/mol) | with L2 on Ti–Nb |
|---|---|---|
| as published | −52 ± 36 | −68 ± 11 |
| replaced by the PBE value here (full relaxation) | **−20 ± 7** | **−19 ± 7** |
| left out | −24 ± 5 | −36 ± 7 |
| *ML_RHEAs, for comparison* | *+11 ± 11* | *−9 ± 8* |

Most of the disagreement came from that one binary energy. Once it is corrected, the two sets
are 1–2σ apart, and both put the Ti–Nb–Ta ternary excess at |T| ≲ 20 kJ/mol. That is under
0.75 kJ/mol at the equiatomic composition. The decision in `../README.md` (no ternary) stands.
