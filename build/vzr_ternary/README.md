# RHEA9 against published Nb–V–Zr and Ti–V–Zr data

Question (TASKS.md item 3): is the 1–3 kJ/mol bcc demixing shortfall seen in NbTiVZr
(`../laves_v/`) already present in the ternaries, and does it justify a bcc ternary parameter?

**Answer: RHEA9 is not changed.**
- **Nb–V–Zr:** the main error is a missing C14 Laves phase, not the bcc.
- **Ti–V–Zr:** the high-temperature reaction is right. The low-temperature one suggests a small positive bcc
  ternary, but that would not repair NbTiVZr.

## Data found

| system | source | what it gives | how it was read |
|---|---|---|---|
| Nb–V–Zr | Li et al., Acta Mater. 213 (2021) 116919; accepted manuscript at NSF PAR 10228632 | NbVZr after 72 h at 1373 K: 28% bcc Nb46±2 V12±4 Zr42±8, 67% C14, 5% C15 (area). As cast and laser melted: bcc + C14 + C15 | full text |
| Nb–V–Zr | Sun et al., J. Nucl. Mater. (2024), 10.1016/j.jnucmat.2024.155160; preprint SSRN 4727532 | 1473 K: C15 dissolves up to 16.9 at.% Nb; a C14 phase τ with 19.8–40.5 at.% Nb. Full CALPHAD assessment | **abstract only**, as quoted by a search engine |
| Ti–V–Zr | Cui et al., Calphad (2016), 10.1016/j.calphad.2016.09.003 | L → bcc(V) + bcc(Zr) + V₂Zr at 1485 K; V₂Zr + bcc(Zr) → bcc(V) + hcp(Zr) at 803 K. Sections at 1073 and 1273 K, and a CALPHAD assessment | **abstract only**, as quoted by a search engine |

The two assessments are what a fit needs. No open full text could be reached: SSRN refuses automated access, and the
Calphad paper is not open. Abstract-only numbers are used here as checks, never as fitting targets.
King et al., Acta Mater. 166 (2019) 435 (Nb–Ti–V–Zr alloys, accepted manuscript at Bangor and Imperial) is open, but
the copies tried (Bangor, CORE) also refuse automated access.

## Nb–V–Zr: a Laves phase is missing (`compare_vzr.py` → `compare_vzr_output.txt`)

| | measured | RHEA9 |
|---|---|---|
| NbVZr, 1373 K | bcc + 72% Laves (mostly C14) | 100% bcc |
| Nb in C15, 1473 K | up to 16.9 at.% | up to 0.9 at.% |
| C14 with V | stable, 19.8–40.5 at.% Nb | impossible: V is not a constituent of C14_LAVES |

- The mass balance puts the average Laves composition near Nb28 V42 Zr30 (area taken as atomic fraction). With only
  42% V, Nb must share the V sites.
- If the RHEA9 bcc is right, the Laves phase must have −8.2 kJ/mol-atom there (relative to the bcc elements).
  RHEA9 gives −5.9 for bcc and −0.2 for C15. So the C15 is about 8 kJ/mol too high.
- The measured bcc composition is only 1.0 kJ/mol above the RHEA9 equilibrium. The bcc error is the smaller one.
- This contradicts the DFT hint in `../laves_v/dft/` that the Laves phase would hardly dissolve Nb alongside Zr.
  That calculation only covers mixing on the Zr site.
- The same C14 phase may be what is missing in NbTiV2Zr. This is untested.

## Ti–V–Zr and the bcc (`bcc_trials.py` → `bcc_trials.csv`)

| trial | V–Zr eutectoid (measured ≈1050 K) | bcc + bcc + C15 down to (abstract: 803 K) | liquid + C15 down to (abstract: 1485 K) | NbTiVZr solvus | Zr-rich phase above the plane, 1273 / 1073 K |
|---|---|---|---|---|---|
| RHEA9 | 1047 K | 1020 K | 1481 K | 735 K | 2.9 / 2.0 kJ/mol |
| V–Zr slope × 0.75 | 1063 | 880 | 1480 | 855 | 2.7 / 1.8 |
| V–Zr slope × 0.5 | 1078 | 760 | 1478 | 950 | 2.6 / 1.7 |
| V–Zr slope × 0 | 1104 | 820 | 1474 | 1094 | 2.4 / 1.5 |
| L(Ti,V,Zr) +5 kJ/mol | 1047 | 920 | 1476 | 778 | 2.7 / 1.9 |
| L(Ti,V,Zr) +10 | 1047 | 760 | 1470 | 823 | 2.6 / 1.8 |
| L(Ti,V,Zr) +20 | 1047 | 820 | 1457 | 932 | 2.4 / 1.6 |
| L(Ti,V,Zr) +30 | 1047 | 860 | 1440 | 1055 | 2.1 / 1.4 |
| L(Ti,V,Zr) +40 | 1047 | 900 | 1429 | 1192 | 1.9 / 1.3 |

- **High temperature is right.** RHEA9 gives the same ternary eutectic, 4 K from the reported temperature.
- **Low temperature is not.** In RHEA9 the V-rich and Zr-rich bcc merge on cooling (below about 1020 K), because the
  V–Zr bcc interaction falls with temperature. The paper keeps them separate down to 803 K.
- **The V–Zr binary is not to blame.** A weaker slope would separate the bcc, but it moves the V–Zr eutectoid away from
  the measured value, which RHEA9 meets.
- **A ternary of about +10 to +20 kJ/mol fits the 803 K reaction**, at the cost of 11–24 K in the eutectic (a liquid
  ternary could restore it).
- **It does not repair NbTiVZr.** The Zr-rich phase stays 2.4–2.6 kJ/mol short at 1273 K, and the solvus stays below the
  1073 K anneal. The rest is either Nb–V–Zr, or oxygen or nitrogen in the alloy.

Limits: the 803 K value is read on a composition grid in 20 K steps. The one bcc + bcc result for NbVZr at slope × 0.75
in the CSV is isolated (none at 0.5 or 0) and is not interpreted. The RHEA9 V–Zr eutectic, unchanged from its SGTE
assessment, is 1526 K against 1503 K quoted in the literature.

## Next

With the full text of Sun et al. (2024) and Cui et al. (2016):
1. Add V to C14_LAVES, and test the published Nb–V–Zr Laves parameters against NbVZr and NbTiV2Zr.
2. Compare RHEA9 with the measured 1073 and 1273 K Ti–V–Zr sections, then decide on L(BCC_A2,TI,V,ZR).
3. Rerun the as-cast and annealed benchmarks before accepting anything.
