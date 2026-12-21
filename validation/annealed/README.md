# Annealed-alloy benchmark (RHEA9 at the heat-treatment temperature)

As-cast phases depend on cooling, so they test CALPHAD only indirectly. Heat-treated alloys test it
directly: the phases present at the anneal temperature should be the equilibrium ones.

## Data (`annealed_benchmark.csv`)

- **39 entries:** 35 annealed and 4 sintered, 32 compositions. 29 come from a compilation and 10 were added from four papers.
- **Elements:** all within Cr–Hf–Mo–Nb–Ta–Ti–V–W–Zr.
- **Compiled entries (29):** the compilation of Omprakash et al., arXiv:2611.26866 (2026), Table 1. Entries with processing "Anneal" or "Powder" were taken; each row names the primary reference.
- **Observed labels:** as compiled. "Sec." is an unspecified second phase. The Fazakas et al. (2014) rows were checked against the paper: it anneals for 600 s at 573, 773, 973 and 1173 K, so the compilation's 1073 K and 873 K for HfNbTiVZr are corrected to 1173 K and 973 K.
- **Added entries (10)**, nine of them found through the user-supplied as-cast spreadsheet (`../../ml/sheet_review.csv`):
  - **NbTiVZr** at 1073, 1273 and 1473 K, and **CrNbTaTi** at 1473 K (96 h), from Yurchenko et al. (2016) and Gupta et al. (2024), checked in the full text. The NbTiVZr phase that Yurchenko et al. call C15 is Ti-rich (Ti77Nb9V9Zr5 at 1273 K), so it cannot be a ZrV₂-type Laves phase and is scored as "Sec.".
  - **Five V–Ti–Cr–Nb–Mo alloys** at 1473 K (8 h, water quenched), from the full text of Liang et al. (2025). Four are reported as bcc + hcp (+ C14). An hcp phase at 1473 K in alloys with a Mo-equivalent above 40 wt.% is doubtful, so they are scored as "Sec.": any second phase counts.
  - **NbVZr** at 1373 K (72 h, argon), from the accepted manuscript of Li et al. (2021): 28% bcc, 67% C14 and 5% C15 Laves (`../../build/vzr_ternary/`).
- **Three entries are excluded** from the scores (`exclude = True`), because the observation is probably not the equilibrium state at T:
  - **HfNbTaZr at 2073 K, BCC+HCP:** hcp cannot be stable at 2073 K, so it formed on cooling.
  - **HfNbTiVZr at 973 K, BCC:** 600 s only, and the same paper finds Laves at 1173 K, so 973 K is likely kinetically limited.
  - **NbTiVZr at 1473 K, BCC+Sec.:** Senkov et al. (2013) call it essentially single-phase bcc, with fine intragranular precipitates. King et al. (Data in Brief 24 (2019) 103921) find bcc + hcp after cooling at 2 K/min from the same anneal. The precipitates are therefore likely cooling products. Yurchenko et al. (2016) also report single bcc after 24 h at this temperature.

## Method

`run_annealed.py` uses the screening engine of `../../calphad_screen.py`, with the anneal
temperatures added as report temperatures. It runs seeded repeated equilibria with all RHEA9
phases, so bcc miscibility gaps are found. `score_annealed.py` then makes two checks:
- **Class:** single bcc vs multiphase.
- **Phase type:** each phase named in the observation (Laves, HCP, a second BCC) must be predicted. "Sec." accepts any second phase.

Output: `annealed_rhea9.csv` and `annealed_validation.md`.

## Result (36 scored entries)

| | predicted single BCC | predicted multiphase |
|---|---|---|
| observed single BCC | 12 | 0 |
| observed multiphase | 9 | 15 |

| entries | scored | class accuracy | multiphase recall | second-phase type right |
|---|---|---|---|---|
| all | 36 | 0.75 | 0.62 | 10/24 |
| without the four doubtful Liang entries | 32 | 0.84 | 0.75 | 10/20 |
| the 29 compiled entries only (the earlier benchmark) | 26 | 0.92 | 0.88 | 9/16 |

- Single-BCC recall is 1.00: RHEA9 gives no false second phase.
- The added entries are harder. All seven new misses contain V: two are a bcc separation that RHEA9 does not form (NbTiVZr), one is a missing C14 Laves phase (NbVZr), four are the doubtful Liang entries.
- This is still much better than the as-cast test (multiphase recall 0.31), as expected for an equilibrium model.

**Correct, including the phase:**
- **Cr-rich alloys (20 at.% or more) with a second phase:** all seven compositions annealed (CrMoTaTi, CrNbTaTi at 1673 and 1473 K, CrNbTiW, Cr3NbTiZr, CrNbTiZr, CrNbTiVZr, CrHfNbTiZr) and the sintered CrMoNbTiW. All get C15 except CrNbTiW, which gets a second bcc (observed: an unidentified second phase). Its solvus, 1678 K, is only 5 K above the anneal.
- **MoNbTaTiZr (BCC+BCC at 1273 K).**
- **The single-bcc alloys:** HfNbTaTi, HfNbTiZr, HfMoNbTiZr, HfNbTaTiZr at 1473 K, NbTiVZr at 1473 K, V5Ti40Cr5Nb35Mo15, MoNbTaTi, NbTaTiW, MoNbTaTiW and CrMoNbTi. The CrMoNbTi solvus is 1580 K, 93 K below its 1673 K anneal (1636 K before the Cr–Ti swap to Flores 2024, `build/crti_check/`).

**Misses** (Laves or hcp phases that RHEA9 does not form):

| entry | observed | RHEA9 | diagnosis (`../../build/laves_v/`) |
|---|---|---|---|
| NbTiV2Zr, 1473 K | 2BCC + Sec. | BCC | C15 (≈ZrV₂) short by 5.0 kJ/mol |
| NbVZr, 1373 K | BCC + 72% Laves (mostly C14) | BCC (solvus 1308 K, second bcc) | V is not a constituent of C14 in RHEA9, and C15 is about 8 kJ/mol too high at the Laves composition (`../../build/vzr_ternary/`) |
| NbTiVZr, 1073 and 1273 K | BCC (Nb–V-rich) + HCP (Zr-rich) + Ti-rich fcc | BCC | the bcc separation is short by 1–3 kJ/mol; not a V-Laves case |
| V10Ti35Cr5Nb35Mo15, V15Ti30Cr5Nb35Mo15, V15Ti35Cr5Nb30Mo15, V5Ti35Cr5Nb40Mo15, 1473 K | BCC + HCP (+ C14 in the first three) | BCC (solvus 1033–1095 K) | doubtful observation: the paper describes the hcp and Laves as partly dissolved after 8 h, and its lattice parameters do not fit the alloy (bcc a = 3.05 Å, against about 3.21 Å by Vegard) |
| HfNbTiVZr, 1173 K (600 s) | BCC + Laves | BCC (solvus 1011 K, second bcc) | C15 (≈(Hf,Zr)V₂) short by 2.8 kJ/mol (1.8 at 1073 K) |
| CrTaVW, Cr24Ta24Ti4V24W24, Cr23Ta23Ti7V23W23 (sintered 1773 K) | BCC + Laves | BCC + BCC | C15 ((Cr,V)₂Ta) short by 3.3–4.1 kJ/mol; class right, phase wrong |
| HfNbTaTiZr, 1073 K (nanocrystalline) | BCC + HCP | BCC + BCC | hcp appears only lower (773 K: BCC + HCP, matching apart from the second bcc) |

## What this says about the as-cast misses (TASKS.md item 3)

- **CrNbTaTi** depends on the casting. Coury et al. (2018) report bcc as cast and bcc + Laves after 1673 K; Gupta et al. (2024) find Cr₂Nb Laves (C15) already as cast, with two bcc phases, and Laves after every heat treatment. RHEA9 predicts 16% C15 at 1673 K and 27% at 1473 K. No Cr–Nb–Ti ternary is needed for it.
- **Hf–Ta–Ti–Zr with 12–17% Ta** (as-cast BCC+HCP, Huang et al., Adv. Mater. 2017) are metastability-engineered alloys: the hcp is martensite. That is outside equilibrium CALPHAD, so no Hf–Ti–Zr–Ta ternary is indicated.
- **The V-Laves alloys** (HfNbTiVZr and NbTiV2Zr, annealed) are the real thermodynamic gap. The as-cast "Laves" of HfNbTiVZr is an unknown metastable phase (Fazakas 2014; `../curation/`). The binaries ZrV₂ and HfV₂ are right. The multicomponent Laves is a few kJ/mol short, and the V:Nb and V:Ti endmembers cannot close that gap without creating Laves phases in binary V–Nb and V–Ti. A ternary description is needed (Nb/Ti–V–Zr, Hf–V–Nb), from ternary phase data or new DFT. The ML_RHEAs SQS set has no V.
- **W-containing Laves alloys** (sintered CrTaVW family) need W solubility in the Laves phase. The as-cast HfNbTaTiWZr and HfMoNbTaTiWZr are two disordered bcc phases, not Laves (Wang et al. 2019; `../curation/`), and RHEA9 predicts bcc + bcc for them. All W endmembers except Hf–W are the +60 kJ/mol estimates (TASKS.md item 4).

## Limits

- Anneal times and cooling rates are not in the compilation. Some second phases may have formed on cooling, as in the excluded NbTiVZr entry.
- "Sec." hides the phase identity in 4 compiled entries, and is used on purpose for the 4 doubtful Liang entries.
- CrNbTaTi was still dendritic after 96 h at 1473 K (Gupta), and the NbTiVZr anneals may be contaminated by oxygen or nitrogen (Yurchenko).
- The labels were not rechecked against every primary paper.
- 39 entries are a start. More annealed data (TASKS.md item 9) would firm up the statistics, especially for multiphase alloys without Cr.
