---
title: "RHEA9-SGTE: an open CALPHAD database for refractory high-entropy alloys of Cr, Hf, Mo, Nb, Ta, Ti, V, W and Zr, tested against as-cast and annealed alloys"
author: "[authors and affiliations: to be completed]"
bibliography: references.bib
csl: elsevier-with-titles.csl
link-citations: true
---

> **First draft.** Sections 2 and 3 are written. The abstract and Sections 1, 4 and 5 are plans in note form.
> Numbers come from the result files of the repository; `numbers.txt` recomputes the main scores. Open points are marked **[check]**.

# Abstract

*[Plan, about 200 words. To be written last.]*

- Refractory high-entropy alloys need phase predictions; the databases in common use are commercial, so calculations cannot be repeated or corrected by others.
- We present an open database for nine elements: all 36 binaries, 8 phases, 519 parameters, every parameter with its source, rebuilt by a script.
- Four binaries were refitted and others replaced, because their bcc mixing enthalpy disagreed with DFT or with newer measurements.
- Tested on 62 as-cast alloys (accuracy 0.85) and 92 heat-treated states (0.88; 47 of 50 right for entries labelled before the calculation).
- The weak point is the type of second phase (17 of 41), mostly Laves phases with V and W.
- A martensite criterion from the same database finds half of the hcp and multiphase alloys that equilibrium misses. Trained classifiers do not reliably improve on it.

# 1. Introduction

*[Plan]*

- Refractory high-entropy alloys and why phase stability decides their use [@Senkov2010; @Miracle2017; @Senkov2018].
- CALPHAD as the standard screening tool [@Lukas2007; @Senkov2015]. Commercial databases such as TCHEA [@Mao2017] cannot be inspected or changed.
- What is open today: the SGTE collection of binary datasets [@Hallstedt2025] and pycalphad [@Otis2017], but not a merged and tested multicomponent database.
- Closest work: Liu et al. [@Liu2024npj] combined published assessments for the same nine elements to train a surrogate model. They state that an accurate database was not their goal, and neither the article nor its supplement contains the database file.
  Marker et al. [@Marker2018] cover Ti–Mo–Nb–Ta–Zr, and Ding et al. [@Ding2025] Ti–Hf–Zr–Nb–Ta. **[check: other open databases, before submission]**
- Three questions: (i) can the published binaries be merged without changing them; (ii) which binaries are wrong, judged on binary evidence; (iii) how well does the result predict real alloys, as cast and after annealing?

# 2. Methods

## 2.1 Sources and selection of the binaries

RHEA9-SGTE describes the liquid and seven solid phases (bcc, hcp, fcc, the C14, C15 and C36 Laves phases, and ω) of the system Cr–Hf–Mo–Nb–Ta–Ti–V–W–Zr. Its basis is the SGTE collection of binary datasets [@Hallstedt2025], which is published under CC BY 4.0 and uses the SGTE unary data [@Dinsdale1991]. Where the collection has several assessments of one system, we took the Landolt–Börnstein ("LB") selection if there is one, because these datasets share the same unary functions, phase names and Laves convention. We departed from this default only for the reasons given in Sections 2.2 to 2.4. The 36 binaries (Table 1) are therefore of four kinds:

- 27 taken unchanged from the SGTE collection;
- 3 from the same collection with the Laves phases put on a common convention (Section 2.2);
- 2 transcribed from recent publications (V–Zr and Ti–W);
- 4 refitted in this work (Mo–Ta, Mo–Ti, Mo–V and V–W).

Solution phases are described with Redlich–Kister polynomials, and the binaries are extrapolated to higher-order systems by the Muggianu method [@Muggianu1975]. Bcc is modelled as disordered; B2 order is not included.

**Table 1.** Binary descriptions in RHEA9-SGTE. H: Laves phases harmonised; T: transcribed here; R: refitted here.

| System | Source | System | Source |
|--------|---------------|--------|---------------|
| Cr–Hf (H) | Pavlů et al. [@Pavlu2010] | Mo–V (R) | this work, from Yang et al. [@Yang2021] |
| Cr–Mo | Frisk, Gustafson [@Frisk1988] | Mo–W | Gustafson [@Gustafson1988b] |
| Cr–Nb | Costa Neto et al. [@CostaNeto1993] | Mo–Zr | Jerlerud Pérez, Sundman [@Jerlerud2003] |
| Cr–Ta | Dupin, Ansara [@Dupin1993] | Nb–Ta | Xiong et al. [@Xiong2004] |
| Cr–Ti (H) | Flores et al. [@Flores2024] | Nb–Ti | Zhang et al. [@Zhang2001] |
| Cr–V | Lee [@Lee1992] | Nb–V | Hari Kumar et al. [@HariKumar1994a] |
| Cr–W | Gustafson [@Gustafson1988a] | Nb–W | Huang, Selleby [@HuangSelleby1997] |
| Cr–Zr | Zeng et al. [@Zeng1998] | Nb–Zr | Fernández Guillermet [@Guillermet1991] |
| Hf–Mo | Shao [@Shao2002] | Ta–Ti | Saunders [@Saunders1998] |
| Hf–Nb | Ghosh et al. [@Ghosh2002] | Ta–V | Danon, Servant [@Danon2004] |
| Hf–Ta | Fernández Guillermet [@Guillermet1995a] | Ta–W | Kaufman et al. [@Kaufman2001] |
| Hf–Ti | Bittermann, Rogl [@Bittermann1997] | Ta–Zr | Fernández Guillermet [@Guillermet1995b] |
| Hf–V | Servant [@Servant2005] | Ti–V | Ghosh [@Ghosh2002b] |
| Hf–W | Shao [@Shao2002] | Ti–W (T) | Spitaler, Romaner [@Spitaler2025] |
| Hf–Zr | Bittermann, Rogl [@Bittermann2002] | Ti–Zr | Hari Kumar et al. [@HariKumar1994b] |
| Mo–Nb | Chevalier [@Chevalier1980] | V–W (R) | this work, from Bratberg [@Bratberg2005] |
| Mo–Ta (R) | this work, from Kaufman [@Kaufman1991] | V–Zr (T) | Cui et al. [@Cui2016] |
| Mo–Ti (R) | this work, from Saunders [@Saunders1998] | W–Zr (H) | Chevalier [@Chevalier2005] |

## 2.2 Merging and the Laves phases

A script builds the database from the source files. It stops if two sources disagree on a unary function, a phase definition or a shared parameter. The only differences found were temperature limits of parameters given twice; there the widest range is kept.

The Laves phases are described as (A,B)~2~(A,B)~1~. A shared Laves phase requires that every source treats the pure endmembers alike. The LB datasets use *G*(*i*:*i*) = 3 *G*~*i*~^SER^ + 15 kJ per mole of formula units, and we adopted this convention throughout. Three sources had to be adapted:

- **Cr–Hf and Cr–Ti** use DFT-based endmembers. We replaced the pure and antisite endmembers by the convention, kept the energy of the stoichiometric compound, and refitted the antisite interactions to the Gibbs energy of the original phase. The rms deviation is 68 J/mol for Cr–Hf and 77–82 J/mol for Cr–Ti. The phase sets of the original and harmonised Cr–Hf diagrams agree at 99.7 % of the grid points; the polytype transitions of TiCr~2~ move by at most 32 K.
- **W–Zr** treats ZrW~2~ as a line compound. We folded it into the C15 phase, with antisite interactions that keep the composition within 1/3 ± 0.005.

Of the 155 endmembers of the merged C15, C14 and C36 phases, 83 have no source. The pure ones follow the convention. The mixed ones, for pairs without such a Laves phase, are set to 2 *G*~*i*~^SER^ + *G*~*j*~^SER^ + 60 kJ. This value was chosen because +15 and +30 kJ make false Laves phases stable in binaries with a bcc or hcp miscibility gap, whereas +45 kJ and above do not. For the 33 as-cast alloys with Cr, V or W, values of +45 and +90 kJ change the solidus by at most 22 K and the solvus by at most 53 K, and no alloy changes class. *[These sensitivity numbers are from an earlier version of the database; to be repeated with the final one. **check**]*

## 2.3 Which binaries were changed, and why

The phase diagram of an isomorphous binary hardly constrains its bcc mixing energy, but this energy decides whether a multicomponent bcc phase separates. We therefore compared the bcc mixing enthalpy of all 36 binaries at *x* = 0.5 with density functional theory (DFT) values for random bcc alloys: the special-quasirandom-structure [@Zunger1990] data of Bokas et al. [@Bokas2021], as distributed with the code of Omprakash et al. [@Omprakash2026a], and, for Hf–Mo–Nb–Ta–Ti–Zr, our own set of 252 cells (PBEsol; ML_RHEAs repository).

DFT was used to find doubtful binaries, not to overrule measurements. We followed three rules:

1. A binary is changed only on evidence about that binary (phase diagram, thermochemistry, DFT), not to improve the score on multicomponent alloys.
2. DFT may propose an enthalpy, but the phase equilibria decide.
3. A ternary parameter must not compensate for an error in a binary.

Several checks were started because a multicomponent alloy was predicted wrongly (V–Zr, Hf–Nb and Mo–V). The decision was then made on the lower-order data. Section 3.4 discusses what this means for the benchmark.

**Table 2.** Binaries changed because of their bcc mixing energy. ΔH and S are the bcc mixing enthalpy and mixing entropy at *x* = 0.5 (the ideal S is 5.8 J/mol/K). Temperature-dependent interactions in J/mol, T in K.

| System | bcc interaction | ΔH before → now (kJ/mol) | DFT (kJ/mol) | S left (J/mol/K) | fitted to |
|--------|----------------|-----------|---------|---------|----------------------|
| Mo–Ti | L0 = −32421 + 6.99 T; L1 = −12930 | +0.5 → −8.1 | −7 to −9 ^a^ | 4.0 | DFT; median phase boundaries of eight assessments (rms 9 K) |
| Mo–Ta | L0 = −44707 + 3.01 T; L1 = +3886 | −4.8 → −11.2 | −10.9 to −15.6 | 5.0 | DFT; excess Gibbs energy at 1200 K; median liquidus and solidus (rms 13 K) |
| Mo–V | L0 = −37600 + 21.02 T | +4.8 → −9.4 | −9.1 to −9.8 | 0.5 | DFT; solidus and liquidus of Rudy [@Rudy1969] (rms 12 and 12 K) |
| V–W | L0 = −24900 + 11.94 T | +4.5 → −6.2 | −6.2 | 2.8 | DFT; solidus of Rudy [@Rudy1969] (rms 15 K) |
| Ti–W | Spitaler, Romaner [@Spitaler2025] | +1.1 → −3.6 | −4.1 ^b^ | 0.6 | published assessment |

^a^ Relative to a fitted bcc Ti reference. The data of Bokas et al. give −14.1 kJ/mol relative to ideal bcc Ti (see text).
^b^ Ångqvist et al. [@Angqvist2019], corrected to real bcc Ti.

*Mo–Ta.* Six published assessments give excess Gibbs energies between −2 and −18 kJ/mol at 1800 K and *x* = 0.5. The three with a temperature-dependent bcc interaction (among them Xiong et al. [@Xiong2004] and Rajkumar et al. [@Rajkumar2020]) agree at 1200 K, where electromotive-force measurements exist, but they need excess entropies of −6 to −9 J/mol/K. These exceed the ideal mixing entropy. DFT gives about −11 kJ/mol for the random alloy and −18 kJ/mol for ordered B2, so the larger published enthalpies resemble the ordered compound. We could not obtain the original measurements; the agreement of the three assessments stands in for them.

*Mo–Ti.* The assessment of Saunders [@Saunders1998] is almost ideal in bcc, against −7 to −9 kJ/mol in two DFT sets. The refit has no bcc miscibility gap, in line with the ab initio diagram of Barzilai et al. [@Barzilai2017]. Its targets are calculated boundaries of published assessments, not raw data.

*Mo–V.* Yang et al. [@Yang2021] reported a bcc miscibility gap below 1124 K from alloys annealed for 70 days. Their own diffusion couple shows mixing over only 1–2 µm in that time, while the two regions in the alloys are 50–100 µm wide. We therefore read the two compositions as casting segregation and did not fit the gap. The fitted entropy term is large and rests on the width of the measured freezing range [@Rudy1969] alone. The "liquidus" points of that work are temperatures at which the specimen collapsed, so they are lower limits.

*V–W.* The assessment used before [@Bratberg2005] has a positive mixing enthalpy and an unmeasured bcc gap below 1070 K. All first-principles studies we found give a negative enthalpy, e.g. [@Muzyk2011]. The melting data do not fix the entropy term; the bcc Gibbs energy is uncertain by about ±2.5 kJ/mol at 1473 K.

*Ti–W.* This system has a measured bcc gap [@Rudy1969]. The older assessment [@Jonsson1996] and that of Spitaler and Romaner [@Spitaler2025] reproduce the gap and the solidus about equally well, but only the latter also agrees with DFT (rms 0.8 against 4.9 kJ/mol) and with the measured eutectoid temperature. Its mixing entropy becomes negative in W-rich alloys (−1.3 J/mol/K at 75 % W and 1500 K), which is doubtful.

*Reference state of Ti.* DFT mixing enthalpies are given relative to ideal bcc Ti, which is unstable at 0 K. Molecular dynamics places real bcc Ti 5.4 kJ/mol lower [@Angqvist2019], and our fitted reference gives 5.3 kJ/mol. At *x* = 0.5 the correction is +2.7 kJ/mol. It explains part of the remaining difference for Mo–Ti in Fig. 1.

![**Fig. 1.** Bcc mixing enthalpy of the 36 binaries at *x* = 0.5: RHEA9 against the DFT data of Bokas et al. [@Bokas2021]. Open symbols: the assessments before the five changes of Table 2. For Mo–V and V–W the enthalpy was taken from DFT, so their agreement is not a test.](figures/fig1_dft_parity.png){width=11cm}

Over all 36 systems the changes lower the rms difference to DFT from 6.6 to 5.2 kJ/mol, and the median from 4.1 to 2.9 kJ/mol. The largest remaining outliers are Cr–Zr (−21.6 kJ/mol) and V–Zr (−10.2 kJ/mol). Both have little mutual solubility in bcc, so neither experiment nor DFT (bcc Zr is unstable at 0 K) constrains the value well. The nine Hf and Zr binaries within the six-element subset were also tested with their bcc enthalpy shifted to DFT. This contradicts measured diagrams, e.g. it moves the top of the Nb–Zr bcc gap from 1240 to 1710 K (measured: about 1250 K), so the shift was not adopted.

Three further systems were changed on phase-equilibrium evidence:

- **Hf–Nb.** Ghosh et al. [@Ghosh2002] replaces Fernández Guillermet [@Guillermet1996], which forms hcp in Nb-rich alloys where three studies find single bcc.
- **V–Zr.** Cui et al. [@Cui2016] replaces Servant [@Servant2005], whose eutectoid is 24 K too low (1046 against 1070 K).
- **Cr–Ti.** Flores et al. [@Flores2024] replaces Saunders [@Saunders1998], which lacks the C36 phase and has a formation enthalpy of TiCr~2~ of only −0.6 kJ/mol-atom (−6.8 to −11.4 in the other assessments).

## 2.4 Ternary parameters

Published ternary parameters belong to the binaries they were fitted on. We therefore tested each candidate on the RHEA9 binaries, and adopted 27 parameters in three systems:

- **Ti–Mo–Ta:** a bcc interaction of +20 kJ/mol, fitted to the positive ternary excess in DFT and limited by the absence of a bcc gap at 873 K [@Nikitin1971]. The published value of −155 kJ/mol [@Marker2018] opens a false gap on our binaries.
- **Ti–V–Zr:** +26 kJ/mol in bcc and +13 kJ/mol in the liquid, fitted to 14 tie-lines and the ternary eutectic of Cui et al. [@Cui2016], and one C15 endmember for the solubility of Ti in V~2~Zr.
- **Nb–V–Zr:** 23 C14 and C15 parameters of Sun et al. [@Sun2024]. With them 9 of 11 measured phase sets at 1473 K are reproduced (none before).

A published Ti–Nb–Ta parameter [@Marker2018] was rejected for the same reason as that for Ti–Mo–Ta. All other ternaries are extrapolated.

## 2.5 Calculations

Equilibria were calculated with pycalphad [@Otis2017]. In five- and six-component alloys a single minimisation can miss a second bcc phase. We therefore repeated each calculation, adding every phase composition found so far, at any temperature, as a starting point, and kept the lowest Gibbs energy until nothing improved. Temperatures were scanned in steps of 50 K, and phase boundaries were refined by bisection to 5 K. The remaining numerical uncertainty is about ±35 K for a solvus near the top of a miscibility gap.

For each alloy we report the solidus, the *solvus* (the lower end of the single-bcc field directly below the solidus), and their difference, the *single-bcc window*. We also calculated *T*~0~(bcc/hcp), the temperature below which hcp has a lower Gibbs energy than bcc at the composition of the alloy. Below *T*~0~ a diffusionless transformation of bcc to hcp is possible.

## 2.6 Test data

**As-cast alloys.** Sixty-two alloys of the dataset of Borg et al. [@Borg2020] lie within the nine elements. Each observation was traced to its paper (DOI). For 20 alloys the label was also checked in the paper, a full text where available; the other 42 labels are those of the dataset. The class changed for five. For example, the two W-containing alloys listed as bcc + Laves have two bcc phases [@Wang2019W]. An alloy is *predicted single bcc* if its single-bcc window is at least 100 K wide.

**Heat-treated alloys.** The second set has 103 entries (alloy and temperature) for annealed or sintered alloys. Of these, 29 come from the compilation of Omprakash et al. [@Omprakash2026b] and 74 from papers read in full, among them the Ti–Ta–Zr and Ti–Nb–Zr series of Whitfield et al. [@Whitfield2020; @Whitfield2021]. Eleven entries are listed but not scored: the paper shows remaining segregation, the second phase formed on cooling or through oxygen and nitrogen, the anneal was too short, the observation contradicts a longer one or is undecided, or the entry is a duplicate. The 92 scored entries cover 51 alloys in 30 systems between 773 and 2073 K.

For the last 58 entries, inclusion rules were written and the labels were committed to the public version history before the benchmark was run on them. Fifty of these are scored, and for 43 no RHEA9 result of any kind existed.

Two scores are given. *Class*: single bcc or more than one phase. *Type*: for multiphase entries, every phase named in the observation (Laves, hcp, second bcc) must also be predicted.

# 3. Validation

## 3.1 Binaries

The merged database reproduces all 36 binary source files. On a grid of 25 compositions and 21 temperatures from 500 to 3500 K per system (18 900 points) no phase set differs, and the largest difference in Gibbs energy is 0 J/mol. The merged phases, estimated endmembers and ternary parameters therefore do not disturb any binary, and the experimental support of each assessment carries over. For Cr–Hf, Cr–Ti and W–Zr the reference is the harmonised file.

## 3.2 Ternary tie-lines

**Table 3.** Measured phase sets reproduced, and rms error of the phase compositions (at.%). The parameters were fitted to, or taken from, these data, so this is not an independent test.

| | binaries before the V–Zr change | RHEA9 |
|---|---|---|
| Nb–V–Zr, 1473 K [@Sun2024] | 0/11, 7.6 | 9/11, 2.3 |
| Ti–V–Zr, 1073 K [@Cui2016] | 2/6, 11.9 | 5/6, 4.6 |
| Ti–V–Zr, 1273 K [@Cui2016] | 4/8, 11.6 | 6/8, 6.4 |

## 3.3 As-cast alloys

**Table 4.** As-cast alloys (62; 49 single bcc, 13 multiphase). Intervals are 95 % Wilson intervals.

| prediction | accuracy | multiphase found | false alarms | balanced accuracy | MCC |
|----------------|--------------|--------|-------|--------|-----|
| always single bcc | 0.79 (0.67–0.87) | 0/13 | 0/49 | 0.50 | – |
| window < 100 K | 0.85 (0.75–0.92) | 4/13 | 0/49 | 0.65 | 0.51 |
| window < 100 K or *T*~0~ > 600 K | 0.92 (0.82–0.97) | 8/13 | 0/49 | 0.81 | 0.75 |

The equilibrium rule never rejects an alloy that is single bcc, and it finds the alloys whose second phase is stable up to the solidus: two with C15 Laves and two with a second bcc phase. In all four the type of the phase is right. (CrNbTaTi is disputed: Coury et al. [@Coury2018] report single bcc as cast, Gupta et al. [@Gupta2024] bcc and C15.) Because most alloys are single bcc, however, the accuracy is only slightly above that of always predicting bcc.

All nine misses have a documented origin that an equilibrium calculation cannot describe:

- **Martensite (4).** HfTiZr and three Hf–Ta–Ti–Zr alloys contain hcp that forms from bcc without diffusion on cooling [@Huang2017].
- **Solidification segregation (4).** MoNbTaTiZr [@Todai2017; @WangXu2017], TaTiZr and two Nb–Ta–Ti–Zr alloys show two or more bcc phases with the composition of dendrites and interdendritic regions.
- **A metastable phase (1).** HfNbTiVZr contains an unidentified phase that dissolves within 600 s at 573 K [@Fazakas2014].

The martensitic cases can still be found with the same database (Fig. 2). *T*~0~ is 675–1165 K for the four alloys with hcp and at most 445 K for the 49 single-bcc alloys. Adding the condition *T*~0~ > 600 K finds all four without a false alarm. The threshold was chosen after seeing these data; any value between 450 and 670 K gives the same result.

![**Fig. 2.** As-cast alloys with curated labels: the 60 alloys of the ML set taken from Borg et al. and 22 newer alloys (Section 3.6). Shaded: predicted multiphase, by the window rule (left) or the *T*~0~ rule (top). The search for *T*~0~ ends at 300 K.](figures/fig2_ascast_map.png){width=13cm}

## 3.4 Heat-treated alloys

**Table 5.** Heat-treated alloys, current database.

| entries | scored | class accuracy | always single bcc | single bcc kept | multiphase found | type right |
|---|---|---|---|---|---|---|
| all | 92 | 0.88 (0.80–0.93) | 0.55 | 49/51 | 32/41 | 17/41 |
| first 45 | 42 | 0.79 (0.64–0.88) | 0.36 | 14/15 | 19/27 | 10/27 |
| later 58, labels fixed first | 50 | 0.96 (0.87–0.99) | 0.72 | 35/36 | 13/14 | 7/14 |

Here the equilibrium calculation is tested on its own ground, and it is far better than always predicting bcc (MCC 0.76). Counting each of the 30 alloy systems once gives 0.89.

*How independent is this test?* No parameter was fitted to these alloys. However, misses among the first 45 entries prompted the checks of V–Zr and Hf–Nb, so these entries are partly development data; the V–Zr change alone raised their accuracy from 0.69 to 0.81. The later entries are a cleaner test. In the first run on them 47 of 50 were right, and 40 of the 43 for which no result had existed. One of the three misses, CrMoNbV at 1673 K, then prompted the check of Mo–V. That entry is right in Table 5 and no longer counts as blind. The change of Ti–W had the opposite effect and turned the borderline CrNbTiW into a miss. The later entries are also partly easy: 36 of the 50 belong to two ternary systems studied by one group.

Fig. 3 shows the errors against the distance from the calculated solvus. Of the 11 wrong entries, 4 lie within 35 K of it, which is within the numerical and thermodynamic uncertainty:

- HfNbTaTiZr at 1173 K is single bcc after 1000 h when protected from oxygen [@Poulain2024]; RHEA9 splits it into two bcc phases below 1208 K.
- The other three are Ti5Nb56Zr39 at 1173 K (solvus 1185 K), CrNbTiW at 1673 K (1651 K) and Ti~20~V~19~Cr~20~Nb~20~Ta~21~ at 1473 K (1451 K).

Four more are V–Ti–Cr–Nb–Mo alloys at 1473 K whose reported hcp phase [@Liang2025] is doubtful at this temperature. The remaining three are NbTiV2Zr, HfNbTiVZr and NbTiVZr (1273 K). The first two lack a V-rich Laves phase or a second bcc phase; in the third the separation of the bcc phase is underestimated.

![**Fig. 3.** Heat-treated alloys: heat-treatment temperature minus the calculated bcc solvus. The vertical spread within each row has no meaning.](figures/fig3_annealed.png){width=14cm}

Where phase compositions were measured, they can be compared directly (Table 6). In the Ti–Ta–Zr and Ti–Nb–Zr alloys the calculated compositions agree within 7 at.%, and the gaps are slightly too wide. None of these data were used in the database.

**Table 6.** Measured and calculated phase compositions (at.%).

| alloy, temperature | phase | measured | RHEA9 |
|--------------|--------|-------------|---------------|
| Ti45Ta25Zr30, 1173 K [@Whitfield2020] | Zr-rich bcc | Ti 46, Ta 21, Zr 33 | Ti 46.7, Ta 20.5, Zr 32.7 |
| | Ta-rich bcc | Ti 37, Ta 52, Zr 11 | Ti 31.9, Ta 58.9, Zr 9.2 |
| Ti5Nb40Zr55, 973 K [@Whitfield2021] | Zr-rich bcc | Ti 4.3, Nb 28.6, Zr 67.1 | Ti 6.0, Nb 24.5, Zr 69.5 |
| | Nb-rich bcc | Ti 4.8, Nb 82.7, Zr 12.5 | Ti 2.2, Nb 86.7, Zr 11.1 |

## 3.5 The type of the second phase, and what the V and W Laves phases cost

The type of the second phase is right in only 17 of 41 multiphase entries. There are two main reasons.

*Missing hcp (9 entries).* Five are Nb–Ti–V–Zr alloys. Their reported hcp regions contain 10–29 at.% Nb + V, and the anneals were above the transus of a Ti–Zr alloy with the same Ti:Zr ratio, so hcp cannot be an equilibrium phase of the four metals there. In three Nb–Ti–Zr entries the hcp is rich in oxygen and lies near grain boundaries [@Whitfield2021]. The ninth is nanocrystalline HfNbTaTiZr at 1073 K [@Schuh2018]. Oxygen and cooling are the likely origins, and the database contains no oxygen.

*Missing Laves phases (8 entries).* Laves phases with V or W are not stable enough. C15 is 2.9–3.5 kJ/mol of atoms short of stability in the CrTaVW alloys [@Waseem2018] at 1773 K, 3.8–4.1 in CrMoNbV [@Feng2021] at 1373–1473 K, and 1.1–1.6 in HfNbTiVZr (1173 K) and NbTiV2Zr (1473 K). The binary Laves phases ZrV~2~ and HfV~2~ are right, and lowering the binary endmembers would create false Laves phases in V–Nb and V–Ti. The missing stability is therefore a ternary effect, for which we lack data. DFT cannot supply it either: on the assessed Laves phases our PBE energies deviate by up to 9–11 kJ/mol of atoms, in both directions.

To see how much this weakness matters, we added artificial three-element C15 interactions that leave all binaries unchanged, and rescored both sets (Table 7). Their sizes were chosen by hand to close the known gaps, so the result is a best case, not a proposal.

**Table 7.** Trial variants with more stable (Cr,V)~2~(Nb,Ta), (Cr,W)~2~(Nb,Ta) and V~2~(Zr,Hf,Nb,Ti) Laves phases.

| | RHEA9 | medium | strong |
|------------------------|--------|--------|--------|
| heat-treated: class accuracy | 0.88 (81/92) | 0.89 (82/92) | 0.90 (83/92) |
| heat-treated: type right | 17/41 | 21/41 | 25/41 |
| heat-treated: single bcc kept | 49/51 | 49/51 | 48/51 |
| as cast, 82 curated alloys: MCC of window or *T*~0~ rule | 0.61 | 0.61 | 0.61 |

The Laves phases limit mainly the type of the second phase, which could rise from 41 to about 61 %. The class accuracy hardly changes, and none of the 82 curated as-cast alloys changes class. The strong variant also forms Laves phases where none is observed, for example in single-bcc Ti~24~V~24~Cr~5~Nb~21~Ta~27~. Measured Laves compositions in V- and W-containing alloys would be needed for a real improvement.

## 3.6 Does machine learning improve the as-cast prediction?

We trained logistic regression and random forest models on 200 as-cast alloys: 60 from Borg et al., 118 from the compilation of Peivaste et al. [@Peivaste2023], and 22 from four recent papers. The features were the composition, empirical descriptors, and quantities from RHEA9, including *T*~0~ and a Scheil simulation. In the cross-validation all alloys of one element system stayed in the same fold. The scores refer to the 82 alloys of the first and third group, and are means over repeated cross-validation.

**Table 8.** Rules without training and the main trained models, on 82 as-cast alloys (26 multiphase).

| method | ROC AUC | balanced accuracy | MCC |
|------------------------|------|--------|------|
| RHEA9, window rule (AUC: solvus/solidus) | 0.68 | 0.65 | 0.48 |
| **RHEA9, window or *T*~0~ rule** | – | **0.73** | **0.61** |
| logistic regression, RHEA9 features | 0.79 | 0.68 | 0.40 |
| random forest, RHEA9 features | 0.72 | 0.65 | 0.44 |
| logistic regression, composition | 0.59 | 0.61 | 0.23 |
| logistic regression, empirical descriptors | 0.42 | 0.44 | −0.11 |

No trained model reaches the MCC of the simple rule. The best AUC difference to RHEA9 alone is +0.15 (95 % bootstrap interval +0.03 to +0.27), but it depends on yes/no features (which phase appears first below the solidus) that flip with small changes of the database, and it is not significant without the five doubtful alloys (AUC 0.81 against 0.76). The empirical descriptors do not transfer between the data sources.

On the 22 newer alloys, which were added after the rules had been fixed, the window rule finds 5 of 14 multiphase alloys, all with the right phase, and gives no false alarm on 8 single-bcc alloys. These alloys belong to only four composition series.

# 4. Discussion

*[Plan]*

- **What the database can be used for:** whether an alloy can be single bcc below the solidus, solvus temperatures to about ±60–100 K, and bcc phase separation. Not reliable: the type of the second phase in V- and W-containing alloys, and hcp in contaminated alloys.
- **As cast is not equilibrium:** Table 4 against Table 5. *T*~0~ as a cheap addition.
- **DFT as a detector of bad binaries:** what worked (the five systems of Table 2) and what did not (Hf and Zr binaries, Laves phases, reference state of Ti).
- **Independence of the tests:** repeat the points of Section 3.4 openly.
- **Comparison with other databases.** The authors have no access to a commercial database, so only published calculations can be compared:
  - HfNbTaTiZr: Ding et al. [@Ding2025] give a bcc solvus of 1303 K, RHEA9 1208 K. The alloy is single bcc at 1173 K [@Poulain2024], so both are too high, RHEA9 by less.
  - HfNbTaTiWZr: Wang et al. [@Wang2019W] calculate with the commercial TCHEA1 that the bcc phase separates below 2013 K. In RHEA9 it does so from the solidus, 2052 K. Both databases thus agree on two bcc phases, as observed.
- **Limitations:**
  - most ternaries are extrapolated;
  - 83 estimated Laves endmembers;
  - large negative excess entropies in Mo–V and Ti–W; negative total mixing entropy in W-rich Ti–W;
  - V–W uncertain by ±2.5 kJ/mol;
  - no Al, no interstitials, no B2 order;
  - NbVZr comes out as 100 % Laves at 1373 K, where 72 % is measured [@Li2021].

# 5. Conclusions

*[Plan: four or five sentences that answer the three questions of Section 1.]*

# Data and code availability

The database (TDB), the source and provenance of every parameter, the build scripts, both test sets with labels and references, and all results are in the repository RHEAs_CALPHAD. The database and data are under CC BY 4.0, the scripts under the MIT licence. **[check: tag a version and add a DOI, e.g. Zenodo]**

# Declarations

**[To be completed by the authors: author contributions, funding, competing interests, acknowledgements, and the declaration on the use of generative AI that Elsevier journals ask for.]**

# References
