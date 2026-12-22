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
| A+B+C | calphad | logistic | 0.81 (0.70–0.86) | 0.72 (0.62–0.80) | 0.47 (0.26–0.65) |
| A+B+C | calphad | random_forest | 0.72 (0.67–0.78) | 0.65 (0.61–0.67) | 0.45 (0.39–0.52) |
| A+B+C | calphad without T0 | logistic | 0.73 (0.68–0.78) | 0.65 (0.57–0.74) | 0.34 (0.19–0.53) |
| A+B+C | calphad without T0 | random_forest | 0.70 (0.65–0.76) | 0.64 (0.61–0.65) | 0.41 (0.35–0.48) |
| A+B+C | empirical+calphad | logistic | 0.79 (0.68–0.86) | 0.67 (0.60–0.77) | 0.38 (0.24–0.59) |
| A+B+C | empirical+calphad | random_forest | 0.68 (0.62–0.74) | 0.64 (0.62–0.66) | 0.44 (0.39–0.48) |
| A+B+C | composition+empirical+calphad | logistic | 0.77 (0.65–0.84) | 0.67 (0.61–0.76) | 0.38 (0.26–0.54) |
| A+B+C | composition+empirical+calphad | random_forest | 0.67 (0.63–0.74) | 0.64 (0.61–0.65) | 0.44 (0.39–0.48) |
| A+B+C | calphad+scheil | logistic | 0.81 (0.69–0.86) | 0.69 (0.58–0.78) | 0.41 (0.19–0.57) |
| A+B+C | calphad+scheil | random_forest | 0.70 (0.62–0.75) | 0.64 (0.61–0.66) | 0.42 (0.34–0.48) |
| A+B+C | empirical+calphad+scheil | logistic | 0.78 (0.67–0.85) | 0.65 (0.56–0.75) | 0.33 (0.16–0.51) |
| A+B+C | empirical+calphad+scheil | random_forest | 0.65 (0.59–0.71) | 0.63 (0.61–0.65) | 0.43 (0.35–0.48) |
| A+C only | empirical | logistic | 0.32 (0.26–0.38) | 0.37 (0.31–0.41) | -0.25 (-0.36–-0.17) |
| A+C only | empirical | random_forest | 0.44 (0.39–0.50) | 0.45 (0.42–0.49) | -0.11 (-0.24–-0.02) |
| A+C only | calphad | logistic | 0.76 (0.69–0.80) | 0.71 (0.66–0.75) | 0.40 (0.32–0.48) |
| A+C only | calphad | random_forest | 0.63 (0.58–0.68) | 0.54 (0.44–0.60) | 0.07 (-0.13–0.19) |
| A+C only | calphad without T0 | logistic | 0.69 (0.66–0.73) | 0.66 (0.62–0.70) | 0.31 (0.22–0.40) |
| A+C only | calphad without T0 | random_forest | 0.62 (0.57–0.65) | 0.52 (0.43–0.57) | 0.05 (-0.16–0.15) |
| A+C only | empirical+calphad | logistic | 0.70 (0.68–0.72) | 0.59 (0.53–0.64) | 0.18 (0.06–0.27) |
| A+C only | empirical+calphad | random_forest | 0.57 (0.49–0.63) | 0.51 (0.45–0.60) | 0.02 (-0.14–0.22) |
| A+C only | calphad+scheil | logistic | 0.72 (0.60–0.78) | 0.62 (0.55–0.66) | 0.23 (0.11–0.30) |
| A+C only | calphad+scheil | random_forest | 0.63 (0.59–0.68) | 0.54 (0.45–0.59) | 0.09 (-0.10–0.18) |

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
| A+B+C | calphad | logistic | 0.79 (0.64–0.83) | 0.70 (0.62–0.76) | 0.45 (0.30–0.58) |
| A+B+C | calphad | random_forest | 0.73 (0.65–0.78) | 0.69 (0.64–0.71) | 0.52 (0.46–0.59) |
| A+B+C | calphad without T0 | logistic | 0.70 (0.64–0.74) | 0.64 (0.59–0.69) | 0.31 (0.17–0.46) |
| A+B+C | calphad without T0 | random_forest | 0.71 (0.65–0.76) | 0.67 (0.63–0.69) | 0.48 (0.41–0.56) |
| A+B+C | empirical+calphad | logistic | 0.79 (0.64–0.84) | 0.68 (0.61–0.73) | 0.39 (0.27–0.51) |
| A+B+C | empirical+calphad | random_forest | 0.74 (0.67–0.80) | 0.67 (0.64–0.71) | 0.51 (0.46–0.56) |
| A+B+C | composition+empirical+calphad | logistic | 0.78 (0.63–0.83) | 0.70 (0.63–0.73) | 0.42 (0.26–0.51) |
| A+B+C | composition+empirical+calphad | random_forest | 0.74 (0.68–0.80) | 0.67 (0.64–0.69) | 0.51 (0.46–0.56) |
| A+B+C | calphad+scheil | logistic | 0.80 (0.66–0.85) | 0.70 (0.60–0.77) | 0.42 (0.24–0.59) |
| A+B+C | calphad+scheil | random_forest | 0.73 (0.63–0.79) | 0.68 (0.63–0.71) | 0.50 (0.41–0.56) |
| A+B+C | empirical+calphad+scheil | logistic | 0.79 (0.64–0.84) | 0.69 (0.59–0.76) | 0.39 (0.22–0.53) |
| A+B+C | empirical+calphad+scheil | random_forest | 0.72 (0.64–0.78) | 0.67 (0.63–0.69) | 0.50 (0.41–0.56) |
| A+C only | empirical | logistic | 0.39 (0.32–0.46) | 0.41 (0.33–0.46) | -0.17 (-0.30–-0.08) |
| A+C only | empirical | random_forest | 0.52 (0.46–0.59) | 0.47 (0.42–0.51) | -0.07 (-0.22–0.03) |
| A+C only | calphad | logistic | 0.76 (0.66–0.80) | 0.69 (0.62–0.73) | 0.36 (0.23–0.41) |
| A+C only | calphad | random_forest | 0.65 (0.59–0.70) | 0.58 (0.46–0.64) | 0.15 (-0.08–0.28) |
| A+C only | calphad without T0 | logistic | 0.67 (0.63–0.70) | 0.62 (0.58–0.66) | 0.23 (0.17–0.31) |
| A+C only | calphad without T0 | random_forest | 0.64 (0.57–0.68) | 0.56 (0.45–0.61) | 0.12 (-0.11–0.23) |
| A+C only | empirical+calphad | logistic | 0.75 (0.70–0.79) | 0.65 (0.58–0.71) | 0.27 (0.14–0.38) |
| A+C only | empirical+calphad | random_forest | 0.65 (0.56–0.73) | 0.54 (0.46–0.65) | 0.07 (-0.11–0.30) |
| A+C only | calphad+scheil | logistic | 0.73 (0.58–0.80) | 0.67 (0.57–0.73) | 0.32 (0.14–0.41) |
| A+C only | calphad+scheil | random_forest | 0.66 (0.60–0.72) | 0.59 (0.48–0.64) | 0.16 (-0.05–0.26) |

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
| A+B+C | calphad | logistic | 0.74 (0.50–0.82) | 0.68 (0.53–0.76) | 0.36 (0.08–0.56) |
| A+B+C | calphad | random_forest | 0.70 (0.59–0.77) | 0.63 (0.54–0.67) | 0.40 (0.25–0.53) |
| A+B+C | calphad without T0 | logistic | 0.61 (0.51–0.67) | 0.56 (0.49–0.64) | 0.15 (-0.03–0.34) |
| A+B+C | calphad without T0 | random_forest | 0.66 (0.56–0.73) | 0.60 (0.53–0.65) | 0.32 (0.14–0.46) |
| A+B+C | empirical+calphad | logistic | 0.75 (0.49–0.85) | 0.65 (0.54–0.73) | 0.29 (0.07–0.45) |
| A+B+C | empirical+calphad | random_forest | 0.74 (0.60–0.84) | 0.61 (0.54–0.67) | 0.38 (0.26–0.53) |
| A+B+C | composition+empirical+calphad | logistic | 0.73 (0.48–0.83) | 0.67 (0.55–0.73) | 0.33 (0.11–0.45) |
| A+B+C | composition+empirical+calphad | random_forest | 0.74 (0.61–0.84) | 0.61 (0.54–0.63) | 0.40 (0.26–0.46) |
| A+B+C | calphad+scheil | logistic | 0.74 (0.50–0.82) | 0.68 (0.51–0.79) | 0.34 (0.02–0.58) |
| A+B+C | calphad+scheil | random_forest | 0.71 (0.57–0.80) | 0.62 (0.54–0.67) | 0.38 (0.20–0.53) |
| A+B+C | empirical+calphad+scheil | logistic | 0.73 (0.48–0.83) | 0.66 (0.49–0.77) | 0.30 (-0.02–0.51) |
| A+B+C | empirical+calphad+scheil | random_forest | 0.72 (0.61–0.80) | 0.60 (0.54–0.63) | 0.37 (0.26–0.46) |
| A+C only | empirical | logistic | 0.50 (0.43–0.58) | 0.46 (0.38–0.52) | -0.07 (-0.19–0.03) |
| A+C only | empirical | random_forest | 0.58 (0.53–0.66) | 0.51 (0.40–0.58) | 0.01 (-0.21–0.15) |
| A+C only | calphad | logistic | 0.70 (0.54–0.76) | 0.64 (0.55–0.74) | 0.24 (0.10–0.40) |
| A+C only | calphad | random_forest | 0.56 (0.51–0.60) | 0.49 (0.44–0.52) | -0.01 (-0.10–0.04) |
| A+C only | calphad without T0 | logistic | 0.56 (0.51–0.61) | 0.54 (0.48–0.63) | 0.06 (-0.04–0.22) |
| A+C only | calphad without T0 | random_forest | 0.55 (0.49–0.60) | 0.49 (0.45–0.52) | -0.02 (-0.09–0.05) |
| A+C only | empirical+calphad | logistic | 0.68 (0.65–0.73) | 0.59 (0.50–0.67) | 0.15 (0.00–0.28) |
| A+C only | empirical+calphad | random_forest | 0.63 (0.57–0.68) | 0.53 (0.45–0.60) | 0.06 (-0.10–0.19) |
| A+C only | calphad+scheil | logistic | 0.68 (0.56–0.75) | 0.64 (0.56–0.71) | 0.23 (0.10–0.36) |
| A+C only | calphad+scheil | random_forest | 0.57 (0.52–0.63) | 0.50 (0.46–0.55) | -0.00 (-0.08–0.10) |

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
| A+B+C | calphad | logistic | 0.79 (0.72–0.83) | 0.72 (0.66–0.78) | 0.39 (0.27–0.50) |
| A+B+C | calphad | random_forest | 0.73 (0.69–0.78) | 0.66 (0.63–0.69) | 0.35 (0.29–0.40) |
| A+B+C | calphad without T0 | logistic | 0.73 (0.70–0.77) | 0.67 (0.62–0.74) | 0.30 (0.23–0.43) |
| A+B+C | calphad without T0 | random_forest | 0.71 (0.68–0.75) | 0.65 (0.62–0.66) | 0.33 (0.28–0.37) |
| A+B+C | empirical+calphad | logistic | 0.76 (0.71–0.81) | 0.68 (0.62–0.75) | 0.32 (0.23–0.44) |
| A+B+C | empirical+calphad | random_forest | 0.72 (0.67–0.75) | 0.63 (0.61–0.65) | 0.32 (0.28–0.37) |
| A+B+C | composition+empirical+calphad | logistic | 0.75 (0.70–0.79) | 0.68 (0.63–0.75) | 0.34 (0.26–0.43) |
| A+B+C | composition+empirical+calphad | random_forest | 0.71 (0.66–0.76) | 0.63 (0.61–0.64) | 0.34 (0.28–0.37) |
| A+B+C | calphad+scheil | logistic | 0.79 (0.70–0.83) | 0.69 (0.61–0.76) | 0.35 (0.20–0.47) |
| A+B+C | calphad+scheil | random_forest | 0.71 (0.65–0.75) | 0.64 (0.61–0.66) | 0.32 (0.26–0.37) |
| A+B+C | empirical+calphad+scheil | logistic | 0.75 (0.69–0.81) | 0.66 (0.59–0.75) | 0.29 (0.17–0.44) |
| A+B+C | empirical+calphad+scheil | random_forest | 0.69 (0.65–0.73) | 0.63 (0.60–0.65) | 0.32 (0.24–0.40) |

## AUC difference to CALPHAD alone on tiers A + C (checked labels) (paired bootstrap)

AUC of the repeat-averaged out-of-fold probability, minus the AUC of T_solvus/T_solidus (0.68); 2000 bootstrap resamples of the alloys.

| training | features | model | AUC | difference (95 % interval) | share of resamples better |
|---|---|---|---|---|---|
| A+B+C | composition | logistic | 0.59 | -0.08 (-0.22 to +0.06) | 0.13 |
| A+B+C | composition | random_forest | 0.69 | +0.02 (-0.10 to +0.14) | 0.59 |
| A+B+C | empirical | logistic | 0.40 | -0.27 (-0.40 to -0.13) | 0.00 |
| A+B+C | empirical | random_forest | 0.53 | -0.14 (-0.26 to -0.01) | 0.02 |
| A+B+C | calphad | logistic | 0.84 | +0.16 (+0.05 to +0.29) | 1.00 |
| A+B+C | calphad | random_forest | 0.72 | +0.04 (-0.06 to +0.15) | 0.81 |
| A+B+C | calphad without T0 | logistic | 0.74 | +0.07 (-0.03 to +0.17) | 0.90 |
| A+B+C | calphad without T0 | random_forest | 0.70 | +0.03 (-0.07 to +0.13) | 0.69 |
| A+B+C | empirical+calphad | logistic | 0.81 | +0.14 (+0.02 to +0.26) | 0.99 |
| A+B+C | empirical+calphad | random_forest | 0.68 | +0.01 (-0.10 to +0.11) | 0.57 |
| A+B+C | composition+empirical+calphad | logistic | 0.80 | +0.13 (+0.01 to +0.25) | 0.98 |
| A+B+C | composition+empirical+calphad | random_forest | 0.68 | +0.00 (-0.10 to +0.10) | 0.51 |
| A+B+C | calphad+scheil | logistic | 0.83 | +0.16 (+0.04 to +0.28) | 1.00 |
| A+B+C | calphad+scheil | random_forest | 0.71 | +0.03 (-0.07 to +0.13) | 0.74 |
| A+B+C | empirical+calphad+scheil | logistic | 0.80 | +0.12 (+0.00 to +0.25) | 0.98 |
| A+B+C | empirical+calphad+scheil | random_forest | 0.65 | -0.03 (-0.13 to +0.07) | 0.28 |
| A+C only | empirical | logistic | 0.31 | -0.36 (-0.53 to -0.19) | 0.00 |
| A+C only | empirical | random_forest | 0.44 | -0.24 (-0.39 to -0.08) | 0.00 |
| A+C only | calphad | logistic | 0.78 | +0.10 (+0.01 to +0.21) | 0.99 |
| A+C only | calphad | random_forest | 0.64 | -0.03 (-0.12 to +0.06) | 0.25 |
| A+C only | calphad without T0 | logistic | 0.70 | +0.03 (-0.06 to +0.13) | 0.70 |
| A+C only | calphad without T0 | random_forest | 0.62 | -0.05 (-0.15 to +0.05) | 0.16 |
| A+C only | empirical+calphad | logistic | 0.70 | +0.03 (-0.06 to +0.12) | 0.74 |
| A+C only | empirical+calphad | random_forest | 0.58 | -0.09 (-0.20 to +0.02) | 0.04 |
| A+C only | calphad+scheil | logistic | 0.75 | +0.08 (-0.03 to +0.18) | 0.93 |
| A+C only | calphad+scheil | random_forest | 0.64 | -0.04 (-0.12 to +0.05) | 0.18 |

## AUC difference to CALPHAD alone on tier A (curated) (paired bootstrap)

AUC of the repeat-averaged out-of-fold probability, minus the AUC of T_solvus/T_solidus (0.70); 2000 bootstrap resamples of the alloys.

| training | features | model | AUC | difference (95 % interval) | share of resamples better |
|---|---|---|---|---|---|
| A+B+C | composition | logistic | 0.71 | +0.00 (-0.24 to +0.23) | 0.52 |
| A+B+C | composition | random_forest | 0.74 | +0.04 (-0.18 to +0.23) | 0.65 |
| A+B+C | empirical | logistic | 0.44 | -0.27 (-0.50 to -0.03) | 0.01 |
| A+B+C | empirical | random_forest | 0.68 | -0.02 (-0.20 to +0.16) | 0.39 |
| A+B+C | calphad | logistic | 0.78 | +0.08 (-0.06 to +0.24) | 0.83 |
| A+B+C | calphad | random_forest | 0.69 | -0.01 (-0.15 to +0.13) | 0.43 |
| A+B+C | calphad without T0 | logistic | 0.62 | -0.09 (-0.16 to -0.01) | 0.01 |
| A+B+C | calphad without T0 | random_forest | 0.67 | -0.03 (-0.16 to +0.10) | 0.30 |
| A+B+C | empirical+calphad | logistic | 0.78 | +0.08 (-0.07 to +0.24) | 0.84 |
| A+B+C | empirical+calphad | random_forest | 0.77 | +0.06 (-0.08 to +0.21) | 0.81 |
| A+B+C | composition+empirical+calphad | logistic | 0.77 | +0.06 (-0.12 to +0.23) | 0.76 |
| A+B+C | composition+empirical+calphad | random_forest | 0.76 | +0.05 (-0.10 to +0.19) | 0.76 |
| A+B+C | calphad+scheil | logistic | 0.79 | +0.09 (-0.09 to +0.27) | 0.83 |
| A+B+C | calphad+scheil | random_forest | 0.72 | +0.01 (-0.12 to +0.15) | 0.58 |
| A+B+C | empirical+calphad+scheil | logistic | 0.77 | +0.06 (-0.12 to +0.24) | 0.76 |
| A+B+C | empirical+calphad+scheil | random_forest | 0.74 | +0.04 (-0.10 to +0.18) | 0.70 |
| A+C only | empirical | logistic | 0.51 | -0.20 (-0.43 to +0.06) | 0.06 |
| A+C only | empirical | random_forest | 0.59 | -0.11 (-0.33 to +0.10) | 0.15 |
| A+C only | calphad | logistic | 0.72 | +0.01 (-0.12 to +0.15) | 0.56 |
| A+C only | calphad | random_forest | 0.58 | -0.12 (-0.25 to -0.01) | 0.02 |
| A+C only | calphad without T0 | logistic | 0.57 | -0.14 (-0.23 to -0.05) | 0.00 |
| A+C only | calphad without T0 | random_forest | 0.56 | -0.14 (-0.27 to -0.03) | 0.01 |
| A+C only | empirical+calphad | logistic | 0.69 | -0.02 (-0.14 to +0.12) | 0.40 |
| A+C only | empirical+calphad | random_forest | 0.64 | -0.06 (-0.22 to +0.10) | 0.23 |
| A+C only | calphad+scheil | logistic | 0.70 | -0.01 (-0.16 to +0.16) | 0.46 |
| A+C only | calphad+scheil | random_forest | 0.58 | -0.13 (-0.25 to -0.01) | 0.02 |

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
| calphad, logistic | 0.83 | 7/14 | 0/8 | 0.75 | 0.52 |
| calphad, random_forest | 0.66 | 5/14 | 0/8 | 0.68 | 0.41 |
| calphad without T0, logistic | 0.47 | 5/14 | 5/8 | 0.37 | -0.26 |
| calphad without T0, random_forest | 0.64 | 5/14 | 0/8 | 0.68 | 0.41 |
| empirical+calphad, logistic | 0.85 | 6/14 | 0/8 | 0.71 | 0.46 |
| empirical+calphad, random_forest | 0.45 | 5/14 | 0/8 | 0.68 | 0.41 |
| composition+empirical+calphad, logistic | 0.90 | 5/14 | 0/8 | 0.68 | 0.41 |
| composition+empirical+calphad, random_forest | 0.45 | 5/14 | 0/8 | 0.68 | 0.41 |
| calphad+scheil, logistic | 0.92 | 6/14 | 0/8 | 0.71 | 0.46 |
| calphad+scheil, random_forest | 0.64 | 5/14 | 0/8 | 0.68 | 0.41 |
| empirical+calphad+scheil, logistic | 0.90 | 5/14 | 0/8 | 0.68 | 0.41 |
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
| calphad, logistic | 0.74 | 5/9 | 0/8 | 0.78 | 0.61 |
| calphad, random_forest | 0.76 | 5/9 | 0/8 | 0.78 | 0.61 |
| calphad without T0, logistic | 0.62 | 5/9 | 5/8 | 0.47 | -0.07 |
| calphad without T0, random_forest | 0.74 | 5/9 | 0/8 | 0.78 | 0.61 |
| empirical+calphad, logistic | 0.76 | 5/9 | 0/8 | 0.78 | 0.61 |
| empirical+calphad, random_forest | 0.65 | 5/9 | 0/8 | 0.78 | 0.61 |
| composition+empirical+calphad, logistic | 0.85 | 5/9 | 0/8 | 0.78 | 0.61 |
| composition+empirical+calphad, random_forest | 0.67 | 5/9 | 0/8 | 0.78 | 0.61 |
| calphad+scheil, logistic | 0.88 | 5/9 | 0/8 | 0.78 | 0.61 |
| calphad+scheil, random_forest | 0.72 | 5/9 | 0/8 | 0.78 | 0.61 |
| empirical+calphad+scheil, logistic | 0.85 | 5/9 | 0/8 | 0.78 | 0.61 |
| empirical+calphad+scheil, random_forest | 0.62 | 5/9 | 0/8 | 0.78 | 0.61 |

## Standardised logistic coefficients (fit on all alloys; positive = more likely multiphase)

|                     |   empirical |   calphad |   empirical+calphad |
|:--------------------|------------:|----------:|--------------------:|
| H_mix               |      -0.903 |           |              -0.201 |
| Mo_eq               |       0.072 |           |              -0.327 |
| S_mix               |       0.145 |           |               0.13  |
| T0_bcc_hcp_K        |             |     0.762 |               0.647 |
| T_solidus_K         |             |     0.027 |              -0.031 |
| Tm_avg              |       0.41  |           |               0.181 |
| VEC                 |      -0.443 |           |              -0.234 |
| bcc2_1273K          |             |     0.302 |               0.349 |
| bcc_window_K        |             |    -0.415 |              -0.374 |
| chi_avg             |      -0.493 |           |              -0.077 |
| delta_chi           |      -0.388 |           |              -0.338 |
| delta_r             |       0.304 |           |              -0.358 |
| first_bcc2          |             |     0.112 |              -0.007 |
| first_hcp           |             |    -0.473 |              -0.577 |
| first_laves         |             |     1.056 |               1.116 |
| freezing_range_K    |             |    -0.009 |               0.229 |
| hcp_frac_1273K      |             |    -0.18  |              -0.165 |
| laves_frac_1273K    |             |    -0.072 |               0.055 |
| log_Omega           |       0.048 |           |               0.039 |
| solvus_over_solidus |             |     0.154 |               0.109 |
