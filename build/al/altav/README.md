# Al–Ta–V

Source: C. Wang et al., J. Phase Equilib. Diffus. 45 (2024) 156, doi:10.1007/s11669-024-01102-1. `tielines.csv`: Tables 2 and 3, 35 alloys at 1273 and 1473 K. `make_rows.py`: values of the authors' database file (supplement, supplied by the author of this work; not stored here), nothing fitted.

- L0(sigma; AL:TA:TA,V) differs between the printed table (-38.093*T) and the file (-138.093*T). The file is used.
- The authors' file gives 18 of their 35 alloys here. C14 is too stable in it.
- Laves phases are not taken: the Al-Ta end of RHEA10 comes from DFT cells and is 10 to 20 kJ/mol of atoms lower.

Rules, choice and result: `../next_ternaries/README.md`. Right states: 1.0.2 5 of 35, `compounds` 16, **`published` 20**.
