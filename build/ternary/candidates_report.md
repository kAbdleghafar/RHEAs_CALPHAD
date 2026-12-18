# Ternary candidates: evidence

Base: RHEA9 without ternary parameters. DFT: Marker et al. (2018), bcc SQS, kJ/mol-atom relative to SER; CALPHAD at 300 K.


## NB-TA-TI (Marker2018) - rejected

Parameters: L(BCC_A2,NB,TA,TI;0) = -136603.3; L(BCC_A2,NB,TA,TI;1) = -136602.7

Note: Marker et al., Calphad 61 (2018) 72, Table 4 (Muggianu v_NB L0 + v_TA L1); fitted to Na & Warnes 823 K bcc boundaries; REJECTED on the RHEA9 binaries (build/tnt_fit/): it opens a bcc miscibility gap inside Ti-Nb-Ta at 1073-1273 K (Ti-rich vs Nb-Ta-rich bcc), which in HfNbTaTiZr becomes the Nb-Ta-rich / Hf-Zr-rich split and raises the solvus 1288 -> 1530 K, while the alloy is single bcc at 1473 K. A constant L0 of similar size opens no gap: the composition dependence is what fails

| composition        |   DFT |   base |   with parameter |
|:-------------------|------:|-------:|-----------------:|
| Ti0.33Nb0.33Ta0.33 |  1.82 |   5.13 |             1.76 |
| Ti0.50Nb0.25Ta0.25 |  3.8  |   6.57 |             4.44 |
| Ti0.74Nb0.13Ta0.13 |  5.59 |   7.42 |             6.97 |

mean |error|: base 2.64, with parameter 0.69 kJ/mol


823 K (Na et al.: bcc/hcp phase boundaries): 12/171 grid points change their phase set.
- base: [('BCC_A2', 105), ('BCC_A2+HCP_A3', 66)]
- with parameter: [('BCC_A2', 93), ('BCC_A2+HCP_A3', 78)]

## NB-TA-TI (RHEA9-tnt_fit) - rejected

Parameters: L(BCC_A2,NB,TA,TI;0) = 7500.0

Note: build/tnt_fit/: value the three Na & Warnes 823 K boundary points prefer on the RHEA9 binaries (+5 to +10 kJ/mol); NOT adopted: the gain (rms 0.10 -> 0.075 in 1 - x_Ti) is within the scatter of the points and of the low-temperature Ti-Nb/Ti-Ta beta boundaries (a 20-30 K shift does the same), and DFT does not support a ternary (ML_RHEAs +11 +- 11 kJ/mol, Marker -52 +- 36: opposite signs)

| composition        |   DFT |   base |   with parameter |
|:-------------------|------:|-------:|-----------------:|
| Ti0.33Nb0.33Ta0.33 |  1.82 |   5.13 |             5.41 |
| Ti0.50Nb0.25Ta0.25 |  3.8  |   6.57 |             6.81 |
| Ti0.74Nb0.13Ta0.13 |  5.59 |   7.42 |             7.51 |

mean |error|: base 2.64, with parameter 2.84 kJ/mol


823 K (Na et al.: bcc/hcp phase boundaries): 15/171 grid points change their phase set.
- base: [('BCC_A2', 105), ('BCC_A2+HCP_A3', 66)]
- with parameter: [('BCC_A2', 90), ('BCC_A2+HCP_A3', 81)]

## MO-TA-TI (RHEA9-tmt_fit) - adopted

Parameters: L(BCC_A2,MO,TA,TI;0) = 20000.0

Note: build/tmt_fit/: fitted on the RHEA9 binaries (Mo-Ti and Mo-Ta refits). DFT ternary excess, independent of the CALPHAD binaries: ML_RHEAs PBEsol SQS +21 +- 9 kJ/mol (12 ternary cells), Marker PBE +61, joint +37 +- 7; phase equilibria: Nikitin 873 K bcc+hcp samples 7/7 and no bcc miscibility gap at 873 K need L0 <= ~25 kJ/mol (+28 opens a gap, +40 moves a sample out of bcc+hcp). Adopted +20 (enthalpy only): within 1 sigma of the ML_RHEAs value, inside the phase-equilibrium window. First stable bcc gap with it: 673 K (binaries alone: none down to 648 K). Nikitin's hcp solvus (1.5-3 at.%) is not reproduced with or without it (model 0.4-0.7 at.%): an hcp issue, not fitted

| composition        |   DFT |   base |   with parameter |
|:-------------------|------:|-------:|-----------------:|
| Ti0.33Mo0.33Ta0.33 | -5.34 |  -5.03 |            -4.29 |
| Ti0.50Mo0.25Ta0.25 | -1.82 |  -1.58 |            -0.95 |
| Ti0.74Mo0.13Ta0.13 |  2.77 |   3.02 |             3.28 |

mean |error|: base 0.27, with parameter 0.81 kJ/mol


873 K (Nikitin: bcc+hcp at the Ti corner, no bcc miscibility gap): 7/171 grid points change their phase set.
- base: [('BCC_A2', 143), ('BCC_A2+HCP_A3', 28)]
- with parameter: [('BCC_A2', 142), ('BCC_A2+HCP_A3', 29)]

## MO-TA-TI (Marker2018) - rejected

Parameters: L(BCC_A2,MO,TA,TI;0) = -154731.2

Note: Marker et al. 2018, Table 4; fitted to Ti-Mo-Ta phase boundaries at 873 K (Nikitin) on Xiong 2004 Mo-Ta and Saunders Mo-Ti; REJECTED after the refit on the RHEA9 binaries (build/tmt_fit/): on RHEA9 it opens a bcc miscibility gap at 1073-1273 K, moves the hcp solvus away from Nikitin's data, and has the opposite sign to the DFT ternary excess (+21 to +61 kJ/mol); replaced by the RHEA9-tmt_fit row

| composition        |   DFT |   base |   with parameter |
|:-------------------|------:|-------:|-----------------:|
| Ti0.33Mo0.33Ta0.33 | -5.34 |  -5.03 |           -10.76 |
| Ti0.50Mo0.25Ta0.25 | -1.82 |  -1.58 |            -6.42 |
| Ti0.74Mo0.13Ta0.13 |  2.77 |   3.02 |             1.09 |

mean |error|: base 0.27, with parameter 3.90 kJ/mol


873 K (Nikitin: bcc+hcp at the Ti corner, no bcc miscibility gap): 11/171 grid points change their phase set.
- base: [('BCC_A2', 143), ('BCC_A2+HCP_A3', 28)]
- with parameter: [('BCC_A2', 140), ('BCC_A2+HCP_A3', 31)]

## NB-TI-ZR (DFT-excess) - rejected

Parameters: L(BCC_A2,NB,TI,ZR;0) = 137600.0

Note: implied by Marker DFT ternary excess; makes the whole ternary two-phase bcc at 1273 K, contradicting experiment

| composition        |   DFT |   base |   with parameter |
|:-------------------|------:|-------:|-----------------:|
| Ti0.33Nb0.33Zr0.33 |  9.82 |   7.38 |            12.47 |
| Ti0.50Nb0.25Zr0.25 | 10.06 |   7.19 |            11.49 |
| Ti0.74Nb0.13Zr0.13 |  8.75 |   6.9  |             8.62 |

mean |error|: base 2.39, with parameter 1.40 kJ/mol


843 K (two-phase and tie-triangle data; binary extrapolation agrees): 141/171 grid points change their phase set.
- base: [('BCC_A2#2', 83), ('BCC_A2', 51), ('BCC_A2+HCP_A3', 30), ('BCC_A2#2+HCP_A3', 7)]
- with parameter: [('BCC_A2+HCP_A3', 171)]

1273 K (single bcc across the ternary (beta-Ti alloys)): 162/171 grid points change their phase set.
- base: [('BCC_A2', 171)]
- with parameter: [('BCC_A2#2', 149), ('BCC_A2#3', 13), ('BCC_A2', 9)]

## MO-TI-ZR (DFT-excess) - rejected

Parameters: L(BCC_A2,MO,TI,ZR;0) = 215600.0

Note: implied by Marker DFT ternary excess; opens bcc miscibility gaps at 1273 K not seen experimentally (Kar et al.)

| composition        |   DFT |   base |   with parameter |
|:-------------------|------:|-------:|-----------------:|
| Ti0.33Mo0.33Zr0.33 |  8.36 |   2.55 |            10.53 |
| Ti0.50Mo0.25Zr0.25 |  7.73 |   2.04 |             8.78 |
| Ti0.74Mo0.13Zr0.13 |  6.82 |   3.31 |             6.01 |

mean |error|: base 5.00, with parameter 1.34 kJ/mol


1273 K (Kar et al.: bcc + C15 phase boundaries; binary extrapolation agrees): 134/171 grid points change their phase set.
- base: [('BCC_A2', 110), ('BCC_A2+C15_LAVES', 40), ('BCC_A2#2+C15_LAVES', 16), ('BCC_A2#2', 5)]
- with parameter: [('BCC_A2#2', 102), ('BCC_A2#2+C15_LAVES', 46), ('BCC_A2+C15_LAVES', 23)]
