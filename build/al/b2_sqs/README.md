# Can DFT give the B2 ordering temperature of Ti-Al-X alloys? (rules written on 2026-12-29, before the first calculation)

Why: B2 is missed most in alloys with Mo and Nb or Ta (`../test2/v11_ordering_result.txt`), and no published source has B2 parameters for Al-Mo-Nb or Al-Mo-Ta. The first DFT attempt (`../b2_order/`, energies of Al pairs in one metal, no relaxation)
failed against the measured Al-Nb-Ti, Al-Mo-Ti and Al-Ta-Ti alloys. This is a second method, tested on the same three systems first. **If it fails here, it is not used for Al-Mo-Nb and Al-Mo-Ta.**

**Method.** The ternary alloy itself is calculated, in 16-atom cells (2 x 2 x 2 bcc cells), PBE, in two states of the same composition and volume:
- *A2*: both simple cubic sublattices have the composition of the alloy. All 8 neighbours of the other sublattice are in the cell, so the first shell is exactly random; the second and third shell are chosen as close to random as the cell allows.
- *B2*: all Ti on one sublattice, Al and X on the other, also as random as possible.
Difference dE = E(A2) - E(B2), J/mol of atoms, mean over 3 cells of A2 and 2 of B2; pressure corrected with -P^2 V / 2B, B = 130 GPa. With an energy quadratic in the order parameter and ideal mixing on the sublattices, T = 2 dE / R for both compositions below.
Mean-field temperatures are too high because short-range order is missing, so **one** factor s, the same for all systems, is allowed: T = s * 2 dE / R.

**Measured** (`../b2_order/ordering_ternary.csv`, means of the exact values):

| | Nb | Ta | Mo |
|---|---|---|---|
| Ti-25Al-25X (test) | 1428 K (1414, 1442) | 1518 K | 1695 K (1691, 1693, 1700) |
| Ti-37.5Al-12.5X (check) | 1498 K | 1793 K (Ti-33Al-17Ta: 1478, contradiction) | 1560 and 1674 K |

**Decision**
1. The relaxed energies decide (positions free, cell cubic and fixed). A cell in which an atom moves more than 0.6 A from its bcc position (a quarter of the neighbour distance) after the common shift is removed counts as collapsed. If more than one of the five cells of a system collapses, the relaxed energy of that system does not exist and the method has failed.
2. Passed if, for Ti-25Al-25X: (a) the order Nb < Ta < Mo is right; (b) each system is predicted within 100 K with s taken from the other two; (c) s lies between 0.5 and 1.1.
3. If passed: the check at Ti-37.5Al-12.5Nb must be right within 100 K with the same s, before anything is calculated for Al-Mo-Nb and Al-Mo-Ta. Mo and Ta are reported there, but their measurements contradict each other.
4. Unrelaxed energies are calculated first and reported. If they miss (b) by more than 400 K in any system, relaxation is not started: it changes dE by less than that in alloys of atoms of similar size, and it costs ten times as much.
5. No alloy with more than two metals besides Al is looked at. No parameter of the database is changed in this step.

## Result (30 December 2026): failed, stopped at rule 4

`result.txt`, outputs in `out_k4/` and `out_k6/`. Unrelaxed, Ti-25Al-25X:

| | dE, kJ/mol | 2 dE/R | measured | predicted with s from the other two | difference |
|---|---|---|---|---|---|
| Nb | 9.15 | 2201 K | 1428 K | 1281 K | -147 K |
| Ta | 8.70 | 2093 K | 1518 K | 1177 K | -341 K |
| Mo | 13.49 | 3245 K | 1695 K | 2223 K | **+528 K** |

- Mo misses by more than 400 K, so relaxation is not started (rule 4). By rule 2 the method is not used for Al-Mo-Nb and Al-Mo-Ta, and the check at 37.5 % Al is not calculated.
- All three systems miss the 100 K limit, and the order of Nb and Ta is wrong. That order means little: the A2 cells of one alloy differ by 1.5 to 2.5 kJ/mol, more than Nb and Ta differ (0.45).
- Mo is ordered most strongly, as measured, but by far too much.
- Not the reason: k-points (6 x 6 x 6 changes dE of the same pair from 9.21 to 9.26 kJ/mol) and the pressure correction (without it Mo misses by 517 K). With one A2 and one B2 cell per system, 1 of 216 combinations is within 100 K in all three systems.
- Not tested: whether relaxation would change this. The assumption in rule 4 that it changes dE by less than 400 K was not checked.
