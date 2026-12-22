# As-cast phase classifier: grouped cross-validation

200 alloys (60 tier A, 118 tier B, 22 tier C), 37 multiphase (12 in tier A, 14 in tier C), 81 element systems. 20 repeats of 5-fold StratifiedGroupKFold by element system; mean (5–95 % over repeats).

## Evaluated on tiers A + C (checked labels)

| training | features | model | ROC AUC | balanced accuracy | MCC |
|---|---|---|---|---|---|
| none | CALPHAD alone | T_solvus/T_solidus; window rule | 0.68 | 0.65 | 0.48 |
| none | CALPHAD alone + T0 | window rule or T0 > 600 K | – | 0.73 | 0.61 |
| none | CALPHAD score: T0(bcc/hcp) | score only | 0.57 | – | – |
| none | CALPHAD score: Scheil lattice-parameter spread | score only | 0.54 | – | – |
| A+B+C | composition | logistic | 0.59 (0.56–0.63) | 0.61 (0.55–0.65) | 0.23 (0.10–0.34) |
| A+B+C | composition | random_forest | 0.67 (0.57–0.75) | 0.56 (0.52–0.60) | 0.23 (0.09–0.37) |
| A+B+C | empirical | logistic | 0.42 (0.39–0.46) | 0.44 (0.40–0.47) | -0.11 (-0.18–-0.05) |
| A+B+C | empirical | random_forest | 0.53 (0.47–0.57) | 0.54 (0.49–0.60) | 0.13 (-0.04–0.31) |
| A+B+C | calphad | logistic | 0.80 (0.69–0.84) | 0.67 (0.60–0.72) | 0.39 (0.27–0.49) |
| A+B+C | calphad | random_forest | 0.76 (0.67–0.82) | 0.64 (0.60–0.66) | 0.41 (0.30–0.47) |
| A+B+C | calphad without T0 | logistic | 0.70 (0.64–0.76) | 0.60 (0.57–0.64) | 0.25 (0.17–0.35) |
| A+B+C | calphad without T0 | random_forest | 0.74 (0.68–0.80) | 0.63 (0.61–0.66) | 0.40 (0.34–0.48) |
| A+B+C | empirical+calphad | logistic | 0.76 (0.67–0.83) | 0.65 (0.60–0.71) | 0.32 (0.23–0.47) |
| A+B+C | empirical+calphad | random_forest | 0.64 (0.59–0.69) | 0.63 (0.61–0.65) | 0.43 (0.35–0.48) |
| A+B+C | composition+empirical+calphad | logistic | 0.76 (0.64–0.83) | 0.66 (0.58–0.74) | 0.35 (0.20–0.49) |
| A+B+C | composition+empirical+calphad | random_forest | 0.64 (0.56–0.69) | 0.63 (0.61–0.65) | 0.43 (0.37–0.48) |
| A+B+C | calphad+scheil | logistic | 0.79 (0.69–0.83) | 0.68 (0.61–0.74) | 0.39 (0.28–0.53) |
| A+B+C | calphad+scheil | random_forest | 0.71 (0.63–0.78) | 0.64 (0.61–0.66) | 0.41 (0.35–0.48) |
| A+B+C | empirical+calphad+scheil | logistic | 0.76 (0.67–0.82) | 0.65 (0.60–0.70) | 0.33 (0.22–0.43) |
| A+B+C | empirical+calphad+scheil | random_forest | 0.62 (0.56–0.69) | 0.63 (0.61–0.65) | 0.43 (0.35–0.48) |
| A+C only | empirical | logistic | 0.32 (0.26–0.38) | 0.37 (0.31–0.41) | -0.25 (-0.36–-0.17) |
| A+C only | empirical | random_forest | 0.44 (0.39–0.50) | 0.45 (0.42–0.49) | -0.11 (-0.24–-0.02) |
| A+C only | calphad | logistic | 0.78 (0.70–0.82) | 0.72 (0.66–0.78) | 0.44 (0.34–0.53) |
| A+C only | calphad | random_forest | 0.65 (0.60–0.69) | 0.56 (0.48–0.61) | 0.13 (-0.06–0.24) |
| A+C only | calphad without T0 | logistic | 0.70 (0.67–0.74) | 0.68 (0.63–0.73) | 0.35 (0.26–0.45) |
| A+C only | calphad without T0 | random_forest | 0.64 (0.59–0.68) | 0.54 (0.46–0.59) | 0.09 (-0.12–0.17) |
| A+C only | empirical+calphad | logistic | 0.69 (0.65–0.73) | 0.64 (0.58–0.70) | 0.28 (0.17–0.39) |
| A+C only | empirical+calphad | random_forest | 0.55 (0.48–0.62) | 0.50 (0.43–0.61) | -0.01 (-0.19–0.25) |
| A+C only | calphad+scheil | logistic | 0.73 (0.59–0.79) | 0.67 (0.60–0.74) | 0.35 (0.21–0.46) |
| A+C only | calphad+scheil | random_forest | 0.64 (0.59–0.69) | 0.56 (0.50–0.60) | 0.13 (-0.01–0.23) |

## Evaluated on tiers A + C without the doubtful alloys

| training | features | model | ROC AUC | balanced accuracy | MCC |
|---|---|---|---|---|---|
| none | CALPHAD alone | T_solvus/T_solidus; window rule | 0.76 | 0.69 | 0.56 |
| none | CALPHAD alone + T0 | window rule or T0 > 600 K | – | 0.79 | 0.70 |
| none | CALPHAD score: T0(bcc/hcp) | score only | 0.59 | – | – |
| none | CALPHAD score: Scheil lattice-parameter spread | score only | 0.60 | – | – |
| A+B+C | composition | logistic | 0.72 (0.68–0.75) | 0.66 (0.61–0.70) | 0.31 (0.19–0.42) |
| A+B+C | composition | random_forest | 0.77 (0.65–0.85) | 0.58 (0.53–0.62) | 0.28 (0.12–0.43) |
| A+B+C | empirical | logistic | 0.51 (0.46–0.57) | 0.49 (0.44–0.53) | -0.02 (-0.11–0.05) |
| A+B+C | empirical | random_forest | 0.65 (0.58–0.69) | 0.56 (0.50–0.63) | 0.18 (-0.02–0.37) |
| A+B+C | calphad | logistic | 0.82 (0.68–0.86) | 0.72 (0.63–0.77) | 0.47 (0.33–0.57) |
| A+B+C | calphad | random_forest | 0.81 (0.71–0.88) | 0.68 (0.62–0.71) | 0.48 (0.36–0.55) |
| A+B+C | calphad without T0 | logistic | 0.73 (0.67–0.77) | 0.64 (0.61–0.68) | 0.31 (0.24–0.42) |
| A+B+C | calphad without T0 | random_forest | 0.78 (0.71–0.85) | 0.67 (0.63–0.70) | 0.47 (0.41–0.56) |
| A+B+C | empirical+calphad | logistic | 0.80 (0.68–0.85) | 0.69 (0.64–0.77) | 0.40 (0.30–0.54) |
| A+B+C | empirical+calphad | random_forest | 0.73 (0.67–0.79) | 0.66 (0.63–0.69) | 0.50 (0.41–0.56) |
| A+B+C | composition+empirical+calphad | logistic | 0.79 (0.66–0.85) | 0.71 (0.61–0.78) | 0.42 (0.27–0.53) |
| A+B+C | composition+empirical+calphad | random_forest | 0.73 (0.65–0.79) | 0.66 (0.63–0.69) | 0.50 (0.43–0.56) |
| A+B+C | calphad+scheil | logistic | 0.82 (0.69–0.86) | 0.73 (0.64–0.79) | 0.48 (0.34–0.58) |
| A+B+C | calphad+scheil | random_forest | 0.78 (0.68–0.86) | 0.68 (0.63–0.71) | 0.48 (0.41–0.56) |
| A+B+C | empirical+calphad+scheil | logistic | 0.81 (0.68–0.86) | 0.70 (0.64–0.75) | 0.41 (0.30–0.53) |
| A+B+C | empirical+calphad+scheil | random_forest | 0.72 (0.65–0.77) | 0.66 (0.64–0.69) | 0.50 (0.42–0.56) |
| A+C only | empirical | logistic | 0.39 (0.32–0.46) | 0.41 (0.33–0.46) | -0.17 (-0.30–-0.08) |
| A+C only | empirical | random_forest | 0.52 (0.46–0.59) | 0.47 (0.42–0.51) | -0.07 (-0.22–0.03) |
| A+C only | calphad | logistic | 0.81 (0.70–0.84) | 0.76 (0.69–0.81) | 0.49 (0.36–0.57) |
| A+C only | calphad | random_forest | 0.68 (0.62–0.73) | 0.60 (0.49–0.66) | 0.20 (-0.02–0.32) |
| A+C only | calphad without T0 | logistic | 0.72 (0.66–0.75) | 0.68 (0.64–0.72) | 0.35 (0.28–0.43) |
| A+C only | calphad without T0 | random_forest | 0.67 (0.60–0.72) | 0.58 (0.47–0.64) | 0.16 (-0.08–0.26) |
| A+C only | empirical+calphad | logistic | 0.78 (0.69–0.83) | 0.71 (0.64–0.78) | 0.38 (0.26–0.51) |
| A+C only | empirical+calphad | random_forest | 0.63 (0.55–0.73) | 0.52 (0.43–0.66) | 0.04 (-0.15–0.33) |
| A+C only | calphad+scheil | logistic | 0.77 (0.62–0.84) | 0.74 (0.60–0.82) | 0.44 (0.19–0.59) |
| A+C only | calphad+scheil | random_forest | 0.68 (0.62–0.73) | 0.60 (0.53–0.64) | 0.20 (0.05–0.31) |

## Evaluated on tier A (curated)

| training | features | model | ROC AUC | balanced accuracy | MCC |
|---|---|---|---|---|---|
| none | CALPHAD alone | T_solvus/T_solidus; window rule | 0.71 | 0.62 | 0.46 |
| none | CALPHAD alone + T0 | window rule or T0 > 600 K | – | 0.79 | 0.73 |
| none | CALPHAD score: T0(bcc/hcp) | score only | 0.66 | – | – |
| none | CALPHAD score: Scheil lattice-parameter spread | score only | 0.44 | – | – |
| A+B+C | composition | logistic | 0.70 (0.63–0.75) | 0.65 (0.59–0.70) | 0.27 (0.16–0.35) |
| A+B+C | composition | random_forest | 0.72 (0.57–0.82) | 0.59 (0.52–0.63) | 0.29 (0.08–0.45) |
| A+B+C | empirical | logistic | 0.45 (0.40–0.53) | 0.46 (0.37–0.53) | -0.07 (-0.21–0.05) |
| A+B+C | empirical | random_forest | 0.65 (0.45–0.73) | 0.53 (0.45–0.58) | 0.10 (-0.15–0.37) |
| A+B+C | calphad | logistic | 0.77 (0.53–0.84) | 0.70 (0.55–0.78) | 0.39 (0.11–0.56) |
| A+B+C | calphad | random_forest | 0.76 (0.58–0.84) | 0.62 (0.52–0.66) | 0.34 (0.07–0.46) |
| A+B+C | calphad without T0 | logistic | 0.63 (0.53–0.69) | 0.57 (0.51–0.62) | 0.14 (0.02–0.29) |
| A+B+C | calphad without T0 | random_forest | 0.71 (0.56–0.80) | 0.60 (0.53–0.65) | 0.30 (0.14–0.46) |
| A+B+C | empirical+calphad | logistic | 0.76 (0.53–0.84) | 0.67 (0.54–0.78) | 0.31 (0.08–0.55) |
| A+B+C | empirical+calphad | random_forest | 0.71 (0.57–0.82) | 0.59 (0.54–0.63) | 0.37 (0.26–0.46) |
| A+B+C | composition+empirical+calphad | logistic | 0.73 (0.48–0.82) | 0.64 (0.53–0.72) | 0.27 (0.06–0.42) |
| A+B+C | composition+empirical+calphad | random_forest | 0.72 (0.56–0.81) | 0.60 (0.54–0.63) | 0.37 (0.26–0.46) |
| A+B+C | calphad+scheil | logistic | 0.76 (0.53–0.82) | 0.73 (0.57–0.81) | 0.43 (0.17–0.58) |
| A+B+C | calphad+scheil | random_forest | 0.74 (0.56–0.81) | 0.62 (0.53–0.66) | 0.35 (0.14–0.46) |
| A+B+C | empirical+calphad+scheil | logistic | 0.75 (0.52–0.83) | 0.68 (0.56–0.77) | 0.34 (0.12–0.51) |
| A+B+C | empirical+calphad+scheil | random_forest | 0.71 (0.54–0.80) | 0.59 (0.54–0.63) | 0.36 (0.26–0.46) |
| A+C only | empirical | logistic | 0.50 (0.43–0.58) | 0.46 (0.38–0.52) | -0.07 (-0.19–0.03) |
| A+C only | empirical | random_forest | 0.58 (0.53–0.66) | 0.51 (0.40–0.58) | 0.01 (-0.21–0.15) |
| A+C only | calphad | logistic | 0.76 (0.58–0.82) | 0.75 (0.63–0.80) | 0.42 (0.24–0.55) |
| A+C only | calphad | random_forest | 0.59 (0.52–0.64) | 0.52 (0.47–0.56) | 0.04 (-0.06–0.12) |
| A+C only | calphad without T0 | logistic | 0.61 (0.52–0.66) | 0.60 (0.57–0.64) | 0.18 (0.12–0.23) |
| A+C only | calphad without T0 | random_forest | 0.57 (0.50–0.61) | 0.50 (0.44–0.54) | 0.00 (-0.12–0.08) |
| A+C only | empirical+calphad | logistic | 0.72 (0.68–0.77) | 0.66 (0.58–0.73) | 0.27 (0.14–0.38) |
| A+C only | empirical+calphad | random_forest | 0.63 (0.55–0.69) | 0.54 (0.45–0.62) | 0.07 (-0.10–0.22) |
| A+C only | calphad+scheil | logistic | 0.74 (0.58–0.79) | 0.73 (0.60–0.79) | 0.39 (0.19–0.49) |
| A+C only | calphad+scheil | random_forest | 0.59 (0.54–0.64) | 0.52 (0.47–0.57) | 0.03 (-0.06–0.14) |

## Evaluated on all

| training | features | model | ROC AUC | balanced accuracy | MCC |
|---|---|---|---|---|---|
| none | CALPHAD alone | T_solvus/T_solidus; window rule | 0.71 | 0.66 | 0.41 |
| none | CALPHAD alone + T0 | window rule or T0 > 600 K | – | 0.72 | 0.49 |
| none | CALPHAD score: T0(bcc/hcp) | score only | 0.55 | – | – |
| none | CALPHAD score: Scheil lattice-parameter spread | score only | 0.58 | – | – |
| A+B+C | composition | logistic | 0.63 (0.61–0.66) | 0.63 (0.60–0.65) | 0.21 (0.16–0.25) |
| A+B+C | composition | random_forest | 0.70 (0.63–0.74) | 0.59 (0.56–0.61) | 0.25 (0.18–0.32) |
| A+B+C | empirical | logistic | 0.51 (0.49–0.55) | 0.51 (0.47–0.55) | 0.01 (-0.04–0.07) |
| A+B+C | empirical | random_forest | 0.59 (0.55–0.62) | 0.58 (0.52–0.62) | 0.20 (0.05–0.35) |
| A+B+C | calphad | logistic | 0.78 (0.71–0.81) | 0.66 (0.62–0.70) | 0.29 (0.21–0.36) |
| A+B+C | calphad | random_forest | 0.75 (0.69–0.80) | 0.66 (0.64–0.67) | 0.36 (0.31–0.40) |
| A+B+C | calphad without T0 | logistic | 0.72 (0.69–0.76) | 0.63 (0.61–0.65) | 0.23 (0.19–0.28) |
| A+B+C | calphad without T0 | random_forest | 0.73 (0.68–0.77) | 0.65 (0.62–0.67) | 0.34 (0.28–0.40) |
| A+B+C | empirical+calphad | logistic | 0.74 (0.69–0.79) | 0.65 (0.62–0.69) | 0.26 (0.21–0.34) |
| A+B+C | empirical+calphad | random_forest | 0.67 (0.64–0.72) | 0.63 (0.61–0.65) | 0.33 (0.29–0.37) |
| A+B+C | composition+empirical+calphad | logistic | 0.76 (0.69–0.80) | 0.67 (0.61–0.75) | 0.31 (0.21–0.44) |
| A+B+C | composition+empirical+calphad | random_forest | 0.68 (0.64–0.72) | 0.63 (0.61–0.65) | 0.34 (0.28–0.40) |
| A+B+C | calphad+scheil | logistic | 0.78 (0.70–0.82) | 0.68 (0.64–0.71) | 0.32 (0.26–0.38) |
| A+B+C | calphad+scheil | random_forest | 0.70 (0.64–0.75) | 0.65 (0.63–0.67) | 0.35 (0.30–0.38) |
| A+B+C | empirical+calphad+scheil | logistic | 0.74 (0.68–0.80) | 0.65 (0.61–0.70) | 0.27 (0.19–0.34) |
| A+B+C | empirical+calphad+scheil | random_forest | 0.65 (0.60–0.70) | 0.63 (0.62–0.66) | 0.34 (0.30–0.40) |

## AUC difference to CALPHAD alone on tiers A + C (checked labels) (paired bootstrap)

AUC of the repeat-averaged out-of-fold probability, minus the AUC of T_solvus/T_solidus (0.68); 2000 bootstrap resamples of the alloys.

| training | features | model | AUC | difference (95 % interval) | share of resamples better |
|---|---|---|---|---|---|
| A+B+C | composition | logistic | 0.59 | -0.08 (-0.22 to +0.05) | 0.12 |
| A+B+C | composition | random_forest | 0.69 | +0.01 (-0.10 to +0.14) | 0.58 |
| A+B+C | empirical | logistic | 0.40 | -0.27 (-0.41 to -0.13) | 0.00 |
| A+B+C | empirical | random_forest | 0.53 | -0.14 (-0.26 to -0.01) | 0.02 |
| A+B+C | calphad | logistic | 0.81 | +0.13 (+0.04 to +0.24) | 1.00 |
| A+B+C | calphad | random_forest | 0.78 | +0.11 (+0.01 to +0.21) | 0.99 |
| A+B+C | calphad without T0 | logistic | 0.71 | +0.03 (-0.05 to +0.13) | 0.74 |
| A+B+C | calphad without T0 | random_forest | 0.75 | +0.07 (-0.03 to +0.17) | 0.92 |
| A+B+C | empirical+calphad | logistic | 0.79 | +0.11 (+0.01 to +0.23) | 0.98 |
| A+B+C | empirical+calphad | random_forest | 0.64 | -0.03 (-0.12 to +0.06) | 0.21 |
| A+B+C | composition+empirical+calphad | logistic | 0.78 | +0.11 (-0.00 to +0.22) | 0.97 |
| A+B+C | composition+empirical+calphad | random_forest | 0.65 | -0.03 (-0.12 to +0.07) | 0.24 |
| A+B+C | calphad+scheil | logistic | 0.81 | +0.14 (+0.03 to +0.26) | 0.99 |
| A+B+C | calphad+scheil | random_forest | 0.72 | +0.05 (-0.04 to +0.14) | 0.85 |
| A+B+C | empirical+calphad+scheil | logistic | 0.78 | +0.10 (-0.01 to +0.22) | 0.96 |
| A+B+C | empirical+calphad+scheil | random_forest | 0.63 | -0.05 (-0.14 to +0.05) | 0.14 |
| A+C only | empirical | logistic | 0.31 | -0.36 (-0.53 to -0.19) | 0.00 |
| A+C only | empirical | random_forest | 0.44 | -0.24 (-0.39 to -0.08) | 0.00 |
| A+C only | calphad | logistic | 0.80 | +0.12 (+0.03 to +0.23) | 0.99 |
| A+C only | calphad | random_forest | 0.66 | -0.01 (-0.10 to +0.09) | 0.39 |
| A+C only | calphad without T0 | logistic | 0.71 | +0.04 (-0.05 to +0.14) | 0.78 |
| A+C only | calphad without T0 | random_forest | 0.64 | -0.03 (-0.13 to +0.07) | 0.26 |
| A+C only | empirical+calphad | logistic | 0.70 | +0.02 (-0.06 to +0.10) | 0.67 |
| A+C only | empirical+calphad | random_forest | 0.57 | -0.11 (-0.22 to +0.00) | 0.03 |
| A+C only | calphad+scheil | logistic | 0.78 | +0.11 (+0.01 to +0.21) | 0.99 |
| A+C only | calphad+scheil | random_forest | 0.65 | -0.02 (-0.11 to +0.07) | 0.28 |

## AUC difference to CALPHAD alone on tier A (curated) (paired bootstrap)

AUC of the repeat-averaged out-of-fold probability, minus the AUC of T_solvus/T_solidus (0.71); 2000 bootstrap resamples of the alloys.

| training | features | model | AUC | difference (95 % interval) | share of resamples better |
|---|---|---|---|---|---|
| A+B+C | composition | logistic | 0.71 | -0.01 (-0.24 to +0.22) | 0.49 |
| A+B+C | composition | random_forest | 0.74 | +0.03 (-0.18 to +0.21) | 0.62 |
| A+B+C | empirical | logistic | 0.44 | -0.28 (-0.52 to -0.03) | 0.01 |
| A+B+C | empirical | random_forest | 0.68 | -0.03 (-0.22 to +0.15) | 0.36 |
| A+B+C | calphad | logistic | 0.81 | +0.10 (-0.05 to +0.26) | 0.88 |
| A+B+C | calphad | random_forest | 0.79 | +0.07 (-0.07 to +0.23) | 0.83 |
| A+B+C | calphad without T0 | logistic | 0.61 | -0.10 (-0.19 to -0.01) | 0.02 |
| A+B+C | calphad without T0 | random_forest | 0.72 | +0.01 (-0.14 to +0.16) | 0.53 |
| A+B+C | empirical+calphad | logistic | 0.79 | +0.08 (-0.09 to +0.25) | 0.82 |
| A+B+C | empirical+calphad | random_forest | 0.74 | +0.03 (-0.09 to +0.16) | 0.68 |
| A+B+C | composition+empirical+calphad | logistic | 0.77 | +0.05 (-0.13 to +0.23) | 0.72 |
| A+B+C | composition+empirical+calphad | random_forest | 0.74 | +0.03 (-0.11 to +0.17) | 0.67 |
| A+B+C | calphad+scheil | logistic | 0.79 | +0.08 (-0.09 to +0.26) | 0.81 |
| A+B+C | calphad+scheil | random_forest | 0.77 | +0.05 (-0.09 to +0.20) | 0.76 |
| A+B+C | empirical+calphad+scheil | logistic | 0.78 | +0.06 (-0.13 to +0.25) | 0.75 |
| A+B+C | empirical+calphad+scheil | random_forest | 0.73 | +0.02 (-0.11 to +0.16) | 0.62 |
| A+C only | empirical | logistic | 0.51 | -0.20 (-0.45 to +0.05) | 0.06 |
| A+C only | empirical | random_forest | 0.59 | -0.12 (-0.35 to +0.10) | 0.14 |
| A+C only | calphad | logistic | 0.79 | +0.08 (-0.05 to +0.22) | 0.89 |
| A+C only | calphad | random_forest | 0.59 | -0.12 (-0.26 to +0.02) | 0.04 |
| A+C only | calphad without T0 | logistic | 0.63 | -0.08 (-0.18 to +0.02) | 0.05 |
| A+C only | calphad without T0 | random_forest | 0.57 | -0.14 (-0.29 to -0.02) | 0.02 |
| A+C only | empirical+calphad | logistic | 0.74 | +0.03 (-0.09 to +0.16) | 0.65 |
| A+C only | empirical+calphad | random_forest | 0.64 | -0.07 (-0.24 to +0.10) | 0.20 |
| A+C only | calphad+scheil | logistic | 0.80 | +0.08 (-0.07 to +0.25) | 0.85 |
| A+C only | calphad+scheil | random_forest | 0.60 | -0.12 (-0.25 to +0.01) | 0.03 |

## External test on tier C (22 alloys, 14 multiphase)

Models fitted on the 165 alloys of tiers A + B whose element system is not in tier C.

| predictor | ROC AUC | multiphase found | false alarms | balanced accuracy | MCC |
|---|---|---|---|---|---|
| window rule (AUC: T_solvus/T_solidus) | 0.55 | 5/14 | 0/8 | 0.68 | 0.41 |
| window rule or T0 > 600 K | – | 5/14 | 0/8 | 0.68 | 0.41 |
| composition, logistic | 0.56 | 5/14 | 0/8 | 0.68 | 0.41 |
| composition, random_forest | 0.62 | 3/14 | 0/8 | 0.61 | 0.30 |
| empirical, logistic | 0.38 | 6/14 | 8/8 | 0.21 | -0.57 |
| empirical, random_forest | 0.41 | 4/14 | 0/8 | 0.64 | 0.36 |
| calphad, logistic | 0.69 | 7/14 | 0/8 | 0.75 | 0.52 |
| calphad, random_forest | 0.62 | 6/14 | 0/8 | 0.71 | 0.46 |
| calphad without T0, logistic | 0.55 | 7/14 | 2/8 | 0.62 | 0.24 |
| calphad without T0, random_forest | 0.70 | 5/14 | 0/8 | 0.68 | 0.41 |
| empirical+calphad, logistic | 0.61 | 7/14 | 0/8 | 0.75 | 0.52 |
| empirical+calphad, random_forest | 0.45 | 5/14 | 0/8 | 0.68 | 0.41 |
| composition+empirical+calphad, logistic | 0.64 | 8/14 | 0/8 | 0.79 | 0.57 |
| composition+empirical+calphad, random_forest | 0.46 | 5/14 | 0/8 | 0.68 | 0.41 |
| calphad+scheil, logistic | 0.65 | 7/14 | 0/8 | 0.75 | 0.52 |
| calphad+scheil, random_forest | 0.70 | 4/14 | 0/8 | 0.64 | 0.36 |
| empirical+calphad+scheil, logistic | 0.64 | 7/14 | 0/8 | 0.75 | 0.52 |
| empirical+calphad+scheil, random_forest | 0.42 | 5/14 | 0/8 | 0.68 | 0.41 |

## External test on tier C without the doubtful alloys (17 alloys, 9 multiphase)

Models fitted on the 165 alloys of tiers A + B whose element system is not in tier C.

| predictor | ROC AUC | multiphase found | false alarms | balanced accuracy | MCC |
|---|---|---|---|---|---|
| window rule (AUC: T_solvus/T_solidus) | 0.86 | 5/9 | 0/8 | 0.78 | 0.61 |
| window rule or T0 > 600 K | – | 5/9 | 0/8 | 0.78 | 0.61 |
| composition, logistic | 0.87 | 5/9 | 0/8 | 0.78 | 0.61 |
| composition, random_forest | 0.90 | 3/9 | 0/8 | 0.67 | 0.44 |
| empirical, logistic | 0.60 | 6/9 | 8/8 | 0.33 | -0.44 |
| empirical, random_forest | 0.64 | 4/9 | 0/8 | 0.72 | 0.52 |
| calphad, logistic | 0.93 | 7/9 | 0/8 | 0.89 | 0.79 |
| calphad, random_forest | 0.94 | 6/9 | 0/8 | 0.83 | 0.70 |
| calphad without T0, logistic | 0.86 | 7/9 | 2/8 | 0.76 | 0.53 |
| calphad without T0, random_forest | 0.99 | 5/9 | 0/8 | 0.78 | 0.61 |
| empirical+calphad, logistic | 0.94 | 7/9 | 0/8 | 0.89 | 0.79 |
| empirical+calphad, random_forest | 0.67 | 5/9 | 0/8 | 0.78 | 0.61 |
| composition+empirical+calphad, logistic | 0.89 | 8/9 | 0/8 | 0.94 | 0.89 |
| composition+empirical+calphad, random_forest | 0.69 | 5/9 | 0/8 | 0.78 | 0.61 |
| calphad+scheil, logistic | 1.00 | 7/9 | 0/8 | 0.89 | 0.79 |
| calphad+scheil, random_forest | 0.94 | 4/9 | 0/8 | 0.72 | 0.52 |
| empirical+calphad+scheil, logistic | 1.00 | 7/9 | 0/8 | 0.89 | 0.79 |
| empirical+calphad+scheil, random_forest | 0.65 | 5/9 | 0/8 | 0.78 | 0.61 |

## Standardised logistic coefficients (fit on all alloys; positive = more likely multiphase)

|                     |   empirical |   calphad |   empirical+calphad |
|:--------------------|------------:|----------:|--------------------:|
| H_mix               |      -0.903 |           |              -0.259 |
| Mo_eq               |       0.072 |           |               0.003 |
| S_mix               |       0.145 |           |               0.294 |
| T0_bcc_hcp_K        |             |     0.743 |               0.638 |
| T_solidus_K         |             |    -0.113 |               0.077 |
| Tm_avg              |       0.41  |           |              -0.142 |
| VEC                 |      -0.443 |           |              -0.252 |
| bcc2_1273K          |             |     0.561 |               0.579 |
| bcc_window_K        |             |    -0.289 |              -0.323 |
| chi_avg             |      -0.493 |           |              -0.112 |
| delta_chi           |      -0.388 |           |              -0.461 |
| delta_r             |       0.304 |           |              -0.539 |
| first_bcc2          |             |     0.147 |               0.142 |
| first_hcp           |             |    -0.443 |              -0.469 |
| first_laves         |             |     0.957 |               0.908 |
| freezing_range_K    |             |    -0.127 |               0.028 |
| hcp_frac_1273K      |             |    -0.186 |              -0.158 |
| laves_frac_1273K    |             |     0.149 |               0.397 |
| log_Omega           |       0.048 |           |              -0.005 |
| solvus_over_solidus |             |    -0.053 |               0.014 |
