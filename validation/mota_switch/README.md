# Effect of the Mo–Ta switch and of the Ti–Nb–Ta ternary

> **Superseded.** RHEA9 now uses a Mo–Ta refit (`../../build/mota_refit/`), not Turchi 2005.
> The comparison below explains why Turchi was first adopted. The refit's survey shows that
> its −18 kJ/mol is too strong at high temperature: at 1200 K the thermochemistry gives about
> −10 kJ/mol. "Released" in the tables below refers to the intermediate version. Results
> for the refit: `../mota_refit/`.

In December 2026 the Mo–Ta binary of RHEA9 was switched from the LB set (Kaufman 1991) to
Turchi et al. (2005), and the Marker et al. (2018) Ti–Nb–Ta ternary was tested
(`build/ternary/`). Both mainly change BCC miscibility gaps, so the effect was checked on the six
equiatomic Hf–Mo–Nb–Ta–Ti–Zr alloys and on the 62 as-cast alloys.

## Why Mo–Ta was switched

At Mo0.5Ta0.5 the bcc enthalpy of mixing is −4.7 kJ/mol with Kaufman 1991 and −15.6 kJ/mol
from DFT (Marker et al. 2018). Every later assessment is close to DFT: Xiong 2004 −18.8,
Turchi 2005 −19.0, and others −16.8 to −21.0 kJ/mol. Kaufman 1991 is +10.9 kJ/mol off at
x = 0.5, the largest binary error found against DFT. Turchi 2005 is in the SGTE collection and
belongs to the same family as the Ta–W set already used. Both descriptions reproduce the
experimental Mo–Ta phase diagram (complete bcc solubility), so the diagram alone cannot
decide between them.

## Equiatomic alloys (`equiatomic_variants.csv`)

All six alloys are single BCC as cast.

BCC window (K) below the solidus:

| alloy | Kaufman Mo–Ta | Kaufman + Ti–Nb–Ta | **Turchi (released)** | Turchi + Ti–Nb–Ta |
|---|---|---|---|---|
| HfMoNbTaTiZr | 700 | 654 | **269** | 309 |
| HfNbTaTiZr | 832 | 612 | **832** | 612 |
| HfMoTaTiZr | 738 | 738 | **0** | 0 |
| HfMoNbTiZr | 672 | 672 | **672** | 672 |
| HfMoNbTaZr | 572 | 572 | **122** | 122 |
| HfMoNbTaTi | 1178 | 1166 | **738** | 814 |

- **Mo–Ta switch.** In every alloy with both Mo and Ta, the BCC solvus rises by 300–700 K.
  The second phase is a Mo–Ta-rich BCC that separates from a Hf–Zr–Ti-rich BCC. For
  HfMoTaTiZr at 1900 K the two compositions are Mo0.36Ta0.37Hf0.10Ti0.12Zr0.06 and
  Hf0.25Zr0.27Ti0.24Mo0.13Ta0.12. In HfMoTaTiZr the gap reaches the solidus. The cause is the
  stronger Mo–Ta attraction acting against the repulsive Mo/Ta–Hf/Zr binaries. The ML_RHEAs
  SQS energies put Mo–Ta at −10.9 kJ/mol at x = 0.5, between Kaufman (−5) and Turchi (−19)
  (`build/dft_sqs/`), so this rise is probably an upper bound. The same data make the
  Mo/Ta–Hf/Zr pairs more repulsive than RHEA9, which works the other way.
- **Ti–Nb–Ta ternary.** It raises the HfNbTaTiZr solvus from 1288 K to 1530 K, through a
  Nb–Ta–Ti-rich / Hf–Zr-rich split. HfNbTaTiZr is single BCC after 24–48 h at 1200 °C
  (1473 K), and it splits into BCC + Nb–Ta-rich BCC only at about 900 °C and below. This
  contradicts the ternary, so it was **not adopted** (status `candidate`). The 1288 K without
  it agrees with those experiments.

## As-cast alloys (62, MPEA dataset)

| | Kaufman Mo–Ta (v1) | Turchi Mo–Ta (released) |
|---|---|---|
| observed single BCC predicted single (of 50) | 49 | 47 |
| observed multiphase predicted not single (of 12) | 3 | 3 |
| ROC AUC of solvus/solidus, all 62 | 0.70 | 0.66 |
| ROC AUC, six original elements (29) | 0.53 | 0.45 |

Two alloys change class, both observed single BCC and now predicted not single:
HfMoTaTiZr (window 0) and CrMoTaTi (window 47 K). In MoNbTaTiZr, observed BCC+BCC, the window
shrinks from 609 to 119 K: the second BCC is now predicted, but still 119 K below the solidus.
In all, 18 alloys change their window by more than 20 K; all of them contain Mo and Ta.

## Decision

Turchi Mo–Ta is kept: it is the binary description supported by DFT and by every later
assessment. The as-cast comparison is slightly worse with it. But that comparison tests a
non-equilibrium state, and its signal is weak: within the six elements the AUC is near 0.5
with either Mo–Ta. The Mo–Ta switch also uncovers compensating errors that the old Mo–Ta hid,
and these are now the next targets:

- Mo–Ta itself: the two DFT sets disagree (Marker: close to Turchi; ML_RHEAs SQS: between
  Kaufman and Turchi, `build/dft_sqs/`);
- the Mo/Ta–Hf/Zr binaries, which the ML_RHEAs SQS data make 3–5 kJ/mol more repulsive than
  RHEA9 at x = 0.5;
- annealing data for Mo–Ta-containing RHEAs (e.g. HfMoTaTiZr) to test the predicted gap.

The previous results remain in `mpea_ascast_9el_calphad_KaufmanMoTa.csv`. To rebuild with the
old Mo–Ta, set `"Mo-Ta": ("sgte", "MoTa-91Kau-LB")` in `build/build_rhea9.py`.

The EST_CROSS sensitivity study (`../sensitivity_est_cross/`) was first run with Kaufman Mo–Ta (it has since been repeated with the final database). It
tests the estimated Laves endmembers, which the Mo–Ta switch does not touch.
