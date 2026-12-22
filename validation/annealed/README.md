# Annealed-alloy benchmark (RHEA9 at the heat-treatment temperature)

As-cast phases depend on cooling, so they test CALPHAD only indirectly. Heat-treated alloys test it
directly: the phases present at the anneal temperature should be the equilibrium ones.

## Data (`annealed_benchmark.csv`)

- **45 entries:** 41 annealed and 4 sintered, 34 compositions. 29 come from a compilation and 16 were added from six papers.
- **Elements:** all within Cr–Hf–Mo–Nb–Ta–Ti–V–W–Zr.
- **Compiled entries (29):** the compilation of Omprakash et al., arXiv:2611.26866 (2026), Table 1. Entries with processing "Anneal" or "Powder" were taken; each row names the primary reference.
- **Observed labels:** as compiled. "Sec." is an unspecified second phase. The Fazakas et al. (2014) rows were checked against the paper: it anneals for 600 s at 573, 773, 973 and 1173 K, so the compilation's 1073 K and 873 K for HfNbTiVZr are corrected to 1173 K and 973 K.
- **Added entries (16)**, nine of them found through the user-supplied as-cast spreadsheet (`../../ml/sheet_review.csv`):
  - **NbTiVZr** at 1073, 1273 and 1473 K, and **CrNbTaTi** at 1473 K (96 h), from Yurchenko et al. (2016) and Gupta et al. (2024), checked in the full text. The NbTiVZr phase that Yurchenko et al. call C15 is Ti-rich (Ti77Nb9V9Zr5 at 1273 K), so it cannot be a ZrV₂-type Laves phase and is scored as "Sec.".
  - **Five V–Ti–Cr–Nb–Mo alloys** at 1473 K (8 h, water quenched), from the full text of Liang et al. (2025). Four are reported as bcc + hcp (+ C14). An hcp phase at 1473 K in alloys with a Mo-equivalent above 40 wt.% is doubtful, so they are scored as "Sec.": any second phase counts.
  - **NbVZr** at 1373 K (72 h, argon), from the accepted manuscript of Li et al. (2021): 28% bcc, 67% C14 and 5% C15 Laves (`../../build/vzr_ternary/`).
  - **NbTiVZr₀.₅ and NbTiVZr₂** at 1473 K, and **NbTiVZr₀.₅, NbTiVZr and NbTiVZr₂** at 973 K (100 h each), from the full text of King et al., Acta Mater. 166 (2019) 435. Their NbTiVZr at 1473 K is single bcc too, like the Yurchenko entry already listed.
  - **HfNbTaTiZr** at 1173 K (1000 h, Ti getter, water quenched), from the accepted manuscript of Poulain et al., Acta Mater. 280 (2024) 120295: single bcc.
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

## Result (42 scored entries)

| | predicted single BCC | predicted multiphase |
|---|---|---|
| observed single BCC | 14 | 1 |
| observed multiphase | 7 | 20 |

| entries | scored | class accuracy | multiphase recall | second-phase type right |
|---|---|---|---|---|
| all | 42 | 0.81 | 0.74 | 11/27 |
| all, with RHEA9 before the V–Zr change (`../../build/vzr_ternary/`) | 42 | 0.69 | 0.56 | 10/27 |
| without the four doubtful Liang entries | 38 | 0.89 | 0.87 | 11/23 |
| the 29 compiled entries only (the earlier benchmark) | 26 | 0.92 | 0.88 | 9/16 |

- Single-BCC recall is 0.93 (14/15). The one false second phase is in HfNbTaTiZr at 1173 K: RHEA9 gives 19 % of a (Nb,Ta)-rich second bcc (solvus 1208 K; 1288 K before the Hf–Nb change, `../../build/hfnbtatizr_split/`),
  while the alloy stays single bcc when it is protected from oxygen.
- The V–Zr change fixes the class of five entries (NbVZr; NbTiVZr at 1073 and 973 K; NbTiVZr₀.₅ and NbTiVZr₂ at 973 K). None of the
  five was used in the fit. The type is right in only one of them (NbVZr), because the Zr-rich phase is reported as hcp and
  RHEA9 gives a second bcc. That hcp cannot be a metal-only equilibrium phase (`../../build/hcp_nbtivzr/`). Read as bcc at temperature, the type score is 14/27.
- Seven misses remain: four are the doubtful Liang entries, and the others are NbTiV2Zr, HfNbTiVZr and NbTiVZr at 1273 K.
- This is much better than the as-cast test (multiphase recall 0.31), as expected for an equilibrium model.

**Correct, including the phase:**
- **Cr-rich alloys (20 at.% or more) with a second phase:** all seven compositions annealed (CrMoTaTi, CrNbTaTi at 1673 and 1473 K, CrNbTiW, Cr3NbTiZr, CrNbTiZr, CrNbTiVZr, CrHfNbTiZr) and the sintered CrMoNbTiW. All get C15 except CrNbTiW, which gets a second bcc (observed: an unidentified second phase). Its solvus, 1678 K, is only 5 K above the anneal.
- **MoNbTaTiZr (BCC+BCC at 1273 K).**
- **The single-bcc alloys:** HfNbTaTi, HfNbTiZr, HfMoNbTiZr, HfNbTaTiZr at 1473 K, NbTiVZr at 1473 K, V5Ti40Cr5Nb35Mo15, MoNbTaTi, NbTaTiW, MoNbTaTiW and CrMoNbTi. The CrMoNbTi solvus is 1580 K, 93 K below its 1673 K anneal (1636 K before the Cr–Ti swap to Flores 2024, `build/crti_check/`).

**Misses** (Laves or hcp phases that RHEA9 does not form):

| entry | observed | RHEA9 | diagnosis (`../../build/laves_v/`) |
|---|---|---|---|
| NbTiV2Zr, 1473 K | 2BCC + Sec. | BCC (solvus 1298 K, second bcc) | C15 (≈ZrV₂) short by 1.9 kJ/mol (5.0 before the V–Zr change) |
| NbTiVZr, 1273 K | BCC (Nb–V-rich) + HCP (Zr-rich) + Ti-rich fcc | BCC (solvus 1163 K, second bcc) | the separation is short by 1.6–1.9 kJ/mol; not a V-Laves case |
| NbTiVZr at 1073 and 973 K, NbTiVZr₀.₅ and NbTiVZr₂ at 973 K | BCC + HCP (+ C15 at 973 K, except NbTiVZr₀.₅) | BCC + BCC (+ C15 in NbTiVZr₂) | class right. The reported hcp lies above its transus, so it is probably due to oxygen or cooling (`../../build/hcp_nbtivzr/`). C15 is missed in NbTiVZr |
| V10Ti35Cr5Nb35Mo15, V15Ti30Cr5Nb35Mo15, V15Ti35Cr5Nb30Mo15, V5Ti35Cr5Nb40Mo15, 1473 K | BCC + HCP (+ C14 in the first three) | BCC (solvus 1033–1095 K) | doubtful observation: the paper describes the hcp and Laves as partly dissolved after 8 h, and its lattice parameters do not fit the alloy (bcc a = 3.05 Å, against about 3.21 Å by Vegard) |
| HfNbTiVZr, 1173 K (600 s) | BCC + Laves | BCC (solvus 1042 K, second bcc) | C15 (≈(Hf,Zr)V₂) short by 1.5 kJ/mol (2.8 before the V–Zr change) |
| CrTaVW, Cr24Ta24Ti4V24W24, Cr23Ta23Ti7V23W23 (sintered 1773 K) | BCC + Laves | BCC + BCC | C15 ((Cr,V)₂Ta) short by 3.3–4.1 kJ/mol; class right, phase wrong |
| HfNbTaTiZr, 1073 K (nanocrystalline) | BCC + HCP | BCC + BCC | hcp appears only lower (773 K: BCC + HCP, matching apart from the second bcc) |

## What this says about the as-cast misses (TASKS.md item 3)

- **CrNbTaTi** depends on the casting. Coury et al. (2018) report bcc as cast and bcc + Laves after 1673 K; Gupta et al. (2024) find Cr₂Nb Laves (C15) already as cast, with two bcc phases, and Laves after every heat treatment. RHEA9 predicts 16% C15 at 1673 K and 27% at 1473 K. No Cr–Nb–Ti ternary is needed for it.
- **Hf–Ta–Ti–Zr with 12–17% Ta** (as-cast BCC+HCP, Huang et al., Adv. Mater. 2017) are metastability-engineered alloys: the hcp is martensite. That is outside equilibrium CALPHAD, so no Hf–Ti–Zr–Ta ternary is indicated.
- **The V-Laves alloys** (HfNbTiVZr and NbTiV2Zr, annealed) are the real thermodynamic gap. The as-cast "Laves" of HfNbTiVZr is an unknown metastable phase (Fazakas 2014; `../curation/`). The binaries ZrV₂ and HfV₂ are right. The V:Nb and V:Ti endmembers cannot close the gap without creating Laves phases in binary V–Nb and V–Ti. The Nb–V–Zr and Ti–V–Zr descriptions (`../../build/vzr_ternary/`) reduced it from 5.0 to 1.9 and from 2.8 to 1.4 kJ/mol. Hf–Nb–V and Hf–V–Zr are still extrapolated.
- **W-containing Laves alloys** (sintered CrTaVW family) need W solubility in the Laves phase. The as-cast HfNbTaTiWZr and HfMoNbTaTiWZr are two disordered bcc phases, not Laves (Wang et al. 2019; `../curation/`), and RHEA9 predicts bcc + bcc for them. All W endmembers except Hf–W are the +60 kJ/mol estimates (TASKS.md item 4).

## Limits

- Anneal times and cooling rates are not in the compilation. Some second phases may have formed on cooling, as in the excluded NbTiVZr entry.
- "Sec." hides the phase identity in 4 compiled entries, and is used on purpose for the 4 doubtful Liang entries.
- CrNbTaTi was still dendritic after 96 h at 1473 K (Gupta), and the NbTiVZr anneals may be contaminated by oxygen or nitrogen (Yurchenko).
- Oxygen can create hcp and a second bcc in these alloys (Poulain et al. 2024). The oxygen content is unknown for most entries, including HfNbTaTiZr at 1073 and 773 K.
- The labels were not rechecked against every primary paper.
- 45 entries are a start. More annealed data (TASKS.md item 9) would firm up the statistics, especially for multiphase alloys without Cr.
