# Ternary candidates: evidence

Base: RHEA9 without ternary parameters. DFT: Marker et al. (2018), bcc SQS, kJ/mol-atom relative to SER; CALPHAD at 300 K.


## NB-TA-TI (Marker2018) - candidate

Parameters: L(BCC_A2,NB,TA,TI;0) = -136603.3; L(BCC_A2,NB,TA,TI;1) = -136602.7

Note: Marker et al., Calphad 61 (2018) 72, Table 4; fitted to Ti-Nb-Ta phase boundaries at 823 K (Na et al.) on the same three binaries as RHEA9; brings the DFT bcc enthalpies into line (mean |error| 2.64 -> 0.69 kJ/mol) but NOT adopted: in HfNbTaTiZr it raises the bcc solvus from 1288 to 1530 K, while the alloy is single bcc after 24-48 h at 1473 K; the Nb-Ta-rich / Hf-Zr-rich bcc split is not explained by too-repulsive Hf/Zr-Nb/Ta binaries (the ML_RHEAs SQS energies make them more repulsive, build/dft_sqs/); cause open; keep as candidate

| composition        |   DFT |   base |   with parameter |
|:-------------------|------:|-------:|-----------------:|
| Ti0.33Nb0.33Ta0.33 |  1.82 |   5.13 |             1.76 |
| Ti0.50Nb0.25Ta0.25 |  3.8  |   6.57 |             4.44 |
| Ti0.74Nb0.13Ta0.13 |  5.59 |   7.42 |             6.97 |

mean |error|: base 2.64, with parameter 0.69 kJ/mol


823 K (Na et al.: bcc/hcp phase boundaries): 12/171 grid points change their phase set.
- base: [('BCC_A2', 105), ('BCC_A2+HCP_A3', 66)]
- with parameter: [('BCC_A2', 93), ('BCC_A2+HCP_A3', 78)]

## MO-TA-TI (Marker2018) - candidate

Parameters: L(BCC_A2,MO,TA,TI;0) = -154731.2

Note: Marker et al. 2018, Table 4; fitted to Ti-Mo-Ta phase boundaries at 873 K (Nikitin) with Xiong 2004 Mo-Ta; RHEA9 uses Turchi 2005 Mo-Ta (bcc H_mix at x=0.5: -19.0 vs -18.8 kJ/mol); NOT adopted: on RHEA9 it overshoots the DFT bcc enthalpy by up to 5 kJ/mol (Ti0.33Mo0.33Ta0.33: -10.4 vs -5.3) and DFT implies the opposite sign; needs a refit to the phase-boundary data

| composition        |   DFT |   base |   with parameter |
|:-------------------|------:|-------:|-----------------:|
| Ti0.33Mo0.33Ta0.33 | -5.34 |  -4.68 |           -10.41 |
| Ti0.50Mo0.25Ta0.25 | -1.82 |   0.42 |            -4.41 |
| Ti0.74Mo0.13Ta0.13 |  2.77 |   5.17 |             3.23 |

mean |error|: base 1.77, with parameter 2.71 kJ/mol


873 K (Nikitin: bcc+hcp at the Ti corner, no bcc miscibility gap): 91/171 grid points change their phase set.
- base: [('BCC_A2+HCP_A3', 114), ('BCC_A2', 28), ('BCC_A2#2', 22), ('BCC_A2#2+HCP_A3', 7)]
- with parameter: [('BCC_A2', 110), ('BCC_A2+HCP_A3', 58), ('BCC_A2#2', 2), ('BCC_A2#2+HCP_A3', 1)]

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
| Ti0.33Mo0.33Zr0.33 |  8.36 |   6.37 |            14.36 |
| Ti0.50Mo0.25Zr0.25 |  7.73 |   6    |            12.74 |
| Ti0.74Mo0.13Zr0.13 |  6.82 |   5.98 |             8.68 |

mean |error|: base 1.52, with parameter 4.29 kJ/mol


1273 K (Kar et al.: bcc + C15 phase boundaries; binary extrapolation agrees): 113/171 grid points change their phase set.
- base: [('BCC_A2', 89), ('BCC_A2+C15_LAVES', 82)]
- with parameter: [('BCC_A2+C15_LAVES', 85), ('BCC_A2#2+C15_LAVES', 49), ('BCC_A2#2', 37)]
