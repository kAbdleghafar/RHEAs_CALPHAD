# V–Zr, Nb–V–Zr and Ti–V–Zr in RHEA9

Question (TASKS.md item 3): why does RHEA9 miss the Laves phase in NbVZr and the bcc separation in NbTiVZr, and do
published ternary data justify new parameters?

**Answer: yes. RHEA9 was changed in three places** (`models.py`, entry "adopted"):

| change | parameters | from |
|---|---|---|
| V–Zr binary replaced | `VZr-16Cui.tdb` instead of VZr-05Ser | Cui et al. 2016, Table 5 |
| Nb–V–Zr Laves phases: C15 dissolves Nb, and V is now a constituent of C14 | `../ternary/laves_parameters.csv` | Sun et al. 2024, Table 4 |
| Ti–V–Zr: bcc L0 = +26 kJ/mol, liquid L0 = +13 kJ/mol, Ti:Zr endmember of C15 = +28.5 kJ/mol | `../ternary/` | fitted here to the tie-lines of Cui et al. 2016 |

`RHEA9_before.tdb` is the database before the change. All scripts here start from it.

## Data (full texts, supplied by the user; the PDFs are not in the repository)

| system | source | what is used |
|---|---|---|
| Nb–V–Zr | Sun et al., J. Nucl. Mater. 598 (2024) 155160 | 11 alloys at 1473 K, primary phases of 21 as-cast alloys, CALPHAD parameters |
| Ti–V–Zr | Cui et al., Calphad 55 (2016) 189 | 10 alloys each at 1073 and 1273 K, primary phases of 26 as-cast alloys, invariants from DTA, CALPHAD parameters |
| Nb–Ti–V–Zr | King et al., Acta Mater. 166 (2019) 435 | NbTiVZr₀.₅, NbTiVZr, NbTiVZr₂ after 100 h at 1473 K and 973 K; used only as a test |
| Nb–V–Zr | Li et al., Acta Mater. 213 (2021) 116919 (accepted manuscript, NSF PAR 10228632) | NbVZr after 72 h at 1373 K; used only as a test |

**Errors found in the printed tables** (`tielines.csv` has a note on each):
- Sun Table 3: overall V of b3 is 56.0, not 44.0; overall Zr of b10 is 49.3, not 42.3. The lever rule confirms both.
- Sun Table 4: the liquid V–Zr L0 is printed as −160000; the source (Cui) has −15999.99.
- Cui Tables 2 and 3: alloys 6, 17 and 19 have identical compositions at 1073 and 1273 K, probably copied. The 1073 K rows are
  not used. Three more rows fail the lever rule and are not used (13 at 1073 K; 5 and 6 at 1273 K).

## Correction: the V–Zr binary was partly to blame

An earlier version of this file said it was not, using a eutectoid of about 1050 K. Cui et al. show that both their own DTA
and Williams (1955) are near 1070 K (`vzr_binary.py`):

| | measured | old (Servant 2005) | now (Cui 2016) |
|---|---|---|---|
| eutectoid | ≈1070 K | 1046 K | 1070 K |

The old bcc interaction also falls too fast on cooling, so the V-rich and Zr-rich bcc merged below about 1020 K in Ti–V–Zr.

## Tie-lines (`score_tielines.py`)

Phase sets reproduced, and rms composition error:

| | Nb–V–Zr 1473 K | Ti–V–Zr 1073 K | Ti–V–Zr 1273 K |
|---|---|---|---|
| RHEA9 before | 0/11, 7.6 at.% | 2/6, 11.9 | 4/8, 11.6 |
| with V–Zr of Cui only | 0/11, 7.9 | 5/6, 7.5 | 3/8, 9.7 |
| **adopted** | **9/11, 2.3** | **5/6, 4.6** | **6/8, 6.4** |

The misses lie next to a measured three-phase field, where one phase is lost or gained.

## Why these parameters

- **Nb–V–Zr: only Sun's Laves parameters.** Their liquid, bcc and hcp ternaries are left out. They do not improve the
  tie-lines (8/11 with them, 9/11 without). Their bcc term also changes sign on cooling (−42.5 + 0.039·T kJ/mol for the first
  one), which works against the bcc separation measured in NbTiVZr at 1073 K. The cost is in the as-cast primary phases: 3/5 of the C14-primary alloys are right. Adding Sun's liquid terms alone
  would give 5/5, but the largest reaches about +155 kJ/mol at 1500 K, too large to extrapolate to five-component alloys.
- **Ti–V–Zr: not Cui's own ternary.** It is −254 kJ/mol and compensates a Ti–Zr binary very different from the one in
  RHEA9, so it cannot be transferred. It was refitted on the RHEA9 Ti–V and Ti–Zr binaries (`fit_tivzr.py` → `fit_tivzr.csv`):
  - One constant bcc term gives +26.0 to +26.3 kJ/mol from every start. A temperature slope adds nothing.
  - Three composition-dependent terms fit better (13/14 phase sets with the C15 terms, against 12/14), but reach +100 to +140 kJ/mol. They are
    not used: too large to trust in five-component alloys.
  - The C15 endmember stands for the measured 3.5–9.7 at.% Ti in V₂Zr. The model still gives only 2–4%.
- **The liquid term** (`liquidus.py` → `liquidus.csv`) restores the ternary eutectic after the bcc term: 1453 K without it,
  1484 K with it, 1485 K measured. All 26 Ti–V–Zr primary phases are right with it.

## Tests on data that were not fitted (`validate.py` → `validate.csv`; benchmark in `../../validation/annealed/`)

| | measured | before | now |
|---|---|---|---|
| NbVZr, 1373 K | bcc + 72% C14/C15 | bcc | 100% C14 |
| NbTiVZr, 1073 K | Nb–V-rich bcc + Zr-rich phase | bcc | bcc + bcc |
| NbTiVZr₂, 973 K | 2 bcc + hcp + C15 | bcc | 2 bcc + C15 |
| NbTiVZr, 973 K | bcc + hcp + C15 | bcc | bcc + bcc |
| NbTiVZr₀.₅, 973 K | bcc + hcp | bcc | bcc + bcc |
| NbTiVZr₀.₅, NbTiVZr, NbTiVZr₂, 1473 K | bcc | bcc | bcc |
| NbTiVZr, 1273 K | bcc + Zr-rich phase | bcc | bcc (missed; solvus 1163 K) |
| NbTiV2Zr, 1473 K | 2 bcc + second phase | bcc | bcc (missed; solvus 1298 K, was 814) |
| HfNbTiVZr, 1173 K | bcc + Laves | bcc | bcc (missed; solvus 1172 K, was 1011) |
| Ti–V–Zr three-phase reaction (Cui, DTA) | 803 K | above 1000 K | 840 K |
| Ti–V–Zr, 1023 K, 14 alloys (Nowikow and Baer 1958): one or two phases | – | 10/14 | 12/14 |

The Nb–Ti–V–Zr rows are from the benchmark, which repeats each equilibrium from several starting points. `validate.py` solves each
point once and is only a quick check; it misses the bcc gap in NbTiVZr₀.₅ at 973 K (solvus 992 K).

## Cost: as-cast ranking

The as-cast rule (single-bcc window of at least 100 K) finds the same alloys as before on all checked labels. The ranking score T_solvus/T_solidus is worse:
AUC 0.75 → 0.71 on the 62 as-cast alloys, and 0.74 → 0.67 on the 82 checked alloys of `../../ml/`. The solvus of single-bcc alloys with
V and Zr rises, because the bcc separation is now in the database. Anneals show that separation, but casting is too fast for it.
The change is kept because the annealed alloys and the tie-lines test equilibrium directly and the as-cast alloys do not.

## Limits

- **hcp in Nb–Ti–V–Zr:** the Zr-rich phase is reported as hcp and is a second bcc in RHEA9. This is not an error of RHEA9 (`../hcp_nbtivzr/`).
- **NbVZr** comes out as all Laves; about 28% bcc is measured.
- **Laves driving force:** C15 is still 1.9 kJ/mol short in NbTiV2Zr (was 5.0) and 1.4 in HfNbTiVZr (was 2.8).
- **V in C14 with other elements:** every C14 V cross endmember except those with Nb and Zr is the +60 kJ/mol estimate.
- The invariant temperatures are read on composition grids, in 20 K steps for the 803 K reaction.

## Files

`compare_vzr.py` and `bcc_trials.py` (with their outputs) are the earlier study, made before the full texts were available. Its trial values
of L(Ti,V,Zr) = 10–20 kJ/mol came from the 803 K reaction alone and are superseded by the fit above.
