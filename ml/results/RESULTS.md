# As-cast phase classifier: grouped cross-validation

179 alloys (61 tier A, 118 tier B), 23 multiphase (12 in tier A), 81 element systems. 20 repeats of 5-fold StratifiedGroupKFold by element system; mean (5–95 % over repeats).

## Evaluated on tier A (curated)

| training | features | model | ROC AUC | balanced accuracy | MCC |
|---|---|---|---|---|---|
| none | CALPHAD alone | T_solvus/T_solidus; window rule | 0.72 | 0.61 | 0.37 |
| none | CALPHAD alone + T0 | window rule or T0 > 600 K | – | 0.78 | 0.66 |
| none | CALPHAD score: T0(bcc/hcp) | score only | 0.64 | – | – |
| none | CALPHAD score: Scheil lattice-parameter spread | score only | 0.46 | – | – |
| A+B | composition | logistic | 0.74 (0.69–0.78) | 0.71 (0.65–0.74) | 0.36 (0.27–0.43) |
| A+B | composition | random_forest | 0.70 (0.57–0.78) | 0.60 (0.53–0.72) | 0.30 (0.14–0.49) |
| A+B | empirical | logistic | 0.41 (0.28–0.54) | 0.44 (0.31–0.57) | -0.10 (-0.31–0.11) |
| A+B | empirical | random_forest | 0.67 (0.45–0.79) | 0.55 (0.52–0.61) | 0.22 (0.08–0.37) |
| A+B | calphad | logistic | 0.76 (0.50–0.81) | 0.68 (0.59–0.74) | 0.31 (0.17–0.43) |
| A+B | calphad | random_forest | 0.63 (0.50–0.72) | 0.61 (0.53–0.66) | 0.30 (0.08–0.45) |
| A+B | calphad without T0 | logistic | 0.64 (0.53–0.70) | 0.57 (0.49–0.62) | 0.13 (-0.01–0.20) |
| A+B | calphad without T0 | random_forest | 0.58 (0.51–0.64) | 0.56 (0.51–0.61) | 0.19 (0.03–0.31) |
| A+B | empirical+calphad | logistic | 0.72 (0.48–0.80) | 0.66 (0.57–0.73) | 0.29 (0.12–0.45) |
| A+B | empirical+calphad | random_forest | 0.68 (0.53–0.77) | 0.59 (0.57–0.66) | 0.30 (0.27–0.45) |
| A+B | composition+empirical+calphad | logistic | 0.70 (0.46–0.79) | 0.66 (0.55–0.73) | 0.28 (0.10–0.45) |
| A+B | composition+empirical+calphad | random_forest | 0.67 (0.51–0.75) | 0.59 (0.56–0.66) | 0.32 (0.19–0.45) |
| A+B | calphad+scheil | logistic | 0.72 (0.47–0.79) | 0.66 (0.52–0.74) | 0.28 (0.04–0.40) |
| A+B | calphad+scheil | random_forest | 0.62 (0.49–0.71) | 0.60 (0.53–0.66) | 0.31 (0.14–0.45) |
| A+B | empirical+calphad+scheil | logistic | 0.68 (0.44–0.76) | 0.64 (0.53–0.71) | 0.25 (0.06–0.39) |
| A+B | empirical+calphad+scheil | random_forest | 0.66 (0.50–0.75) | 0.59 (0.56–0.66) | 0.30 (0.20–0.45) |
| A only | empirical | logistic | 0.56 (0.45–0.65) | 0.54 (0.46–0.65) | 0.07 (-0.06–0.24) |
| A only | empirical | random_forest | 0.64 (0.51–0.74) | 0.62 (0.50–0.67) | 0.27 (-0.00–0.39) |
| A only | calphad | logistic | 0.70 (0.44–0.76) | 0.65 (0.51–0.72) | 0.24 (0.02–0.37) |
| A only | calphad | random_forest | 0.59 (0.47–0.69) | 0.53 (0.46–0.62) | 0.07 (-0.08–0.30) |
| A only | calphad without T0 | logistic | 0.62 (0.51–0.68) | 0.57 (0.46–0.63) | 0.11 (-0.06–0.21) |
| A only | calphad without T0 | random_forest | 0.56 (0.46–0.64) | 0.51 (0.44–0.57) | 0.02 (-0.13–0.12) |
| A only | empirical+calphad | logistic | 0.68 (0.45–0.78) | 0.62 (0.44–0.69) | 0.19 (-0.09–0.32) |
| A only | empirical+calphad | random_forest | 0.67 (0.53–0.76) | 0.60 (0.51–0.67) | 0.28 (0.02–0.46) |
| A only | calphad+scheil | logistic | 0.62 (0.40–0.67) | 0.61 (0.49–0.66) | 0.17 (-0.01–0.26) |
| A only | calphad+scheil | random_forest | 0.57 (0.49–0.64) | 0.52 (0.44–0.61) | 0.05 (-0.13–0.28) |

## Evaluated on all

| training | features | model | ROC AUC | balanced accuracy | MCC |
|---|---|---|---|---|---|
| none | CALPHAD alone | T_solvus/T_solidus; window rule | 0.77 | 0.67 | 0.39 |
| none | CALPHAD alone + T0 | window rule or T0 > 600 K | – | 0.75 | 0.52 |
| none | CALPHAD score: T0(bcc/hcp) | score only | 0.56 | – | – |
| none | CALPHAD score: Scheil lattice-parameter spread | score only | 0.58 | – | – |
| A+B | composition | logistic | 0.73 (0.67–0.77) | 0.68 (0.63–0.70) | 0.26 (0.19–0.29) |
| A+B | composition | random_forest | 0.72 (0.67–0.76) | 0.63 (0.59–0.69) | 0.31 (0.20–0.41) |
| A+B | empirical | logistic | 0.50 (0.42–0.57) | 0.50 (0.43–0.57) | 0.00 (-0.09–0.10) |
| A+B | empirical | random_forest | 0.68 (0.58–0.75) | 0.56 (0.52–0.60) | 0.19 (0.05–0.28) |
| A+B | calphad | logistic | 0.78 (0.64–0.82) | 0.70 (0.65–0.74) | 0.31 (0.22–0.37) |
| A+B | calphad | random_forest | 0.68 (0.60–0.73) | 0.63 (0.59–0.67) | 0.28 (0.19–0.37) |
| A+B | calphad without T0 | logistic | 0.71 (0.67–0.74) | 0.65 (0.60–0.68) | 0.21 (0.15–0.26) |
| A+B | calphad without T0 | random_forest | 0.65 (0.59–0.69) | 0.60 (0.56–0.64) | 0.22 (0.14–0.29) |
| A+B | empirical+calphad | logistic | 0.73 (0.62–0.78) | 0.69 (0.63–0.74) | 0.29 (0.18–0.36) |
| A+B | empirical+calphad | random_forest | 0.70 (0.62–0.76) | 0.60 (0.58–0.63) | 0.26 (0.21–0.32) |
| A+B | composition+empirical+calphad | logistic | 0.71 (0.60–0.79) | 0.67 (0.62–0.74) | 0.27 (0.18–0.39) |
| A+B | composition+empirical+calphad | random_forest | 0.71 (0.60–0.76) | 0.61 (0.59–0.63) | 0.29 (0.20–0.34) |
| A+B | calphad+scheil | logistic | 0.74 (0.59–0.78) | 0.67 (0.59–0.73) | 0.25 (0.13–0.33) |
| A+B | calphad+scheil | random_forest | 0.67 (0.59–0.71) | 0.63 (0.59–0.66) | 0.29 (0.22–0.36) |
| A+B | empirical+calphad+scheil | logistic | 0.70 (0.58–0.75) | 0.66 (0.58–0.72) | 0.24 (0.13–0.32) |
| A+B | empirical+calphad+scheil | random_forest | 0.69 (0.59–0.74) | 0.62 (0.58–0.66) | 0.30 (0.20–0.39) |

## Tier A: AUC difference to CALPHAD alone (paired bootstrap)

AUC of the repeat-averaged out-of-fold probability, minus the AUC of T_solvus/T_solidus (0.72); 2000 bootstrap resamples of the tier-A alloys.

| training | features | model | AUC | difference (95 % interval) | share of resamples better |
|---|---|---|---|---|---|
| A+B | composition | logistic | 0.76 | +0.04 (-0.15 to +0.24) | 0.66 |
| A+B | composition | random_forest | 0.71 | -0.01 (-0.19 to +0.17) | 0.46 |
| A+B | empirical | logistic | 0.38 | -0.34 (-0.53 to -0.13) | 0.00 |
| A+B | empirical | random_forest | 0.71 | -0.01 (-0.25 to +0.21) | 0.47 |
| A+B | calphad | logistic | 0.79 | +0.07 (-0.07 to +0.22) | 0.84 |
| A+B | calphad | random_forest | 0.66 | -0.05 (-0.18 to +0.08) | 0.21 |
| A+B | calphad without T0 | logistic | 0.63 | -0.08 (-0.20 to +0.02) | 0.06 |
| A+B | calphad without T0 | random_forest | 0.59 | -0.12 (-0.24 to -0.01) | 0.01 |
| A+B | empirical+calphad | logistic | 0.74 | +0.02 (-0.14 to +0.19) | 0.59 |
| A+B | empirical+calphad | random_forest | 0.73 | +0.01 (-0.15 to +0.15) | 0.56 |
| A+B | composition+empirical+calphad | logistic | 0.73 | +0.01 (-0.16 to +0.19) | 0.54 |
| A+B | composition+empirical+calphad | random_forest | 0.69 | -0.02 (-0.19 to +0.12) | 0.39 |
| A+B | calphad+scheil | logistic | 0.76 | +0.04 (-0.11 to +0.19) | 0.67 |
| A+B | calphad+scheil | random_forest | 0.64 | -0.08 (-0.22 to +0.06) | 0.13 |
| A+B | empirical+calphad+scheil | logistic | 0.70 | -0.01 (-0.19 to +0.16) | 0.43 |
| A+B | empirical+calphad+scheil | random_forest | 0.70 | -0.02 (-0.18 to +0.13) | 0.43 |
| A only | empirical | logistic | 0.57 | -0.15 (-0.40 to +0.11) | 0.13 |
| A only | empirical | random_forest | 0.66 | -0.06 (-0.35 to +0.22) | 0.33 |
| A only | calphad | logistic | 0.72 | +0.00 (-0.21 to +0.20) | 0.52 |
| A only | calphad | random_forest | 0.59 | -0.12 (-0.27 to +0.02) | 0.05 |
| A only | calphad without T0 | logistic | 0.62 | -0.10 (-0.25 to +0.07) | 0.11 |
| A only | calphad without T0 | random_forest | 0.55 | -0.16 (-0.31 to -0.03) | 0.01 |
| A only | empirical+calphad | logistic | 0.70 | -0.02 (-0.23 to +0.18) | 0.45 |
| A only | empirical+calphad | random_forest | 0.71 | -0.00 (-0.23 to +0.22) | 0.49 |
| A only | calphad+scheil | logistic | 0.63 | -0.08 (-0.31 to +0.12) | 0.22 |
| A only | calphad+scheil | random_forest | 0.57 | -0.15 (-0.30 to -0.01) | 0.02 |

## Standardised logistic coefficients (fit on all alloys; positive = more likely multiphase)

|                     |   empirical |   calphad |   empirical+calphad |
|:--------------------|------------:|----------:|--------------------:|
| H_mix               |      -0.936 |           |              -0.402 |
| Mo_eq               |      -0.298 |           |              -0.133 |
| S_mix               |       0.004 |           |               0.041 |
| T0_bcc_hcp_K        |             |     0.726 |               0.654 |
| T_solidus_K         |             |    -0.219 |              -0.12  |
| Tm_avg              |       0.58  |           |               0.015 |
| VEC                 |      -0.466 |           |              -0.08  |
| bcc2_1273K          |             |     0.237 |               0.236 |
| bcc_window_K        |             |    -0.457 |              -0.494 |
| chi_avg             |      -0.326 |           |              -0.003 |
| delta_chi           |      -0.5   |           |              -0.694 |
| delta_r             |       0.588 |           |              -0.233 |
| first_bcc2          |             |     0.258 |               0.296 |
| first_hcp           |             |    -0.303 |              -0.288 |
| first_laves         |             |     0.043 |              -0.005 |
| freezing_range_K    |             |    -0.246 |               0.031 |
| hcp_frac_1273K      |             |    -0.169 |              -0.139 |
| laves_frac_1273K    |             |     0.671 |               0.652 |
| log_Omega           |       0.009 |           |              -0.051 |
| solvus_over_solidus |             |     0.487 |               0.514 |
