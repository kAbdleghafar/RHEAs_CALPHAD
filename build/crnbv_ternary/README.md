# A ternary Laves parameter for Cr–Nb–V (adopted in RHEA9, 23 December 2026)

**Question.** Without a ternary parameter RHEA9 stops the C15 Laves phase of Cr–Nb–V at far too little V (`../../validation/primary_phase/`). Can one ternary
parameter, fitted to published isothermal sections only, repair this and hold on alloys that were not used?

**Answer: yes.** L(C15,Cr,V:Nb;0) = −60 kJ/mol of formula units, the same value for C14.

## Data (`sections.py`)

All sections were digitised from Fig. 2 of Luiz et al., J. Phase Equilib. Diffus. 47 (2026) 1, which redraws them. The original papers were not seen.

| section | source | use |
|---|---|---|
| 1623 K | Takasugi, Yoshida, Hanada, J. Mater. Res. 10 (1995) 2463 | five measured tie-lines: **the fit** |
| 1273 K | Fedotov 1974 | 64 alloys, single bcc or with C15: test |
| 1173 K | Fedotov 1974 | 63 alloys: test, but doubtful (below) |
| 1723 K | Svechnikov 1959 | drawn boundaries only: C15 up to 10 wt% V (about 16 at.%); not used |

## Fit (`fit.py` → `fit.csv`, `fit.txt`)

- rms over the C15 and bcc compositions of the tie-lines: 7.8 at.% without a parameter, with C15 missing in two of five; **3.2 at.% with −60 kJ/mol**, C15 found in all.
- The minimum is flat: −50 to −70 kJ/mol gives 3.2–3.8 at.%.
- An asymmetry (L1) or a bcc ternary of ±20 kJ/mol improves the rms by less than 0.1 at.%, so neither is used.
- C14 gets the same value by assumption; no data fix it. Without it the first-phase score is the same.
- No binary changes: the parameter is zero unless Cr, Nb and V are all present.
- The largest remaining error is in the Nb-rich bcc, which takes up 10 at.% too little Cr at 1623 K.

## Tests on data not used in the fit

| test | without | with −60 kJ/mol |
|---|---|---|
| Fedotov 1273 K, alloys with C15 | 34/58 | **56/58** |
| Fedotov 1273 K, single bcc | 6/6 | 5/6 |
| Skripov et al., 1123 K, four Nb(V,Cr)₂ alloys, all C15 + bcc (cited by Luiz) | 1/4 | **4/4** |
| 23 cast alloys (Luiz): single bcc or not | 16/23 | **21/23** |
| 23 cast alloys: first phase to solidify | 16/23 | 16/23 |
| 14 heat-treated entries with Cr, Nb and V: class right (11 scored) | 6/11 | 7/11 |
| 15 multicomponent as-cast alloys of the ML tiers B and C with Cr, Nb and V | 15 classes | no class changes |
| Fedotov 1173 K, single bcc | 22/29 | 4/29 |

- **First phase to solidify: no net gain.** Two more Laves alloys are right (5 of 9 instead of 3), but one bcc alloy and one of the two eutectic alloys become
  wrong. The V-rich alloys whose first phase is the unidentified phase U stay wrong. With −50 the score is 16, with −70 it is 15.
- **Fedotov's 1173 K section gets worse.** It conflicts with the other data: it shows single bcc at about 36 % Nb, 49 % V, where Skripov et al. find C15 + bcc after 110 h at 1123 K
  (33 % Nb, 51 % V), and it has less C15 than Fedotov's own section 100 K higher. Its samples may not have reached equilibrium. We could not check the original.
- **Heat-treated alloys** (`apply.py` → `applied_L60.csv`): the change is Ti20.2V19.0Cr20.2Nb19.9Ta20.8 at 1473 K, where Laves is observed and now found (9.9 %). The single-bcc
  alloy Ti23.6V24.0Cr4.7Nb20.6Ta27.0 stays single bcc. CrMoNbV at 1373 and 1473 K (Laves observed) is still missed.

## Files

`model.py` (RHEA9 with other values in place of the adopted ones), `primary_phase_L60.csv` and `cast_L60.csv` (the 23 cast alloys). `apply.py` compared the tests before and after; its "old" columns come from the
database without the parameter.

## Decision

Adopted. The two rows are in `../ternary/laves_parameters.csv`. After the rebuild all tests that contain Cr, Nb and V together were repeated; nothing else can change:

- All 36 binaries are still reproduced exactly.
- Heat-treated alloys: class 81 → 82 of 92, type of the second phase 17 → 18 of 41 (`../../validation/annealed/`).
- Cast Cr–Nb–V alloys, single bcc or not: 16 → 21 of 23; first phase to solidify 16 → 16 of 23 (`../../validation/primary_phase/`).
- The 62 as-cast alloys of the main test and the melting data contain no alloy with all three elements.

The alloys of Luiz et al. prompted this fit, although none of them was used in it. They are therefore no longer an independent test; their first result, without the parameter, is kept in
`../../validation/primary_phase/comparison_before_crnbv.txt`.
