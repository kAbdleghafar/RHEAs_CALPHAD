# As-cast phase classifier: grouped cross-validation

200 alloys (60 tier A, 118 tier B, 22 tier C), 37 multiphase (12 in tier A, 14 in tier C), 81 element systems. 20 repeats of 5-fold StratifiedGroupKFold by element system; mean (5–95 % over repeats).

## Evaluated on tiers A + C (checked labels)

| training | features | model | ROC AUC | balanced accuracy | MCC |
|---|---|---|---|---|---|
| none | CALPHAD alone | T_solvus/T_solidus; window rule | 0.74 | 0.65 | 0.48 |
| none | CALPHAD alone + T0 | window rule or T0 > 600 K | – | 0.73 | 0.61 |
| none | CALPHAD score: T0(bcc/hcp) | score only | 0.55 | – | – |
| none | CALPHAD score: Scheil lattice-parameter spread | score only | 0.57 | – | – |
| A+B+C | composition | logistic | 0.59 (0.56–0.63) | 0.61 (0.55–0.65) | 0.23 (0.10–0.34) |
| A+B+C | composition | random_forest | 0.67 (0.57–0.75) | 0.56 (0.52–0.60) | 0.23 (0.09–0.37) |
| A+B+C | empirical | logistic | 0.42 (0.39–0.46) | 0.44 (0.40–0.47) | -0.11 (-0.18–-0.05) |
| A+B+C | empirical | random_forest | 0.53 (0.47–0.57) | 0.54 (0.49–0.60) | 0.13 (-0.04–0.31) |
| A+B+C | calphad | logistic | 0.68 (0.57–0.71) | 0.62 (0.58–0.66) | 0.25 (0.17–0.32) |
| A+B+C | calphad | random_forest | 0.67 (0.57–0.71) | 0.65 (0.61–0.67) | 0.43 (0.35–0.52) |
| A+B+C | calphad without T0 | logistic | 0.60 (0.58–0.62) | 0.56 (0.51–0.60) | 0.11 (0.02–0.20) |
| A+B+C | calphad without T0 | random_forest | 0.64 (0.56–0.68) | 0.63 (0.61–0.66) | 0.39 (0.31–0.48) |
| A+B+C | empirical+calphad | logistic | 0.66 (0.57–0.69) | 0.61 (0.57–0.65) | 0.22 (0.14–0.31) |
| A+B+C | empirical+calphad | random_forest | 0.60 (0.53–0.65) | 0.62 (0.60–0.65) | 0.39 (0.30–0.48) |
| A+B+C | composition+empirical+calphad | logistic | 0.72 (0.64–0.76) | 0.65 (0.60–0.72) | 0.33 (0.22–0.45) |
| A+B+C | composition+empirical+calphad | random_forest | 0.62 (0.56–0.66) | 0.63 (0.61–0.65) | 0.44 (0.35–0.48) |
| A+B+C | calphad+scheil | logistic | 0.67 (0.57–0.71) | 0.64 (0.58–0.68) | 0.29 (0.18–0.38) |
| A+B+C | calphad+scheil | random_forest | 0.62 (0.52–0.68) | 0.64 (0.61–0.67) | 0.43 (0.35–0.52) |
| A+B+C | empirical+calphad+scheil | logistic | 0.65 (0.57–0.70) | 0.62 (0.57–0.65) | 0.26 (0.16–0.32) |
| A+B+C | empirical+calphad+scheil | random_forest | 0.59 (0.52–0.63) | 0.63 (0.60–0.65) | 0.42 (0.37–0.48) |
| A+C only | empirical | logistic | 0.32 (0.26–0.38) | 0.37 (0.31–0.41) | -0.25 (-0.36–-0.17) |
| A+C only | empirical | random_forest | 0.44 (0.39–0.50) | 0.45 (0.42–0.49) | -0.11 (-0.24–-0.02) |
| A+C only | calphad | logistic | 0.60 (0.47–0.67) | 0.59 (0.48–0.64) | 0.17 (-0.04–0.26) |
| A+C only | calphad | random_forest | 0.51 (0.41–0.58) | 0.46 (0.41–0.54) | -0.09 (-0.20–0.08) |
| A+C only | calphad without T0 | logistic | 0.52 (0.41–0.59) | 0.50 (0.39–0.57) | -0.00 (-0.20–0.12) |
| A+C only | calphad without T0 | random_forest | 0.50 (0.42–0.57) | 0.43 (0.38–0.51) | -0.14 (-0.25–0.03) |
| A+C only | empirical+calphad | logistic | 0.52 (0.42–0.63) | 0.52 (0.46–0.61) | 0.04 (-0.08–0.21) |
| A+C only | empirical+calphad | random_forest | 0.50 (0.43–0.58) | 0.49 (0.44–0.53) | -0.03 (-0.15–0.06) |
| A+C only | calphad+scheil | logistic | 0.55 (0.42–0.62) | 0.56 (0.44–0.63) | 0.12 (-0.12–0.25) |
| A+C only | calphad+scheil | random_forest | 0.52 (0.43–0.57) | 0.47 (0.41–0.56) | -0.06 (-0.20–0.12) |

## Evaluated on tiers A + C without the doubtful alloys

| training | features | model | ROC AUC | balanced accuracy | MCC |
|---|---|---|---|---|---|
| none | CALPHAD alone | T_solvus/T_solidus; window rule | 0.80 | 0.69 | 0.56 |
| none | CALPHAD alone + T0 | window rule or T0 > 600 K | – | 0.79 | 0.70 |
| none | CALPHAD score: T0(bcc/hcp) | score only | 0.57 | – | – |
| none | CALPHAD score: Scheil lattice-parameter spread | score only | 0.63 | – | – |
| A+B+C | composition | logistic | 0.72 (0.68–0.75) | 0.66 (0.61–0.70) | 0.31 (0.19–0.42) |
| A+B+C | composition | random_forest | 0.77 (0.65–0.85) | 0.58 (0.53–0.62) | 0.28 (0.12–0.43) |
| A+B+C | empirical | logistic | 0.51 (0.46–0.57) | 0.49 (0.44–0.53) | -0.02 (-0.11–0.05) |
| A+B+C | empirical | random_forest | 0.65 (0.58–0.69) | 0.56 (0.50–0.63) | 0.18 (-0.02–0.37) |
| A+B+C | calphad | logistic | 0.78 (0.64–0.81) | 0.68 (0.63–0.73) | 0.34 (0.25–0.43) |
| A+B+C | calphad | random_forest | 0.74 (0.62–0.80) | 0.69 (0.63–0.71) | 0.51 (0.41–0.59) |
| A+B+C | calphad without T0 | logistic | 0.70 (0.67–0.73) | 0.61 (0.55–0.65) | 0.20 (0.10–0.28) |
| A+B+C | calphad without T0 | random_forest | 0.70 (0.62–0.76) | 0.67 (0.63–0.70) | 0.46 (0.38–0.56) |
| A+B+C | empirical+calphad | logistic | 0.76 (0.64–0.80) | 0.66 (0.61–0.71) | 0.31 (0.22–0.41) |
| A+B+C | empirical+calphad | random_forest | 0.71 (0.62–0.76) | 0.66 (0.62–0.69) | 0.46 (0.36–0.56) |
| A+B+C | composition+empirical+calphad | logistic | 0.77 (0.66–0.82) | 0.71 (0.64–0.79) | 0.42 (0.30–0.56) |
| A+B+C | composition+empirical+calphad | random_forest | 0.72 (0.66–0.77) | 0.67 (0.63–0.69) | 0.50 (0.41–0.56) |
| A+B+C | calphad+scheil | logistic | 0.77 (0.63–0.82) | 0.70 (0.62–0.74) | 0.38 (0.25–0.48) |
| A+B+C | calphad+scheil | random_forest | 0.71 (0.59–0.78) | 0.67 (0.63–0.71) | 0.50 (0.41–0.59) |
| A+B+C | empirical+calphad+scheil | logistic | 0.75 (0.63–0.80) | 0.67 (0.61–0.71) | 0.35 (0.24–0.41) |
| A+B+C | empirical+calphad+scheil | random_forest | 0.69 (0.61–0.74) | 0.66 (0.62–0.69) | 0.49 (0.42–0.56) |
| A+C only | empirical | logistic | 0.39 (0.32–0.46) | 0.41 (0.33–0.46) | -0.17 (-0.30–-0.08) |
| A+C only | empirical | random_forest | 0.52 (0.46–0.59) | 0.47 (0.42–0.51) | -0.07 (-0.22–0.03) |
| A+C only | calphad | logistic | 0.69 (0.55–0.79) | 0.66 (0.53–0.72) | 0.28 (0.05–0.40) |
| A+C only | calphad | random_forest | 0.55 (0.44–0.63) | 0.49 (0.42–0.59) | -0.03 (-0.16–0.17) |
| A+C only | calphad without T0 | logistic | 0.61 (0.47–0.69) | 0.55 (0.43–0.63) | 0.10 (-0.12–0.24) |
| A+C only | calphad without T0 | random_forest | 0.53 (0.42–0.60) | 0.46 (0.40–0.55) | -0.08 (-0.21–0.10) |
| A+C only | empirical+calphad | logistic | 0.61 (0.48–0.76) | 0.57 (0.50–0.69) | 0.13 (-0.00–0.33) |
| A+C only | empirical+calphad | random_forest | 0.58 (0.50–0.68) | 0.51 (0.45–0.57) | 0.01 (-0.12–0.13) |
| A+C only | calphad+scheil | logistic | 0.64 (0.48–0.73) | 0.63 (0.47–0.71) | 0.23 (-0.06–0.38) |
| A+C only | calphad+scheil | random_forest | 0.58 (0.48–0.63) | 0.50 (0.42–0.61) | 0.00 (-0.16–0.20) |

## Evaluated on tier A (curated)

| training | features | model | ROC AUC | balanced accuracy | MCC |
|---|---|---|---|---|---|
| none | CALPHAD alone | T_solvus/T_solidus; window rule | 0.73 | 0.62 | 0.46 |
| none | CALPHAD alone + T0 | window rule or T0 > 600 K | – | 0.79 | 0.73 |
| none | CALPHAD score: T0(bcc/hcp) | score only | 0.64 | – | – |
| none | CALPHAD score: Scheil lattice-parameter spread | score only | 0.46 | – | – |
| A+B+C | composition | logistic | 0.70 (0.63–0.75) | 0.65 (0.59–0.70) | 0.27 (0.16–0.35) |
| A+B+C | composition | random_forest | 0.72 (0.57–0.82) | 0.59 (0.52–0.63) | 0.29 (0.08–0.45) |
| A+B+C | empirical | logistic | 0.45 (0.40–0.53) | 0.46 (0.37–0.53) | -0.07 (-0.21–0.05) |
| A+B+C | empirical | random_forest | 0.65 (0.45–0.73) | 0.53 (0.45–0.58) | 0.10 (-0.15–0.37) |
| A+B+C | calphad | logistic | 0.72 (0.47–0.78) | 0.67 (0.58–0.75) | 0.29 (0.14–0.42) |
| A+B+C | calphad | random_forest | 0.67 (0.45–0.73) | 0.62 (0.53–0.67) | 0.36 (0.14–0.53) |
| A+B+C | calphad without T0 | logistic | 0.59 (0.56–0.63) | 0.54 (0.44–0.61) | 0.06 (-0.11–0.20) |
| A+B+C | calphad without T0 | random_forest | 0.60 (0.43–0.68) | 0.58 (0.53–0.62) | 0.27 (0.11–0.46) |
| A+B+C | empirical+calphad | logistic | 0.69 (0.46–0.77) | 0.63 (0.52–0.72) | 0.22 (0.04–0.38) |
| A+B+C | empirical+calphad | random_forest | 0.68 (0.50–0.76) | 0.58 (0.53–0.62) | 0.29 (0.11–0.46) |
| A+B+C | composition+empirical+calphad | logistic | 0.69 (0.48–0.77) | 0.65 (0.53–0.75) | 0.28 (0.06–0.45) |
| A+B+C | composition+empirical+calphad | random_forest | 0.70 (0.55–0.79) | 0.61 (0.54–0.67) | 0.40 (0.25–0.53) |
| A+B+C | calphad+scheil | logistic | 0.71 (0.47–0.78) | 0.69 (0.56–0.77) | 0.32 (0.11–0.47) |
| A+B+C | calphad+scheil | random_forest | 0.65 (0.44–0.74) | 0.60 (0.53–0.67) | 0.34 (0.14–0.53) |
| A+B+C | empirical+calphad+scheil | logistic | 0.68 (0.45–0.76) | 0.65 (0.53–0.71) | 0.27 (0.06–0.36) |
| A+B+C | empirical+calphad+scheil | random_forest | 0.66 (0.47–0.74) | 0.59 (0.54–0.63) | 0.36 (0.25–0.46) |
| A+C only | empirical | logistic | 0.50 (0.43–0.58) | 0.46 (0.38–0.52) | -0.07 (-0.19–0.03) |
| A+C only | empirical | random_forest | 0.58 (0.53–0.66) | 0.51 (0.40–0.58) | 0.01 (-0.21–0.15) |
| A+C only | calphad | logistic | 0.69 (0.49–0.75) | 0.64 (0.53–0.70) | 0.23 (0.05–0.32) |
| A+C only | calphad | random_forest | 0.54 (0.45–0.58) | 0.48 (0.43–0.51) | -0.03 (-0.12–0.02) |
| A+C only | calphad without T0 | logistic | 0.56 (0.52–0.60) | 0.49 (0.46–0.53) | -0.01 (-0.07–0.05) |
| A+C only | calphad without T0 | random_forest | 0.51 (0.46–0.56) | 0.43 (0.39–0.47) | -0.12 (-0.17–-0.05) |
| A+C only | empirical+calphad | logistic | 0.61 (0.48–0.68) | 0.60 (0.53–0.66) | 0.15 (0.05–0.25) |
| A+C only | empirical+calphad | random_forest | 0.60 (0.52–0.65) | 0.56 (0.47–0.65) | 0.10 (-0.06–0.25) |
| A+C only | calphad+scheil | logistic | 0.63 (0.44–0.70) | 0.61 (0.50–0.69) | 0.18 (-0.00–0.30) |
| A+C only | calphad+scheil | random_forest | 0.54 (0.46–0.58) | 0.48 (0.43–0.52) | -0.03 (-0.12–0.04) |

## Evaluated on all

| training | features | model | ROC AUC | balanced accuracy | MCC |
|---|---|---|---|---|---|
| none | CALPHAD alone | T_solvus/T_solidus; window rule | 0.74 | 0.67 | 0.42 |
| none | CALPHAD alone + T0 | window rule or T0 > 600 K | – | 0.72 | 0.51 |
| none | CALPHAD score: T0(bcc/hcp) | score only | 0.52 | – | – |
| none | CALPHAD score: Scheil lattice-parameter spread | score only | 0.60 | – | – |
| A+B+C | composition | logistic | 0.63 (0.61–0.66) | 0.63 (0.60–0.65) | 0.21 (0.16–0.25) |
| A+B+C | composition | random_forest | 0.70 (0.63–0.74) | 0.59 (0.56–0.61) | 0.25 (0.18–0.32) |
| A+B+C | empirical | logistic | 0.51 (0.49–0.55) | 0.51 (0.47–0.55) | 0.01 (-0.04–0.07) |
| A+B+C | empirical | random_forest | 0.59 (0.55–0.62) | 0.58 (0.52–0.62) | 0.20 (0.05–0.35) |
| A+B+C | calphad | logistic | 0.71 (0.63–0.74) | 0.65 (0.61–0.68) | 0.24 (0.19–0.30) |
| A+B+C | calphad | random_forest | 0.71 (0.66–0.75) | 0.65 (0.63–0.68) | 0.36 (0.30–0.42) |
| A+B+C | calphad without T0 | logistic | 0.66 (0.64–0.68) | 0.61 (0.57–0.64) | 0.18 (0.12–0.22) |
| A+B+C | calphad without T0 | random_forest | 0.69 (0.65–0.72) | 0.64 (0.61–0.66) | 0.32 (0.27–0.37) |
| A+B+C | empirical+calphad | logistic | 0.69 (0.64–0.72) | 0.64 (0.61–0.67) | 0.24 (0.19–0.28) |
| A+B+C | empirical+calphad | random_forest | 0.64 (0.60–0.68) | 0.62 (0.60–0.64) | 0.30 (0.24–0.36) |
| A+B+C | composition+empirical+calphad | logistic | 0.73 (0.67–0.77) | 0.67 (0.63–0.71) | 0.30 (0.24–0.35) |
| A+B+C | composition+empirical+calphad | random_forest | 0.67 (0.63–0.70) | 0.63 (0.61–0.65) | 0.34 (0.30–0.40) |
| A+B+C | calphad+scheil | logistic | 0.71 (0.63–0.74) | 0.66 (0.61–0.69) | 0.27 (0.20–0.32) |
| A+B+C | calphad+scheil | random_forest | 0.67 (0.61–0.70) | 0.64 (0.62–0.66) | 0.35 (0.30–0.39) |
| A+B+C | empirical+calphad+scheil | logistic | 0.68 (0.63–0.73) | 0.64 (0.60–0.67) | 0.24 (0.18–0.30) |
| A+B+C | empirical+calphad+scheil | random_forest | 0.62 (0.58–0.65) | 0.63 (0.60–0.65) | 0.33 (0.29–0.38) |

## AUC difference to CALPHAD alone on tiers A + C (checked labels) (paired bootstrap)

AUC of the repeat-averaged out-of-fold probability, minus the AUC of T_solvus/T_solidus (0.74); 2000 bootstrap resamples of the alloys.

| training | features | model | AUC | difference (95 % interval) | share of resamples better |
|---|---|---|---|---|---|
| A+B+C | composition | logistic | 0.59 | -0.15 (-0.29 to -0.01) | 0.02 |
| A+B+C | composition | random_forest | 0.69 | -0.05 (-0.17 to +0.06) | 0.19 |
| A+B+C | empirical | logistic | 0.40 | -0.34 (-0.50 to -0.17) | 0.00 |
| A+B+C | empirical | random_forest | 0.53 | -0.21 (-0.35 to -0.06) | 0.00 |
| A+B+C | calphad | logistic | 0.69 | -0.05 (-0.13 to +0.03) | 0.10 |
| A+B+C | calphad | random_forest | 0.68 | -0.06 (-0.18 to +0.05) | 0.14 |
| A+B+C | calphad without T0 | logistic | 0.61 | -0.14 (-0.20 to -0.07) | 0.00 |
| A+B+C | calphad without T0 | random_forest | 0.64 | -0.11 (-0.23 to +0.01) | 0.03 |
| A+B+C | empirical+calphad | logistic | 0.67 | -0.07 (-0.17 to +0.02) | 0.06 |
| A+B+C | empirical+calphad | random_forest | 0.61 | -0.13 (-0.25 to -0.01) | 0.02 |
| A+B+C | composition+empirical+calphad | logistic | 0.74 | -0.00 (-0.09 to +0.08) | 0.48 |
| A+B+C | composition+empirical+calphad | random_forest | 0.62 | -0.12 (-0.24 to -0.00) | 0.02 |
| A+B+C | calphad+scheil | logistic | 0.69 | -0.05 (-0.15 to +0.04) | 0.12 |
| A+B+C | calphad+scheil | random_forest | 0.63 | -0.11 (-0.22 to -0.00) | 0.03 |
| A+B+C | empirical+calphad+scheil | logistic | 0.67 | -0.07 (-0.18 to +0.04) | 0.11 |
| A+B+C | empirical+calphad+scheil | random_forest | 0.59 | -0.15 (-0.27 to -0.03) | 0.01 |
| A+C only | empirical | logistic | 0.31 | -0.43 (-0.60 to -0.25) | 0.00 |
| A+C only | empirical | random_forest | 0.44 | -0.31 (-0.46 to -0.15) | 0.00 |
| A+C only | calphad | logistic | 0.62 | -0.13 (-0.20 to -0.05) | 0.00 |
| A+C only | calphad | random_forest | 0.51 | -0.23 (-0.32 to -0.15) | 0.00 |
| A+C only | calphad without T0 | logistic | 0.53 | -0.21 (-0.28 to -0.14) | 0.00 |
| A+C only | calphad without T0 | random_forest | 0.50 | -0.25 (-0.34 to -0.15) | 0.00 |
| A+C only | empirical+calphad | logistic | 0.53 | -0.22 (-0.31 to -0.12) | 0.00 |
| A+C only | empirical+calphad | random_forest | 0.50 | -0.24 (-0.36 to -0.11) | 0.00 |
| A+C only | calphad+scheil | logistic | 0.56 | -0.18 (-0.27 to -0.08) | 0.00 |
| A+C only | calphad+scheil | random_forest | 0.52 | -0.23 (-0.31 to -0.15) | 0.00 |

## AUC difference to CALPHAD alone on tier A (curated) (paired bootstrap)

AUC of the repeat-averaged out-of-fold probability, minus the AUC of T_solvus/T_solidus (0.73); 2000 bootstrap resamples of the alloys.

| training | features | model | AUC | difference (95 % interval) | share of resamples better |
|---|---|---|---|---|---|
| A+B+C | composition | logistic | 0.71 | -0.02 (-0.25 to +0.20) | 0.45 |
| A+B+C | composition | random_forest | 0.74 | +0.01 (-0.18 to +0.19) | 0.56 |
| A+B+C | empirical | logistic | 0.44 | -0.29 (-0.53 to -0.05) | 0.01 |
| A+B+C | empirical | random_forest | 0.68 | -0.05 (-0.22 to +0.13) | 0.28 |
| A+B+C | calphad | logistic | 0.74 | +0.01 (-0.13 to +0.14) | 0.53 |
| A+B+C | calphad | random_forest | 0.69 | -0.04 (-0.19 to +0.11) | 0.30 |
| A+B+C | calphad without T0 | logistic | 0.60 | -0.13 (-0.22 to -0.05) | 0.00 |
| A+B+C | calphad without T0 | random_forest | 0.61 | -0.12 (-0.25 to +0.02) | 0.05 |
| A+B+C | empirical+calphad | logistic | 0.71 | -0.02 (-0.16 to +0.13) | 0.41 |
| A+B+C | empirical+calphad | random_forest | 0.72 | -0.01 (-0.14 to +0.13) | 0.43 |
| A+B+C | composition+empirical+calphad | logistic | 0.72 | -0.01 (-0.17 to +0.15) | 0.46 |
| A+B+C | composition+empirical+calphad | random_forest | 0.72 | -0.01 (-0.14 to +0.13) | 0.47 |
| A+B+C | calphad+scheil | logistic | 0.74 | +0.01 (-0.15 to +0.17) | 0.54 |
| A+B+C | calphad+scheil | random_forest | 0.66 | -0.07 (-0.21 to +0.07) | 0.17 |
| A+B+C | empirical+calphad+scheil | logistic | 0.72 | -0.01 (-0.19 to +0.15) | 0.44 |
| A+B+C | empirical+calphad+scheil | random_forest | 0.68 | -0.05 (-0.17 to +0.08) | 0.20 |
| A+C only | empirical | logistic | 0.51 | -0.22 (-0.46 to +0.04) | 0.04 |
| A+C only | empirical | random_forest | 0.59 | -0.14 (-0.35 to +0.07) | 0.09 |
| A+C only | calphad | logistic | 0.69 | -0.04 (-0.15 to +0.07) | 0.24 |
| A+C only | calphad | random_forest | 0.54 | -0.19 (-0.31 to -0.08) | 0.00 |
| A+C only | calphad without T0 | logistic | 0.59 | -0.14 (-0.23 to -0.07) | 0.00 |
| A+C only | calphad without T0 | random_forest | 0.51 | -0.22 (-0.34 to -0.11) | 0.00 |
| A+C only | empirical+calphad | logistic | 0.64 | -0.08 (-0.18 to +0.02) | 0.05 |
| A+C only | empirical+calphad | random_forest | 0.64 | -0.09 (-0.25 to +0.07) | 0.13 |
| A+C only | calphad+scheil | logistic | 0.65 | -0.08 (-0.22 to +0.06) | 0.13 |
| A+C only | calphad+scheil | random_forest | 0.54 | -0.19 (-0.31 to -0.08) | 0.00 |

## External test on tier C (22 alloys, 14 multiphase)

Models fitted on the 165 alloys of tiers A + B whose element system is not in tier C.

| predictor | ROC AUC | multiphase found | false alarms | balanced accuracy | MCC |
|---|---|---|---|---|---|
| window rule (AUC: T_solvus/T_solidus) | 0.96 | 5/14 | 0/8 | 0.68 | 0.41 |
| window rule or T0 > 600 K | – | 5/14 | 0/8 | 0.68 | 0.41 |
| composition, logistic | 0.56 | 5/14 | 0/8 | 0.68 | 0.41 |
| composition, random_forest | 0.62 | 3/14 | 0/8 | 0.61 | 0.30 |
| empirical, logistic | 0.38 | 6/14 | 8/8 | 0.21 | -0.57 |
| empirical, random_forest | 0.41 | 4/14 | 0/8 | 0.64 | 0.36 |
| calphad, logistic | 0.92 | 6/14 | 0/8 | 0.71 | 0.46 |
| calphad, random_forest | 0.84 | 6/14 | 0/8 | 0.71 | 0.46 |
| calphad without T0, logistic | 0.72 | 7/14 | 0/8 | 0.75 | 0.52 |
| calphad without T0, random_forest | 0.85 | 6/14 | 0/8 | 0.71 | 0.46 |
| empirical+calphad, logistic | 0.88 | 6/14 | 0/8 | 0.71 | 0.46 |
| empirical+calphad, random_forest | 0.52 | 5/14 | 0/8 | 0.68 | 0.41 |
| composition+empirical+calphad, logistic | 0.87 | 6/14 | 0/8 | 0.71 | 0.46 |
| composition+empirical+calphad, random_forest | 0.52 | 5/14 | 0/8 | 0.68 | 0.41 |
| calphad+scheil, logistic | 0.95 | 6/14 | 0/8 | 0.71 | 0.46 |
| calphad+scheil, random_forest | 0.83 | 5/14 | 0/8 | 0.68 | 0.41 |
| empirical+calphad+scheil, logistic | 0.78 | 6/14 | 0/8 | 0.71 | 0.46 |
| empirical+calphad+scheil, random_forest | 0.47 | 5/14 | 0/8 | 0.68 | 0.41 |

## External test on tier C without the doubtful alloys (17 alloys, 9 multiphase)

Models fitted on the 165 alloys of tiers A + B whose element system is not in tier C.

| predictor | ROC AUC | multiphase found | false alarms | balanced accuracy | MCC |
|---|---|---|---|---|---|
| window rule (AUC: T_solvus/T_solidus) | 0.94 | 5/9 | 0/8 | 0.78 | 0.61 |
| window rule or T0 > 600 K | – | 5/9 | 0/8 | 0.78 | 0.61 |
| composition, logistic | 0.87 | 5/9 | 0/8 | 0.78 | 0.61 |
| composition, random_forest | 0.90 | 3/9 | 0/8 | 0.67 | 0.44 |
| empirical, logistic | 0.60 | 6/9 | 8/8 | 0.33 | -0.44 |
| empirical, random_forest | 0.64 | 4/9 | 0/8 | 0.72 | 0.52 |
| calphad, logistic | 0.94 | 6/9 | 0/8 | 0.83 | 0.70 |
| calphad, random_forest | 0.95 | 6/9 | 0/8 | 0.83 | 0.70 |
| calphad without T0, logistic | 0.94 | 7/9 | 0/8 | 0.89 | 0.79 |
| calphad without T0, random_forest | 0.94 | 6/9 | 0/8 | 0.83 | 0.70 |
| empirical+calphad, logistic | 1.00 | 6/9 | 0/8 | 0.83 | 0.70 |
| empirical+calphad, random_forest | 0.81 | 5/9 | 0/8 | 0.78 | 0.61 |
| composition+empirical+calphad, logistic | 0.92 | 6/9 | 0/8 | 0.83 | 0.70 |
| composition+empirical+calphad, random_forest | 0.79 | 5/9 | 0/8 | 0.78 | 0.61 |
| calphad+scheil, logistic | 0.94 | 6/9 | 0/8 | 0.83 | 0.70 |
| calphad+scheil, random_forest | 0.97 | 5/9 | 0/8 | 0.78 | 0.61 |
| empirical+calphad+scheil, logistic | 0.97 | 6/9 | 0/8 | 0.83 | 0.70 |
| empirical+calphad+scheil, random_forest | 0.74 | 5/9 | 0/8 | 0.78 | 0.61 |

## Standardised logistic coefficients (fit on all alloys; positive = more likely multiphase)

|                     |   empirical |   calphad |   empirical+calphad |
|:--------------------|------------:|----------:|--------------------:|
| H_mix               |      -0.903 |           |              -0.563 |
| Mo_eq               |       0.072 |           |               0.147 |
| S_mix               |       0.145 |           |               0.291 |
| T0_bcc_hcp_K        |             |     0.593 |               0.493 |
| T_solidus_K         |             |    -0.127 |               0.049 |
| Tm_avg              |       0.41  |           |              -0.388 |
| VEC                 |      -0.443 |           |              -0.285 |
| bcc2_1273K          |             |     0.363 |               0.442 |
| bcc_window_K        |             |    -0.334 |              -0.424 |
| chi_avg             |      -0.493 |           |              -0.088 |
| delta_chi           |      -0.388 |           |              -0.678 |
| delta_r             |       0.304 |           |              -0.755 |
| first_bcc2          |             |     0.023 |               0.037 |
| first_hcp           |             |    -0.482 |              -0.501 |
| first_laves         |             |     0.28  |               0.246 |
| freezing_range_K    |             |    -0.255 |              -0.094 |
| hcp_frac_1273K      |             |    -0.157 |              -0.104 |
| laves_frac_1273K    |             |     0.438 |               0.619 |
| log_Omega           |       0.048 |           |               0.086 |
| solvus_over_solidus |             |     0.206 |               0.336 |
