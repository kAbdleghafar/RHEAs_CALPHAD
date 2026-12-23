# Which phase solidifies first in Cr–Nb–Ta and Cr–Nb–V

Two papers from 2026 report the primary phase of 46 arc-melted alloys: 19 Cr–Nb–Ta alloys
(Silveira et al., doi 10.1007/s10853-026-13371-x) and 27 Cr–Nb–V alloys (Luiz et al., doi 10.1007/s11669-026-01228-4).
Eight of them are binary; two binary compositions (Cr74.8Nb25.2 and Cr52.4Nb47.6) occur in both papers. Neither paper gives measured liquidus temperatures. Nothing in RHEA9 was fitted to these alloys.

## Rules, written before any calculation on these alloys

1. *Primary phase.* The first solid on cooling in equilibrium must be of the observed kind, bcc or Laves.
   The Laves type (C14, C15, C36) is counted separately. The unidentified phase U of Cr–Nb–V counts as Laves,
   as the authors propose; the score is also given without its three alloys.
2. *Eutectic alloys* (no primary phase seen) are right if at most 10 mol% of the alloy is solid when the second solid phase appears.
3. *Cast alloys, class.* Single bcc or not, with the two rules of the paper: single-bcc window of at least 100 K,
   and the same with T0(bcc/hcp) at most 600 K.
4. The 38 ternary alloys are the test. The 8 binary alloys are listed apart, because the binary assessments rest on such data.

## Result (ternary alloys)

| observed first phase | Cr–Nb–Ta | Cr–Nb–V |
|---|---|---|
| bcc | 1/1 | 12/12 |
| Laves | 9/9 (all C14, as observed) | 3/9 (the 3 are C15, as observed) |
| eutectic | 5/5 | 1/2 |
| all | 15/15 | 16/23 (16/20 without the three U alloys) |

- Binary alloys: 7 of 8. Cr48Ta52 misses the 10 % limit narrowly (10.5 %). In the Cr–Nb binary RHEA9 has C14 as the first Laves phase (Costa Neto 1993), the papers find C15.
- The first run located temperatures to 5 K, too coarse for alloys whose two solids appear within 2 K. It was repeated with 0.5 K. The rules did not change.
  No ternary score changed. Among the binary alloys, the two Cr52.4Nb47.6 entries went from wrong to right and Cr48Ta52 from right (9.8 %) to wrong (10.5 %).
- Cast alloys, single bcc or not: 31 of 38 (15/15 and 16/23). All six single-bcc alloys are kept; the seven misses are Cr–Nb–V alloys with 21–35 at.% V
  whose Laves phase is not found. The T0 condition changes nothing (T0 is at most 300 K).
- The other calculations in Fig. 3 of Luiz et al., read from the figure: SSOL7 (Thermo-Calc) has none of the nine Laves alloys clearly inside its Laves field
  (#9 lies on the boundary); the authors' extrapolation from newer binary assessments has four (#8, #9, #10, #19).

**Reading.** Extrapolation from the binaries works for Cr–Nb–Ta and fails for V-rich Cr–Nb–V, where the Laves phases need extra stability.
These alloys could support a ternary parameter for Cr–Nb–V, together with the published isothermal sections. They would then no longer be an independent test.

| file | content |
|---|---|
| `make_labels.py`, `labels.csv` | Observed first phase and cast phases (committed before the calculation). |
| `calculate.py`, `calculated.csv` | First and second solid phase with RHEA9 (under a minute). |
| `screen.csv` | Output of `calphad_screen.py` for the same alloys. |
| `compare.py`, `comparison.txt` | Scores. |
| `field.py`, `field.csv` | First solid phase on a 2.5 at.% grid, for Fig. 6 of the paper. |
