# Mo–Ta functional test: B2 MoTa with PBEsol and PBE

The two DFT sets for random bcc Mo0.5Ta0.5 disagree by 4.7 kJ/mol:
- ML_RHEAs: −10.9 kJ/mol (PBEsol, relaxed 32-atom SQS);
- Marker et al. 2018: −15.6 kJ/mol (PBE, SQS).

Is the difference the functional? `run_b2.py` computes the formation energy of B2 MoTa with
both functionals:
- settings as ML_RHEAs: PSlibrary 1.0.0 PAW, each functional with its own pseudopotentials,
  55/550 Ry, Gaussian smearing 0.009 Ry, Quantum ESPRESSO 7.6;
- Mo2, Ta2 and MoTa in the same 2-atom simple-cubic cell with a 16×16×16 mesh;
- lattice parameter relaxed for each cell.

    python run_b2.py PSEUDO_DIR WORKDIR b2_results.csv --np 4

| functional | a(Mo) (bohr) | a(Ta) (bohr) | a(B2) (bohr) | ΔH(B2 MoTa) (kJ/mol) |
|---|---|---|---|---|
| PBEsol | 5.907 | 6.168 | 6.019 | −18.45 |
| PBE | 5.964 | 6.237 | 6.082 | −18.06 |

The functional changes the B2 formation energy by only 0.4 kJ/mol. The PBE value agrees with
Huhn and Widom (JOM 2013, PBE): about −17.8 kJ/mol for B2, which lies 1.4 meV/atom above the
oA12 ground state.

Readings:
- **The 4.7 kJ/mol gap between the random-alloy values is not the functional.** It must come
  from the SQS cells themselves: their size, their pair correlations or relaxation. The fit
  is insensitive to it (variants B and C in `../fits/` give the same G_ex at 1200–2100 K
  within 1.3 kJ/mol).
- **Ordering energy:** B2 MoTa is 7.5 kJ/mol below the random alloy (PBEsol, both at
  x = 0.5). The assessments with ΔH_mix ≈ −17 to −21 kJ/mol (Cui, Xiong, Turchi, Rajkumar,
  Zhang) are therefore closer to the fully ordered compound than to the disordered solution.
- **B2 ordering is a real possibility.** It is predicted to set in at about 1770 K (CVM,
  Turchi et al. 2005) to 2020 K (Monte Carlo, Kim and Widom, arXiv:2212.02470) but has not
  been observed. RHEA9 has no B2 phase.

`inputs/` holds the pw.x inputs (with `PSEUDO_DIR` in place of the local path).
