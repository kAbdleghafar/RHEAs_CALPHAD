# As-cast phase classifier: grouped cross-validation

200 alloys (60 tier A, 118 tier B, 22 tier C), 37 multiphase (12 in tier A, 14 in tier C), 81 element systems. 20 repeats of 5-fold StratifiedGroupKFold by element system; mean (5–95 % over repeats).

## Evaluated on tiers A + C (checked labels)

| training | features | model | ROC AUC | balanced accuracy | MCC |
|---|---|---|---|---|---|
| none | CALPHAD alone | T_solvus/T_solidus; window rule | 0.67 | 0.65 | 0.48 |
| none | CALPHAD alone + T0 | window rule or T0 > 600 K | – | 0.73 | 0.61 |
| none | CALPHAD score: T0(bcc/hcp) | score only | 0.55 | – | – |
| none | CALPHAD score: Scheil lattice-parameter spread | score only | 0.56 | – | – |
| A+B+C | composition | logistic | 0.59 (0.56–0.63) | 0.61 (0.55–0.65) | 0.23 (0.10–0.34) |
| A+B+C | composition | random_forest | 0.67 (0.57–0.75) | 0.56 (0.52–0.60) | 0.23 (0.09–0.37) |
| A+B+C | empirical | logistic | 0.42 (0.39–0.46) | 0.44 (0.40–0.47) | -0.11 (-0.18–-0.05) |
| A+B+C | empirical | random_forest | 0.53 (0.47–0.57) | 0.54 (0.49–0.60) | 0.13 (-0.04–0.31) |
| A+B+C | calphad | logistic | 0.64 (0.55–0.69) | 0.62 (0.54–0.65) | 0.24 (0.10–0.31) |
| A+B+C | calphad | random_forest | 0.69 (0.57–0.75) | 0.65 (0.61–0.67) | 0.44 (0.35–0.52) |
| A+B+C | calphad without T0 | logistic | 0.57 (0.53–0.60) | 0.55 (0.50–0.57) | 0.10 (0.00–0.14) |
| A+B+C | calphad without T0 | random_forest | 0.66 (0.60–0.72) | 0.63 (0.61–0.65) | 0.39 (0.30–0.43) |
| A+B+C | empirical+calphad | logistic | 0.59 (0.53–0.64) | 0.58 (0.52–0.62) | 0.17 (0.04–0.23) |
| A+B+C | empirical+calphad | random_forest | 0.60 (0.55–0.64) | 0.59 (0.57–0.63) | 0.27 (0.19–0.40) |
| A+B+C | composition+empirical+calphad | logistic | 0.65 (0.57–0.71) | 0.61 (0.55–0.67) | 0.24 (0.12–0.36) |
| A+B+C | composition+empirical+calphad | random_forest | 0.61 (0.55–0.66) | 0.62 (0.60–0.65) | 0.41 (0.35–0.48) |
| A+B+C | calphad+scheil | logistic | 0.68 (0.57–0.72) | 0.66 (0.56–0.71) | 0.33 (0.15–0.44) |
| A+B+C | calphad+scheil | random_forest | 0.64 (0.55–0.69) | 0.63 (0.61–0.65) | 0.42 (0.35–0.48) |
| A+B+C | empirical+calphad+scheil | logistic | 0.63 (0.55–0.68) | 0.61 (0.58–0.65) | 0.23 (0.15–0.29) |
| A+B+C | empirical+calphad+scheil | random_forest | 0.59 (0.54–0.64) | 0.62 (0.58–0.65) | 0.39 (0.26–0.48) |
| A+C only | empirical | logistic | 0.32 (0.26–0.38) | 0.37 (0.31–0.41) | -0.25 (-0.36–-0.17) |
| A+C only | empirical | random_forest | 0.44 (0.39–0.50) | 0.45 (0.42–0.49) | -0.11 (-0.24–-0.02) |
| A+C only | calphad | logistic | 0.57 (0.45–0.64) | 0.62 (0.51–0.68) | 0.22 (0.01–0.33) |
| A+C only | calphad | random_forest | 0.57 (0.47–0.64) | 0.48 (0.43–0.59) | -0.04 (-0.14–0.19) |
| A+C only | calphad without T0 | logistic | 0.50 (0.38–0.57) | 0.55 (0.45–0.61) | 0.10 (-0.09–0.21) |
| A+C only | calphad without T0 | random_forest | 0.56 (0.47–0.62) | 0.47 (0.41–0.55) | -0.07 (-0.20–0.10) |
| A+C only | empirical+calphad | logistic | 0.49 (0.38–0.60) | 0.54 (0.47–0.65) | 0.08 (-0.06–0.28) |
| A+C only | empirical+calphad | random_forest | 0.51 (0.44–0.59) | 0.49 (0.44–0.54) | -0.03 (-0.18–0.08) |
| A+C only | calphad+scheil | logistic | 0.59 (0.46–0.67) | 0.59 (0.49–0.66) | 0.16 (-0.02–0.30) |
| A+C only | calphad+scheil | random_forest | 0.55 (0.48–0.63) | 0.51 (0.41–0.60) | 0.01 (-0.20–0.20) |

## Evaluated on tiers A + C without the doubtful alloys

| training | features | model | ROC AUC | balanced accuracy | MCC |
|---|---|---|---|---|---|
| none | CALPHAD alone | T_solvus/T_solidus; window rule | 0.76 | 0.69 | 0.56 |
| none | CALPHAD alone + T0 | window rule or T0 > 600 K | – | 0.79 | 0.70 |
| none | CALPHAD score: T0(bcc/hcp) | score only | 0.57 | – | – |
| none | CALPHAD score: Scheil lattice-parameter spread | score only | 0.61 | – | – |
| A+B+C | composition | logistic | 0.72 (0.68–0.75) | 0.66 (0.61–0.70) | 0.31 (0.19–0.42) |
| A+B+C | composition | random_forest | 0.77 (0.65–0.85) | 0.58 (0.53–0.62) | 0.28 (0.12–0.43) |
| A+B+C | empirical | logistic | 0.51 (0.46–0.57) | 0.49 (0.44–0.53) | -0.02 (-0.11–0.05) |
| A+B+C | empirical | random_forest | 0.65 (0.58–0.69) | 0.56 (0.50–0.63) | 0.18 (-0.02–0.37) |
| A+B+C | calphad | logistic | 0.76 (0.64–0.80) | 0.67 (0.58–0.71) | 0.33 (0.16–0.41) |
| A+B+C | calphad | random_forest | 0.75 (0.61–0.80) | 0.69 (0.63–0.72) | 0.51 (0.41–0.59) |
| A+B+C | calphad without T0 | logistic | 0.68 (0.64–0.72) | 0.59 (0.54–0.61) | 0.17 (0.07–0.22) |
| A+B+C | calphad without T0 | random_forest | 0.70 (0.62–0.75) | 0.66 (0.64–0.69) | 0.46 (0.37–0.50) |
| A+B+C | empirical+calphad | logistic | 0.70 (0.59–0.74) | 0.63 (0.57–0.67) | 0.25 (0.12–0.32) |
| A+B+C | empirical+calphad | random_forest | 0.70 (0.64–0.75) | 0.63 (0.60–0.66) | 0.33 (0.25–0.46) |
| A+B+C | composition+empirical+calphad | logistic | 0.72 (0.63–0.79) | 0.66 (0.59–0.73) | 0.32 (0.19–0.46) |
| A+B+C | composition+empirical+calphad | random_forest | 0.72 (0.65–0.77) | 0.65 (0.62–0.69) | 0.48 (0.41–0.56) |
| A+B+C | calphad+scheil | logistic | 0.79 (0.65–0.84) | 0.71 (0.59–0.78) | 0.42 (0.21–0.54) |
| A+B+C | calphad+scheil | random_forest | 0.71 (0.60–0.78) | 0.66 (0.63–0.69) | 0.48 (0.41–0.56) |
| A+B+C | empirical+calphad+scheil | logistic | 0.74 (0.62–0.79) | 0.67 (0.62–0.71) | 0.32 (0.24–0.39) |
| A+B+C | empirical+calphad+scheil | random_forest | 0.69 (0.64–0.74) | 0.65 (0.60–0.69) | 0.46 (0.31–0.56) |
| A+C only | empirical | logistic | 0.39 (0.32–0.46) | 0.41 (0.33–0.46) | -0.17 (-0.30–-0.08) |
| A+C only | empirical | random_forest | 0.52 (0.46–0.59) | 0.47 (0.42–0.51) | -0.07 (-0.22–0.03) |
| A+C only | calphad | logistic | 0.69 (0.53–0.78) | 0.68 (0.54–0.76) | 0.33 (0.08–0.46) |
| A+C only | calphad | random_forest | 0.60 (0.51–0.69) | 0.51 (0.45–0.64) | 0.01 (-0.10–0.26) |
| A+C only | calphad without T0 | logistic | 0.59 (0.44–0.69) | 0.61 (0.49–0.68) | 0.20 (-0.02–0.33) |
| A+C only | calphad without T0 | random_forest | 0.58 (0.45–0.64) | 0.49 (0.42–0.59) | -0.01 (-0.17–0.18) |
| A+C only | empirical+calphad | logistic | 0.58 (0.46–0.73) | 0.60 (0.51–0.72) | 0.18 (0.03–0.39) |
| A+C only | empirical+calphad | random_forest | 0.60 (0.51–0.69) | 0.51 (0.44–0.56) | 0.02 (-0.15–0.14) |
| A+C only | calphad+scheil | logistic | 0.70 (0.53–0.81) | 0.65 (0.54–0.74) | 0.27 (0.07–0.43) |
| A+C only | calphad+scheil | random_forest | 0.61 (0.54–0.69) | 0.54 (0.42–0.65) | 0.07 (-0.16–0.28) |

## Evaluated on tier A (curated)

| training | features | model | ROC AUC | balanced accuracy | MCC |
|---|---|---|---|---|---|
| none | CALPHAD alone | T_solvus/T_solidus; window rule | 0.69 | 0.62 | 0.46 |
| none | CALPHAD alone + T0 | window rule or T0 > 600 K | – | 0.79 | 0.73 |
| none | CALPHAD score: T0(bcc/hcp) | score only | 0.65 | – | – |
| none | CALPHAD score: Scheil lattice-parameter spread | score only | 0.46 | – | – |
| A+B+C | composition | logistic | 0.70 (0.63–0.75) | 0.65 (0.59–0.70) | 0.27 (0.16–0.35) |
| A+B+C | composition | random_forest | 0.72 (0.57–0.82) | 0.59 (0.52–0.63) | 0.29 (0.08–0.45) |
| A+B+C | empirical | logistic | 0.45 (0.40–0.53) | 0.46 (0.37–0.53) | -0.07 (-0.21–0.05) |
| A+B+C | empirical | random_forest | 0.65 (0.45–0.73) | 0.53 (0.45–0.58) | 0.10 (-0.15–0.37) |
| A+B+C | calphad | logistic | 0.70 (0.47–0.76) | 0.64 (0.48–0.72) | 0.24 (-0.04–0.38) |
| A+B+C | calphad | random_forest | 0.67 (0.46–0.75) | 0.62 (0.54–0.67) | 0.38 (0.24–0.53) |
| A+B+C | calphad without T0 | logistic | 0.59 (0.49–0.64) | 0.51 (0.45–0.56) | 0.01 (-0.10–0.11) |
| A+B+C | calphad without T0 | random_forest | 0.60 (0.45–0.66) | 0.59 (0.54–0.65) | 0.30 (0.19–0.39) |
| A+B+C | empirical+calphad | logistic | 0.64 (0.41–0.72) | 0.59 (0.47–0.66) | 0.15 (-0.07–0.27) |
| A+B+C | empirical+calphad | random_forest | 0.69 (0.51–0.78) | 0.56 (0.51–0.63) | 0.15 (0.03–0.34) |
| A+B+C | composition+empirical+calphad | logistic | 0.65 (0.44–0.76) | 0.63 (0.52–0.74) | 0.23 (0.04–0.43) |
| A+B+C | composition+empirical+calphad | random_forest | 0.70 (0.55–0.79) | 0.60 (0.54–0.67) | 0.38 (0.26–0.53) |
| A+B+C | calphad+scheil | logistic | 0.72 (0.46–0.79) | 0.71 (0.50–0.82) | 0.37 (-0.00–0.56) |
| A+B+C | calphad+scheil | random_forest | 0.64 (0.44–0.72) | 0.60 (0.54–0.66) | 0.36 (0.26–0.46) |
| A+B+C | empirical+calphad+scheil | logistic | 0.68 (0.45–0.77) | 0.63 (0.53–0.71) | 0.24 (0.06–0.36) |
| A+B+C | empirical+calphad+scheil | random_forest | 0.67 (0.52–0.74) | 0.58 (0.53–0.63) | 0.32 (0.08–0.46) |
| A+C only | empirical | logistic | 0.50 (0.43–0.58) | 0.46 (0.38–0.52) | -0.07 (-0.19–0.03) |
| A+C only | empirical | random_forest | 0.58 (0.53–0.66) | 0.51 (0.40–0.58) | 0.01 (-0.21–0.15) |
| A+C only | calphad | logistic | 0.69 (0.48–0.75) | 0.67 (0.56–0.74) | 0.28 (0.10–0.39) |
| A+C only | calphad | random_forest | 0.56 (0.47–0.60) | 0.50 (0.46–0.54) | -0.00 (-0.07–0.07) |
| A+C only | calphad without T0 | logistic | 0.56 (0.50–0.62) | 0.57 (0.51–0.62) | 0.11 (0.02–0.18) |
| A+C only | calphad without T0 | random_forest | 0.53 (0.47–0.57) | 0.46 (0.41–0.49) | -0.07 (-0.15–-0.02) |
| A+C only | empirical+calphad | logistic | 0.60 (0.45–0.68) | 0.62 (0.53–0.69) | 0.19 (0.05–0.30) |
| A+C only | empirical+calphad | random_forest | 0.62 (0.56–0.69) | 0.56 (0.45–0.64) | 0.11 (-0.11–0.24) |
| A+C only | calphad+scheil | logistic | 0.68 (0.45–0.76) | 0.64 (0.53–0.73) | 0.23 (0.05–0.38) |
| A+C only | calphad+scheil | random_forest | 0.55 (0.47–0.61) | 0.49 (0.43–0.55) | -0.01 (-0.12–0.09) |

## Evaluated on all

| training | features | model | ROC AUC | balanced accuracy | MCC |
|---|---|---|---|---|---|
| none | CALPHAD alone | T_solvus/T_solidus; window rule | 0.71 | 0.66 | 0.41 |
| none | CALPHAD alone + T0 | window rule or T0 > 600 K | – | 0.72 | 0.49 |
| none | CALPHAD score: T0(bcc/hcp) | score only | 0.53 | – | – |
| none | CALPHAD score: Scheil lattice-parameter spread | score only | 0.59 | – | – |
| A+B+C | composition | logistic | 0.63 (0.61–0.66) | 0.63 (0.60–0.65) | 0.21 (0.16–0.25) |
| A+B+C | composition | random_forest | 0.70 (0.63–0.74) | 0.59 (0.56–0.61) | 0.25 (0.18–0.32) |
| A+B+C | empirical | logistic | 0.51 (0.49–0.55) | 0.51 (0.47–0.55) | 0.01 (-0.04–0.07) |
| A+B+C | empirical | random_forest | 0.59 (0.55–0.62) | 0.58 (0.52–0.62) | 0.20 (0.05–0.35) |
| A+B+C | calphad | logistic | 0.69 (0.62–0.72) | 0.63 (0.57–0.66) | 0.22 (0.13–0.28) |
| A+B+C | calphad | random_forest | 0.71 (0.63–0.76) | 0.65 (0.61–0.67) | 0.34 (0.25–0.39) |
| A+B+C | calphad without T0 | logistic | 0.64 (0.62–0.67) | 0.59 (0.57–0.62) | 0.16 (0.11–0.21) |
| A+B+C | calphad without T0 | random_forest | 0.68 (0.65–0.72) | 0.64 (0.60–0.66) | 0.31 (0.24–0.37) |
| A+B+C | empirical+calphad | logistic | 0.65 (0.61–0.69) | 0.61 (0.58–0.64) | 0.19 (0.14–0.23) |
| A+B+C | empirical+calphad | random_forest | 0.64 (0.60–0.67) | 0.60 (0.58–0.63) | 0.24 (0.18–0.31) |
| A+B+C | composition+empirical+calphad | logistic | 0.69 (0.64–0.74) | 0.64 (0.59–0.67) | 0.25 (0.15–0.30) |
| A+B+C | composition+empirical+calphad | random_forest | 0.66 (0.62–0.69) | 0.62 (0.60–0.64) | 0.32 (0.27–0.36) |
| A+B+C | calphad+scheil | logistic | 0.71 (0.64–0.74) | 0.65 (0.58–0.69) | 0.26 (0.14–0.33) |
| A+B+C | calphad+scheil | random_forest | 0.66 (0.59–0.70) | 0.64 (0.63–0.66) | 0.34 (0.30–0.40) |
| A+B+C | empirical+calphad+scheil | logistic | 0.67 (0.62–0.72) | 0.63 (0.58–0.67) | 0.22 (0.14–0.29) |
| A+B+C | empirical+calphad+scheil | random_forest | 0.62 (0.58–0.67) | 0.62 (0.60–0.64) | 0.31 (0.25–0.37) |

## AUC difference to CALPHAD alone on tiers A + C (checked labels) (paired bootstrap)

AUC of the repeat-averaged out-of-fold probability, minus the AUC of T_solvus/T_solidus (0.67); 2000 bootstrap resamples of the alloys.

| training | features | model | AUC | difference (95 % interval) | share of resamples better |
|---|---|---|---|---|---|
| A+B+C | composition | logistic | 0.59 | -0.07 (-0.21 to +0.08) | 0.16 |
| A+B+C | composition | random_forest | 0.69 | +0.03 (-0.10 to +0.15) | 0.66 |
| A+B+C | empirical | logistic | 0.40 | -0.26 (-0.39 to -0.12) | 0.00 |
| A+B+C | empirical | random_forest | 0.53 | -0.13 (-0.27 to +0.01) | 0.03 |
| A+B+C | calphad | logistic | 0.67 | +0.00 (-0.09 to +0.10) | 0.50 |
| A+B+C | calphad | random_forest | 0.70 | +0.04 (-0.05 to +0.13) | 0.77 |
| A+B+C | calphad without T0 | logistic | 0.59 | -0.07 (-0.13 to -0.01) | 0.01 |
| A+B+C | calphad without T0 | random_forest | 0.67 | -0.00 (-0.09 to +0.09) | 0.48 |
| A+B+C | empirical+calphad | logistic | 0.61 | -0.06 (-0.17 to +0.06) | 0.16 |
| A+B+C | empirical+calphad | random_forest | 0.61 | -0.05 (-0.15 to +0.05) | 0.13 |
| A+B+C | composition+empirical+calphad | logistic | 0.66 | -0.01 (-0.12 to +0.11) | 0.45 |
| A+B+C | composition+empirical+calphad | random_forest | 0.61 | -0.05 (-0.15 to +0.06) | 0.15 |
| A+B+C | calphad+scheil | logistic | 0.70 | +0.04 (-0.08 to +0.16) | 0.76 |
| A+B+C | calphad+scheil | random_forest | 0.65 | -0.02 (-0.10 to +0.07) | 0.33 |
| A+B+C | empirical+calphad+scheil | logistic | 0.65 | -0.02 (-0.14 to +0.11) | 0.39 |
| A+B+C | empirical+calphad+scheil | random_forest | 0.60 | -0.06 (-0.16 to +0.04) | 0.11 |
| A+C only | empirical | logistic | 0.31 | -0.35 (-0.51 to -0.18) | 0.00 |
| A+C only | empirical | random_forest | 0.44 | -0.23 (-0.38 to -0.07) | 0.00 |
| A+C only | calphad | logistic | 0.60 | -0.06 (-0.16 to +0.05) | 0.12 |
| A+C only | calphad | random_forest | 0.57 | -0.10 (-0.21 to +0.02) | 0.04 |
| A+C only | calphad without T0 | logistic | 0.50 | -0.17 (-0.24 to -0.09) | 0.00 |
| A+C only | calphad without T0 | random_forest | 0.56 | -0.11 (-0.22 to +0.01) | 0.03 |
| A+C only | empirical+calphad | logistic | 0.47 | -0.19 (-0.30 to -0.07) | 0.00 |
| A+C only | empirical+calphad | random_forest | 0.52 | -0.15 (-0.27 to -0.01) | 0.02 |
| A+C only | calphad+scheil | logistic | 0.63 | -0.03 (-0.14 to +0.08) | 0.25 |
| A+C only | calphad+scheil | random_forest | 0.55 | -0.12 (-0.21 to -0.02) | 0.01 |

## AUC difference to CALPHAD alone on tier A (curated) (paired bootstrap)

AUC of the repeat-averaged out-of-fold probability, minus the AUC of T_solvus/T_solidus (0.69); 2000 bootstrap resamples of the alloys.

| training | features | model | AUC | difference (95 % interval) | share of resamples better |
|---|---|---|---|---|---|
| A+B+C | composition | logistic | 0.71 | +0.02 (-0.24 to +0.26) | 0.57 |
| A+B+C | composition | random_forest | 0.74 | +0.05 (-0.17 to +0.25) | 0.70 |
| A+B+C | empirical | logistic | 0.44 | -0.25 (-0.48 to -0.03) | 0.01 |
| A+B+C | empirical | random_forest | 0.68 | -0.01 (-0.20 to +0.19) | 0.47 |
| A+B+C | calphad | logistic | 0.75 | +0.06 (-0.10 to +0.23) | 0.74 |
| A+B+C | calphad | random_forest | 0.69 | +0.00 (-0.14 to +0.16) | 0.50 |
| A+B+C | calphad without T0 | logistic | 0.60 | -0.08 (-0.18 to +0.01) | 0.04 |
| A+B+C | calphad without T0 | random_forest | 0.60 | -0.08 (-0.21 to +0.05) | 0.09 |
| A+B+C | empirical+calphad | logistic | 0.69 | +0.00 (-0.18 to +0.18) | 0.51 |
| A+B+C | empirical+calphad | random_forest | 0.73 | +0.04 (-0.10 to +0.19) | 0.72 |
| A+B+C | composition+empirical+calphad | logistic | 0.67 | -0.02 (-0.22 to +0.18) | 0.41 |
| A+B+C | composition+empirical+calphad | random_forest | 0.72 | +0.03 (-0.11 to +0.19) | 0.68 |
| A+B+C | calphad+scheil | logistic | 0.76 | +0.07 (-0.13 to +0.26) | 0.77 |
| A+B+C | calphad+scheil | random_forest | 0.66 | -0.03 (-0.18 to +0.12) | 0.36 |
| A+B+C | empirical+calphad+scheil | logistic | 0.73 | +0.04 (-0.16 to +0.24) | 0.65 |
| A+B+C | empirical+calphad+scheil | random_forest | 0.69 | +0.00 (-0.14 to +0.15) | 0.49 |
| A+C only | empirical | logistic | 0.51 | -0.18 (-0.41 to +0.06) | 0.07 |
| A+C only | empirical | random_forest | 0.59 | -0.09 (-0.32 to +0.13) | 0.21 |
| A+C only | calphad | logistic | 0.72 | +0.04 (-0.10 to +0.19) | 0.68 |
| A+C only | calphad | random_forest | 0.55 | -0.13 (-0.28 to -0.00) | 0.02 |
| A+C only | calphad without T0 | logistic | 0.59 | -0.10 (-0.18 to -0.01) | 0.01 |
| A+C only | calphad without T0 | random_forest | 0.51 | -0.18 (-0.32 to -0.06) | 0.00 |
| A+C only | empirical+calphad | logistic | 0.62 | -0.06 (-0.19 to +0.07) | 0.16 |
| A+C only | empirical+calphad | random_forest | 0.65 | -0.04 (-0.21 to +0.14) | 0.32 |
| A+C only | calphad+scheil | logistic | 0.72 | +0.03 (-0.14 to +0.21) | 0.64 |
| A+C only | calphad+scheil | random_forest | 0.55 | -0.13 (-0.28 to -0.00) | 0.02 |

## External test on tier C (22 alloys, 14 multiphase)

Models fitted on the 165 alloys of tiers A + B whose element system is not in tier C.

| predictor | ROC AUC | multiphase found | false alarms | balanced accuracy | MCC |
|---|---|---|---|---|---|
| window rule (AUC: T_solvus/T_solidus) | 0.59 | 5/14 | 0/8 | 0.68 | 0.41 |
| window rule or T0 > 600 K | – | 5/14 | 0/8 | 0.68 | 0.41 |
| composition, logistic | 0.56 | 5/14 | 0/8 | 0.68 | 0.41 |
| composition, random_forest | 0.62 | 3/14 | 0/8 | 0.61 | 0.30 |
| empirical, logistic | 0.38 | 6/14 | 8/8 | 0.21 | -0.57 |
| empirical, random_forest | 0.41 | 4/14 | 0/8 | 0.64 | 0.36 |
| calphad, logistic | 0.60 | 6/14 | 0/8 | 0.71 | 0.46 |
| calphad, random_forest | 0.71 | 6/14 | 0/8 | 0.71 | 0.46 |
| calphad without T0, logistic | 0.53 | 6/14 | 2/8 | 0.59 | 0.18 |
| calphad without T0, random_forest | 0.67 | 6/14 | 0/8 | 0.71 | 0.46 |
| empirical+calphad, logistic | 0.54 | 5/14 | 0/8 | 0.68 | 0.41 |
| empirical+calphad, random_forest | 0.40 | 5/14 | 0/8 | 0.68 | 0.41 |
| composition+empirical+calphad, logistic | 0.57 | 6/14 | 0/8 | 0.71 | 0.46 |
| composition+empirical+calphad, random_forest | 0.45 | 5/14 | 0/8 | 0.68 | 0.41 |
| calphad+scheil, logistic | 0.64 | 6/14 | 0/8 | 0.71 | 0.46 |
| calphad+scheil, random_forest | 0.72 | 5/14 | 0/8 | 0.68 | 0.41 |
| empirical+calphad+scheil, logistic | 0.57 | 7/14 | 0/8 | 0.75 | 0.52 |
| empirical+calphad+scheil, random_forest | 0.41 | 5/14 | 0/8 | 0.68 | 0.41 |

## External test on tier C without the doubtful alloys (17 alloys, 9 multiphase)

Models fitted on the 165 alloys of tiers A + B whose element system is not in tier C.

| predictor | ROC AUC | multiphase found | false alarms | balanced accuracy | MCC |
|---|---|---|---|---|---|
| window rule (AUC: T_solvus/T_solidus) | 0.90 | 5/9 | 0/8 | 0.78 | 0.61 |
| window rule or T0 > 600 K | – | 5/9 | 0/8 | 0.78 | 0.61 |
| composition, logistic | 0.87 | 5/9 | 0/8 | 0.78 | 0.61 |
| composition, random_forest | 0.90 | 3/9 | 0/8 | 0.67 | 0.44 |
| empirical, logistic | 0.60 | 6/9 | 8/8 | 0.33 | -0.44 |
| empirical, random_forest | 0.64 | 4/9 | 0/8 | 0.72 | 0.52 |
| calphad, logistic | 0.93 | 6/9 | 0/8 | 0.83 | 0.70 |
| calphad, random_forest | 0.89 | 6/9 | 0/8 | 0.83 | 0.70 |
| calphad without T0, logistic | 0.82 | 6/9 | 2/8 | 0.71 | 0.42 |
| calphad without T0, random_forest | 0.88 | 6/9 | 0/8 | 0.83 | 0.70 |
| empirical+calphad, logistic | 0.83 | 5/9 | 0/8 | 0.78 | 0.61 |
| empirical+calphad, random_forest | 0.62 | 5/9 | 0/8 | 0.78 | 0.61 |
| composition+empirical+calphad, logistic | 0.89 | 6/9 | 0/8 | 0.83 | 0.70 |
| composition+empirical+calphad, random_forest | 0.69 | 5/9 | 0/8 | 0.78 | 0.61 |
| calphad+scheil, logistic | 1.00 | 6/9 | 0/8 | 0.83 | 0.70 |
| calphad+scheil, random_forest | 0.88 | 5/9 | 0/8 | 0.78 | 0.61 |
| empirical+calphad+scheil, logistic | 0.89 | 7/9 | 0/8 | 0.89 | 0.79 |
| empirical+calphad+scheil, random_forest | 0.64 | 5/9 | 0/8 | 0.78 | 0.61 |

## Standardised logistic coefficients (fit on all alloys; positive = more likely multiphase)

|                     |   empirical |   calphad |   empirical+calphad |
|:--------------------|------------:|----------:|--------------------:|
| H_mix               |      -0.903 |           |              -0.46  |
| Mo_eq               |       0.072 |           |               0.149 |
| S_mix               |       0.145 |           |               0.312 |
| T0_bcc_hcp_K        |             |     0.631 |               0.528 |
| T_solidus_K         |             |    -0.12  |               0.073 |
| Tm_avg              |       0.41  |           |              -0.247 |
| VEC                 |      -0.443 |           |              -0.269 |
| bcc2_1273K          |             |     0.416 |               0.462 |
| bcc_window_K        |             |    -0.283 |              -0.393 |
| chi_avg             |      -0.493 |           |              -0.202 |
| delta_chi           |      -0.388 |           |              -0.564 |
| delta_r             |       0.304 |           |              -0.743 |
| first_bcc2          |             |     0.164 |               0.144 |
| first_hcp           |             |    -0.242 |              -0.267 |
| first_laves         |             |     0.5   |               0.458 |
| freezing_range_K    |             |    -0.081 |               0.042 |
| hcp_frac_1273K      |             |    -0.142 |              -0.103 |
| laves_frac_1273K    |             |     0.419 |               0.615 |
| log_Omega           |       0.048 |           |               0.013 |
| solvus_over_solidus |             |    -0.01  |               0.125 |
