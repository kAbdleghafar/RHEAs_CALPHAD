# Al–Cr–Mo

Source: C. Wang et al., J. Phase Equilib. Diffus. 45 (2024) 18, doi:10.1007/s11669-023-01076-6. `tielines.csv`: Tables 2 and 3, 31 alloys at 1273 and 1473 K (the mean of the measured phases is calculated). `make_rows.py`: Table 4 as rows for `../al_ternary_parameters.csv`, nothing fitted.

One constant is not from the paper: L0(A15; AL:CR,NB) = 250 kJ keeps Cr off the Nb site, fitted to Al-Cr-Nb (`trial/scan_cr_nb.txt`); without it five measured Al-Cr-Nb states are lost (`trial1/`).

Rules, choice and result: `../next_ternaries/README.md`. Right states: 1.0.2 17 of 31, `published` 19, `compounds` 21, **`shift` 23**. Not taken: Mo in Al8Cr5 and the phase eta, Al3(Cr,Mo).
