# As-cast validation (62 alloys)

Prediction: single-BCC window >= 100 K below the solidus.


## All (62 alloys)

| | predicted single BCC | predicted not |
|---|---|---|
| observed single BCC | 48 | 1 |
| observed multiphase | 10 | 3 |

accuracy 0.82; single-BCC recall 0.98; multiphase recall 0.23; ROC AUC of T_solvus/T_solidus 0.70

## Within Ti-Zr-Hf-Nb-Ta-Mo (29 alloys)

| | predicted single BCC | predicted not |
|---|---|---|
| observed single BCC | 20 | 0 |
| observed multiphase | 9 | 0 |

accuracy 0.69; single-BCC recall 1.00; multiphase recall 0.00; ROC AUC of T_solvus/T_solidus 0.51

## Containing Cr, V or W (33 alloys)

| | predicted single BCC | predicted not |
|---|---|---|
| observed single BCC | 28 | 1 |
| observed multiphase | 1 | 3 |

accuracy 0.94; single-BCC recall 0.97; multiphase recall 0.75; ROC AUC of T_solvus/T_solidus 0.90

## Observed multiphase alloys

| composition                                            | observed_microstructure    |   T_solidus_K |   T_solvus_K |   bcc_window_K | first_second_phase   | phases_1273K     |
|:-------------------------------------------------------|:---------------------------|--------------:|-------------:|---------------:|:---------------------|:-----------------|
| Hf0.294 Ta0.118 Ti0.294 Zr0.294                        | BCC+HCP(martensite)        |        2032.8 |       1078.1 |          954.7 | HCP_A3               | BCC_A2           |
| Hf0.286 Ta0.143 Ti0.286 Zr0.286                        | BCC+HCP(martensite)        |        2039.1 |       1135.9 |          903.2 | BCC_A2#2             | BCC_A2           |
| Hf0.278 Ta0.167 Ti0.278 Zr0.278                        | BCC+HCP(martensite)        |        2045.3 |       1185.9 |          859.4 | BCC_A2#2             | BCC_A2           |
| Mo0.200 Nb0.200 Ta0.200 Ti0.200 Zr0.200                | BCC+BCC(segregation)       |        2048.4 |       1517.2 |          531.2 | BCC_A2#2             | BCC_A2#2         |
| Hf0.333 Ti0.333 Zr0.333                                | HCP                        |        2004.7 |       1217.2 |          787.5 | HCP_A3               | BCC_A2           |
| Nb0.250 Ta0.250 Ti0.250 Zr0.250                        | BCC | BCC+BCC(segregation) |        2064.1 |       1239.1 |          825   | BCC_A2#2             | BCC_A2           |
| Ta0.333 Ti0.333 Zr0.333                                | BCC+BCC(segregation)+Sec.  |        1979.7 |       1414.1 |          565.6 | BCC_A2#2             | BCC_A2#2         |
| Nb0.375 Ta0.250 Ti0.250 Zr0.125                        | BCC+BCC(segregation)+Sec.  |        2201.6 |       1057.2 |         1144.4 | BCC_A2#2             | BCC_A2           |
| Nb0.125 Ta0.250 Ti0.250 Zr0.375                        | BCC+BCC(segregation)+Sec.  |        2001.6 |       1376.6 |          625   | BCC_A2#2             | BCC_A2#2         |
| Cr0.200 Hf0.200 Nb0.200 Ti0.200 Zr0.200                | BCC+Laves                  |        1639.1 |       1639.1 |            0   | C15_LAVES            | BCC_A2+C15_LAVES |
| Hf0.200 Nb0.200 Ti0.200 V0.200 Zr0.200                 | BCC+Sec.(metastable)       |        1760.9 |       1010.9 |          750   | BCC_A2#2             | BCC_A2           |
| Hf0.167 Nb0.167 Ta0.167 Ti0.167 W0.167 Zr0.167         | BCC+BCC(segregation)       |        2051.6 |       2051.6 |            0   | BCC_A2#2             | BCC_A2#2         |
| Hf0.143 Mo0.143 Nb0.143 Ta0.143 Ti0.143 W0.143 Zr0.143 | BCC+BCC(segregation)       |        2042.2 |       2042.2 |            0   | BCC_A2#2             | BCC_A2#2         |

## Observed single BCC but predicted window < 100 K

| composition                     | observed_microstructure   |   T_solidus_K |   T_solvus_K |   bcc_window_K | first_second_phase   | phases_1273K     |
|:--------------------------------|:--------------------------|--------------:|-------------:|---------------:|:---------------------|:-----------------|
| Cr0.250 Nb0.250 Ta0.250 Ti0.250 | BCC                       |        1807.8 |       1807.8 |              0 | C15_LAVES            | BCC_A2+C15_LAVES |

## Window distribution of observed single-BCC alloys

|   count |   mean |   std |   min |   25% |   50% |   75% |   max |
|--------:|-------:|------:|------:|------:|------:|------:|------:|
|      49 |    989 |   501 |     0 |   672 |   910 |  1281 |  2367 |
