# As-cast phase classifier: grouped cross-validation

200 alloys (60 tier A, 118 tier B, 22 tier C), 37 multiphase (12 in tier A, 14 in tier C), 81 element systems. 20 repeats of 5-fold StratifiedGroupKFold by element system; mean (5–95 % over repeats).

## Evaluated on tiers A + C (checked labels)

| training | features | model | ROC AUC | balanced accuracy | MCC |
|---|---|---|---|---|---|
| none | CALPHAD alone | T_solvus/T_solidus; window rule | 0.67 | 0.65 | 0.48 |
| none | CALPHAD alone + T0 | window rule or T0 > 600 K | – | 0.73 | 0.61 |
| none | CALPHAD score: T0(bcc/hcp) | score only | 0.57 | – | – |
| none | CALPHAD score: Scheil lattice-parameter spread | score only | 0.53 | – | – |
| A+B+C | composition | logistic | 0.59 (0.56–0.63) | 0.61 (0.55–0.65) | 0.23 (0.10–0.34) |
| A+B+C | composition | random_forest | 0.67 (0.57–0.75) | 0.56 (0.52–0.60) | 0.23 (0.09–0.37) |
| A+B+C | empirical | logistic | 0.42 (0.39–0.46) | 0.44 (0.40–0.47) | -0.11 (-0.18–-0.05) |
| A+B+C | empirical | random_forest | 0.53 (0.47–0.57) | 0.54 (0.49–0.60) | 0.13 (-0.04–0.31) |
| A+B+C | calphad | logistic | 0.79 (0.67–0.85) | 0.69 (0.61–0.80) | 0.42 (0.25–0.65) |
| A+B+C | calphad | random_forest | 0.71 (0.63–0.77) | 0.65 (0.61–0.66) | 0.42 (0.35–0.47) |
| A+B+C | calphad without T0 | logistic | 0.70 (0.64–0.76) | 0.61 (0.57–0.67) | 0.27 (0.16–0.46) |
| A+B+C | calphad without T0 | random_forest | 0.69 (0.64–0.75) | 0.64 (0.61–0.66) | 0.40 (0.35–0.47) |
| A+B+C | empirical+calphad | logistic | 0.78 (0.67–0.85) | 0.65 (0.56–0.77) | 0.33 (0.16–0.57) |
| A+B+C | empirical+calphad | random_forest | 0.68 (0.62–0.73) | 0.64 (0.61–0.65) | 0.43 (0.35–0.48) |
| A+B+C | composition+empirical+calphad | logistic | 0.76 (0.64–0.84) | 0.65 (0.58–0.72) | 0.34 (0.21–0.45) |
| A+B+C | composition+empirical+calphad | random_forest | 0.66 (0.60–0.72) | 0.64 (0.61–0.65) | 0.45 (0.39–0.48) |
| A+B+C | calphad+scheil | logistic | 0.80 (0.68–0.86) | 0.68 (0.57–0.77) | 0.39 (0.18–0.55) |
| A+B+C | calphad+scheil | random_forest | 0.70 (0.60–0.76) | 0.65 (0.61–0.66) | 0.43 (0.35–0.47) |
| A+B+C | empirical+calphad+scheil | logistic | 0.77 (0.66–0.83) | 0.63 (0.57–0.70) | 0.29 (0.16–0.43) |
| A+B+C | empirical+calphad+scheil | random_forest | 0.65 (0.59–0.70) | 0.63 (0.61–0.65) | 0.43 (0.39–0.48) |
| A+C only | empirical | logistic | 0.32 (0.26–0.38) | 0.37 (0.31–0.41) | -0.25 (-0.36–-0.17) |
| A+C only | empirical | random_forest | 0.44 (0.39–0.50) | 0.45 (0.42–0.49) | -0.11 (-0.24–-0.02) |
| A+C only | calphad | logistic | 0.76 (0.68–0.80) | 0.70 (0.64–0.75) | 0.38 (0.28–0.48) |
| A+C only | calphad | random_forest | 0.63 (0.58–0.67) | 0.54 (0.45–0.58) | 0.08 (-0.12–0.17) |
| A+C only | calphad without T0 | logistic | 0.69 (0.66–0.73) | 0.66 (0.61–0.70) | 0.31 (0.22–0.40) |
| A+C only | calphad without T0 | random_forest | 0.62 (0.57–0.65) | 0.53 (0.45–0.57) | 0.07 (-0.11–0.15) |
| A+C only | empirical+calphad | logistic | 0.70 (0.67–0.73) | 0.60 (0.53–0.65) | 0.19 (0.06–0.31) |
| A+C only | empirical+calphad | random_forest | 0.56 (0.49–0.62) | 0.51 (0.46–0.60) | 0.02 (-0.12–0.23) |
| A+C only | calphad+scheil | logistic | 0.72 (0.59–0.78) | 0.61 (0.55–0.66) | 0.22 (0.09–0.30) |
| A+C only | calphad+scheil | random_forest | 0.62 (0.57–0.68) | 0.55 (0.45–0.58) | 0.09 (-0.10–0.16) |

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
| A+B+C | calphad | logistic | 0.78 (0.62–0.82) | 0.69 (0.63–0.76) | 0.43 (0.30–0.58) |
| A+B+C | calphad | random_forest | 0.72 (0.63–0.77) | 0.69 (0.63–0.71) | 0.50 (0.41–0.55) |
| A+B+C | calphad without T0 | logistic | 0.68 (0.62–0.72) | 0.63 (0.59–0.67) | 0.31 (0.19–0.46) |
| A+B+C | calphad without T0 | random_forest | 0.70 (0.62–0.75) | 0.67 (0.63–0.71) | 0.47 (0.41–0.54) |
| A+B+C | empirical+calphad | logistic | 0.78 (0.63–0.84) | 0.66 (0.59–0.73) | 0.35 (0.22–0.49) |
| A+B+C | empirical+calphad | random_forest | 0.74 (0.67–0.80) | 0.67 (0.63–0.69) | 0.50 (0.41–0.56) |
| A+B+C | composition+empirical+calphad | logistic | 0.77 (0.63–0.83) | 0.68 (0.61–0.73) | 0.38 (0.26–0.46) |
| A+B+C | composition+empirical+calphad | random_forest | 0.74 (0.66–0.80) | 0.67 (0.64–0.69) | 0.51 (0.46–0.56) |
| A+B+C | calphad+scheil | logistic | 0.80 (0.64–0.85) | 0.70 (0.60–0.75) | 0.42 (0.24–0.55) |
| A+B+C | calphad+scheil | random_forest | 0.73 (0.61–0.80) | 0.68 (0.64–0.71) | 0.50 (0.41–0.54) |
| A+B+C | empirical+calphad+scheil | logistic | 0.78 (0.64–0.83) | 0.67 (0.60–0.74) | 0.36 (0.23–0.52) |
| A+B+C | empirical+calphad+scheil | random_forest | 0.72 (0.66–0.78) | 0.67 (0.64–0.69) | 0.50 (0.46–0.56) |
| A+C only | empirical | logistic | 0.39 (0.32–0.46) | 0.41 (0.33–0.46) | -0.17 (-0.30–-0.08) |
| A+C only | empirical | random_forest | 0.52 (0.46–0.59) | 0.47 (0.42–0.51) | -0.07 (-0.22–0.03) |
| A+C only | calphad | logistic | 0.76 (0.65–0.80) | 0.69 (0.62–0.72) | 0.35 (0.24–0.41) |
| A+C only | calphad | random_forest | 0.65 (0.59–0.70) | 0.58 (0.46–0.63) | 0.15 (-0.08–0.25) |
| A+C only | calphad without T0 | logistic | 0.67 (0.63–0.70) | 0.62 (0.58–0.67) | 0.24 (0.17–0.31) |
| A+C only | calphad without T0 | random_forest | 0.63 (0.57–0.68) | 0.57 (0.47–0.62) | 0.14 (-0.06–0.23) |
| A+C only | empirical+calphad | logistic | 0.76 (0.69–0.80) | 0.66 (0.58–0.71) | 0.29 (0.14–0.41) |
| A+C only | empirical+calphad | random_forest | 0.64 (0.56–0.72) | 0.54 (0.47–0.65) | 0.08 (-0.09–0.31) |
| A+C only | calphad+scheil | logistic | 0.73 (0.57–0.80) | 0.67 (0.57–0.73) | 0.31 (0.14–0.41) |
| A+C only | calphad+scheil | random_forest | 0.65 (0.59–0.72) | 0.59 (0.48–0.63) | 0.17 (-0.05–0.25) |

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
| A+B+C | calphad | logistic | 0.72 (0.48–0.80) | 0.66 (0.55–0.76) | 0.33 (0.11–0.56) |
| A+B+C | calphad | random_forest | 0.69 (0.57–0.77) | 0.63 (0.53–0.66) | 0.37 (0.14–0.46) |
| A+B+C | calphad without T0 | logistic | 0.58 (0.49–0.64) | 0.55 (0.49–0.61) | 0.12 (-0.03–0.30) |
| A+B+C | calphad without T0 | random_forest | 0.65 (0.54–0.73) | 0.60 (0.53–0.66) | 0.32 (0.14–0.45) |
| A+B+C | empirical+calphad | logistic | 0.74 (0.48–0.84) | 0.62 (0.48–0.73) | 0.24 (-0.05–0.45) |
| A+B+C | empirical+calphad | random_forest | 0.74 (0.59–0.84) | 0.61 (0.54–0.67) | 0.38 (0.26–0.53) |
| A+B+C | composition+empirical+calphad | logistic | 0.71 (0.47–0.80) | 0.65 (0.52–0.72) | 0.28 (0.05–0.42) |
| A+B+C | composition+empirical+calphad | random_forest | 0.73 (0.59–0.84) | 0.61 (0.54–0.67) | 0.41 (0.26–0.53) |
| A+B+C | calphad+scheil | logistic | 0.73 (0.48–0.82) | 0.68 (0.51–0.75) | 0.34 (0.02–0.52) |
| A+B+C | calphad+scheil | random_forest | 0.71 (0.55–0.79) | 0.62 (0.54–0.66) | 0.38 (0.15–0.46) |
| A+B+C | empirical+calphad+scheil | logistic | 0.72 (0.46–0.82) | 0.64 (0.51–0.74) | 0.26 (0.02–0.48) |
| A+B+C | empirical+calphad+scheil | random_forest | 0.72 (0.59–0.81) | 0.60 (0.54–0.63) | 0.37 (0.26–0.46) |
| A+C only | empirical | logistic | 0.50 (0.43–0.58) | 0.46 (0.38–0.52) | -0.07 (-0.19–0.03) |
| A+C only | empirical | random_forest | 0.58 (0.53–0.66) | 0.51 (0.40–0.58) | 0.01 (-0.21–0.15) |
| A+C only | calphad | logistic | 0.70 (0.53–0.76) | 0.64 (0.55–0.74) | 0.25 (0.10–0.40) |
| A+C only | calphad | random_forest | 0.55 (0.50–0.59) | 0.50 (0.44–0.54) | 0.00 (-0.11–0.08) |
| A+C only | calphad without T0 | logistic | 0.56 (0.51–0.61) | 0.54 (0.48–0.63) | 0.07 (-0.03–0.23) |
| A+C only | calphad without T0 | random_forest | 0.54 (0.48–0.59) | 0.49 (0.45–0.54) | -0.01 (-0.10–0.07) |
| A+C only | empirical+calphad | logistic | 0.69 (0.65–0.76) | 0.60 (0.54–0.68) | 0.17 (0.07–0.31) |
| A+C only | empirical+calphad | random_forest | 0.63 (0.57–0.68) | 0.54 (0.47–0.60) | 0.07 (-0.06–0.19) |
| A+C only | calphad+scheil | logistic | 0.69 (0.55–0.75) | 0.64 (0.56–0.70) | 0.22 (0.10–0.34) |
| A+C only | calphad+scheil | random_forest | 0.56 (0.51–0.61) | 0.50 (0.45–0.55) | 0.00 (-0.10–0.10) |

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
| A+B+C | calphad | logistic | 0.79 (0.71–0.82) | 0.70 (0.64–0.78) | 0.36 (0.27–0.50) |
| A+B+C | calphad | random_forest | 0.72 (0.67–0.77) | 0.66 (0.63–0.68) | 0.34 (0.30–0.39) |
| A+B+C | calphad without T0 | logistic | 0.71 (0.66–0.74) | 0.64 (0.62–0.68) | 0.26 (0.20–0.34) |
| A+B+C | calphad without T0 | random_forest | 0.70 (0.67–0.75) | 0.65 (0.62–0.68) | 0.33 (0.28–0.39) |
| A+B+C | empirical+calphad | logistic | 0.77 (0.70–0.82) | 0.66 (0.60–0.74) | 0.29 (0.19–0.42) |
| A+B+C | empirical+calphad | random_forest | 0.72 (0.67–0.76) | 0.63 (0.61–0.65) | 0.32 (0.28–0.37) |
| A+B+C | composition+empirical+calphad | logistic | 0.75 (0.68–0.81) | 0.67 (0.61–0.72) | 0.31 (0.23–0.40) |
| A+B+C | composition+empirical+calphad | random_forest | 0.70 (0.66–0.75) | 0.63 (0.61–0.65) | 0.35 (0.30–0.40) |
| A+B+C | calphad+scheil | logistic | 0.79 (0.69–0.83) | 0.69 (0.60–0.75) | 0.34 (0.19–0.44) |
| A+B+C | calphad+scheil | random_forest | 0.71 (0.64–0.75) | 0.65 (0.61–0.68) | 0.33 (0.27–0.39) |
| A+B+C | empirical+calphad+scheil | logistic | 0.75 (0.69–0.81) | 0.65 (0.60–0.70) | 0.27 (0.18–0.39) |
| A+B+C | empirical+calphad+scheil | random_forest | 0.69 (0.65–0.73) | 0.63 (0.61–0.65) | 0.32 (0.28–0.41) |

## AUC difference to CALPHAD alone on tiers A + C (checked labels) (paired bootstrap)

AUC of the repeat-averaged out-of-fold probability, minus the AUC of T_solvus/T_solidus (0.67); 2000 bootstrap resamples of the alloys.

| training | features | model | AUC | difference (95 % interval) | share of resamples better |
|---|---|---|---|---|---|
| A+B+C | composition | logistic | 0.59 | -0.08 (-0.21 to +0.06) | 0.15 |
| A+B+C | composition | random_forest | 0.69 | +0.02 (-0.10 to +0.15) | 0.61 |
| A+B+C | empirical | logistic | 0.40 | -0.27 (-0.40 to -0.12) | 0.00 |
| A+B+C | empirical | random_forest | 0.53 | -0.14 (-0.26 to -0.00) | 0.02 |
| A+B+C | calphad | logistic | 0.81 | +0.14 (+0.03 to +0.27) | 0.99 |
| A+B+C | calphad | random_forest | 0.72 | +0.05 (-0.06 to +0.15) | 0.81 |
| A+B+C | calphad without T0 | logistic | 0.70 | +0.03 (-0.05 to +0.12) | 0.70 |
| A+B+C | calphad without T0 | random_forest | 0.69 | +0.02 (-0.08 to +0.12) | 0.65 |
| A+B+C | empirical+calphad | logistic | 0.81 | +0.14 (+0.02 to +0.27) | 0.99 |
| A+B+C | empirical+calphad | random_forest | 0.68 | +0.01 (-0.10 to +0.11) | 0.57 |
| A+B+C | composition+empirical+calphad | logistic | 0.79 | +0.12 (+0.01 to +0.25) | 0.98 |
| A+B+C | composition+empirical+calphad | random_forest | 0.66 | -0.01 (-0.11 to +0.10) | 0.45 |
| A+B+C | calphad+scheil | logistic | 0.82 | +0.15 (+0.02 to +0.28) | 0.99 |
| A+B+C | calphad+scheil | random_forest | 0.71 | +0.04 (-0.07 to +0.14) | 0.75 |
| A+B+C | empirical+calphad+scheil | logistic | 0.79 | +0.12 (-0.01 to +0.25) | 0.96 |
| A+B+C | empirical+calphad+scheil | random_forest | 0.64 | -0.03 (-0.13 to +0.08) | 0.29 |
| A+C only | empirical | logistic | 0.31 | -0.36 (-0.52 to -0.18) | 0.00 |
| A+C only | empirical | random_forest | 0.44 | -0.24 (-0.38 to -0.08) | 0.00 |
| A+C only | calphad | logistic | 0.77 | +0.11 (+0.01 to +0.22) | 0.98 |
| A+C only | calphad | random_forest | 0.64 | -0.03 (-0.12 to +0.07) | 0.27 |
| A+C only | calphad without T0 | logistic | 0.71 | +0.04 (-0.06 to +0.15) | 0.75 |
| A+C only | calphad without T0 | random_forest | 0.63 | -0.04 (-0.13 to +0.06) | 0.21 |
| A+C only | empirical+calphad | logistic | 0.70 | +0.03 (-0.05 to +0.12) | 0.74 |
| A+C only | empirical+calphad | random_forest | 0.58 | -0.09 (-0.19 to +0.02) | 0.06 |
| A+C only | calphad+scheil | logistic | 0.75 | +0.08 (-0.03 to +0.18) | 0.93 |
| A+C only | calphad+scheil | random_forest | 0.63 | -0.04 (-0.12 to +0.05) | 0.18 |

## AUC difference to CALPHAD alone on tier A (curated) (paired bootstrap)

AUC of the repeat-averaged out-of-fold probability, minus the AUC of T_solvus/T_solidus (0.70); 2000 bootstrap resamples of the alloys.

| training | features | model | AUC | difference (95 % interval) | share of resamples better |
|---|---|---|---|---|---|
| A+B+C | composition | logistic | 0.71 | +0.01 (-0.23 to +0.23) | 0.53 |
| A+B+C | composition | random_forest | 0.74 | +0.04 (-0.17 to +0.23) | 0.66 |
| A+B+C | empirical | logistic | 0.44 | -0.27 (-0.50 to -0.02) | 0.01 |
| A+B+C | empirical | random_forest | 0.68 | -0.02 (-0.20 to +0.16) | 0.40 |
| A+B+C | calphad | logistic | 0.76 | +0.05 (-0.10 to +0.23) | 0.73 |
| A+B+C | calphad | random_forest | 0.69 | -0.01 (-0.15 to +0.14) | 0.47 |
| A+B+C | calphad without T0 | logistic | 0.58 | -0.12 (-0.20 to -0.04) | 0.00 |
| A+B+C | calphad without T0 | random_forest | 0.67 | -0.03 (-0.16 to +0.10) | 0.31 |
| A+B+C | empirical+calphad | logistic | 0.78 | +0.08 (-0.09 to +0.24) | 0.83 |
| A+B+C | empirical+calphad | random_forest | 0.77 | +0.07 (-0.07 to +0.22) | 0.85 |
| A+B+C | composition+empirical+calphad | logistic | 0.76 | +0.06 (-0.12 to +0.23) | 0.75 |
| A+B+C | composition+empirical+calphad | random_forest | 0.75 | +0.05 (-0.10 to +0.19) | 0.74 |
| A+B+C | calphad+scheil | logistic | 0.76 | +0.06 (-0.13 to +0.25) | 0.74 |
| A+B+C | calphad+scheil | random_forest | 0.72 | +0.02 (-0.12 to +0.17) | 0.62 |
| A+B+C | empirical+calphad+scheil | logistic | 0.75 | +0.05 (-0.15 to +0.23) | 0.69 |
| A+B+C | empirical+calphad+scheil | random_forest | 0.73 | +0.03 (-0.11 to +0.19) | 0.67 |
| A+C only | empirical | logistic | 0.51 | -0.19 (-0.43 to +0.06) | 0.06 |
| A+C only | empirical | random_forest | 0.59 | -0.11 (-0.33 to +0.10) | 0.16 |
| A+C only | calphad | logistic | 0.71 | +0.01 (-0.12 to +0.16) | 0.55 |
| A+C only | calphad | random_forest | 0.57 | -0.13 (-0.26 to -0.00) | 0.02 |
| A+C only | calphad without T0 | logistic | 0.57 | -0.13 (-0.24 to -0.03) | 0.00 |
| A+C only | calphad without T0 | random_forest | 0.56 | -0.14 (-0.27 to -0.02) | 0.01 |
| A+C only | empirical+calphad | logistic | 0.69 | -0.01 (-0.14 to +0.13) | 0.45 |
| A+C only | empirical+calphad | random_forest | 0.65 | -0.05 (-0.21 to +0.12) | 0.27 |
| A+C only | calphad+scheil | logistic | 0.70 | -0.00 (-0.17 to +0.17) | 0.49 |
| A+C only | calphad+scheil | random_forest | 0.57 | -0.13 (-0.25 to -0.01) | 0.02 |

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
| calphad, logistic | 0.81 | 5/14 | 0/8 | 0.68 | 0.41 |
| calphad, random_forest | 0.70 | 5/14 | 0/8 | 0.68 | 0.41 |
| calphad without T0, logistic | 0.39 | 6/14 | 5/8 | 0.40 | -0.19 |
| calphad without T0, random_forest | 0.62 | 5/14 | 0/8 | 0.68 | 0.41 |
| empirical+calphad, logistic | 0.90 | 5/14 | 0/8 | 0.68 | 0.41 |
| empirical+calphad, random_forest | 0.46 | 5/14 | 0/8 | 0.68 | 0.41 |
| composition+empirical+calphad, logistic | 0.93 | 5/14 | 0/8 | 0.68 | 0.41 |
| composition+empirical+calphad, random_forest | 0.44 | 5/14 | 0/8 | 0.68 | 0.41 |
| calphad+scheil, logistic | 0.92 | 5/14 | 0/8 | 0.68 | 0.41 |
| calphad+scheil, random_forest | 0.68 | 5/14 | 0/8 | 0.68 | 0.41 |
| empirical+calphad+scheil, logistic | 0.96 | 5/14 | 0/8 | 0.68 | 0.41 |
| empirical+calphad+scheil, random_forest | 0.46 | 5/14 | 0/8 | 0.68 | 0.41 |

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
| calphad, random_forest | 0.78 | 5/9 | 0/8 | 0.78 | 0.61 |
| calphad without T0, logistic | 0.61 | 6/9 | 5/8 | 0.52 | 0.04 |
| calphad without T0, random_forest | 0.72 | 5/9 | 0/8 | 0.78 | 0.61 |
| empirical+calphad, logistic | 0.85 | 5/9 | 0/8 | 0.78 | 0.61 |
| empirical+calphad, random_forest | 0.65 | 5/9 | 0/8 | 0.78 | 0.61 |
| composition+empirical+calphad, logistic | 0.89 | 5/9 | 0/8 | 0.78 | 0.61 |
| composition+empirical+calphad, random_forest | 0.65 | 5/9 | 0/8 | 0.78 | 0.61 |
| calphad+scheil, logistic | 0.87 | 5/9 | 0/8 | 0.78 | 0.61 |
| calphad+scheil, random_forest | 0.75 | 5/9 | 0/8 | 0.78 | 0.61 |
| empirical+calphad+scheil, logistic | 0.94 | 5/9 | 0/8 | 0.78 | 0.61 |
| empirical+calphad+scheil, random_forest | 0.65 | 5/9 | 0/8 | 0.78 | 0.61 |

## Standardised logistic coefficients (fit on all alloys; positive = more likely multiphase)

|                     |   empirical |   calphad |   empirical+calphad |
|:--------------------|------------:|----------:|--------------------:|
| H_mix               |      -0.903 |           |              -0.15  |
| Mo_eq               |       0.072 |           |              -0.277 |
| S_mix               |       0.145 |           |               0.193 |
| T0_bcc_hcp_K        |             |     0.766 |               0.635 |
| T_solidus_K         |             |    -0.081 |              -0.072 |
| Tm_avg              |       0.41  |           |               0.091 |
| VEC                 |      -0.443 |           |              -0.277 |
| bcc2_1273K          |             |     0.331 |               0.386 |
| bcc_window_K        |             |    -0.352 |              -0.302 |
| chi_avg             |      -0.493 |           |              -0.109 |
| delta_chi           |      -0.388 |           |              -0.327 |
| delta_r             |       0.304 |           |              -0.436 |
| first_bcc2          |             |     0.089 |              -0.034 |
| first_hcp           |             |    -0.48  |              -0.592 |
| first_laves         |             |     0.996 |               1.057 |
| freezing_range_K    |             |     0.024 |               0.262 |
| hcp_frac_1273K      |             |    -0.173 |              -0.156 |
| laves_frac_1273K    |             |     0.068 |               0.256 |
| log_Omega           |       0.048 |           |               0.043 |
| solvus_over_solidus |             |     0.048 |               0.025 |
