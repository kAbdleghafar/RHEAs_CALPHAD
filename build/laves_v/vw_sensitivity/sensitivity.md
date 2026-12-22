# V- and W-Laves sensitivity: scores

## Annealed benchmark (92 scored entries)

| variant | class accuracy | single bcc kept | second phase found | right type of second phase |
|---|---|---|---|---|
| RHEA9 | 0.88 (81/92) | 49/51 | 32/41 | 17/41 |
| medium | 0.89 (82/92) | 49/51 | 33/41 | 21/41 |
| strong | 0.90 (83/92) | 48/51 | 35/41 | 25/41 |

Entries that change:

| variant | alloy | T (K) | observed | RHEA9 | variant gives | right |
|---|---|---|---|---|---|---|
| medium | CrTaVW | 1773 | BCC+Laves | BCC_A2#2 | BCC_A2#2+C15_LAVES | yes |
| medium | Cr24Ta24Ti4V24W24 | 1773 | BCC+Laves | BCC_A2#2 | BCC_A2#2+C15_LAVES | yes |
| medium | Cr23Ta23Ti7V23W23 | 1773 | BCC+Laves | BCC_A2#2 | BCC_A2#2+C15_LAVES | yes |
| medium | NbTiVZr | 973 | BCC+HCP+Laves | BCC_A2#2 | BCC_A2#2+C15_LAVES | no |
| medium | Ti20.2V19.0Cr20.2Nb19.9Ta20.8 | 1473 | BCC+Laves | BCC_A2 | BCC_A2+C15_LAVES | yes |
| strong | CrNbTiW | 1673 | BCC+Sec. | BCC_A2 | BCC_A2+C15_LAVES | yes |
| strong | HfNbTiVZr | 1173 | BCC+Laves | BCC_A2 | BCC_A2+C15_LAVES | yes |
| strong | CrTaVW | 1773 | BCC+Laves | BCC_A2#2 | BCC_A2#2+C15_LAVES | yes |
| strong | Cr24Ta24Ti4V24W24 | 1773 | BCC+Laves | BCC_A2#2 | BCC_A2#2+C15_LAVES | yes |
| strong | Cr23Ta23Ti7V23W23 | 1773 | BCC+Laves | BCC_A2#2 | BCC_A2#2+C15_LAVES | yes |
| strong | NbTiVZr | 1073 | BCC+HCP+Sec. | BCC_A2#2 | BCC_A2#2+C15_LAVES | no |
| strong | Nb2Ti2V2Zr | 973 | BCC+HCP | BCC_A2#2 | BCC_A2#2+C15_LAVES | no |
| strong | NbTiVZr | 973 | BCC+HCP+Laves | BCC_A2#2 | BCC_A2#2+C15_LAVES | no |
| strong | Ti23.6V24.0Cr4.7Nb20.6Ta27.0 | 1473 | BCC | BCC_A2 | BCC_A2+C15_LAVES | no |
| strong | Ti20.2V19.0Cr20.2Nb19.9Ta20.8 | 1473 | BCC+Laves | BCC_A2 | BCC_A2+C15_LAVES | yes |
| strong | CrMoNbV | 1373 | BCC+Laves | BCC_A2#2 | BCC_A2#2+C15_LAVES | yes |
| strong | CrMoNbV | 1473 | BCC+Laves | BCC_A2#2 | BCC_A2#2+C15_LAVES | yes |

## As-cast and ML alloys (no training)

| alloys | variant | accuracy, window rule | MCC, window rule | MCC, window or T0 rule | AUC, solvus/solidus |
|---|---|---|---|---|---|
| all (200) | RHEA9 | 0.84 | 0.41 | 0.49 | 0.71 |
| all (200) | medium | 0.85 | 0.43 | 0.51 | 0.71 |
| all (200) | strong | 0.84 | 0.42 | 0.50 | 0.72 |
| tier A (60) | RHEA9 | 0.85 | 0.46 | 0.73 | 0.70 |
| tier A (60) | medium | 0.85 | 0.46 | 0.73 | 0.70 |
| tier A (60) | strong | 0.85 | 0.46 | 0.73 | 0.71 |
| tiers A + C (82, checked labels) | RHEA9 | 0.78 | 0.48 | 0.61 | 0.68 |
| tiers A + C (82, checked labels) | medium | 0.78 | 0.48 | 0.61 | 0.68 |
| tiers A + C (82, checked labels) | strong | 0.78 | 0.48 | 0.61 | 0.68 |

Alloys whose single-bcc window shrinks (resolution 100-150 K):

| variant | alloy | tier | observed | window in RHEA9 (K) | window in variant (K) |
|---|---|---|---|---|---|
| medium | Cr0.091 Mo0.182 Nb0.182 Ta0.182 V0.182 W0.182 | B | single bcc | 1057 | 950 |
| medium | Cr0.120 Mo0.200 Nb0.420 Ta0.010 Ti0.130 V0.120 | B | multiphase | 862 | 800 |
| medium | Cr0.250 Ta0.250 Ti0.250 V0.250 | B | multiphase | 472 | 10 |
| medium | Hf0.250 Nb0.125 Ti0.250 V0.125 Zr0.250 | B | single bcc | 812 | 800 |
| strong | Cr0.050 Mo0.150 Nb0.350 Ti0.300 V0.150 | C | multiphase | 1159 | 950 |
| strong | Cr0.091 Mo0.182 Nb0.182 Ta0.182 V0.182 W0.182 | B | single bcc | 1057 | 800 |
| strong | Cr0.120 Mo0.200 Nb0.420 Ta0.010 Ti0.130 V0.120 | B | multiphase | 862 | 650 |
| strong | Cr0.200 Mo0.200 Nb0.200 Ti0.200 V0.200 | B | single bcc | 798 | 650 |
| strong | Cr0.200 Mo0.200 Ta0.200 V0.200 W0.200 | B | single bcc | 669 | 650 |
| strong | Cr0.250 Mo0.250 Nb0.250 V0.250 | B | single bcc | 703 | 650 |
| strong | Cr0.250 Nb0.250 Ti0.250 W0.250 | A | single bcc | 216 | 200 |
| strong | Cr0.250 Ta0.250 Ti0.250 V0.250 | B | multiphase | 472 | 10 |
| strong | Hf0.143 Nb0.286 Ti0.143 V0.143 Zr0.286 | B | single bcc | 834 | 800 |
| strong | Hf0.200 Nb0.200 Ti0.200 V0.200 Zr0.200 | A | multiphase | 747 | 650 |
| strong | Hf0.250 Nb0.125 Ti0.250 V0.125 Zr0.250 | B | single bcc | 812 | 800 |
| strong | Hf0.250 Nb0.150 Ti0.200 V0.100 Zr0.300 | B | single bcc | 888 | 800 |
| strong | Nb0.125 Ti0.125 V0.625 Zr0.125 | B | single bcc | 288 | 100 |
| strong | Nb0.143 Ti0.143 V0.571 Zr0.143 | B | single bcc | 272 | 100 |
| strong | Nb0.167 Ti0.167 V0.500 Zr0.167 | B | single bcc | 294 | 200 |
