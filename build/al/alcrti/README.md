# Al–Cr–Ti

Source: V.T. Witusiewicz et al., J. Alloys Compd. 644 (2015) 939, doi:10.1016/j.jallcom.2015.04.231; parameters from its supplementary file. The file is not stored here.

`make_rows.py` takes the ternary parameters, the ternary phase near Al67Cr8Ti25 (TAU_L12) and the ternary B2 terms. Al–Cr and Al–Ti are the binaries of RHEA10. Cr–Ti differs (Cupid et al. 2011 there, Flores et al. 2024 here), so
calculated corrections are added, nothing is fitted: 3·(difference of L0) on every ternary order of bcc, liquid and hcp; 2·(difference of G(Cr2Ti)) on L0(Al,Cr:Ti) of the Laves phases.

Check against the authors' database, 44 compositions per temperature, bcc without ordering (`compare_source.py`, `compare_*.txt`):

| T, K | same phases | phase amounts agree |
|---|---|---|
| 1273 | 40 of 44 | 97 % |
| 1473 | 40 of 44 | 97 % |
| 1573 | 39 of 44 | 94 % |
| 1673 | 41 of 44 | 96 % |

The remaining differences are close to binary Cr–Ti or at phase boundaries. The file gives L0(C14,Al,Cr:Ti) twice; the last value counts, as in Thermo-Calc.
