# Al–Nb–Ta

Source: J. Wu et al., Calphad 94 (2026) 102987, Table 4 (parameters) and Tables 2 and 3 (42 alloys annealed 120 days at 1073 and 1273 K, `alloys.csv`). Same Al–Nb (09Wit), Al–Ta (10Wit) and Nb–Ta as RHEA10; only bcc Al–Ta differs (−578.9 there, −60000 + 26 T here).

- `alloys.csv`: alloy and phase compositions as measured. Alloy A4, second phase: printed as ε (Al3M) with 15.6 at.% Al; taken as A15, a misprint.
- `make_rows.py`: rows for `../al_ternary_parameters.csv`. Published values, except sigma: 25 % published and 75 % the mean of Nb2Al and Ta2Al, decided by DFT (`../next_ternaries/README.md`). The bcc term gets 3·(L0 there − L0 here), as in Al–Cr–Nb. Endmembers without Al are not taken (`../next_ternaries/README.md`, rule 6).
- Left out: L(Ta:Nb:Al,Nb) of sigma, because RHEA10 has no Al on the site with 4 atoms.

| alloys with the measured phases (of 42) | |
|---|---|
| RHEA10 1.0.2 | 31 |
| + A15 with Ta and AL38TA48 with Nb only (`compounds`) | 36 |
| + everything, sigma as published (first trial) | 40 |
| + everything, sigma 25 % published (`all`) | **41** |
| the authors' bcc Al–Ta in place of ours, sigma as published (`source`) | 41 |

