# Why RHEA9 split HfNbTaTiZr into two bcc phases at 1173 K

Protected from oxygen, HfNbTaTiZr is single bcc after 1000 h at 1173 K (Poulain et al., Acta Mater. 280 (2024) 120295). RHEA9 gave bcc + bcc
below 1288 K. This folder looks for the cause, using binary and ternary phase data only; HfNbTaTiZr itself stays a test.

**Result: the Hf–Nb binary was wrong, and is replaced.**

- RHEA9 used Fernández Guillermet 1996 (HfNb-96Fer-LB). It precipitates hcp in Nb-rich alloys where three studies find single bcc.
- Ghosh et al. 2002 (HfNb-02Gho, same SGTE collection, CC BY 4.0) fits the Hf–Nb measurements better, and is adopted.
- **The HfNbTaTiZr solvus falls from 1288 K to 1208 K.** The alloy still splits at 1173 K, but the remaining 35 K is within the uncertainty of the other measured systems.
- **Hf–Ta is settled:** the bcc gap of RHEA9 is real (Krug et al. 1975).

Scripts in sections 1–3 use `RHEA9_before.tdb`, the database before this change.

## 1. The error was real, but small in energy

- The spinodal was at 1257 K. At 1173 K the alloy would have separated without a nucleation barrier, so slow nucleation cannot explain the single bcc.
- The driving force at 1173 K was only 185 J/mol (31 J/mol now). The solvus is very sensitive: ±2 kJ/mol on every binary bcc L0 gives ±61 K (`combine.py` → `combine.txt`).
- The independent database of Ding et al. (CMC 85 (2025), doi 10.32604/cmc.2025.067266) has the same problem, with a solvus of 1303 K.

| pair (`sensitivity.py`) | bcc L0 at 1173 K (kJ/mol) | solvus change per −1 kJ/mol (K) | L0 change needed alone (kJ/mol) |
|---|---|---|---|
| Ta–Zr | 32.6 | −14.0 | −10 |
| Hf–Ta | 22.9 | −13.0 | −10 |
| Nb–Zr | 19.8 | −10.5 | −13 |
| Hf–Nb | 22.7 (now 13.3) | −9.8 | −15 |
| Ta–Ti | 12.0 | −7.1 | not reached |

## 2. Hf–Ta: the gap is real (`hf_binaries.py` → `hf_binaries.txt`)

- **Krug, Oden & Romans, Metall. Trans. A 6 (1975) 997:** high-temperature XRD in 10⁻⁹ torr (36–38 ppm O) shows two bcc phases directly. DTA gives a monotectoid at 1356 ± 5 K; the gap top is at about 1423 ± 40 K.
- **Carpenter, Liu & Mardon, Metall. Trans. 2 (1971) 125,** claimed a β-isomorphous diagram. Krug et al. estimate 14–18 at.% O in their hcp phase, which moves the hcp field up by some 300 K. Carpenter's one cleaner alloy
  (0.04 at.% O, hcp + bcc after 5 h at 1353 K) lies just below Krug's monotectoid, so it does not contradict it.

| Hf–Ta bcc L0 shift (kJ/mol) | phase sets right (26 points) | bcc gap top (K) |
|---|---|---|
| **0 (RHEA9)** | 21 | 1443 |
| −0.5 | 22 | 1416 |
| −1.0 | 22 | 1389 |
| −1.5 | 21 | 1361 |
| −3 (no stable gap) | 16 | 1280 |
| +0.5 | 17 | 1470 |

RHEA9 is within one point of the best, so Hf–Ta is kept as published.

## 3. Hf–Nb: the 1996 assessment fails on the Nb side (`hfnb_choice.py` → `hfnb_choice.txt`)

Judged on Hf–Nb data only: 19 phase sets of Carpenter et al. 1971, and the bcc/(bcc + hcp) boundary of Taylor & Doyle 1964 as redrawn there.

| | Carpenter phase sets | transus minus Taylor & Doyle at 29 / 40 / 50 / 60 / 70 / 80 at.% Hf (K) | solidus minimum (K) |
|---|---|---|---|
| 96Fer (before) | 14/19 | **+291** / −29 / −195 / −292 / −325 / −295 | 2340 |
| **02Gho (adopted)** | **16/19** | −89 / −189 / −185 / −192 / −215 / −205 | 2350 |

- **The direction of the errors decides.** Oxygen stabilises hcp, so contaminated samples show hcp at *too high* temperatures.
  - 02Gho misses only that way: it has less hcp than was seen, in alloys with up to 0.45 at.% O.
  - 96Fer has four misses the other way: it puts hcp in the 27 at.% (Hf + Zr) alloy at 1073–1373 K, where Carpenter et al. see single bcc. Oxygen cannot cause that.
- **Weak point of 02Gho:** a large negative excess entropy (about −4 J/mol/K at 50 at.%). `../hfzr_check/` calls entropies of that size implausible for other pairs. It does not drive the result:
  shifting all 96Fer interactions by −9 kJ/mol, with no entropy, also gives 1211 K for HfNbTaTiZr, but fits the Hf–Nb data worse (13/19).
- RHEA6-SGTE still uses 96Fer.

## 4. After the change

| | before | now |
|---|---|---|
| HfNbTaTiZr bcc solvus | 1288 K | 1208 K |
| HfNbTaZr | 1511 K | 1451 K |
| HfNbTaTi | 1166 K | 975 K |
| HfNbTiZr | 1048 K | 927 K |
| annealed benchmark (42) | 0.81, type 11/27 | the same |
| as-cast benchmark (62) | 0.85, AUC 0.71 | 0.85, AUC 0.72 |

What the other data leave open (`after.py` → `after.txt`; bcc-only model):

| | solvus (K) |
|---|---|
| RHEA9 now | 1209 |
| Hf–Ta −1 kJ/mol (Krug's gap within its error) | 1195 |
| Nb–Ti–Zr −20 kJ/mol (973 K section, if its axes are at.%) | 1183 |
| Ta–Ti–Zr −5 kJ/mol (Hoch & Butrymowicz 1964) | 1192 |
| all three | **1151** |

None of these three is adopted: each is only allowed by its data, not required. They show that the single bcc at 1173 K no longer conflicts with the binary and ternary measurements.

**Other checks on the measured ternaries**

- **Ta–Ti–Zr** (`tatizr.py`): RHEA9 gets 3/3 alloys at 1773 K, and the 1273 K boundary within −1.3 at.% Zr on average (3.6 rms), without a ternary parameter.
- **Nb–Ti–Zr** (`nbtizr.py`): against the 973 K section in US patent 6,238,491, Fig. 7b, the gap edge is 44 K too high if the axes are at.%, and 5 K too low if wt.%.
- **Later test, labels fixed first** (`../../validation/annealed/`): 1000 h anneals of four Ta–Ti–Zr and five Nb–Ti–Zr alloys (Whitfield et al. 2020, 2021). RHEA9 gets all 16 Ta–Ti–Zr entries and 19 of 20 Nb–Ti–Zr entries.
  The one miss (gap closes at 1185 K, single bcc measured at 1173 K) again says that the Nb–Ti–Zr gap is slightly too wide, as in the −20 kJ/mol option above.
- **Hf ternaries:** no phase data were found. The ML_RHEAs DFT cells give no reliable value (+19 ± 10 to +103 ± 35 kJ/mol, `dft_hf_ternaries.py`).

## Limits

- The Krug, Carpenter, Taylor & Doyle and Hoch & Butrymowicz points are read off figures (about ±0.5 at.%, ±10 K). Taylor & Doyle and Hoch & Butrymowicz come from later papers' figures.
- The case against 96Fer rests mainly on one Carpenter alloy (four temperatures), supported by the Nb-rich end of Taylor & Doyle's boundary and by the diagram of Siemens et al. 1964 as redrawn by Carpenter.
- `bcc.py` is a bcc-only model. Full pycalphad values differ by a few K, and by more where hcp forms first (HfNbTiZr, HfNbTaTi).
- NbTaTiZr after 2 h at 1473 K (Metals 12 (2022) 394) is still dendritic, so it is not used as equilibrium data.
- A useful experiment: an oxygen-protected anneal of HfNbTaZr at 1273 K. RHEA9 predicts bcc + bcc up to 1451 K.
