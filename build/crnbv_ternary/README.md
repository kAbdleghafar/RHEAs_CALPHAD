# A ternary Laves parameter for Cr–Nb–V (trial; RHEA9 is not changed)

**Question.** RHEA9 stops the C15 Laves phase of Cr–Nb–V at far too little V (`../../validation/primary_phase/`). Can one ternary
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

- rms over the C15 and bcc compositions of the tie-lines: 7.8 at.% now, with C15 missing in two of five; **3.2 at.% with −60 kJ/mol**, C15 found in all.
- The minimum is flat: −50 to −70 kJ/mol gives 3.2–3.8 at.%.
- An asymmetry (L1) or a bcc ternary of ±20 kJ/mol improves the rms by less than 0.1 at.%, so neither is used.
- C14 gets the same value by assumption; no data fix it. Without it the first-phase score is the same.
- No binary changes: the parameter is zero unless Cr, Nb and V are all present.
- The largest remaining error is in the Nb-rich bcc, which takes up 10 at.% too little Cr at 1623 K.

## Tests on data not used in the fit

| test | RHEA9 | trial |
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

`model.py` (trial parameters), `RHEA9_trial.tdb` (RHEA9 plus the two parameters), `primary_phase_L60.csv` and `cast_L60.csv` (the 23 cast alloys).

## Decision

Open. If adopted: two rows in `../ternary/ternary_parameters.csv`, rebuild, rerun all checks, and update the paper.
