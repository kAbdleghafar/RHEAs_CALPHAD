# RAPTOR and RHEA9 on the same heat-treated alloys

| entries | scored | database | class accuracy | single bcc kept | multiphase found | MCC |
|---|---|---|---|---|---|---|
| all | 92 | RHEA9 | 0.88 (81/92) | 49/51 | 32/41 | 0.76 |
| all | 92 | RAPTOR | 0.79 (73/92) | 35/51 | 38/41 | 0.62 |
| first 45 | 42 | RHEA9 | 0.79 (33/42) | 14/15 | 19/27 | 0.61 |
| first 45 | 42 | RAPTOR | 0.83 (35/42) | 10/15 | 25/27 | 0.63 |
| later 58 | 50 | RHEA9 | 0.96 (48/50) | 35/36 | 13/14 | 0.90 |
| later 58 | 50 | RAPTOR | 0.76 (38/50) | 25/36 | 13/14 | 0.56 |

- Right only with RHEA9: 19. Right only with RAPTOR: 11. Exact McNemar test: p = 0.2.
- Each alloy system counted once: RHEA9 0.89, RAPTOR 0.84.

Entries where the two differ:

| alloy | T (K) | observed | RHEA9 | RAPTOR | right |
|---|---|---|---|---|---|
| CrMoNbTi | 1673 | BCC | BCC_A2 | BCC_A2#2 | RHEA9 |
| CrNbTiW | 1673 | BCC+Sec. | BCC_A2 | BCC_A2#2 | RAPTOR |
| NbTiV2Zr | 1473 | 2BCC+Sec. | BCC_A2 | BCC_A2#2+V4ZR2_MP | RAPTOR |
| HfNbTiVZr | 1173 | BCC+Laves | BCC_A2 | BCC_A2#2 | RAPTOR |
| HfNbTaTiZr | 1073 | BCC+HCP | BCC_A2#2 | BCC_A2 | RHEA9 |
| MoNbTaTiZr | 1273 | BCC+BCC | BCC_A2#2 | BCC_A2 | RHEA9 |
| NbTiVZr | 1273 | BCC+HCP+Sec. | BCC_A2 | BCC_A2+V4ZR2_MP | RAPTOR |
| NbTiVZr | 1473 | BCC | BCC_A2 | BCC_A2+V4ZR2_MP | RHEA9 |
| V10Ti35Cr5Nb35Mo15 | 1473 | BCC+Sec. | BCC_A2 | BCC_A2#2 | RAPTOR |
| V15Ti30Cr5Nb35Mo15 | 1473 | BCC+Sec. | BCC_A2 | BCC_A2#2 | RAPTOR |
| V15Ti35Cr5Nb30Mo15 | 1473 | BCC+Sec. | BCC_A2 | BCC_A2#2 | RAPTOR |
| V5Ti35Cr5Nb40Mo15 | 1473 | BCC+Sec. | BCC_A2 | BCC_A2#2 | RAPTOR |
| V5Ti40Cr5Nb35Mo15 | 1473 | BCC | BCC_A2 | BCC_A2#2 | RHEA9 |
| Nb2Ti2V2Zr | 1473 | BCC | BCC_A2 | BCC_A2#2 | RHEA9 |
| NbTiVZr2 | 1473 | BCC | BCC_A2 | BCC_A2+V4ZR2_MP | RHEA9 |
| HfNbTaTiZr | 1173 | BCC | BCC_A2#2 | BCC_A2 | RAPTOR |
| Ti5.0Nb22.9Zr71.7 | 1473 | BCC | BCC_A2 | BCC_A2#2 | RHEA9 |
| Ti5.0Nb22.9Zr71.7 | 1273 | BCC | BCC_A2 | BCC_A2#2 | RHEA9 |
| Ti5.0Nb22.9Zr71.7 | 1173 | BCC | BCC_A2 | BCC_A2#2 | RHEA9 |
| Ti5.0Nb22.9Zr71.7 | 973 | BCC | BCC_A2 | BCC_A2#2+HCP_A3 | RHEA9 |
| Ti5.0Nb40.2Zr54.5 | 1473 | BCC | BCC_A2 | BCC_A2#2 | RHEA9 |
| Ti5.0Nb40.2Zr54.5 | 1273 | BCC | BCC_A2 | BCC_A2#2 | RHEA9 |
| Ti5.0Nb40.2Zr54.5 | 1173 | BCC | BCC_A2 | BCC_A2#2 | RHEA9 |
| Ti5.0Nb55.6Zr39.2 | 1173 | BCC | BCC_A2#2 | BCC_A2 | RAPTOR |
| Ti4.9Nb70.1Zr24.7 | 973 | BCC+BCC+HCP | BCC_A2#2 | BCC_A2 | RHEA9 |
| NbTaTiV | 1473 | BCC | BCC_A2 | BCC_A2+TA2V4_MP | RHEA9 |
| Ti23.6V24.0Cr4.7Nb20.6Ta27.0 | 1473 | BCC | BCC_A2 | BCC_A2#2 | RHEA9 |
| Ti20.2V19.0Cr20.2Nb19.9Ta20.8 | 1473 | BCC+Laves | BCC_A2 | BCC_A2#2 | RAPTOR |
| CrMoNbV | 1673 | BCC | BCC_A2 | BCC_A2#2 | RHEA9 |
| Zr20.8Nb19.8Ti19.8V20.2Hf19.3 | 1773 | BCC | BCC_A2 | BCC_A2#2 | RHEA9 |

Wrong with both: .
