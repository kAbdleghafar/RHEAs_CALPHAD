# As-cast phase classifier: grouped cross-validation

196 alloys (62 tier A, 134 tier B), 30 multiphase (13 in tier A), 85 element systems. 20 repeats of 5-fold StratifiedGroupKFold by element system; mean (5–95 % over repeats).

## Evaluated on tier A (curated)

| training | features | model | ROC AUC | balanced accuracy | MCC |
|---|---|---|---|---|---|
| none | CALPHAD alone | T_solvus/T_solidus; window rule | 0.70 | 0.61 | 0.35 |
| none | CALPHAD alone + T0 | window rule or T0 > 600 K | – | 0.76 | 0.63 |
| A+B | composition | logistic | 0.74 (0.70–0.78) | 0.71 (0.63–0.74) | 0.39 (0.24–0.45) |
| A+B | composition | random_forest | 0.63 (0.56–0.69) | 0.55 (0.52–0.61) | 0.19 (0.07–0.35) |
| A+B | empirical | logistic | 0.33 (0.24–0.41) | 0.39 (0.31–0.46) | -0.19 (-0.31–-0.06) |
| A+B | empirical | random_forest | 0.62 (0.50–0.71) | 0.52 (0.49–0.56) | 0.06 (-0.07–0.19) |
| A+B | calphad | logistic | 0.73 (0.58–0.77) | 0.67 (0.58–0.77) | 0.31 (0.14–0.49) |
| A+B | calphad | random_forest | 0.55 (0.48–0.59) | 0.59 (0.56–0.61) | 0.26 (0.16–0.35) |
| A+B | calphad without T0 | logistic | 0.66 (0.60–0.71) | 0.58 (0.54–0.63) | 0.15 (0.06–0.24) |
| A+B | calphad without T0 | random_forest | 0.54 (0.49–0.60) | 0.59 (0.56–0.61) | 0.26 (0.15–0.35) |
| A+B | empirical+calphad | logistic | 0.70 (0.60–0.78) | 0.65 (0.57–0.71) | 0.28 (0.12–0.42) |
| A+B | empirical+calphad | random_forest | 0.64 (0.55–0.69) | 0.56 (0.52–0.60) | 0.21 (0.07–0.29) |
| A+B | composition+empirical+calphad | logistic | 0.69 (0.58–0.77) | 0.64 (0.57–0.70) | 0.26 (0.12–0.39) |
| A+B | composition+empirical+calphad | random_forest | 0.64 (0.55–0.70) | 0.58 (0.52–0.64) | 0.25 (0.07–0.43) |
| A only | empirical | logistic | 0.59 (0.50–0.65) | 0.56 (0.48–0.63) | 0.11 (-0.04–0.21) |
| A only | empirical | random_forest | 0.67 (0.54–0.75) | 0.62 (0.52–0.66) | 0.27 (0.06–0.37) |
| A only | calphad | logistic | 0.70 (0.45–0.76) | 0.66 (0.52–0.74) | 0.27 (0.03–0.41) |
| A only | calphad | random_forest | 0.56 (0.47–0.62) | 0.49 (0.40–0.55) | -0.01 (-0.19–0.11) |
| A only | calphad without T0 | logistic | 0.63 (0.53–0.71) | 0.58 (0.52–0.64) | 0.14 (0.04–0.23) |
| A only | calphad without T0 | random_forest | 0.54 (0.45–0.62) | 0.47 (0.37–0.57) | -0.05 (-0.27–0.15) |
| A only | empirical+calphad | logistic | 0.71 (0.52–0.81) | 0.63 (0.49–0.71) | 0.22 (-0.02–0.36) |
| A only | empirical+calphad | random_forest | 0.70 (0.59–0.77) | 0.58 (0.50–0.65) | 0.21 (-0.01–0.36) |

## Evaluated on all

| training | features | model | ROC AUC | balanced accuracy | MCC |
|---|---|---|---|---|---|
| none | CALPHAD alone | T_solvus/T_solidus; window rule | 0.80 | 0.71 | 0.48 |
| none | CALPHAD alone + T0 | window rule or T0 > 600 K | – | 0.76 | 0.50 |
| A+B | composition | logistic | 0.77 (0.75–0.80) | 0.73 (0.70–0.75) | 0.35 (0.31–0.40) |
| A+B | composition | random_forest | 0.74 (0.71–0.77) | 0.67 (0.64–0.71) | 0.41 (0.33–0.48) |
| A+B | empirical | logistic | 0.53 (0.48–0.58) | 0.52 (0.44–0.60) | 0.03 (-0.09–0.15) |
| A+B | empirical | random_forest | 0.71 (0.64–0.75) | 0.57 (0.52–0.64) | 0.19 (0.06–0.34) |
| A+B | calphad | logistic | 0.76 (0.70–0.79) | 0.72 (0.67–0.76) | 0.34 (0.26–0.41) |
| A+B | calphad | random_forest | 0.67 (0.64–0.70) | 0.67 (0.65–0.70) | 0.34 (0.29–0.39) |
| A+B | calphad without T0 | logistic | 0.75 (0.70–0.78) | 0.68 (0.65–0.72) | 0.27 (0.23–0.34) |
| A+B | calphad without T0 | random_forest | 0.67 (0.63–0.70) | 0.67 (0.63–0.69) | 0.34 (0.27–0.38) |
| A+B | empirical+calphad | logistic | 0.74 (0.69–0.78) | 0.72 (0.68–0.75) | 0.34 (0.28–0.40) |
| A+B | empirical+calphad | random_forest | 0.72 (0.68–0.74) | 0.65 (0.59–0.70) | 0.32 (0.20–0.42) |
| A+B | composition+empirical+calphad | logistic | 0.74 (0.66–0.79) | 0.70 (0.66–0.74) | 0.32 (0.25–0.39) |
| A+B | composition+empirical+calphad | random_forest | 0.73 (0.70–0.76) | 0.66 (0.61–0.69) | 0.37 (0.26–0.43) |

## Tier A: AUC difference to CALPHAD alone (paired bootstrap)

AUC of the repeat-averaged out-of-fold probability, minus the AUC of T_solvus/T_solidus (0.70); 2000 bootstrap resamples of the tier-A alloys.

| training | features | model | AUC | difference (95 % interval) | share of resamples better |
|---|---|---|---|---|---|
| A+B | composition | logistic | 0.75 | +0.05 (-0.13 to +0.22) | 0.70 |
| A+B | composition | random_forest | 0.63 | -0.07 (-0.28 to +0.13) | 0.24 |
| A+B | empirical | logistic | 0.31 | -0.40 (-0.55 to -0.22) | 0.00 |
| A+B | empirical | random_forest | 0.63 | -0.07 (-0.27 to +0.11) | 0.23 |
| A+B | calphad | logistic | 0.74 | +0.04 (-0.06 to +0.16) | 0.74 |
| A+B | calphad | random_forest | 0.54 | -0.16 (-0.29 to -0.04) | 0.01 |
| A+B | calphad without T0 | logistic | 0.67 | -0.03 (-0.09 to +0.01) | 0.07 |
| A+B | calphad without T0 | random_forest | 0.53 | -0.17 (-0.28 to -0.06) | 0.00 |
| A+B | empirical+calphad | logistic | 0.72 | +0.02 (-0.08 to +0.12) | 0.62 |
| A+B | empirical+calphad | random_forest | 0.64 | -0.06 (-0.20 to +0.07) | 0.16 |
| A+B | composition+empirical+calphad | logistic | 0.72 | +0.01 (-0.10 to +0.14) | 0.58 |
| A+B | composition+empirical+calphad | random_forest | 0.65 | -0.05 (-0.20 to +0.08) | 0.22 |
| A only | empirical | logistic | 0.61 | -0.10 (-0.34 to +0.13) | 0.20 |
| A only | empirical | random_forest | 0.68 | -0.03 (-0.30 to +0.23) | 0.41 |
| A only | calphad | logistic | 0.73 | +0.02 (-0.17 to +0.21) | 0.59 |
| A only | calphad | random_forest | 0.56 | -0.14 (-0.30 to -0.00) | 0.02 |
| A only | calphad without T0 | logistic | 0.64 | -0.06 (-0.22 to +0.09) | 0.21 |
| A only | calphad without T0 | random_forest | 0.55 | -0.15 (-0.29 to -0.02) | 0.02 |
| A only | empirical+calphad | logistic | 0.74 | +0.03 (-0.16 to +0.23) | 0.65 |
| A only | empirical+calphad | random_forest | 0.71 | +0.01 (-0.20 to +0.22) | 0.54 |

## Standardised logistic coefficients (fit on all alloys; positive = more likely multiphase)

|                     |   empirical |   calphad |   empirical+calphad |
|:--------------------|------------:|----------:|--------------------:|
| H_mix               |      -0.702 |           |              -0.233 |
| Mo_eq               |      -0.356 |           |              -0.019 |
| S_mix               |       0.034 |           |               0.122 |
| T0_bcc_hcp_K        |             |     0.649 |               0.699 |
| T_solidus_K         |             |     0.077 |               0.109 |
| Tm_avg              |       0.671 |           |               0.428 |
| VEC                 |       0.26  |           |               0.27  |
| bcc2_1273K          |             |     0     |               0.017 |
| bcc_window_K        |             |    -0.661 |              -0.609 |
| chi_avg             |      -0.576 |           |              -0.356 |
| delta_chi           |      -0.513 |           |              -0.799 |
| delta_r             |       0.72  |           |               0.142 |
| first_bcc2          |             |     0.363 |               0.393 |
| first_hcp           |             |    -0.31  |              -0.25  |
| first_laves         |             |    -0.099 |              -0.157 |
| freezing_range_K    |             |    -0.147 |               0.108 |
| hcp_frac_1273K      |             |    -0.21  |              -0.193 |
| laves_frac_1273K    |             |     0.523 |               0.506 |
| log_Omega           |       0.042 |           |              -0.05  |
| solvus_over_solidus |             |     0.769 |               0.65  |
