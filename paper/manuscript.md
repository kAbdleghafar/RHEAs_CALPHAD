---
title: "RHEA9-SGTE: an open CALPHAD database for refractory high-entropy alloys of Cr, Hf, Mo, Nb, Ta, Ti, V, W and Zr, tested against as-cast and annealed alloys, with a first extension to Al"
author: "[authors and affiliations: to be completed]"
bibliography: references.bib
csl: elsevier-with-titles.csl
link-citations: true
---

> **Draft.** All sections are written, including the extension with Al; the declarations are partly missing.
> Numbers come from the result files of the repository; `numbers.txt` recomputes the main scores. Open points are marked **[check]**.

# Abstract

Phase predictions for refractory high-entropy alloys usually rely on commercial databases, whose parameters cannot be inspected or corrected. We present RHEA9-SGTE, an open CALPHAD database for Cr, Hf, Mo, Nb, Ta, Ti, V, W and Zr, and a first extension to Al. RHEA9 covers the liquid, seven solid phases, all 36 binary and four ternary systems. A script builds it from published assessments, records the source of every parameter, and reproduces every binary description. Density functional theory exposed five binaries with a doubtful bcc mixing enthalpy, which their phase diagrams hardly show; we corrected them. No parameter was fitted to the test alloys, although early misses prompted some changes. For 92 heat-treated states, the database predicts correctly in 89 % whether the alloy is single-phase bcc (always assuming so: 55 %); of 43 states first calculated after their labels had been fixed, 40 are right. The type of the second phase is right in only 18 of 41 multiphase states. As cast, the database is right for 85 % of 62 alloys (always assuming single bcc: 79 %). The extension with Al is not yet reliable. It answers the single-bcc question correctly for 73 % of 108 heat-treated states (always answering no: 64 %, not significantly less), but only for 61 % when they were first calculated, and it finds the B2 phase in 3 of 22 states. All files are openly available.

**Keywords:** CALPHAD; refractory high-entropy alloys; thermodynamic database; open data; phase stability; aluminium; B2 order

# 1. Introduction

Alloys of several refractory metals in similar amounts, known as refractory high-entropy or complex concentrated alloys, are studied as structural materials for temperatures at which nickel superalloys lose their strength [@Senkov2010; @Miracle2017; @Senkov2018]. Most of them solidify as a disordered bcc phase, but this phase is often not stable at the temperatures of use. HfNbTaTiZr, one of the most studied examples, can decompose during annealing [@Schuh2018; @Poulain2024], and alloys with Cr, V or Zr can form Laves phases [@Senkov2018]. The design of such an alloy starts with two questions: which phases are stable, and at which temperature the single bcc phase ends. Properties of the bcc phase can be screened with density functional theory (DFT) and machine learning [@Abdelghafar2026], but the results apply only where this phase forms.

These questions are usually answered with the CALPHAD method, which describes the Gibbs energy of every phase and extrapolates it from binary and ternary systems to alloys with more elements [@Lukas2007; @Senkov2015]. The databases made for high-entropy alloys, such as TCHEA [@Mao2017], are commercial. Their users cannot inspect, correct or redistribute the parameters, nor always publish the data calculated with them [@Liu2024npj].

The parts of an open alternative exist. The SGTE has published its collection of binary datasets under an open licence [@Hallstedt2025], pycalphad provides an open solver [@Otis2017], ORCHID collects literature data on phase equilibria and calculated diagrams of many binaries [@Arroyave2026], and the browser tool GibbScope calculates the binaries of the SGTE collection [@Ramachandran2026]. Assessments of single ternaries and of some multicomponent systems have appeared, such as Ti–Mo–Nb–Ta–Zr [@Marker2018], Ti–Hf–Zr–Nb–Ta [@Ding2025] and, from first principles and for bcc only, Cr–Ta–V–W [@Sun2025WTaCrV]. Open databases for steels, nickel and aluminium alloys lack at least one of the metals [@MatCalc], or, as that of the COST 507 action [@Ansara1998], have bcc interactions for fewer than half of the pairs. Liu et al. [@Liu2024npj] combined assessments of the same nine elements to train machine-learning models; they state that a high-accuracy database was not their goal, and it is not part of the article.

For all nine elements we know of one open set of databases, RAPTOR by Omprakash et al. [@Omprakash2026a; @Omprakash2026b]. Its solid solutions rest on mixing enthalpies from DFT, and its ordered compounds on DFT energies at 0 K. This approach needs no measurements and works for any system. In return it has no liquid phase and no high-temperature hexagonal Laves phases, and by the authors' estimate its miscibility temperatures are typically within 300 K of the measured ones.

We know of no open database for these nine elements that keeps the accuracy of the assessed binaries, gives the source of every parameter, and has been tested against measured phases of multicomponent alloys. RHEA9-SGTE, presented here, is meant to fill this gap. We ask three questions:

1. Can the published binary assessments be merged into one database without changing any of them?
2. Which of them are doubtful when they are judged on evidence about the binary itself?
3. How well does the result predict the phases of real alloys, both as cast and after heat treatment?

Many alloys of technical interest also contain Al, which lowers the density and forms the ordered B2 phase; a fine mixture of bcc and B2 is the structure of the refractory superalloys [@Whitfield2021J; @Soni2020]. The databases for such alloys that we know are commercial or were built on a commercial one [@Mueller2020]. We add a first extension to Al, RHEA10-SGTE, and test it in the same way. It is kept in a separate file, because its predictions are less reliable (73 against 89 % for the single-bcc question).

Details of the parameters, the test data and the individual results are given in the Supplementary material (sections, tables and figures numbered with S). The databases, the scripts that build them, and the test sets with their references are openly available.

# 2. Methods

## 2.1 Sources and selection of the binaries

RHEA9-SGTE describes the liquid and seven solid phases (bcc, hcp, fcc, the C14, C15 and C36 Laves phases, and ω) of the system Cr–Hf–Mo–Nb–Ta–Ti–V–W–Zr. Its basis is the SGTE collection of binary datasets [@Hallstedt2025], which is published under CC BY 4.0 and uses the SGTE unary data [@Dinsdale1991]. Where the collection has several assessments of one system, we took the Landolt–Börnstein ("LB") selection if there is one, because these datasets share the same unary functions, phase names and Laves convention. We departed from this default only for the reasons given in Sections 2.2 to 2.4. The 36 binaries (Table 1) are of four kinds:

- 27 taken unchanged from the SGTE collection;
- 3 from the same collection with the Laves phases put on a common convention (Section 2.2);
- 2 transcribed from recent publications (V–Zr and Ti–W);
- 4 refitted in this work (Mo–Ta, Mo–Ti, Mo–V and V–W).

Solution phases are described with Redlich–Kister polynomials, and the binaries are extrapolated to higher-order systems by the Muggianu method [@Muggianu1975]. Bcc is modelled as disordered; B2 order is included only in the extension with Al (Section 2.7).

**Table 1.** Binary descriptions in RHEA9-SGTE. H: Laves phases harmonized; T: transcribed here; R: refitted here.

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

The Laves phases are described as (A,B)~2~(A,B)~1~. All sources must treat the pure endmembers alike; we adopted the convention of the LB datasets, *G*(*i*:*i*) = 3 *G*~*i*~^SER^ + 15 kJ per mole of formula units, and adapted Cr–Hf, Cr–Ti and W–Zr to it with little change of their diagrams (Section S1). Of the 155 endmembers of the merged C15, C14 and C36 phases, 83 have no source. The mixed ones, for pairs without such a Laves phase, are set to 2 *G*~*i*~^SER^ + *G*~*j*~^SER^ + 60 kJ. Values of +45 kJ and above reproduce all 36 binaries, whereas smaller ones make false Laves phases stable. The results depend little on this choice. With +45 or +90 kJ the phase boundaries of 33 cast alloys with Cr, V or W move by at most 34 K. Of the 92 heat-treated entries of Section 2.6, two change their phases with +45 kJ and none with +90 kJ.

## 2.3 Which binaries were changed, and why

The phase diagram of an isomorphous binary hardly constrains its bcc mixing energy, but this energy decides whether a multicomponent bcc phase separates. We compared the bcc mixing enthalpy of all 36 binaries at *x* = 0.5 with DFT values for random bcc alloys: the special-quasirandom-structure [@Zunger1990] data of Bokas et al. [@Bokas2021], as distributed with the code of Omprakash et al. [@Omprakash2026a], and, for Hf–Mo–Nb–Ta–Ti–Zr, the 252 cells of our earlier study of elastic constants [@Abdelghafar2026] (PBEsol; total energies from its data record [@Abdelghafar2026data]). Fig. 1 shows the result.

![**Fig. 1.** Bcc mixing enthalpy of the 36 binaries at *x* = 0.5: RHEA9 against the DFT data of Bokas et al. [@Bokas2021]. Open symbols: the assessments before the five changes of Table 2. For Mo–V and V–W the enthalpy was taken from DFT, so their agreement is not a test.](figures/fig1_dft_parity.png){width=11cm}

DFT was used to find doubtful binaries, not to overrule measurements. We followed three rules:

1. A binary is changed only on evidence about that binary (phase diagram, thermochemistry, DFT), not to improve the score on multicomponent alloys.
2. DFT may propose an enthalpy, but the phase equilibria decide.
3. A ternary parameter must not compensate for an error in a binary.

Several checks were started because a multicomponent alloy was predicted wrongly (V–Zr, Hf–Nb and Mo–V). The decision was then made on the lower-order data. Section 4.4 discusses what this means for the benchmark.

**Table 2.** Binaries changed because of their bcc mixing energy. ΔH and S are the bcc mixing enthalpy and mixing entropy at *x* = 0.5 (the ideal S is 5.8 J/mol/K). Temperature-dependent interactions in J/mol, T in K.

| System | bcc interaction | ΔH before → now (kJ/mol) | DFT (kJ/mol) | S left (J/mol/K) | fitted to |
|--------|----------------|-----------|---------|---------|----------------------|
| Mo–Ti | L0 = −32421 + 6.99 T; L1 = −12930 | +0.5 → −8.1 | −7 to −9 ^a^ | 4.0 | DFT; median phase boundaries of eight assessments (rms 9 K) |
| Mo–Ta | L0 = −44707 + 3.01 T; L1 = +3886 | −4.8 → −11.2 | −10.9 to −15.6 | 5.0 | DFT; excess Gibbs energy at 1200 K; median liquidus and solidus (rms 13 K) |
| Mo–V | L0 = −37600 + 21.02 T | +4.8 → −9.4 | −9.1 to −9.8 | 0.5 | DFT; solidus and liquidus of Rudy [@Rudy1969] (rms 12 and 12 K) |
| V–W | L0 = −24900 + 11.94 T | +4.5 → −6.2 | −6.2 | 2.8 | DFT; solidus of Rudy [@Rudy1969] (rms 15 K) |
| Ti–W | Spitaler, Romaner [@Spitaler2025] | +1.1 → −3.6 | −4.1 ^b^ | 0.6 | published assessment |

^a^ Relative to a fitted bcc Ti reference. The data of Bokas et al. give −14.1 kJ/mol relative to ideal bcc Ti (Section S2).
^b^ Ångqvist et al. [@Angqvist2019], corrected to real bcc Ti.

Fig. 2 compares the diagrams with those of the earlier assessments and with the data. The earlier assessments meet the measured solidus with rms errors of 20 K (Mo–V), 57 K (V–W) and 23 K (Ti–W), RHEA9 with 12, 15 and 29 K. The mixing enthalpies behind these similar errors differ by 5 to 14 kJ/mol and have opposite signs, so the melting data alone could not reveal the problem.

![**Fig. 2.** The five binaries of Table 2, calculated with RHEA9 and with the assessments used before [@Saunders1998; @Kaufman1991; @Bratberg2002; @Bratberg2005; @Jonsson1996]. Measured points: Rudy [@Rudy1969]; the solidus is the temperature of incipient melting. For Mo–Ti and Mo–Ta the symbols are not measurements but the median and range of the boundaries calculated from eight and six published assessments.](figures/fig2_binaries.png){width=16cm}

Section S2 gives the evidence for each system. Users of the database should know the following:

- For **Mo–Ta** and **Mo–Ti** the refits follow the phase boundaries of published assessments, not raw data.
- For **Mo–V**, a bcc miscibility gap reported below 1124 K [@Yang2021] was not fitted, because we read the two compositions as casting segregation. The entropy term is large and rests on the measured freezing range [@Rudy1969] alone.
- For **V–W**, the assessment used before [@Bratberg2005] has a positive mixing enthalpy, whereas all first-principles studies we found give a negative one, e.g. [@Muzyk2011]. Our bcc Gibbs energy is uncertain by about ±2.5 kJ/mol at 1473 K.
- For **Ti–W**, the older assessment [@Jonsson1996] and the new one [@Spitaler2025] reproduce the measured bcc gap about equally well, but only the latter agrees with DFT (rms 0.8 against 4.9 kJ/mol). Its mixing entropy becomes negative in W-rich alloys, which is doubtful.

All our DFT calculations were done with Quantum ESPRESSO [@Giannozzi2017] and datasets of the PSlibrary [@DalCorso2014]. The 252 bcc cells were not calculated for this work but taken from our earlier study [@Abdelghafar2026; @Abdelghafar2026data]. The settings, and those of the new calculations for Laves phases and Al alloys, are given in Sections S2 and S10.

Over all 36 systems the changes lower the rms difference to DFT from 6.6 to 5.2 kJ/mol. This is partly by construction, because DFT values were used in the four refits. The largest remaining outliers are Cr–Zr and V–Zr, where neither experiment nor DFT constrains the value well. For the Hf and Zr binaries of the six-element subset, shifting the bcc enthalpy to DFT contradicts measured diagrams, so it was not adopted.

Three further systems were changed on phase-equilibrium evidence: for Hf–Nb, Ghosh et al. [@Ghosh2002] replaces Fernández Guillermet [@Guillermet1996]; for V–Zr, Cui et al. [@Cui2016] replaces Servant [@Servant2005]; and for Cr–Ti, Flores et al. [@Flores2024] replaces Saunders [@Saunders1998].

## 2.4 Ternary parameters

Published ternary parameters belong to the binaries they were fitted on. We tested each candidate on the RHEA9 binaries and adopted 29 parameters in four systems (Section S3):

- **Ti–Mo–Ta:** +20 kJ/mol in bcc, from the ternary excess in DFT and the absence of a bcc gap at 873 K [@Nikitin1971].
- **Ti–V–Zr:** +26 kJ/mol in bcc and +13 kJ/mol in the liquid, fitted to data of Cui et al. [@Cui2016], and one C15 endmember.
- **Nb–V–Zr:** 23 C14 and C15 parameters of Sun et al. [@Sun2024].
- **Cr–Nb–V:** −60 kJ per mole of formula units between Cr and V in (Cr,V)~2~Nb, fitted to five C15–bcc tie-lines at 1623 K [@Takasugi1995; @Luiz2026]. The need for it was shown by the tests of Section 3.5, which were not used in the fit.

Published parameters for Ti–Mo–Ta and Ti–Nb–Ta [@Marker2018] were rejected. That for Ti–Mo–Ta opens a false bcc gap on our binaries, and that for Ti–Nb–Ta failed for the same reason. All other ternaries are extrapolated.

## 2.5 Calculations

Equilibria were calculated with pycalphad [@Otis2017]. In five- and six-component alloys a single minimization can miss a second bcc phase. We repeated each calculation, adding every phase composition found so far, at any temperature, as a starting point, and kept the lowest Gibbs energy until nothing improved. Temperatures were scanned in steps of 50 K, and phase boundaries were refined by bisection to 5 K. A phase counts as present if its molar fraction is at least 0.1 %. The remaining numerical uncertainty is about ±35 K for a solvus near the top of a miscibility gap.

For each alloy we report the solidus, the *solvus* (the lower end of the single-bcc field directly below the solidus), and their difference, the *single-bcc window*. We also calculated *T*~0~(bcc/hcp), the temperature below which hcp has a lower Gibbs energy than bcc at the composition of the alloy. Below *T*~0~ a diffusionless transformation of bcc to hcp is possible.

## 2.6 Test data

**As-cast alloys.** Sixty-two alloys of the dataset of Borg et al. [@Borg2020] lie within the nine elements. Each observation was traced to its paper. For 20 alloys, among them all 13 multiphase ones, the label was also checked in the paper, and the class changed for five. The other 42 labels, all single bcc, are those of the dataset, so a second phase overlooked there would go unnoticed here. An alloy is *predicted single bcc* if its single-bcc window is at least 100 K wide. Any limit up to 200 K gives the same scores.

**Heat-treated alloys.** The second set has 103 entries (alloy and temperature) for annealed or sintered alloys: 29 from the compilation of Omprakash et al. [@Omprakash2026b] and 74 from papers read in full, among them the Ti–Ta–Zr and Ti–Nb–Zr series of Whitfield et al. [@Whitfield2020; @Whitfield2021]. Eleven are listed but not scored, for example because the anneal was too short or the second phase formed on cooling (Section S4). The 92 scored entries cover 51 alloys in 30 systems between 773 and 2073 K.

For the last 58 entries, inclusion rules were written and the labels were committed to the version history of the repository before the benchmark was run on them. Fifty of these are scored, and for 43 no RHEA9 result of any kind existed.

Two scores are given. *Class*: single bcc or more than one phase. *Type*: for multiphase entries, every phase named in the observation (Laves, hcp, second bcc) must also be predicted.

## 2.7 Extension with aluminium

RHEA10-SGTE keeps all 521 parameters of RHEA9 and adds 1471, of which 382 are estimates. Its construction is described in Section S10. Without Al it gives the same result as RHEA9 from 900 to 2700 K, but below about 880 K it forms a false compound in Nb–Ti, which also appears in Nb–Ti alloys with up to 3 at.% Al (Section S10). RHEA9 must therefore be used for alloys without Al.

*Binaries and ternary systems.* The nine Al binaries come from the SGTE collection: Al–Cr [@Witusiewicz2015], Al–Hf [@Wang2002AlHf], Al–Mo [@Cupid2010], Al–Nb [@Witusiewicz2009], Al–Ta [@Witusiewicz2010], Al–Ti [@Witusiewicz2008], Al–V [@Berche2018], Al–W [@Wang2017AlW] and Al–Zr [@Long2020]. One was changed: the assessed Al–Ta has almost no bcc mixing enthalpy, whereas DFT gives −14.0 kJ/mol. Ten ternary systems have parameters of their own. Nine follow published assessments: Al–Cr–Nb [@He2010], Al–Cr–Ta [@Xia2024], Al–Cr–Ti [@Witusiewicz2015], Al–Mo–Ti [@Witusiewicz2018], Al–Mo–Zr [@Chen2026], Al–Nb–Ti [@Witusiewicz2009], Al–Nb–Zr [@Ye2026], Al–Ta–Ti [@Witusiewicz2011] and Al–Ti–Zr [@Wang2020AlTiZr]. Their terms were converted to our binaries, and in Al–Nb–Zr, Al–Mo–Zr and Al–Ti–Zr a few were refitted. For Al–V–Zr two terms were fitted to 16 annealed alloys [@Giesselmann2025]. Al–Ta–Zr is an estimate by analogy.

*B2 order.* Bcc has two sublattices, and the ordering energy is added to the disordered description [@Ansara1997]. The ordering terms come from the assessments, except those of Al–Hf and Al–Zr, which are estimates, and those of Al–Nb–Ti, where two terms were fitted to 18 measured ordering temperatures, mainly from [@Distl2022; @Das2003].

*Versions and tests.* No parameter was fitted to alloys with four or more elements. However, the misses in one test set decided what was added next, and the extension went through eleven versions. Each new test set was calculated only after the current version had been committed to the version history. We report two scores for every set: that of the version with which it was first calculated, which is blind, and that of the final version 11, which is not (except for the last set, for which the two are the same). There are seven sets with 108 heat-treated states of 84 alloys. A phase counts from 1 mol% on, and an alloy that consists only of B2 is a single-phase alloy.

*Search for the equilibrium.* With about 50 phases, a single minimization can miss a stable phase. All results of version 11 were calculated with a search that tests every phase against the chemical potentials of the solution and repeats the minimization until no phase has a driving force above 0.1 J/mol of atoms (Section S10). For RHEA9, the same test found no more stable state for any of the 103 heat-treated states.

## 2.8 Use of generative AI in the work

The AI assistant Claude Code (Anthropic; **[check: model versions and period of use]**) was used in the research itself, under the direction of the authors. It wrote and ran the scripts that merge the database, fit parameters, calculate equilibria, score the tests and draw the figures, and it prepared, ran and evaluated the DFT calculations that are new in this work. It also searched the literature and transcribed parameters, measured data and phase labels from the publications. No value was taken from the assistant itself: every parameter and every label is stored with its source, or with the script and the data from which it was fitted or estimated. The scripts, the values used and the results are in the public repository, and the scripts run without the assistant. **[check: the authors state here which parts they checked themselves, for example labels against the papers, or a repeated calculation.]**

# 3. Validation

## 3.1 Binaries and ternary tie-lines

The merged database reproduces all 36 binary source files. On a grid of 25 compositions and 21 temperatures from 500 to 3500 K per system (18 900 points) no phase set differs, and the largest difference in Gibbs energy is 0 J/mol. The merged phases, estimated endmembers and ternary parameters do not disturb any binary. This verifies the merging, not the assessments: agreement with experiment is that of the source, and for the changed systems that of Section 2.3. For Cr–Hf, Cr–Ti and W–Zr the reference is the harmonized file.

RHEA9 gives 9 of 11 measured ternary phase sets for Nb–V–Zr and 11 of 14 for Ti–V–Zr (Table S1). This is not an independent test, because the parameters were fitted to, or taken from, these data.

## 3.2 As-cast alloys

**Table 3.** As-cast alloys (62; 49 single bcc, 13 multiphase). Intervals are 95 % Wilson intervals.

| prediction | accuracy | multiphase found | false alarms | balanced accuracy | MCC |
|----------------|--------------|----------|-------|--------|-----|
| always single bcc | 0.79 (0.67–0.87) | 0/13 | 0/49 | 0.50 | – |
| window < 100 K | 0.85 (0.75–0.92) | 4/13 | 0/49 | 0.65 | 0.51 |
| window < 100 K or *T*~0~ > 600 K | 0.92 (0.82–0.97) | 8/13 | 0/49 | 0.81 | 0.75 |

The equilibrium rule never rejects an alloy that is single bcc, and it finds the four alloys whose second phase is stable up to the solidus, with the right type of phase. (One of them, CrNbTaTi, is disputed [@Coury2018; @Gupta2024].) Because 49 of the 62 alloys are single bcc, the accuracy of 0.85 is not far above the 0.79 of always predicting bcc.

All nine misses are single bcc in the calculation. The papers attribute the additional phases to processes that an equilibrium calculation cannot describe:

- **Martensite (4).** HfTiZr and three Hf–Ta–Ti–Zr alloys contain hcp that forms from bcc without diffusion on cooling [@Huang2017].
- **Solidification segregation (4).** MoNbTaTiZr [@Todai2017; @WangXu2017], TaTiZr and two Nb–Ta–Ti–Zr alloys show two or more bcc phases with the composition of dendrites and interdendritic regions.
- **A metastable phase (1).** HfNbTiVZr contains an unidentified phase that dissolves within 600 s at 573 K [@Fazakas2014].

The martensitic cases can still be found with the same database (Fig. 3). *T*~0~ is 675–1165 K for the four alloys with hcp and at most 445 K for the 49 single-bcc alloys. Adding the condition *T*~0~ > 600 K finds all four without a false alarm. The threshold was chosen after seeing these data; any value between 450 and 670 K gives the same result.

![**Fig. 3.** As-cast alloys with curated labels: the 60 alloys of the ML set taken from Borg et al. and 22 newer alloys (Section 3.6). Shaded: predicted multiphase, by the window rule (left) or the *T*~0~ rule (top). The search for *T*~0~ ends at 300 K.](figures/fig3_ascast_map.png){width=13cm}

## 3.3 Heat-treated alloys

**Table 4.** Heat-treated alloys, current database.

| entries | scored | class accuracy | always single bcc | single bcc kept | multiphase found | type right |
|---|---|---|---|---|---|---|
| all | 92 | 0.89 (0.81–0.94) | 0.55 | 49/51 | 33/41 | 18/41 |
| first 45 | 42 | 0.79 (0.64–0.88) | 0.36 | 14/15 | 19/27 | 10/27 |
| later 58, labels fixed first | 50 | 0.98 (0.90–1.00) | 0.72 | 35/36 | 14/14 | 8/14 |

Long anneals come closer to equilibrium than casting, and here the calculation is right for 89 % of the entries, against 55 % for always predicting bcc (MCC 0.78). If whole alloy systems are resampled instead of single entries, because alloys of one system tend to be right or wrong together, the 95 % interval of the accuracy widens to 0.77–0.97, and the advantage over always predicting bcc is +0.22 to +0.49.

Misses among the first 45 entries prompted the checks of V–Zr and Hf–Nb, so these entries are partly development data. The later entries are a cleaner test. In the first run on them 47 of 50 were right, and 40 of the 43 for which no result had existed. Many of them are easy, however: 36 of the 50 belong to two ternary systems studied by one group (Section S5).

Fig. 4 shows the errors against the distance from the calculated solvus. Of the 10 wrong entries, 3 lie within 35 K of it, which is within the uncertainty. Four are V–Ti–Cr–Nb–Mo alloys whose reported hcp phase [@Liang2025] is doubtful at 1473 K. The remaining three are NbTiV2Zr, HfNbTiVZr and NbTiVZr, in which a Laves phase or a second bcc phase is missing.

![**Fig. 4.** Heat-treated alloys: heat-treatment temperature minus the calculated bcc solvus. The vertical spread within each row has no meaning.](figures/fig4_annealed.png){width=14cm}

For twelve alloys annealed at several temperatures the solvus is known within limits, which are 100 to 500 K apart. The calculated solvus lies between the limits for nine of them; the others are off by at least 12 K (Ti5Nb56Zr39), 35 K (HfNbTaTiZr) and 109 K (NbTiVZr). Where the compositions of two bcc phases were measured, in Ti–Ta–Zr and Ti–Nb–Zr [@Whitfield2020; @Whitfield2021], the calculated ones agree within 7 at.% (Table S2).

## 3.4 The type of the second phase

The type of the second phase is right in only 18 of 41 multiphase entries. There are two main reasons (Section S6).

*Missing hcp (9 entries).* The reported hcp phase is probably caused by oxygen or by cooling: in some alloys it is rich in oxygen [@Whitfield2021], in others it is reported at temperatures at which the four metals alone cannot form it. The database contains no oxygen.

*Missing Laves phases (7 entries).* Laves phases with V or W are 1.0 to 3.5 kJ/mol of atoms short of stability, for example in CrTaVW [@Waseem2018], CrMoNbV [@Feng2021] and HfNbTiVZr. The binary Laves phases ZrV~2~ and HfV~2~ are right, and lowering the binary endmembers would create false Laves phases in V–Nb and V–Ti. The missing stability is thus a ternary effect. For Cr–Nb–V, measured tie-lines allowed us to fit it (Section 2.4); for the other systems we lack data. DFT cannot supply it: on the assessed Laves phases our DFT energies deviate by up to 9–11 kJ/mol of atoms.

Trials with artificial ternary interactions, chosen by hand to close the known gaps, show the most that could be gained: the type of the second phase would be right in 25 instead of 18 of 41 entries, and the class in 83 instead of 82 of 92 (Table S3).

## 3.5 Melting temperatures and the first phase to solidify

*Melting temperatures.* We compared the calculated solidus and liquidus with the few measured melting temperatures of alloys of three or more of the nine elements (Section S7, Table S4 and Fig. S1). None of them was used in building the database. The calculated solidus is mostly too low. In Nb–Ti–Zr [@Mikheev1961] it is right up to about 15 at.% Nb and then falls below the measured values by up to 150 K; the mean deviation of 54 alloys is −58 K (rms 79 K). Eight commercial alloys [@Schmidt1963Nb; @Schmidt1963Ta] and HfNbTiVZr [@Feuerbacher2018] show the same tendency, with one doubtful exception. The only reliable liquidus temperature, that of MoNbTaWZr [@Wang2016ESL], lies 162 K below the calculated one. We did not adjust the database, because one old map of the solidus is not enough evidence.

*First phase to solidify.* Two recent papers report which phase solidifies first in arc-melted alloys of Cr–Nb–Ta [@Silveira2026] and Cr–Nb–V [@Luiz2026]. The labels and the scoring rules were written down before the calculation (Section S8, Table S5). In Cr–Nb–Ta all 15 ternary alloys are right without any ternary parameter. In Cr–Nb–V the extrapolation was right in 16 of 23: the calculated Laves field ended at about 14 at.% V, while Laves phases solidify first up to 35 at.% V (Fig. 5). This prompted the ternary parameter of Section 2.4. The parameter was fitted to tie-lines at 1623 K, so these alloys show how far it carries, although they are no longer an independent test. The number of cast Cr–Nb–V alloys correctly predicted as single bcc or not rises from 16 to 21 of 23, but the number with the right first phase stays at 16. In the section at 1273 K, 56 of 58 alloys with C15 are now right instead of 34. In the section at 1173 K, only 4 of 29 single-bcc alloys are right instead of 22, but this section also disagrees with alloys annealed at 1123 K (Section S8).

![**Fig. 5.** First phase to solidify in (a) Cr–Nb–Ta [@Silveira2026] and (b) Cr–Nb–V [@Luiz2026]. Symbols: observed. Shaded: composition range in which RHEA9 calculates a Laves phase as the first solid, on a grid of 2.5 at.%, which causes the steps in the outline. Dashed: the same without the ternary parameter.](figures/fig5_primary_phase.png)

## 3.6 Does machine learning improve the as-cast prediction?

We also tested whether machine learning on as-cast data adds something to the thermodynamic prediction (Section S9). Logistic regression and random forest models were trained on 200 as-cast alloys and scored by cross-validation on the 82 with curated labels (26 multiphase). No trained model reaches the MCC of the simple rule, "window < 100 K or *T*~0~ > 600 K" (0.61, against 0.44 at best; Table S6). With so few multiphase alloys a small gain could not be detected, so this does not show that machine learning cannot help.

Of these 82 alloys, 22 were added after the rules had been fixed. On them the window rule is right in 13 cases (59 %, against 85 % for the 62 alloys of Section 3.2). It finds 5 of 14 multiphase alloys and gives no false alarm; five of the nine misses have a doubtful second phase. The *T*~0~ condition changes nothing here, so its ability to find martensite remains untested outside the alloys on which it was chosen.

## 3.7 Alloys with aluminium

**Ternary systems.** Extrapolation from the binaries fails: 57 of 248 measured phase sets are right. With the ternary terms 151 are right (Fig. 6a and Table S7). These data are largely those to which the assessments were fitted, so this is not an independent test. The systems in which the result stays poor are poor in the databases of the original authors as well.

![**Fig. 6.** Alloys with Al. (a) Share of the measured phase sets of nine ternary systems (Table S7) that is reproduced; the number of states is given in brackets. (b) Temperature at which bcc orders to B2. Of the alloys with two metals besides Al, those of Al–Nb–Ti (18 of 33) were used in the fit; the alloys with three or four metals [@Laube2020; @Laube2021; @Mueller2020; @Chen2019Acta; @Khanchych2025; @Radi2026] were not.](figures/fig6_aluminium.png){width=16cm}

**Single phase or not.** Table 5 shows the result for alloys with four or more elements. When the sets were first calculated, the database was no better than always answering "multiphase" (66 against 69 of 108 states). With version 11, 79 states are right (73 %; Matthews correlation coefficient, MCC, 0.44). This is less than for RHEA9 without Al (89 %, Section 3.3), and the lead over the fixed answer is not significant (*p* = 0.17, exact McNemar test). The states are not independent either: they come from 16 alloy systems, and resampling these gives a difference in accuracy of −0.10 to +0.33 (95 %). The gain is limited to alloys without Zr, where 31 of 39 states are right (always the more frequent answer: 20; *p* = 0.01, but these are only eight systems). With Zr there is no gain (48 of 69, against 49).

**Table 5.** Heat-treated alloys with Al and at least three other elements. Number of states that are right with the version first used and with the final version 11. Class: single-phase bcc or not; "fixed" always gives the more frequent answer of the set. Phase set: all phases right, for alloys not calculated before and where the source allows this decision. One series of [@Yurchenko2016] at three temperatures makes up about half of the sixth set.

| elements besides Al, source | states | class: fixed | class: first | class: final | phase set: first | phase set: final |
|--------------------------------|-------|-------|------|------|-------|-------|
| Nb, Ta, Zr, partly Ti [@Kozlik2026] | 26 | 16 | 14 | 17 | 10/26 | 12/26 |
| various, compiled in [@Borg2020] | 12 | 8 | 4 | 5 | – | – |
| Nb, Ta, Ti, Zr with Mo or V (superalloys) [@Whitfield2021E; @Soni2018] | 8 | 7 | 6 | 7 | 3/7 | 3/7 |
| Ti, Cr, Mo with Nb or Ta [@Laube2020; @Laube2021; @Laube2022; @Mueller2020; @Mann2022; @Khanchych2025; @Radi2026] | 26 | 14 | 16 | 22 | 12/28 | 15/28 |
| Nb, Ta, Ti, Zr, partly Mo (superalloys) [@Whitfield2021J; @Soni2020] | 6 | 6 | 4 | 6 | 2/6 | 3/6 |
| V or Mo with Zr, and others [@Yurchenko2016; @CasasLuna2025; @Kozlik2024; @Mann2023] | 18 | 14 | 13 | 13 | 2/14 | 2/14 |
| Ti, Zr with Ta or Nb [@Whitfield2020M; @Tang2022] | 12 | 8 | 9 | 9 | 7/12 | 7/12 |
| **all** | **108** | **69** | **66** | **79** | **36/93** | **42/93** |

**Do the ternary terms help?** Without them, 64 instead of 79 of the 108 states are right (*p* = 0.006). Part of this gain is not blind, because misses decided which systems were added; in the last two sets, calculated with nearly final versions, the terms raise the score from 14 to 22 of 30 (*p* = 0.04).

**Whole phase set.** Of 93 states, 42 have all phases right. Always answering "one disordered bcc phase" would be right in 36. RHEA10 cannot be used to predict which phases form. The last two sets were blind tests of nearly final versions: the first failed (2 of 14), and the second gave 7 of 12 but did not pass the criterion set beforehand (Section S11).

**B2 order.** RHEA10 finds B2 in only 3 of the 22 states that contain it, and gives no false alarm in 10 others. The ordering temperatures show the reason (Fig. 6b). They agree with the measurements for Al–Nb–Ti, to which they were fitted, and fairly well for Al–Mo–Ti and Al–Ta–Ti (mean absolute errors 82 and 68 K). In Al–Cr–Ti [@Kainuma2000] they are 280 K too high, and in ten alloys of Al with three or four metals they are on average 153 K too low.

**Comparison with a commercial database.** For 26 alloys with Al at 1673 K, Kozlík et al. [@Kozlik2026] list the phases calculated with TCHEA4 and TCHEA8. TCHEA8 answers the class question correctly in 25, TCHEA4 in 18 and RHEA10 in 17 cases; the whole phase set is right in 15, 8 and 12. RHEA10 was improved after its first result on these alloys (13 and 10), so its numbers are not blind.

The misses have three main causes (Section S11): Laves phases next to V, Mo and Zr are not stable enough, as in Section 3.4; in Al–Ta–Zr, for which we know of no measured phase diagram, the calculated Al–Zr compound removes the Zr too early; and the ordering energy of alloys rich in Mo or Ta is an extrapolation at low Al contents.

# 4. Discussion

## 4.1 Equilibrium, casting and what the database can answer

The database is the same in both test sets, yet it beats always guessing single bcc by 34 percentage points after heat treatment and by only 6 as cast. A cast alloy usually keeps the bcc phase in which it solidified, unless the second phase is already stable near the solidus, or forms without diffusion. This makes as-cast alloys, for which most data exist, a weak test of a thermodynamic database. We recommend heat-treated alloys for such tests, although far fewer data exist.

The condition *T*~0~ > 600 K finds the martensitic cast alloys at almost no cost, because it needs only the Gibbs energies of bcc and hcp at the alloy composition. But it rests on four alloys from two studies, all with Hf, Ti and Zr, and its threshold was chosen on them. It needs a test on further Hf–Ti–Zr-rich alloys. Table 6 summarizes which questions the database can answer, judged by the tests of Section 3.

**Table 6.** Reliability of RHEA9-SGTE, and of its extension RHEA10-SGTE where stated, for different questions.

| question | reliability | evidence |
|----------------------------|-------------|--------------------------------|
| Is the alloy single bcc at a given temperature? | good | 82 of 92 heat-treated entries; 63 of 70 if more than 100 K from the calculated solvus |
| At which temperature does the single bcc phase end? | fair | inside the measured limits for 9 of 12 alloys; the others are off by at least 12, 35 and 109 K |
| Which compositions do two bcc phases have? | good for Ti–Ta–Zr and Ti–Nb–Zr | within 7 at.% (Table S2) |
| Which second phase forms? | poor | 18 of 41; Laves phases with V or W are not stable enough, and hcp stabilized by oxygen is outside the model |
| At which temperature does the alloy begin to melt? | fair | solidus 58 K too low on average in Nb–Ti–Zr (rms 79 K), up to 150 K in Nb-rich alloys (Table S4) |
| At which temperature is it fully molten? | hardly tested | one reliable measurement, 162 K below the calculated liquidus |
| Which phase solidifies first? | good for Cr–Nb–Ta, poor for V-rich Cr–Nb–V | 15 of 15 and 16 of 23 alloys (Table S5) |
| Alloys with Al (RHEA10): single phase or not? | fair without Zr, poor with Zr | 31 of 39 and 48 of 69 states; 66 of 108 when first calculated; a fixed answer gives 69 |
| Alloys with Al (RHEA10): is B2 present? | poor | found in 3 of 22 states |
| Is a cast alloy single bcc? | fair | 57 of 62 with the *T*~0~ rule, but 13 of the 22 newer alloys and 36 of 38 ternary Cr–Nb–(Ta,V) alloys (31 before the Cr–Nb–V parameter); solidification segregation is missed |

## 4.2 Comparison with other databases

RAPTOR [@Omprakash2026a; @Omprakash2026b] is open and covers the same elements, so it can be run on the same alloys. The comparison is not fully even, because misses in the test sets led to changes in RHEA9 but not in RAPTOR. We calculated all 92 heat-treated entries with its files and the solver and scoring of this work (Table 7). As a check, this procedure reproduces the result its authors report for 29 heat-treated and sintered alloys: 24 right.

**Table 7.** RHEA9 and RAPTOR on the same heat-treated alloys (class only).

| entries | database | class accuracy | single bcc kept | multiphase found | MCC |
|--------------|----------|--------------|---------|---------|------|
| all (92) | RHEA9 | 0.89 (82/92) | 49/51 | 33/41 | 0.78 |
| | RAPTOR | 0.79 (73/92) | 35/51 | 38/41 | 0.62 |
| first 45 (42 scored) | RHEA9 | 0.79 (33/42) | 14/15 | 19/27 | 0.61 |
| | RAPTOR | 0.83 (35/42) | 10/15 | 25/27 | 0.63 |
| later 58 (50 scored) | RHEA9 | 0.98 (49/50) | 35/36 | 14/14 | 0.95 |
| | RAPTOR | 0.76 (38/50) | 25/36 | 13/14 | 0.56 |

RHEA9 is right more often, but the two are wrong in different places. RAPTOR finds more of the multiphase alloys and predicts a second phase in 16 of the 51 single-bcc entries; RHEA9 does so in 2. Of the 29 entries on which they differ, RHEA9 is right in 19 and RAPTOR in 10 (*p* = 0.14, exact McNemar test). The overall difference is not statistically significant. Resampling whole alloy systems leads to the same conclusion (difference in accuracy −0.06 to +0.23). It also depends on the choice of alloys: 8 of the 19 are Ti–Nb–Zr alloys, and on the first 45 entries RAPTOR is slightly better. No entry is wrong with both.

The Ti–Nb–Zr alloys show where the assessed binaries help. RAPTOR separates them into two bcc phases up to 1473 K, where single bcc is measured. We found the same tendency when the bcc enthalpy of Nb–Zr was shifted to the DFT value: the top of its miscibility gap rose from 1240 to 1710 K (Section S2). RAPTOR is better where RHEA9 lacks stability, as in NbTiV2Zr, HfNbTiVZr and NbTiVZr. Because the errors differ, the two can be used together: in all 33 entries (20 alloys) for which both predict single bcc, single bcc was observed.

We could not run a commercial database, because we have no access to one. Besides the alloys of Section 3.7, published calculations exist for HfNbTaTiZr [@Ding2025], HfNbTaTiWZr [@Wang2019W] and Cr–Nb–V [@Luiz2026] (Section S12). HfNbTaTiZr is single bcc at 1173 K; the published bcc solvus is 1303 K and that of RHEA9 1208 K, so both are too high. In Cr–Nb–V, the commercial SSOL7 has none of the nine alloys in which a Laves phase solidifies first clearly inside its Laves field, and RHEA9 has five. The missing stability of Laves phases with V is not specific to our database.

## 4.3 DFT as a test of assessed binaries

Four binaries were refitted and one was replaced because their bcc mixing enthalpy disagreed with DFT. In an isomorphous system the phase diagram fixes the difference between the solid and the liquid, but hardly the energy of either. An assessment can therefore reproduce the diagram and still have the wrong sign of the mixing enthalpy, as we found for Mo–Ti, Mo–V, V–W and Ti–W (Fig. 2). In the binary this has no visible consequence, or only a miscibility gap at temperatures where nobody has measured. In a multicomponent alloy the energies of all pairs add up and decide whether the bcc phase separates. We recommend a comparison with DFT before binaries are combined into a multicomponent database.

DFT did not replace the assessment, for three reasons:

- Where measured miscibility gaps exist, as in Nb–Zr, the DFT enthalpy contradicts them.
- For Ti, Zr and Hf the reference state is a problem. Ideal bcc is unstable at 0 K, and for Ti the correction is 5.4 kJ/mol, as large as many of the mixing enthalpies.
- For the Laves phases the deviations between DFT and the assessed energies reach 9–11 kJ/mol of atoms, several times the 1–4 kJ/mol that separate right from wrong predictions (Section 3.4).

The adopted enthalpies also shift the difficulty to the entropy. In Mo–V only 0.5 J/mol/K of mixing entropy is left at *x* = 0.5, and in W-rich Ti–W it even becomes negative. Such values are unlikely for a random alloy. They may point to short-range order, to errors in the old melting data, or to an enthalpy that changes with temperature. Vibrational calculations or new calorimetry on these two systems could decide between these explanations.

## 4.4 How independent are the tests?

No parameter was fitted to the test alloys, but some misses prompted checks of binaries. Which score should a reader trust? We suggest two: 40 of 43 for the entries that were calculated for the first time after their labels had been fixed, and 0.79 for the first 45, which contain more multiphase alloys and more difficult systems. The first is flattered by the many alloys from two well-behaved ternaries, and the second by the changes it prompted. For a new alloy we would expect an accuracy between the two, and a lower one for alloys that contain V together with Cr, Hf or Zr.

The labels limit the test as well. Reported phases depend on annealing time, cooling rate and oxygen content, which are often not given, so several of the remaining misses may be errors of the observation. We kept such entries in the score, because removing them after the calculation would bias it.

## 4.5 What the extension with aluminium shows

In the nine-element database the binaries carry most of the information. With Al, ternary descriptions are needed, and they do not guarantee good predictions. Al forms strong bonds with Ti, Zr, Hf and Nb, so many compounds compete with bcc within a few kJ/mol, and an error of 1 kJ/mol can decide which phase appears. B2 order adds a second difficulty. The assessed Gibbs energy of bcc already contains the effect of order in the binaries, so whatever stabilizes B2 also moves all other equilibria of bcc.

Part of the rise from the first to the final score, 61 to 73 %, was reached by adding the systems in which the test alloys had failed. A paper that gave only the final score would hide this. For a new alloy with Al, we expect a result closer to the first score. We publish the extension because, to our knowledge, it is the only open database that describes all binaries of Al and the nine metals, and because its failures show which measurements are needed.

## 4.6 Limitations and further work

- **Ternary systems.** Only four of the 84 ternaries have parameters of their own; the others are extrapolated. Measured Laves compositions and phase fractions in Cr–V–Ta, Cr–W–Ta and Hf–V–Nb alloys would allow the same step as for Cr–Nb–V. Two new assessments, of Cr–Hf–Nb [@deOliveira2026] and Al–Cr–Zr [@Ye2026AlCrZr], were found after the databases had been frozen and are not included.
- **Laves phases.** Of the 155 endmembers, 83 are estimates. This matters only for alloys close to their solvus. The phase amounts can also be wrong: for NbVZr at 1373 K, RHEA9 gives Laves phase only, where 28 % bcc is measured [@Li2021].
- **Melting range.** The solidus is too low, mostly by 50 to 150 K in alloys with more than about 20 at.% Nb. For choosing a homogenization temperature this error is on the safe side. The liquidus is tested by only one reliable measurement.
- **Uncertain binaries.** These are the entropies of Mo–V and Ti–W and the bcc Gibbs energy of V–W.
- **Alloys with Al.** About a quarter of the added parameters are estimates, and we have not tested how much the results depend on them. The most useful new data would be ordering temperatures of Al–Mo–Ti and Al–Ta–Ti alloys with 5 to 20 at.% Al, tie-lines in Al–Ta–Zr, and Laves phase compositions in Al–Nb–Ti–V–Zr.
- **Missing elements and phases.** Oxygen and nitrogen are not included, and RHEA9 has no B2 order. Oxygen can stabilize hcp and a second bcc phase in alloys with Hf, Ti and Zr [@Poulain2024].

Because every parameter has a documented source and the database is rebuilt by a script, such changes can be made one at a time and their effect on all tests checked.

# 5. Conclusions

RHEA9-SGTE is an open CALPHAD database for the nine refractory elements Cr, Hf, Mo, Nb, Ta, Ti, V, W and Zr. The three questions of the introduction have these answers:

1. **Most published binaries can be merged unchanged.** Of the 36 binaries, 27 were taken unchanged from the SGTE collection. For the merging, only the Laves phases needed work: three systems were adapted to a common convention, and 83 endmembers were estimated, on which the results depend little.
2. **Five binaries are doubtful.** Their bcc mixing enthalpy disagrees with DFT: Mo–Ta, Mo–Ti, Mo–V, V–W and Ti–W. Their phase diagrams hardly show this, but it matters in alloys with more elements. DFT finds such cases; it does not replace the assessment.
3. **The single-bcc question is answered well, the type of the second phase is not.** After heat treatment, the database is right in 82 of 92 cases about whether an alloy is single bcc, and in 40 of the 43 that were calculated for the first time after their labels had been fixed. The type of the second phase is right in 18 of 41 cases. For as-cast alloys, equilibrium is right in 53 of 62 cases, against 49 for always assuming single bcc, because the misses come from martensite, segregation and metastable phases. Machine learning on the as-cast data available today did not reliably improve on this.

Compared with the open DFT-based databases of RAPTOR, RHEA9 is right more often on the heat-treated alloys (82 against 73 of 92), but the difference is not statistically significant, and the two fail on different alloys.

The extension to Al, RHEA10-SGTE, decides correctly in 79 of 108 cases whether the alloy is a single bcc phase, but in only 66 when they were first calculated; a fixed answer gives 69. B2 order is mostly missed. It should not be used for alloy design without further assessment.

RHEA9 is most useful for deciding whether an alloy is single bcc at a given temperature, above all when this temperature is more than 100 K from the calculated solvus. The most valuable next step is to measure Laves phase compositions in alloys with V and W. As the database is open and rebuilt by a script, others can add such data and see the effect on all tests.

# Data and code availability

Both databases (TDB), the source and provenance of every parameter, the build scripts, the test sets with labels and references, and all results are in the public repository RHEAs_CALPHAD (https://github.com/kAbdleghafar/RHEAs_CALPHAD). The database of the extension is the file `RHEA10-SGTE.tdb`; its earlier versions are in the version history under the name `RHEA10-SGTE_trial.tdb`. The databases and data are under CC BY 4.0, the scripts under the MIT licence. Version 1.0.1, used in this work, is archived at Zenodo (doi:10.5281/zenodo.25631712).

# Declarations

**Author contributions.** **[check: to be completed by the authors]**

**Funding.** **[check: to be completed by the authors]**

**Competing interests.** **[check: to be completed by the authors]**

**Acknowledgements.** **[check: to be completed by the authors, or delete]**

**Declaration of generative AI and AI-assisted technologies in the manuscript preparation process.** During the preparation of this work, the authors used Claude Code (Anthropic) in order to draft and revise the text, to collect and format the references, and to write the code for the figures. Its use in the research itself is described in Section 2.8. After using this tool, the authors reviewed and edited the content as needed and take full responsibility for the content of the published article. **[check: the authors confirm that this is true before submission]**

# References
