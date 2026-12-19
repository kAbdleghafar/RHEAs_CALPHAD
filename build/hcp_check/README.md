# Ti-corner hcp solvus (Ti–Mo–Ta, 873 K)

**Question** (TASKS.md item 2): RHEA9 puts the α-Ti (hcp) solvus of the Ti–Mo–Ta corner at
0.4–0.7 at.% solute. Nikitin & Mikheyev (1971) put it at 1.5–3 at.%. Is the Ti–Mo hcp binary the
cause, and is an hcp ternary justified?

**Answer: no change to RHEA9.**
- Both binaries agree with the binary α-Ti solubility data.
- Nikitin's points would need about 3.5 times the measured Mo solubility in α-Ti, and they disagree with each other.
- An hcp ternary cannot move a dilute corner by this much at any reasonable magnitude.

![hcp check](fig_hcp_check.png)

## 1. Binaries (`binary_solvus.py` → `binary_solvus.csv`; panels a, b)

**Binary data**, from Murray's evaluation (Phase Diagrams of Binary Titanium Alloys, ASM 1987):
- Mo in α-Ti: at most about 0.4 at.% (Hansen, Kamen & Kessler 1951). A 1960 report gives ≤ 0.8 at 600 °C. Its units are garbled in the scan, but 0.8 wt.% equals 0.4 at.%.
- Ta in α-Ti: 3 ± 0.2 at.% at 600 °C (873 K). Murray calls this an agreed value (Summers-Smith 1952; Maykuth et al. 1953; Budberg & Shakova 1967).

| solute | 873 K: RHEA9 | maximum, 773–1100 K: RHEA9 | other assessments, 873 K | data |
|---|---|---|---|---|
| Ta | 3.34 at.% | 3.45 at.% (923 K) | RHEA9 = Saunders 1998 (the only SGTE Ta–Ti) | 3 ± 0.2 at.% at 873 K |
| Mo | 0.26 at.% | 0.29 at.% (950–1000 K) | 0.19–0.56 at.% (six realistic SGTE assessments) | ≈ 0.4 at.% (maximum) |

- **Ti–Ta is right.** It sits 0.3 at.% above the agreed value, within about 1.5σ.
- **Ti–Mo is slightly low** (0.29 against about 0.4 at.%), but it is inside the spread of the assessments. The Mo–Ti refit targeted their median (`../timo_refit/`).
- Two assessments are left out of panel (a):
  - MoTi-93Jin has an α solvus of 8 at.%, which is unrealistic.
  - MoTi-20Jia gives 0 at.%: its α phase never coexists with β at these compositions.

## 2. Ternary corner (`ternary_check.py` → `out/variants.csv`, `out/ternary_solvus.csv`; `corner_lines.py` → `out/corner_lines_873K.csv`; panel c)

The solvus is located along the ray from Ti through each Nikitin hcp-solvus point (bisection on
total solute at the first appearance of bcc). Phases are bcc, hcp and liquid, with the adopted
bcc Ti–Mo–Ta ternary (+20 kJ/mol).

| variant | binary Mo in α at 873 K | β transus Ti–5Mo | hcp solvus at points 1 / 2 / 3 (data 2.99 / 1.49 / 1.50 at.%) | rms (mole fraction) |
|---|---|---|---|---|
| RHEA9 | 0.26 at.% | 1051 K | 0.70 / 0.78 / 0.41 | 0.0152 |
| hcp Mo–Ti L0 − 3 kJ/mol | 0.39 at.% (matches Hansen) | 1053 K | 0.97 / 1.08 / 0.61 | 0.0130 |
| − 6 kJ/mol | 0.60 at.% | 1056 K | 1.32 / 1.43 / 0.88 | 0.0103 |
| − 9 kJ/mol | 0.91 at.% | 1060 K | 1.72 / 1.82 / 1.26 | 0.0077 |
| − 12 kJ/mol | 1.38 at.% | 1066 K | 2.14 / 2.21 / 1.75 | 0.0066 |
| hcp ternary L0 = −100 kJ/mol | 0.26 at.% | 1051 K | 0.75 / 0.84 / 0.42 | 0.0149 |
| hcp ternary L0 = −300 kJ/mol | 0.26 at.% | 1051 K | 0.88 / 1.02 / 0.44 | 0.0139 |
| hcp ternary L0 = −1000 kJ/mol | 0.26 at.% | 1051 K | no solvus found below 8 at.% | – |

**The hcp binary is not the cause.**
- Matching the binary datum (−3 kJ/mol) removes only about 15% of the misfit.
- Reaching Nikitin's solvus takes −9 to −12 kJ/mol, which puts Mo solubility in α-Ti at 0.9–1.4 at.%. That is 2.3–3.5 times the binary value.

**Nikitin's points disagree with each other.**
- Points 1 and 2 lie on almost the same ray (Mo:Ta = 0.31 and 0.27), yet put the solvus at 3.0 and 1.5 at.%.
- No smooth model passes through both. At −12 kJ/mol the model overshoots point 2 (2.2 at.%) and undershoots point 1 (2.1 at.%).
- The two-phase sample nearest the Ti–Mo edge (Mo 1.35, Ta 0.13 at.%) independently caps the near-binary Mo solubility below about 1.35 at.%.
- The data were read off a figure in Marker et al. 2018 (`../tmt_fit/nikitin1971_873K.csv`). Their scatter, about ±0.7 at.%, is as large as the model–data gap.

**An hcp ternary is ruled out.**
- In the Ti corner, x_Mo·x_Ta ≈ 10⁻⁴, so the term changes the chemical potential of Mo or Ta by only x_Ta·L or x_Mo·L, about 0.01–0.02 L.
- Even −300 kJ/mol moves the solvus by 0.1–0.2 at.%.
- At −10⁶ J/mol hcp takes over the whole corner: no bcc appears up to 8 at.% solute. A value of that order makes no physical sense.
- It would also be a ternary compensating for a binary disagreement, which the repository rule forbids.

**The β transus barely moves** (+2 to +15 K at Ti–5Mo), so the hcp Mo–Ti parameter is weakly
constrained by the β side. Only α solubility data can set it.

## Decision

- RHEA9 is unchanged.
- No hcp ternary is added.
- Optional, low priority: shift L(HCP_A3,MO,TI;0) by about −3 kJ/mol, so that Mo in α-Ti matches Hansen's ≈ 0.4 at.%. That needs a refit of the α-solvus target in `../timo_refit/`. It is worth doing only if newer binary α-solubility data confirm the value. The effect on the as-cast predictions is negligible, because hcp matters only in Ti-rich alloys below about 1150 K.
- Nikitin's original paper would not change the decision. The binary data and the internal scatter of the points decide it.

## Files

- `binary_solvus.py RHEA9.tdb SGTE_DATASET_DIR binary_solvus.csv`: α solvus of Mo and Ta, 773–1123 K, for RHEA9, eight SGTE Mo–Ti assessments, the Mo–Ti refit and Saunders' Ta–Ti.
- `ternary_check.py out`: the variants in the table above.
- `corner_lines.py out/corner_lines_873K.csv`: solvus lines for panel (c).
- `plot_hcp.py`: `fig_hcp_check.png`.
