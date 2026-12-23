# What would stable V- and W-Laves phases gain?

RHEA9 makes the C15 Laves phases with V and W a little too unstable (`../README.md`). This test asks how much that costs on the
benchmarks. **RHEA9 is not changed.** (For Cr,V:Nb it has a fitted value of −60000 since `../../crnbv_ternary/`; the variants replace it.) The trial terms are not measured and must not be used as parameters.

## Method

- Two variants add three-element C15 interactions, so every binary stays as it is. Their sizes were chosen by hand to close the known shortfalls. The scores are therefore a best case.

| term (J/mol of formula units) | medium | strong |
|---|---|---|
| L(Cr,V:Nb), L(Cr,V:Ta) | −70000 | −100000 |
| L(Cr,W:Nb), L(Cr,W:Ta) | −30000 | −60000 |
| L(V:Nb,Zr), L(V:Ti,Zr), L(V:Hf,Nb), L(V:Hf,Ti) | −25000 | −40000 |

- One RHEA9 equilibrium per alloy and temperature gives the chemical potentials. C15 becomes stable in a variant if its driving force against them is positive.
- 89 alloys contain a combination touched by the terms (644 points, `driving_forces.csv`). Six alloys were also calculated in full and agree.
- The ML models were not retrained; the as-cast scores are those of the rules without training.

## Result (`sensitivity.md`)

| | RHEA9 | medium | strong |
|---|---|---|---|
| annealed: class right | 82/92 | 82/92 | 83/92 |
| annealed: phase type right | 18/41 | 21/41 | 25/41 |
| annealed: single bcc kept | 49/51 | 49/51 | 48/51 |
| as cast, 82 curated alloys: MCC of the window or T0 rule | 0.61 | 0.61 | 0.61 |

- **The gain is in the phase type, not in the class.** Medium corrects the three CrTaVW alloys. (TiVCrNbTa is right in RHEA9 since the Cr–Nb–V parameter.) Strong also corrects CrMoNbV (1373 and 1473 K), CrNbTiW and HfNbTiVZr.
- **Strong goes too far:** it forms Laves in Ti23.6V24.0Cr4.7Nb20.6Ta27.0 (single bcc measured), and in NbTiVZr at 1073 K and Nb2Ti2V2Zr at 973 K, where no such phase was reported.
- **NbTiV2Zr stays wrong** in both variants.
- **As cast nothing changes,** because the wrong as-cast alloys have non-equilibrium causes.

The C15 shortfalls here (CrTaVW alloys 2.9–3.5 kJ/mol, CrMoNbV 1.0–1.3 and 3.8–4.1 before the Cr–Nb–V parameter, NbTiV2Zr 1.6, HfNbTiVZr 1.1) are smaller than those of the older
scripts (3.2–4.0, 4–4.5, 1.9, 1.4). The older scripts search a fixed grid of C15 compositions; this one refines the best point.

## Run

```
python vw_sensitivity.py driving_forces.csv        # about 1.5 min on 4 cores
python score_sensitivity.py driving_forces.csv sensitivity.md
```
