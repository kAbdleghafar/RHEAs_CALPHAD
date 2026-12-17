# As-cast validation (62 alloys)

Prediction: single-BCC window >= 100 K below the solidus.


## All (62 alloys)

| | predicted single BCC | predicted not |
|---|---|---|
| observed single BCC | 49 | 1 |
| observed multiphase | 9 | 3 |

accuracy 0.84; single-BCC recall 0.98; multiphase recall 0.25

## Within Ti-Zr-Hf-Nb-Ta-Mo (29 alloys)

| | predicted single BCC | predicted not |
|---|---|---|
| observed single BCC | 21 | 0 |
| observed multiphase | 8 | 0 |

accuracy 0.72; single-BCC recall 1.00; multiphase recall 0.00

## Containing Cr, V or W (33 alloys)

| | predicted single BCC | predicted not |
|---|---|---|
| observed single BCC | 28 | 1 |
| observed multiphase | 1 | 3 |

accuracy 0.94; single-BCC recall 0.97; multiphase recall 0.75

## Observed multiphase alloys

| composition                                            | observed_microstructure   |   T_solidus_K |   T_solvus_K |   bcc_window_K | first_second_phase   | phases_1273K     |
|:-------------------------------------------------------|:--------------------------|--------------:|-------------:|---------------:|:---------------------|:-----------------|
| Hf0.294 Ta0.118 Ti0.294 Zr0.294                        | BCC+HCP                   |        2032.8 |       1078.1 |          954.7 | HCP_A3               | BCC_A2           |
| Hf0.286 Ta0.143 Ti0.286 Zr0.286                        | BCC+HCP                   |        2039.1 |       1135.9 |          903.2 | BCC_A2#2             | BCC_A2           |
| Hf0.278 Ta0.167 Ti0.278 Zr0.278                        | BCC+HCP                   |        2045.3 |       1185.9 |          859.4 | BCC_A2#2             | BCC_A2           |
| Mo0.200 Nb0.200 Ta0.200 Ti0.200 Zr0.200                | BCC+BCC                   |        2054.7 |       1445.3 |          609.4 | BCC_A2#2             | BCC_A2#2         |
| Hf0.333 Ti0.333 Zr0.333                                | Other                     |        2004.7 |       1217.2 |          787.5 | HCP_A3               | BCC_A2           |
| Ta0.333 Ti0.333 Zr0.333                                | BCC+Sec.                  |        1979.7 |       1414.1 |          565.6 | BCC_A2#2             | BCC_A2#2         |
| Nb0.375 Ta0.250 Ti0.250 Zr0.125                        | BCC+Sec.                  |        2201.6 |       1057.2 |         1144.4 | BCC_A2#2             | BCC_A2           |
| Nb0.125 Ta0.250 Ti0.250 Zr0.375                        | BCC+Sec.                  |        2001.6 |       1376.6 |          625   | BCC_A2#2             | BCC_A2#2         |
| Cr0.200 Hf0.200 Nb0.200 Ti0.200 Zr0.200                | BCC+Laves                 |        1670.3 |       1670.3 |            0   | C15_LAVES            | BCC_A2+C15_LAVES |
| Hf0.200 Nb0.200 Ti0.200 V0.200 Zr0.200                 | BCC+Laves                 |        1760.9 |       1010.9 |          750   | BCC_A2#2             | BCC_A2           |
| Hf0.167 Nb0.167 Ta0.167 Ti0.167 W0.167 Zr0.167         | BCC+Laves                 |        2051.6 |       2051.6 |            0   | BCC_A2#2             | BCC_A2#2         |
| Hf0.143 Mo0.143 Nb0.143 Ta0.143 Ti0.143 W0.143 Zr0.143 | BCC+Laves                 |        2039.1 |       2039.1 |            0   | BCC_A2#2             | BCC_A2#2         |

## Observed single BCC but predicted window < 100 K

| composition                     | observed_microstructure   |   T_solidus_K |   T_solvus_K |   bcc_window_K | first_second_phase   | phases_1273K     |
|:--------------------------------|:--------------------------|--------------:|-------------:|---------------:|:---------------------|:-----------------|
| Cr0.250 Nb0.250 Ta0.250 Ti0.250 | BCC                       |        1857.8 |       1857.8 |              0 | C15_LAVES            | BCC_A2+C15_LAVES |

## Window distribution of observed single-BCC alloys

|   count |   mean |   std |   min |   25% |   50% |   75% |   max |
|--------:|-------:|------:|------:|------:|------:|------:|------:|
|      50 |    988 |   502 |     0 |   651 |   862 |  1314 |  2377 |
