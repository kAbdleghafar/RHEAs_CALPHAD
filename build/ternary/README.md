# Ternary parameters of RHEA9-SGTE

`ternary_parameters.csv` lists every ternary parameter considered: adopted, candidate or
rejected. `build_rhea9.py` uses only the rows with status `adopted`. Set `RHEA9_NO_TERNARY=1`
to build the database without them.

## Rule

A ternary parameter must not compensate for errors in the binaries. Parameters therefore come
from either:

1. a published ternary assessment made on **the same binary descriptions** as RHEA9; or
2. a fit made on the RHEA9 binaries.

DFT enthalpies may propose a parameter. A parameter is kept only if it does not contradict
experimental phase equilibria (`evaluate_candidates.py` → `candidates_report.md`).

## Data

`marker2018_dft_bcc.csv` holds DFT (VASP, PBE) enthalpies of formation of the bcc phase,
relative to the stable elements, for the Ti–X binaries and the Ti–X–Y ternaries (X, Y = Mo,
Nb, Ta, Zr). They come from Tables 2 and 3 of C. Marker, S.-L. Shang, J.-C. Zhao, Z.-K. Liu,
Calphad 61 (2018) 72, doi:10.1016/j.calphad.2018.02.004; the dataset is
doi:10.17632/96cgg97yc3.1 (Mendeley Data, CC BY 4.0). The values were transcribed from the
public-access manuscript (OSTI), because the Mendeley file could not be downloaded here.
The ternary points are SQS at Ti0.33X0.33Y0.33, Ti0.50X0.25Y0.25 and Ti0.74X0.13Y0.13.

## Steps and findings (December 2026)

1. **Binaries first.** RHEA9 was compared with the DFT points (`compare_hform.py`). The
   largest errors were in the binaries: Mo–Ta was +10.9 kJ/mol at Mo0.5Ta0.5 with the LB set
   (Kaufman 1991). Mo–Ta was therefore switched to Turchi et al. (2005), which agrees with DFT
   and with every later assessment at 0 K. (It has since been refitted, `../mota_refit/`:
   Turchi's interaction is too strong at high temperature.) Remaining binary offsets are Ti–Mo (up to +7 kJ/mol; the
   Saunders description has no bcc miscibility gap) and Ta–Zr (+5 kJ/mol). They are left for
   now: they are binary problems.
2. **Ternary excess from DFT alone** (`ternary_excess.py`). The DFT binaries are fitted, then
   extrapolated into the ternary. The difference at the ternary points is the ternary
   interaction that DFT implies, whatever the CALPHAD binaries are:

   | ternary | implied L0 from the 3 points (J/mol) | reading |
   |---|---|---|
   | Ti–Mo–Nb | +250k, −57k, −195k | scattered: no signal |
   | Ti–Mo–Ta | +63k, +59k, +72k | consistent, small (≤ 2.3 kJ/mol) |
   | Ti–Mo–Zr | +165k, +198k, +284k | consistent, large |
   | Ti–Nb–Ta | −50k, −48k, −104k | consistent, small |
   | Ti–Nb–Zr | +131k, +140k, +142k | consistent, large |
   | Ti–Ta–Zr | −19k, −25k, −302k | the Ti-rich point is an outlier: unresolved |

   DFT for Ti- and Zr-rich bcc is unreliable at 0 K, because bcc Ti and Zr are mechanically
   unstable.
3. **Tests against phase equilibria** (`evaluate_candidates.py`, `candidates_report.md`).
   - **Ti–Nb–Ta: candidate, not adopted.** Marker et al. 2018 assessed L0 = −136603.3 and
     L1 = −136602.7 against the 823 K phase boundaries of Na et al. They used the same three
     binaries (Zhang 2001, Saunders 1998, Xiong 2004). On RHEA9 the parameters also bring the
     bcc enthalpy close to DFT: the mean |error| at the three SQS points drops from 2.64 to
     0.69 kJ/mol. But in the five-component alloy HfNbTaTiZr they raise the bcc solvus from
     1288 K to 1530 K (a Nb–Ta–Ti-rich / Hf–Zr-rich split). The alloy is single bcc after
     24–48 h at 1473 K. The parameter is probably right for Ti–Nb–Ta itself and exposes
     a problem elsewhere. It is not too-repulsive Hf/Zr–Nb/Ta binaries: the ML_RHEAs SQS
     energies make those pairs 3–5 kJ/mol *more* repulsive than RHEA9 (`../dft_sqs/`), which
     would widen the split. The cause is open. Candidates are the transfer of a ternary
     parameter fitted at 823 K to 1500 K, missing Hf/Zr-containing ternaries, or excess
     entropy that 0 K DFT does not see. The parameter stays a candidate.
   - **Ti–Mo–Ta: refitted on the RHEA9 binaries and adopted, L0 = +20000** (`../tmt_fit/`).
     The Marker et al. value (−154731.2) was fitted with a different Mo–Ta and Mo–Ti and is now
     **rejected**: on RHEA9 it opens a bcc miscibility gap at 1073–1273 K and has the opposite
     sign to DFT. The refit takes its sign and size from the DFT ternary excess (ML_RHEAs SQS
     +21 ± 9 kJ/mol, Marker SQS +61, joint +37 ± 7). The Nikitin 873 K data cap it at about
     +25 kJ/mol: above that a bcc gap opens at 873 K, and above +40 a two-phase sample leaves
     bcc+hcp.
   - **Ti–Nb–Zr and Ti–Mo–Zr DFT values: rejected.** Both are large and positive. Ti–Nb–Zr
     would make the whole ternary two-phase bcc at 1273 K, and Ti–Mo–Zr would open bcc
     miscibility gaps at 1273 K. The binary extrapolation reproduces the experimental
     sections in both systems (Marker et al. 2018; Kar et al.). The Ti–Mo–Zr value even
     worsens the agreement with DFT on RHEA9 (mean |error| 1.52 → 4.29 kJ/mol): a ternary
     excess derived from the DFT binaries does not carry over to CALPHAD binaries that
     differ from them.
   - **Ti–Mo–Nb, Ti–Ta–Zr: none.** DFT shows no consistent signal, and the binary
     extrapolation reproduces the experiments.

Result of the first round: no ternary was adopted. The one change that came out of it was a
binary one, Mo–Ta, whose effect on multicomponent alloys is documented in
`validation/mota_switch/README.md`. After the Mo–Ti and Mo–Ta refits, Ti–Mo–Ta was refitted on
the RHEA9 binaries (`../tmt_fit/`). It is RHEA9's first and only ternary parameter:
`L(BCC_A2,MO,TA,TI;0) = +20000`.

## Next

- Binaries, from the check against the ML_RHEAs SQS energies (`../dft_sqs/`):
  - Ti–Mo: done. Refitted to DFT and the consensus phase diagram (`../timo_refit/`).
  - Mo–Ta: done. Refitted to DFT, the 1200 K thermochemistry and the consensus lens
    (`../mota_refit/`).
  - Hf/Zr pairs: done. Checked against their phase diagrams (`../hfzr_check/`); the DFT
    shift contradicts them, so all nine are kept.
- Ti–Mo–Ta: done. Refitted on the RHEA9 binaries to the Nikitin 873 K data and the DFT
  (`../tmt_fit/`); L0 = +20000 adopted. Nikitin's hcp solvus (1.5–3 at.%) remains
  unreproduced (model 0.4–0.7 at.%). That is an hcp question (the Ti–Mo hcp binary, or an hcp
  ternary), still open.
- Add ternaries beyond Ti–X–Y. The priorities are those that control Laves and HCP
  formation in the as-cast failures: Hf–Ti–Zr–Ta, Hf/Zr–V–Nb, and Cr–Nb–Ti.
  These need open phase-equilibrium data or new DFT.
