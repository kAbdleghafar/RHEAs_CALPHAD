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
| A+B+C | calphad | logistic | 0.78 (0.67–0.85) | 0.65 (0.58–0.74) | 0.34 (0.21–0.53) |
| A+B+C | calphad | random_forest | 0.71 (0.65–0.77) | 0.65 (0.61–0.67) | 0.44 (0.35–0.52) |
| A+B+C | calphad without T0 | logistic | 0.70 (0.66–0.76) | 0.59 (0.54–0.65) | 0.20 (0.08–0.36) |
| A+B+C | calphad without T0 | random_forest | 0.69 (0.65–0.73) | 0.64 (0.61–0.66) | 0.40 (0.35–0.47) |
| A+B+C | empirical+calphad | logistic | 0.77 (0.65–0.82) | 0.63 (0.58–0.70) | 0.30 (0.19–0.43) |
| A+B+C | empirical+calphad | random_forest | 0.67 (0.62–0.72) | 0.64 (0.62–0.67) | 0.44 (0.38–0.52) |
| A+B+C | composition+empirical+calphad | logistic | 0.75 (0.62–0.82) | 0.66 (0.60–0.70) | 0.34 (0.21–0.43) |
| A+B+C | composition+empirical+calphad | random_forest | 0.66 (0.60–0.71) | 0.63 (0.61–0.65) | 0.41 (0.35–0.48) |
| A+B+C | calphad+scheil | logistic | 0.79 (0.68–0.84) | 0.66 (0.57–0.75) | 0.34 (0.18–0.50) |
| A+B+C | calphad+scheil | random_forest | 0.70 (0.62–0.75) | 0.64 (0.61–0.66) | 0.42 (0.35–0.48) |
| A+B+C | empirical+calphad+scheil | logistic | 0.76 (0.65–0.82) | 0.63 (0.55–0.70) | 0.28 (0.13–0.43) |
| A+B+C | empirical+calphad+scheil | random_forest | 0.65 (0.60–0.71) | 0.63 (0.61–0.65) | 0.42 (0.35–0.48) |
| A+C only | empirical | logistic | 0.32 (0.26–0.38) | 0.37 (0.31–0.41) | -0.25 (-0.36–-0.17) |
| A+C only | empirical | random_forest | 0.44 (0.39–0.50) | 0.45 (0.42–0.49) | -0.11 (-0.24–-0.02) |
| A+C only | calphad | logistic | 0.72 (0.66–0.76) | 0.62 (0.56–0.67) | 0.24 (0.11–0.35) |
| A+C only | calphad | random_forest | 0.61 (0.56–0.65) | 0.51 (0.42–0.57) | 0.01 (-0.17–0.14) |
| A+C only | calphad without T0 | logistic | 0.65 (0.61–0.68) | 0.57 (0.53–0.60) | 0.14 (0.06–0.20) |
| A+C only | calphad without T0 | random_forest | 0.59 (0.54–0.63) | 0.50 (0.40–0.55) | -0.01 (-0.23–0.10) |
| A+C only | empirical+calphad | logistic | 0.64 (0.59–0.67) | 0.58 (0.50–0.63) | 0.15 (0.00–0.24) |
| A+C only | empirical+calphad | random_forest | 0.56 (0.48–0.61) | 0.50 (0.43–0.59) | -0.01 (-0.17–0.21) |
| A+C only | calphad+scheil | logistic | 0.64 (0.53–0.71) | 0.62 (0.54–0.68) | 0.24 (0.09–0.33) |
| A+C only | calphad+scheil | random_forest | 0.61 (0.57–0.67) | 0.54 (0.44–0.57) | 0.07 (-0.12–0.14) |

## Evaluated on tiers A + C without the doubtful alloys

| training | features | model | ROC AUC | balanced accuracy | MCC |
|---|---|---|---|---|---|
| none | CALPHAD alone | T_solvus/T_solidus; window rule | 0.76 | 0.69 | 0.56 |
| none | CALPHAD alone + T0 | window rule or T0 > 600 K | – | 0.79 | 0.70 |
| none | CALPHAD score: T0(bcc/hcp) | score only | 0.59 | – | – |
| none | CALPHAD score: Scheil lattice-parameter spread | score only | 0.59 | – | – |
| A+B+C | composition | logistic | 0.72 (0.68–0.75) | 0.66 (0.61–0.70) | 0.31 (0.19–0.42) |
| A+B+C | composition | random_forest | 0.77 (0.65–0.85) | 0.58 (0.53–0.62) | 0.28 (0.12–0.43) |
| A+B+C | empirical | logistic | 0.51 (0.46–0.57) | 0.49 (0.44–0.53) | -0.02 (-0.11–0.05) |
| A+B+C | empirical | random_forest | 0.65 (0.58–0.69) | 0.56 (0.50–0.63) | 0.18 (-0.02–0.37) |
| A+B+C | calphad | logistic | 0.78 (0.64–0.83) | 0.69 (0.62–0.75) | 0.39 (0.26–0.55) |
| A+B+C | calphad | random_forest | 0.73 (0.65–0.79) | 0.69 (0.64–0.71) | 0.51 (0.42–0.59) |
| A+B+C | calphad without T0 | logistic | 0.70 (0.64–0.73) | 0.62 (0.55–0.67) | 0.25 (0.10–0.38) |
| A+B+C | calphad without T0 | random_forest | 0.71 (0.66–0.75) | 0.67 (0.63–0.71) | 0.47 (0.41–0.54) |
| A+B+C | empirical+calphad | logistic | 0.78 (0.64–0.83) | 0.68 (0.61–0.75) | 0.38 (0.23–0.50) |
| A+B+C | empirical+calphad | random_forest | 0.73 (0.67–0.79) | 0.67 (0.64–0.71) | 0.51 (0.46–0.59) |
| A+B+C | composition+empirical+calphad | logistic | 0.78 (0.64–0.83) | 0.71 (0.64–0.76) | 0.43 (0.28–0.53) |
| A+B+C | composition+empirical+calphad | random_forest | 0.74 (0.67–0.80) | 0.66 (0.63–0.69) | 0.48 (0.41–0.56) |
| A+B+C | calphad+scheil | logistic | 0.80 (0.66–0.85) | 0.70 (0.60–0.77) | 0.41 (0.24–0.56) |
| A+B+C | calphad+scheil | random_forest | 0.73 (0.63–0.80) | 0.67 (0.63–0.71) | 0.49 (0.41–0.56) |
| A+B+C | empirical+calphad+scheil | logistic | 0.78 (0.65–0.84) | 0.68 (0.59–0.76) | 0.37 (0.19–0.53) |
| A+B+C | empirical+calphad+scheil | random_forest | 0.73 (0.66–0.78) | 0.66 (0.63–0.69) | 0.49 (0.41–0.56) |
| A+C only | empirical | logistic | 0.39 (0.32–0.46) | 0.41 (0.33–0.46) | -0.17 (-0.30–-0.08) |
| A+C only | empirical | random_forest | 0.52 (0.46–0.59) | 0.47 (0.42–0.51) | -0.07 (-0.22–0.03) |
| A+C only | calphad | logistic | 0.74 (0.67–0.79) | 0.68 (0.60–0.73) | 0.33 (0.20–0.43) |
| A+C only | calphad | random_forest | 0.63 (0.57–0.69) | 0.54 (0.44–0.63) | 0.08 (-0.13–0.23) |
| A+C only | calphad without T0 | logistic | 0.67 (0.62–0.71) | 0.62 (0.57–0.66) | 0.21 (0.13–0.29) |
| A+C only | calphad without T0 | random_forest | 0.61 (0.56–0.65) | 0.53 (0.40–0.61) | 0.06 (-0.20–0.19) |
| A+C only | empirical+calphad | logistic | 0.72 (0.66–0.77) | 0.64 (0.54–0.70) | 0.25 (0.08–0.36) |
| A+C only | empirical+calphad | random_forest | 0.64 (0.55–0.72) | 0.52 (0.44–0.63) | 0.04 (-0.14–0.28) |
| A+C only | calphad+scheil | logistic | 0.72 (0.56–0.79) | 0.69 (0.58–0.75) | 0.34 (0.16–0.45) |
| A+C only | calphad+scheil | random_forest | 0.65 (0.60–0.72) | 0.58 (0.47–0.63) | 0.14 (-0.07–0.23) |

## Evaluated on tier A (curated)

| training | features | model | ROC AUC | balanced accuracy | MCC |
|---|---|---|---|---|---|
| none | CALPHAD alone | T_solvus/T_solidus; window rule | 0.70 | 0.62 | 0.46 |
| none | CALPHAD alone + T0 | window rule or T0 > 600 K | – | 0.79 | 0.73 |
| none | CALPHAD score: T0(bcc/hcp) | score only | 0.66 | – | – |
| none | CALPHAD score: Scheil lattice-parameter spread | score only | 0.44 | – | – |
| A+B+C | composition | logistic | 0.70 (0.63–0.75) | 0.65 (0.59–0.70) | 0.27 (0.16–0.35) |
| A+B+C | composition | random_forest | 0.72 (0.57–0.82) | 0.59 (0.52–0.63) | 0.29 (0.08–0.45) |
| A+B+C | empirical | logistic | 0.45 (0.40–0.53) | 0.46 (0.37–0.53) | -0.07 (-0.21–0.05) |
| A+B+C | empirical | random_forest | 0.65 (0.45–0.73) | 0.53 (0.45–0.58) | 0.10 (-0.15–0.37) |
| A+B+C | calphad | logistic | 0.74 (0.50–0.81) | 0.66 (0.53–0.75) | 0.31 (0.07–0.52) |
| A+B+C | calphad | random_forest | 0.70 (0.59–0.77) | 0.63 (0.54–0.67) | 0.39 (0.24–0.53) |
| A+B+C | calphad without T0 | logistic | 0.60 (0.52–0.65) | 0.54 (0.45–0.62) | 0.08 (-0.10–0.26) |
| A+B+C | calphad without T0 | random_forest | 0.66 (0.59–0.72) | 0.60 (0.53–0.66) | 0.31 (0.14–0.45) |
| A+B+C | empirical+calphad | logistic | 0.74 (0.49–0.84) | 0.65 (0.53–0.76) | 0.28 (0.06–0.48) |
| A+B+C | empirical+calphad | random_forest | 0.74 (0.60–0.83) | 0.61 (0.54–0.67) | 0.38 (0.26–0.53) |
| A+B+C | composition+empirical+calphad | logistic | 0.72 (0.48–0.82) | 0.67 (0.55–0.77) | 0.32 (0.11–0.51) |
| A+B+C | composition+empirical+calphad | random_forest | 0.73 (0.60–0.85) | 0.60 (0.53–0.66) | 0.35 (0.14–0.46) |
| A+B+C | calphad+scheil | logistic | 0.74 (0.51–0.82) | 0.68 (0.51–0.80) | 0.33 (0.02–0.55) |
| A+B+C | calphad+scheil | random_forest | 0.71 (0.55–0.79) | 0.62 (0.53–0.67) | 0.37 (0.14–0.53) |
| A+B+C | empirical+calphad+scheil | logistic | 0.72 (0.49–0.81) | 0.66 (0.49–0.77) | 0.29 (-0.02–0.51) |
| A+B+C | empirical+calphad+scheil | random_forest | 0.73 (0.63–0.81) | 0.60 (0.54–0.66) | 0.35 (0.20–0.46) |
| A+C only | empirical | logistic | 0.50 (0.43–0.58) | 0.46 (0.38–0.52) | -0.07 (-0.19–0.03) |
| A+C only | empirical | random_forest | 0.58 (0.53–0.66) | 0.51 (0.40–0.58) | 0.01 (-0.21–0.15) |
| A+C only | calphad | logistic | 0.69 (0.56–0.76) | 0.64 (0.54–0.75) | 0.23 (0.07–0.42) |
| A+C only | calphad | random_forest | 0.56 (0.50–0.61) | 0.48 (0.43–0.52) | -0.04 (-0.12–0.04) |
| A+C only | calphad without T0 | logistic | 0.57 (0.51–0.62) | 0.53 (0.49–0.57) | 0.05 (-0.02–0.11) |
| A+C only | calphad without T0 | random_forest | 0.54 (0.49–0.59) | 0.46 (0.42–0.51) | -0.07 (-0.15–0.02) |
| A+C only | empirical+calphad | logistic | 0.66 (0.64–0.71) | 0.60 (0.49–0.65) | 0.15 (-0.02–0.24) |
| A+C only | empirical+calphad | random_forest | 0.62 (0.57–0.67) | 0.54 (0.46–0.61) | 0.06 (-0.08–0.19) |
| A+C only | calphad+scheil | logistic | 0.68 (0.56–0.75) | 0.66 (0.56–0.74) | 0.27 (0.10–0.40) |
| A+C only | calphad+scheil | random_forest | 0.58 (0.54–0.62) | 0.48 (0.43–0.53) | -0.03 (-0.13–0.06) |

## Evaluated on all

| training | features | model | ROC AUC | balanced accuracy | MCC |
|---|---|---|---|---|---|
| none | CALPHAD alone | T_solvus/T_solidus; window rule | 0.71 | 0.66 | 0.41 |
| none | CALPHAD alone + T0 | window rule or T0 > 600 K | – | 0.72 | 0.49 |
| none | CALPHAD score: T0(bcc/hcp) | score only | 0.55 | – | – |
| none | CALPHAD score: Scheil lattice-parameter spread | score only | 0.57 | – | – |
| A+B+C | composition | logistic | 0.63 (0.61–0.66) | 0.63 (0.60–0.65) | 0.21 (0.16–0.25) |
| A+B+C | composition | random_forest | 0.70 (0.63–0.74) | 0.59 (0.56–0.61) | 0.25 (0.18–0.32) |
| A+B+C | empirical | logistic | 0.51 (0.49–0.55) | 0.51 (0.47–0.55) | 0.01 (-0.04–0.07) |
| A+B+C | empirical | random_forest | 0.59 (0.55–0.62) | 0.58 (0.52–0.62) | 0.20 (0.05–0.35) |
| A+B+C | calphad | logistic | 0.78 (0.70–0.82) | 0.67 (0.63–0.73) | 0.31 (0.22–0.42) |
| A+B+C | calphad | random_forest | 0.72 (0.68–0.77) | 0.66 (0.64–0.68) | 0.35 (0.31–0.40) |
| A+B+C | calphad without T0 | logistic | 0.72 (0.69–0.76) | 0.63 (0.59–0.68) | 0.23 (0.15–0.34) |
| A+B+C | calphad without T0 | random_forest | 0.70 (0.67–0.74) | 0.65 (0.62–0.68) | 0.33 (0.27–0.38) |
| A+B+C | empirical+calphad | logistic | 0.75 (0.69–0.80) | 0.65 (0.62–0.70) | 0.28 (0.22–0.36) |
| A+B+C | empirical+calphad | random_forest | 0.71 (0.67–0.74) | 0.63 (0.61–0.65) | 0.32 (0.28–0.37) |
| A+B+C | composition+empirical+calphad | logistic | 0.74 (0.68–0.78) | 0.67 (0.63–0.71) | 0.32 (0.23–0.38) |
| A+B+C | composition+empirical+calphad | random_forest | 0.70 (0.66–0.74) | 0.63 (0.61–0.64) | 0.33 (0.28–0.36) |
| A+B+C | calphad+scheil | logistic | 0.78 (0.70–0.82) | 0.67 (0.60–0.74) | 0.30 (0.18–0.41) |
| A+B+C | calphad+scheil | random_forest | 0.71 (0.65–0.75) | 0.64 (0.61–0.66) | 0.31 (0.26–0.35) |
| A+B+C | empirical+calphad+scheil | logistic | 0.74 (0.68–0.79) | 0.65 (0.59–0.70) | 0.27 (0.16–0.36) |
| A+B+C | empirical+calphad+scheil | random_forest | 0.68 (0.65–0.73) | 0.63 (0.60–0.65) | 0.32 (0.26–0.37) |

## AUC difference to CALPHAD alone on tiers A + C (checked labels) (paired bootstrap)

AUC of the repeat-averaged out-of-fold probability, minus the AUC of T_solvus/T_solidus (0.68); 2000 bootstrap resamples of the alloys.

| training | features | model | AUC | difference (95 % interval) | share of resamples better |
|---|---|---|---|---|---|
| A+B+C | composition | logistic | 0.59 | -0.08 (-0.22 to +0.06) | 0.13 |
| A+B+C | composition | random_forest | 0.69 | +0.01 (-0.11 to +0.14) | 0.58 |
| A+B+C | empirical | logistic | 0.40 | -0.27 (-0.40 to -0.13) | 0.00 |
| A+B+C | empirical | random_forest | 0.53 | -0.15 (-0.27 to -0.01) | 0.02 |
| A+B+C | calphad | logistic | 0.80 | +0.12 (+0.03 to +0.23) | 0.99 |
| A+B+C | calphad | random_forest | 0.71 | +0.03 (-0.07 to +0.13) | 0.72 |
| A+B+C | calphad without T0 | logistic | 0.71 | +0.03 (-0.04 to +0.11) | 0.79 |
| A+B+C | calphad without T0 | random_forest | 0.69 | +0.01 (-0.08 to +0.11) | 0.59 |
| A+B+C | empirical+calphad | logistic | 0.78 | +0.10 (+0.01 to +0.21) | 0.98 |
| A+B+C | empirical+calphad | random_forest | 0.66 | -0.01 (-0.11 to +0.09) | 0.39 |
| A+B+C | composition+empirical+calphad | logistic | 0.77 | +0.10 (-0.01 to +0.20) | 0.97 |
| A+B+C | composition+empirical+calphad | random_forest | 0.67 | -0.01 (-0.11 to +0.09) | 0.41 |
| A+B+C | calphad+scheil | logistic | 0.82 | +0.14 (+0.03 to +0.26) | 0.99 |
| A+B+C | calphad+scheil | random_forest | 0.70 | +0.03 (-0.07 to +0.12) | 0.71 |
| A+B+C | empirical+calphad+scheil | logistic | 0.78 | +0.10 (-0.01 to +0.21) | 0.95 |
| A+B+C | empirical+calphad+scheil | random_forest | 0.65 | -0.03 (-0.13 to +0.08) | 0.28 |
| A+C only | empirical | logistic | 0.31 | -0.36 (-0.53 to -0.19) | 0.00 |
| A+C only | empirical | random_forest | 0.44 | -0.24 (-0.39 to -0.09) | 0.00 |
| A+C only | calphad | logistic | 0.74 | +0.06 (-0.02 to +0.16) | 0.93 |
| A+C only | calphad | random_forest | 0.62 | -0.06 (-0.15 to +0.04) | 0.11 |
| A+C only | calphad without T0 | logistic | 0.67 | -0.01 (-0.08 to +0.07) | 0.39 |
| A+C only | calphad without T0 | random_forest | 0.60 | -0.07 (-0.18 to +0.03) | 0.07 |
| A+C only | empirical+calphad | logistic | 0.64 | -0.03 (-0.12 to +0.06) | 0.21 |
| A+C only | empirical+calphad | random_forest | 0.57 | -0.11 (-0.21 to -0.00) | 0.02 |
| A+C only | calphad+scheil | logistic | 0.67 | -0.00 (-0.09 to +0.09) | 0.46 |
| A+C only | calphad+scheil | random_forest | 0.61 | -0.07 (-0.15 to +0.02) | 0.06 |

## AUC difference to CALPHAD alone on tier A (curated) (paired bootstrap)

AUC of the repeat-averaged out-of-fold probability, minus the AUC of T_solvus/T_solidus (0.70); 2000 bootstrap resamples of the alloys.

| training | features | model | AUC | difference (95 % interval) | share of resamples better |
|---|---|---|---|---|---|
| A+B+C | composition | logistic | 0.71 | +0.00 (-0.24 to +0.23) | 0.52 |
| A+B+C | composition | random_forest | 0.74 | +0.04 (-0.18 to +0.23) | 0.65 |
| A+B+C | empirical | logistic | 0.44 | -0.27 (-0.50 to -0.03) | 0.01 |
| A+B+C | empirical | random_forest | 0.68 | -0.02 (-0.20 to +0.16) | 0.39 |
| A+B+C | calphad | logistic | 0.77 | +0.07 (-0.07 to +0.23) | 0.80 |
| A+B+C | calphad | random_forest | 0.70 | -0.00 (-0.14 to +0.14) | 0.49 |
| A+B+C | calphad without T0 | logistic | 0.63 | -0.08 (-0.15 to -0.00) | 0.02 |
| A+B+C | calphad without T0 | random_forest | 0.67 | -0.03 (-0.16 to +0.09) | 0.29 |
| A+B+C | empirical+calphad | logistic | 0.77 | +0.07 (-0.08 to +0.22) | 0.80 |
| A+B+C | empirical+calphad | random_forest | 0.76 | +0.05 (-0.08 to +0.19) | 0.78 |
| A+B+C | composition+empirical+calphad | logistic | 0.77 | +0.06 (-0.10 to +0.22) | 0.77 |
| A+B+C | composition+empirical+calphad | random_forest | 0.76 | +0.06 (-0.08 to +0.19) | 0.80 |
| A+B+C | calphad+scheil | logistic | 0.78 | +0.08 (-0.10 to +0.25) | 0.81 |
| A+B+C | calphad+scheil | random_forest | 0.73 | +0.02 (-0.11 to +0.15) | 0.64 |
| A+B+C | empirical+calphad+scheil | logistic | 0.75 | +0.05 (-0.14 to +0.22) | 0.70 |
| A+B+C | empirical+calphad+scheil | random_forest | 0.75 | +0.05 (-0.09 to +0.20) | 0.75 |
| A+C only | empirical | logistic | 0.51 | -0.20 (-0.43 to +0.06) | 0.06 |
| A+C only | empirical | random_forest | 0.59 | -0.11 (-0.33 to +0.10) | 0.15 |
| A+C only | calphad | logistic | 0.70 | -0.00 (-0.13 to +0.13) | 0.47 |
| A+C only | calphad | random_forest | 0.57 | -0.13 (-0.25 to -0.02) | 0.01 |
| A+C only | calphad without T0 | logistic | 0.56 | -0.14 (-0.23 to -0.06) | 0.00 |
| A+C only | calphad without T0 | random_forest | 0.57 | -0.14 (-0.25 to -0.04) | 0.00 |
| A+C only | empirical+calphad | logistic | 0.67 | -0.03 (-0.17 to +0.11) | 0.32 |
| A+C only | empirical+calphad | random_forest | 0.64 | -0.07 (-0.22 to +0.09) | 0.20 |
| A+C only | calphad+scheil | logistic | 0.69 | -0.01 (-0.16 to +0.15) | 0.43 |
| A+C only | calphad+scheil | random_forest | 0.57 | -0.13 (-0.24 to -0.02) | 0.01 |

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
| calphad, logistic | 0.79 | 5/14 | 0/8 | 0.68 | 0.41 |
| calphad, random_forest | 0.65 | 5/14 | 0/8 | 0.68 | 0.41 |
| calphad without T0, logistic | 0.40 | 5/14 | 5/8 | 0.37 | -0.26 |
| calphad without T0, random_forest | 0.64 | 5/14 | 0/8 | 0.68 | 0.41 |
| empirical+calphad, logistic | 0.79 | 5/14 | 0/8 | 0.68 | 0.41 |
| empirical+calphad, random_forest | 0.44 | 5/14 | 0/8 | 0.68 | 0.41 |
| composition+empirical+calphad, logistic | 0.79 | 5/14 | 0/8 | 0.68 | 0.41 |
| composition+empirical+calphad, random_forest | 0.43 | 5/14 | 0/8 | 0.68 | 0.41 |
| calphad+scheil, logistic | 0.95 | 5/14 | 0/8 | 0.68 | 0.41 |
| calphad+scheil, random_forest | 0.63 | 5/14 | 0/8 | 0.68 | 0.41 |
| empirical+calphad+scheil, logistic | 0.86 | 5/14 | 0/8 | 0.68 | 0.41 |
| empirical+calphad+scheil, random_forest | 0.43 | 5/14 | 0/8 | 0.68 | 0.41 |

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
| calphad, logistic | 0.79 | 5/9 | 0/8 | 0.78 | 0.61 |
| calphad, random_forest | 0.75 | 5/9 | 0/8 | 0.78 | 0.61 |
| calphad without T0, logistic | 0.62 | 5/9 | 5/8 | 0.47 | -0.07 |
| calphad without T0, random_forest | 0.75 | 5/9 | 0/8 | 0.78 | 0.61 |
| empirical+calphad, logistic | 0.82 | 5/9 | 0/8 | 0.78 | 0.61 |
| empirical+calphad, random_forest | 0.65 | 5/9 | 0/8 | 0.78 | 0.61 |
| composition+empirical+calphad, logistic | 0.89 | 5/9 | 0/8 | 0.78 | 0.61 |
| composition+empirical+calphad, random_forest | 0.65 | 5/9 | 0/8 | 0.78 | 0.61 |
| calphad+scheil, logistic | 0.92 | 5/9 | 0/8 | 0.78 | 0.61 |
| calphad+scheil, random_forest | 0.67 | 5/9 | 0/8 | 0.78 | 0.61 |
| empirical+calphad+scheil, logistic | 0.89 | 5/9 | 0/8 | 0.78 | 0.61 |
| empirical+calphad+scheil, random_forest | 0.62 | 5/9 | 0/8 | 0.78 | 0.61 |

## Standardised logistic coefficients (fit on all alloys; positive = more likely multiphase)

|                     |   empirical |   calphad |   empirical+calphad |
|:--------------------|------------:|----------:|--------------------:|
| H_mix               |      -0.903 |           |              -0.262 |
| Mo_eq               |       0.072 |           |              -0.308 |
| S_mix               |       0.145 |           |               0.158 |
| T0_bcc_hcp_K        |             |     0.756 |               0.641 |
| T_solidus_K         |             |     0.066 |              -0.011 |
| Tm_avg              |       0.41  |           |               0.162 |
| VEC                 |      -0.443 |           |              -0.232 |
| bcc2_1273K          |             |     0.331 |               0.39  |
| bcc_window_K        |             |    -0.396 |              -0.382 |
| chi_avg             |      -0.493 |           |              -0.066 |
| delta_chi           |      -0.388 |           |              -0.37  |
| delta_r             |       0.304 |           |              -0.431 |
| first_bcc2          |             |     0.17  |               0.076 |
| first_hcp           |             |    -0.469 |              -0.558 |
| first_laves         |             |     1.063 |               1.108 |
| freezing_range_K    |             |    -0.045 |               0.155 |
| hcp_frac_1273K      |             |    -0.183 |              -0.167 |
| laves_frac_1273K    |             |    -0.047 |               0.097 |
| log_Omega           |       0.048 |           |               0.032 |
| solvus_over_solidus |             |     0.175 |               0.138 |
