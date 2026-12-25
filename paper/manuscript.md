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

Phase predictions for refractory high-entropy alloys usually rely on commercial databases, whose parameters cannot be inspected or corrected. We present RHEA9-SGTE, an open CALPHAD database for Cr, Hf, Mo, Nb, Ta, Ti, V, W and Zr, and a first extension to Al. RHEA9 covers the liquid, seven solid phases, all 36 binary and four ternary systems. A script builds it from published assessments, records the source of every parameter, and reproduces every binary description. Density functional theory exposed doubtful bcc mixing enthalpies that the binary diagrams hardly reveal; five binaries were corrected. No parameter was fitted to the test alloys, although early misses prompted some changes. For 92 heat-treated states, the database predicts correctly in 89 % whether the alloy is single-phase bcc (always assuming so: 55 %); of 43 states first calculated after their labels had been fixed, 40 are right. The type of the second phase is right in only 18 of 41 multiphase states. As cast, equilibrium is only slightly better than always assuming single bcc (85 against 79 % of 62 alloys), and machine learning gave no reliable improvement. The extension adds the nine Al binaries, ten ternary systems and B2 order. It is not yet reliable for multicomponent alloys: it answers the single-bcc question correctly for 73 % of 108 heat-treated states (always answering no: 64 %, not significantly less), but only for 61 % when they were first calculated, and it finds the B2 phase in 3 of 22 states. All files are openly available.

**Keywords:** CALPHAD; refractory high-entropy alloys; thermodynamic database; open data; phase stability; aluminium; B2 order

# 1. Introduction

Alloys of several refractory metals in similar amounts, known as refractory high-entropy or complex concentrated alloys, are studied as structural materials for temperatures at which nickel superalloys lose their strength [@Senkov2010; @Miracle2017; @Senkov2018]. Most of them solidify as a disordered bcc phase, but this phase is often not stable at the temperatures of use. HfNbTaTiZr, one of the most studied examples, can decompose during annealing [@Schuh2018; @Poulain2024], and alloys with Cr, V or Zr can form Laves phases [@Senkov2018]. Which phases are stable, and at which temperature the single bcc phase ends, is therefore one of the first questions in the design of such an alloy. Properties of the bcc phase, such as the elastic constants, can be screened with density functional theory (DFT) and machine learning [@Abdelghafar2026], but the results apply only where this phase forms.

The usual tool for this question is the CALPHAD method, which describes the Gibbs energy of every phase and extrapolates it from binary and ternary systems to alloys with more elements [@Lukas2007]. It is widely used to screen compositions [@Senkov2015]. The databases made for high-entropy alloys, such as TCHEA [@Mao2017], are commercial. Their users can calculate with them but cannot inspect, correct or redistribute the parameters. This limits more than the access: Liu et al. [@Liu2024npj] report that the data of an earlier study could not be released in full because they were calculated with commercial software, so that its model could not be compared with others.

The parts of an open alternative exist. The SGTE has published its collection of binary datasets under an open licence [@Hallstedt2025], pycalphad provides an open solver [@Otis2017], and assessments of single ternaries and of some multicomponent systems have appeared, such as Ti–Mo–Nb–Ta–Zr [@Marker2018], Ti–Hf–Zr–Nb–Ta [@Ding2025] and, from first principles and for bcc only, Cr–Ta–V–W [@Sun2025WTaCrV]. ORCHID, a new open collection, holds literature data on phase equilibria and calculated diagrams of many binaries [@Arroyave2026], and the browser tool GibbScope calculates the binaries of the SGTE collection [@Ramachandran2026].

Open databases made for other alloys also contain these metals, but do not describe them completely. Each of the MatCalc databases for steels, nickel alloys and aluminium alloys [@MatCalc] lacks at least one of them. The database of the COST 507 action for light alloys [@Ansara1998] lists all nine, and Al, but its file has bcc interactions for fewer than half of the pairs.

For all nine elements Cr, Hf, Mo, Nb, Ta, Ti, V, W and Zr, we know of one open set of databases. RAPTOR, by Omprakash et al. [@Omprakash2026a; @Omprakash2026b], has one file for each element system. The solid solutions rest on mixing enthalpies from DFT, and ordered compounds on DFT energies at 0 K. This approach needs no measurements and works for any system. In return it has no liquid phase and no high-temperature hexagonal Laves phases, and by the authors' estimate its miscibility temperatures are typically within 300 K of the measured ones.

The work of Liu et al. [@Liu2024npj] on the same nine elements has a different aim. It is a machine-learning study: random forests and neural networks are trained to reproduce CALPHAD results quickly. To generate the training data, the authors combined published binary and a few ternary assessments, but they state that a high-accuracy database was not their goal. The article reports no comparison with measured phases of alloys, and the database is not part of the article or its supplement. In our work the database itself is the result.

What is missing is an open database for these nine elements that keeps the accuracy of the assessed binaries, gives the source of every parameter, and has been tested against measured phases of multicomponent alloys.

This work presents such a database, RHEA9-SGTE. It answers three questions:

1. Can the published binary assessments be merged into one database without changing any of them?
2. Which of them are doubtful when they are judged on evidence about the binary itself?
3. How well does the result predict the phases of real alloys, both as cast and after heat treatment?

We also test whether machine learning on as-cast data adds something to the thermodynamic prediction.

Many alloys of technical interest also contain Al, which lowers the density and forms the ordered B2 phase. A fine mixture of bcc and B2 is the structure of the refractory superalloys [@Whitfield2021J; @Soni2020]. The databases for such alloys that we know are commercial or were built on a commercial one, such as that of Müller et al. for Ta–Nb–Mo–Cr–Ti–Al [@Mueller2020]. Of the open databases named above, only that of COST 507 contains Al and all nine metals, and it has no Al–Hf interaction. We therefore add a first extension to Al, RHEA10-SGTE, and test it in the same way. It is kept in a separate file, because its predictions are clearly less reliable.

The databases, the scripts that build it, and the test sets with their references are openly available.

# 2. Methods

## 2.1 Sources and selection of the binaries

RHEA9-SGTE describes the liquid and seven solid phases (bcc, hcp, fcc, the C14, C15 and C36 Laves phases, and ω) of the system Cr–Hf–Mo–Nb–Ta–Ti–V–W–Zr. Its basis is the SGTE collection of binary datasets [@Hallstedt2025], which is published under CC BY 4.0 and uses the SGTE unary data [@Dinsdale1991]. Where the collection has several assessments of one system, we took the Landolt–Börnstein ("LB") selection if there is one, because these datasets share the same unary functions, phase names and Laves convention. We departed from this default only for the reasons given in Sections 2.2 to 2.4. The 36 binaries (Table 1) are therefore of four kinds:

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

The Laves phases are described as (A,B)~2~(A,B)~1~. A shared Laves phase requires that every source treats the pure endmembers alike. The LB datasets use *G*(*i*:*i*) = 3 *G*~*i*~^SER^ + 15 kJ per mole of formula units, and we adopted this convention throughout. Three sources had to be adapted:

- **Cr–Hf and Cr–Ti** use DFT-based endmembers. We replaced the pure and antisite endmembers by the convention, kept the energy of the stoichiometric compound, and refitted the antisite interactions to the Gibbs energy of the original phase. The rms deviation is 68 J/mol for Cr–Hf and 77–82 J/mol for Cr–Ti. The phase sets of the original and harmonized Cr–Hf diagrams agree at 99.7 % of the grid points; the polytype transitions of TiCr~2~ move by at most 32 K.
- **W–Zr** treats ZrW~2~ as a line compound. We folded it into the C15 phase, with antisite interactions that keep the composition within 1/3 ± 0.005.

Of the 155 endmembers of the merged C15, C14 and C36 phases, 83 have no source. The pure ones follow the convention. The mixed ones, for pairs without such a Laves phase, are set to 2 *G*~*i*~^SER^ + *G*~*j*~^SER^ + 60 kJ. The size was chosen on the binaries alone: +15 kJ makes a false Laves phase stable in six of them and +30 kJ in four, whereas with +45 kJ and above all 36 are reproduced. We took +60 kJ to leave a margin, because a Laves phase gains more configurational entropy in a multicomponent alloy than in a binary.

The results depend little on this choice. We rebuilt the database with +45 and +90 kJ. For the 33 as-cast alloys with Cr, V or W the solidus changes by at most 19 K and the solvus by at most 34 K, and no alloy changes class. Of the 92 scored heat-treated entries (Section 2.6), none changes its phases with +90 kJ. With +45 kJ two do, and one of them, CrNbTiW, whose temperature is close to the calculated solvus, forms the reported second phase (83 instead of 82 right). We kept +60 kJ, because choosing the value by this score would make the benchmark part of the fit.

## 2.3 Which binaries were changed, and why

The phase diagram of an isomorphous binary hardly constrains its bcc mixing energy, but this energy decides whether a multicomponent bcc phase separates. We therefore compared the bcc mixing enthalpy of all 36 binaries at *x* = 0.5 with DFT values for random bcc alloys: the special-quasirandom-structure [@Zunger1990] data of Bokas et al. [@Bokas2021], as distributed with the code of Omprakash et al. [@Omprakash2026a], and, for Hf–Mo–Nb–Ta–Ti–Zr, the 252 cells of our earlier study of elastic constants [@Abdelghafar2026] (PBEsol; total energies from its data record [@Abdelghafar2026data]). Fig. 1 shows the result.

![**Fig. 1.** Bcc mixing enthalpy of the 36 binaries at *x* = 0.5: RHEA9 against the DFT data of Bokas et al. [@Bokas2021]. Open symbols: the assessments before the five changes of Table 2. For Mo–V and V–W the enthalpy was taken from DFT, so their agreement is not a test.](figures/fig1_dft_parity.png){width=11cm}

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

Fig. 2 compares the diagrams with those of the earlier assessments and with the data. The earlier assessments meet the measured solidus with rms errors of 20 K (Mo–V), 57 K (V–W) and 23 K (Ti–W), RHEA9 with 12, 15 and 29 K. These are small differences for mixing enthalpies that differ by 5 to 14 kJ/mol and have opposite signs. The melting data alone could therefore not reveal the problem.

![**Fig. 2.** The five binaries of Table 2, calculated with RHEA9 and with the assessments used before [@Saunders1998; @Kaufman1991; @Bratberg2002; @Bratberg2005; @Jonsson1996]. Measured points: Rudy [@Rudy1969]; the solidus is the temperature of incipient melting. For Mo–Ti and Mo–Ta the symbols are not measurements but the median and range of the boundaries calculated from eight and six published assessments.](figures/fig2_binaries.png){width=16cm}

*Mo–Ta.* Six published assessments give excess Gibbs energies between −2 and −18 kJ/mol at 1800 K and *x* = 0.5. The three with a temperature-dependent bcc interaction (among them Xiong et al. [@Xiong2004] and Rajkumar et al. [@Rajkumar2020]) agree at 1200 K, where electromotive-force measurements exist, but they need excess entropies of −6 to −9 J/mol/K. These exceed the ideal mixing entropy. DFT gives about −11 kJ/mol for the random alloy and −18 kJ/mol for ordered B2, so the larger published enthalpies resemble the ordered compound. We could not obtain the original measurements; the agreement of the three assessments stands in for them.

*Mo–Ti.* The assessment of Saunders [@Saunders1998] is almost ideal in bcc, against −7 to −9 kJ/mol in two DFT sets. The refit has no bcc miscibility gap, in line with the ab initio diagram of Barzilai et al. [@Barzilai2017]. Its targets are calculated boundaries of published assessments, not raw data.

*Mo–V.* Yang et al. [@Yang2021] reported a bcc miscibility gap below 1124 K from alloys annealed for 70 days. Their own diffusion couple shows mixing over only 1–2 µm in that time, while the two regions in the alloys are 50–100 µm wide. We therefore read the two compositions as casting segregation and did not fit the gap. The fitted entropy term is large and rests on the width of the measured freezing range [@Rudy1969] alone. The "liquidus" points of that work are temperatures at which the specimen collapsed, so they are lower limits.

*V–W.* The assessment used before [@Bratberg2005] has a positive mixing enthalpy and an unmeasured bcc gap below 1070 K. All first-principles studies we found give a negative enthalpy, e.g. [@Muzyk2011]. The melting data do not fix the entropy term; the bcc Gibbs energy is uncertain by about ±2.5 kJ/mol at 1473 K.

*Ti–W.* This system has a measured bcc gap [@Rudy1969]. The older assessment [@Jonsson1996] and that of Spitaler and Romaner [@Spitaler2025] reproduce the gap and the solidus about equally well, but only the latter also agrees with DFT (rms 0.8 against 4.9 kJ/mol) and with the measured eutectoid temperature. Its mixing entropy becomes negative in W-rich alloys (−1.3 J/mol/K at 75 % W and 1500 K), which is doubtful.

*Reference state of Ti.* DFT mixing enthalpies are given relative to ideal bcc Ti, which is unstable at 0 K. Molecular dynamics places real bcc Ti 5.4 kJ/mol lower [@Angqvist2019], and our fitted reference gives 5.3 kJ/mol. At *x* = 0.5 the correction is +2.7 kJ/mol. It explains part of the remaining difference for Mo–Ti in Fig. 1.

*DFT calculations.* All our calculations were done with Quantum ESPRESSO [@Giannozzi2017] and projector-augmented-wave datasets of the PSlibrary [@DalCorso2014]. The 252 bcc cells (22 binary, 101 ternary, 99 quaternary and 30 with five or six elements) were not calculated for this work but taken from our earlier study [@Abdelghafar2026; @Abdelghafar2026data]. They are relaxed special quasirandom structures of 32–40 atoms, calculated with the PBEsol functional [@Perdew2008], cutoffs of 55 and 550 Ry, and a Gaussian smearing of 0.009 Ry. The 22 C15 cells of Section 3.5 are 6-atom cells, calculated with PBE [@Perdew1996], cutoffs of 60 and 650 Ry, an 8 × 8 × 8 *k*-point mesh, and without spin polarization. In the mixed C15 cells each composition is represented by one ordered arrangement only.

Over all 36 systems the changes lower the rms difference to DFT from 6.6 to 5.2 kJ/mol, and the median from 4.1 to 2.9 kJ/mol. This is partly by construction, because DFT values were used in the four refits. The largest remaining outliers are Cr–Zr (−21.6 kJ/mol) and V–Zr (−10.2 kJ/mol). Both have little mutual solubility in bcc, so neither experiment nor DFT (bcc Zr is unstable at 0 K) constrains the value well. The nine Hf and Zr binaries within the six-element subset were also tested with their bcc enthalpy shifted to DFT. This contradicts measured diagrams, e.g. it moves the top of the Nb–Zr bcc gap from 1240 to 1710 K (measured: about 1250 K), so the shift was not adopted.

Three further systems were changed on phase-equilibrium evidence:

- **Hf–Nb.** Ghosh et al. [@Ghosh2002] replaces Fernández Guillermet [@Guillermet1996], which forms hcp in Nb-rich alloys where three studies find single bcc.
- **V–Zr.** Cui et al. [@Cui2016] replaces Servant [@Servant2005], whose eutectoid is 24 K too low (1046 against 1070 K).
- **Cr–Ti.** Flores et al. [@Flores2024] replaces Saunders [@Saunders1998], which lacks the C36 phase and has a formation enthalpy of TiCr~2~ of only −0.6 kJ/mol-atom (−6.8 to −11.4 in the other assessments).

## 2.4 Ternary parameters

Published ternary parameters belong to the binaries they were fitted on. We therefore tested each candidate on the RHEA9 binaries, and adopted 29 parameters in four systems:

- **Ti–Mo–Ta:** a bcc interaction of +20 kJ/mol, fitted to the positive ternary excess in DFT and limited by the absence of a bcc gap at 873 K [@Nikitin1971]. The published value of −155 kJ/mol [@Marker2018] opens a false gap on our binaries.
- **Ti–V–Zr:** +26 kJ/mol in bcc and +13 kJ/mol in the liquid, fitted to 14 tie-lines and the ternary eutectic of Cui et al. [@Cui2016], and one C15 endmember for the solubility of Ti in V~2~Zr.
- **Nb–V–Zr:** 23 C14 and C15 parameters of Sun et al. [@Sun2024]. With them 9 of 11 measured phase sets at 1473 K are reproduced (none before).
- **Cr–Nb–V:** an interaction of −60 kJ per mole of formula units between Cr and V in (Cr,V)~2~Nb, fitted to the five C15–bcc tie-lines measured at 1623 K by Takasugi et al. [@Takasugi1995], as redrawn by Luiz et al. [@Luiz2026]. The rms deviation of the phase compositions falls from 7.8 to 3.2 at.%; values from −50 to −70 kJ fit almost equally well. C14 received the same value by assumption. The need for this parameter was shown by the tests of Section 3.7, which were not used in the fit.

A published Ti–Nb–Ta parameter [@Marker2018] was rejected for the same reason as that for Ti–Mo–Ta. All other ternaries are extrapolated.

## 2.5 Calculations

Equilibria were calculated with pycalphad [@Otis2017]. In five- and six-component alloys a single minimization can miss a second bcc phase. We therefore repeated each calculation, adding every phase composition found so far, at any temperature, as a starting point, and kept the lowest Gibbs energy until nothing improved. Temperatures were scanned in steps of 50 K, and phase boundaries were refined by bisection to 5 K. A phase counts as present if its molar fraction is at least 0.1 %. The remaining numerical uncertainty is about ±35 K for a solvus near the top of a miscibility gap.

For each alloy we report the solidus, the *solvus* (the lower end of the single-bcc field directly below the solidus), and their difference, the *single-bcc window*. We also calculated *T*~0~(bcc/hcp), the temperature below which hcp has a lower Gibbs energy than bcc at the composition of the alloy. Below *T*~0~ a diffusionless transformation of bcc to hcp is possible.

## 2.6 Test data

**As-cast alloys.** Sixty-two alloys of the dataset of Borg et al. [@Borg2020] lie within the nine elements. Each observation was traced to its paper (DOI). For 20 alloys the label was also checked in the paper, a full text where available; the other 42 labels are those of the dataset. The checks concentrated on labels that other sources contest and on papers we could obtain. All 13 multiphase alloys are among the checked ones, and all 42 unchecked alloys are listed as single bcc, so a second phase overlooked in the dataset would go unnoticed here. The class changed for five. For example, the two W-containing alloys listed as bcc + Laves have two bcc phases [@Wang2019W]. An alloy is *predicted single bcc* if its single-bcc window is at least 100 K wide. Any limit up to 200 K gives the same scores.

**Heat-treated alloys.** The second set has 103 entries (alloy and temperature) for annealed or sintered alloys. Of these, 29 come from the compilation of Omprakash et al. [@Omprakash2026b] and 74 from papers read in full, among them the Ti–Ta–Zr and Ti–Nb–Zr series of Whitfield et al. [@Whitfield2020; @Whitfield2021]. Eleven entries are listed but not scored: the paper shows remaining segregation, the second phase formed on cooling or through oxygen and nitrogen, the anneal was too short, the observation contradicts a longer one or is undecided, or the entry is a duplicate. The 92 scored entries cover 51 alloys in 30 systems between 773 and 2073 K.

For the last 58 entries, inclusion rules were written and the labels were committed to the version history of the repository before the benchmark was run on them. Fifty of these are scored, and for 43 no RHEA9 result of any kind existed.

Two scores are given. *Class*: single bcc or more than one phase. *Type*: for multiphase entries, every phase named in the observation (Laves, hcp, second bcc) must also be predicted.

## 2.7 Extension with aluminium

RHEA10-SGTE keeps all 521 parameters of RHEA9 and adds 1471. Of these, 82 are copies of the bcc parameters that the B2 model needs, and 382 are estimates, most of them (224) endmembers of the σ phase. Without Al it gives the same result as RHEA9 from 900 to 2700 K (checked for 300 random compositions). Below about 880 K it forms a false compound of the Al~2~Ti type in Nb–Ti, because a published endmember is only 300 J/mol above the elements. RHEA9 must therefore be used for alloys without Al.

*Binaries.* The nine Al binaries come from the SGTE collection: Al–Cr [@Witusiewicz2015], Al–Hf [@Wang2002AlHf], Al–Mo [@Cupid2010], Al–Nb [@Witusiewicz2009], Al–Ta [@Witusiewicz2010], Al–Ti [@Witusiewicz2008], Al–V [@Berche2018], Al–W [@Wang2017AlW] and Al–Zr [@Long2020]. They were chosen on binary evidence only. One was changed. The assessed Al–Ta has almost no bcc mixing enthalpy (−0.1 kJ/mol at *x* = 0.5), whereas our DFT cell for the random alloy gives −14.0 kJ/mol. The same method (an eight-atom special quasirandom structure) gives −28.4 kJ/mol for Al–Ti, where the assessments give −32 to −39. For Al with Nb, Hf, V, Zr and Cr, too, it gives values above most assessments, typically by 5 to 14 kJ/mol, so the correction is more likely too small than too large. We therefore set the bcc interaction to −60 000 + 26 *T* J/mol; the slope keeps the measured equilibria of the σ phase with the liquid.

*B2 order.* Bcc has two sublattices, and the ordering energy is added to the disordered description, as in the model of Ansara et al. [@Ansara1997]. The ordering terms for Al with Cr, Nb, Ta and Ti, and those of Al–Cr–Ti and Al–Mo–Ti, come from the assessments. For Al–Hf and Al–Zr we took −18 kJ/mol of atoms, the largest ordering energy that leaves the binary diagrams unchanged; with the DFT values (−20 and −25 kJ/mol), B2 would replace measured compounds. For Al–Nb–Ti, two terms were fitted to 18 measured ordering temperatures, mainly from Distl [@Distl2022] and Das and Das [@Das2003], and the ternary bcc term was adjusted to keep the other equilibria. This was the second attempt. The first failed limits that we had set beforehand; the second meets them, but one of them (10 K for the shift of an invariant reaction) by only 0.3 K. The same correction failed for Al–Cr–Ti and was not adopted.

*Ternary systems.* Ten systems have parameters of their own. Nine follow published assessments (Table 11 and Al–Cr–Ta [@Xia2024]). Because some of their binaries differ from ours, their terms were converted so that the energies in the ternary system stay close to the published ones. In Al–Nb–Zr, Al–Mo–Zr and Al–Ti–Zr this was not enough, and a few terms were refitted to the ternary data of the same sources; for Al–Ti–Zr these are the tie-lines and melting temperatures of Kahrobaee et al. [@Kahrobaee2022]. For Al–V–Zr we found no assessment and fitted two Laves-phase terms to 16 annealed alloys [@Giesselmann2025]. Our DFT cells give the opposite sign for this interaction, so the term may also absorb other errors. Al–Ta–Zr is an estimate by analogy with Al–Nb–Zr. Al in other Laves phases, and compounds without an assessment, rest on DFT cells calculated with the settings of the C15 cells in Section 2.3.

*Versions and tests.* No parameter was fitted to alloys with four or more elements. However, the misses in one test set decided what was added next. The extension therefore went through eleven versions, one of which was rejected before any test. Each new test set was calculated only after the current version had been committed to the version history. We report two scores for every set: the one of the version with which it was first calculated, which is blind, and the one of the final version 11, which is not (except for the last set, for which the two are the same). For two sets the first calculation was repeated with the same database, because an error of our solver routine had been found. All results given for version 11 were calculated once more with the final search described below; the first scores are those of the time. There are seven sets with 108 heat-treated states of 84 alloys, each counted once. The equilibria were calculated as in Section 2.5, but a phase counts from 1 mol% on. With the limit of 0.1 mol% used for RHEA9, the final class score would be 80 instead of 79. For the class, an alloy that consists only of B2 is a single-phase alloy.

*Search for the equilibrium.* With about 50 phases, coarse sampling is not safe enough. After each minimization, every phase, including those already present, was therefore tested against the chemical potentials of the solution. The composition with the largest driving force was found by random steps and then by steps along the gradient, from up to six different starting points. Any composition with a positive driving force was used to start a new minimization; if the solver did not accept it, a linear programme over tangent points supplied the start. This was repeated until no phase had a driving force above 0.1 J/mol of atoms, which is numerical evidence, although not a proof, that no more stable state was missed. The one exception among the states calculated with RHEA10 is a composition with exactly 75 at.% Al, at which the chemical potentials are not unique. Compared with our earlier routine, no phase set of the alloys with four or more elements changed, but 11 of the 248 ternary phase sets did, and their score went from 153 to 151. For RHEA9, the same test found no more stable state for any of the 103 heat-treated states.

## 2.8 Use of generative AI in the work

The AI assistant Claude Code (Anthropic; **[check: model versions and period of use]**) was used in the research itself, under the direction of the authors. It wrote and ran the scripts that merge the database, fit parameters, calculate equilibria, score the tests and draw the figures, and it prepared, ran and evaluated the DFT calculations that are new in this work. It also searched the literature and transcribed parameters, measured data and phase labels from the publications. No value was taken from the assistant itself: every parameter and every label is stored with its source, or with the script and the data from which it was fitted or estimated. The scripts, the values used and the results are in the public repository, and the scripts run without the assistant. **[check: the authors state here which parts they checked themselves, for example labels against the papers, or a repeated calculation.]**

# 3. Validation

## 3.1 Merging of the binaries

The merged database reproduces all 36 binary source files. On a grid of 25 compositions and 21 temperatures from 500 to 3500 K per system (18 900 points) no phase set differs, and the largest difference in Gibbs energy is 0 J/mol. The merged phases, estimated endmembers and ternary parameters therefore do not disturb any binary. This verifies the merging, not the assessments: agreement with experiment is that of the source, and for the changed systems that of Section 2.3. For Cr–Hf, Cr–Ti and W–Zr the reference is the harmonized file.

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
|----------------|--------------|----------|-------|--------|-----|
| always single bcc | 0.79 (0.67–0.87) | 0/13 | 0/49 | 0.50 | – |
| window < 100 K | 0.85 (0.75–0.92) | 4/13 | 0/49 | 0.65 | 0.51 |
| window < 100 K or *T*~0~ > 600 K | 0.92 (0.82–0.97) | 8/13 | 0/49 | 0.81 | 0.75 |

The equilibrium rule never rejects an alloy that is single bcc, and it finds the alloys whose second phase is stable up to the solidus: two with C15 Laves and two with a second bcc phase. In all four the type of the phase is right. (CrNbTaTi is disputed: Coury et al. [@Coury2018] report single bcc as cast, Gupta et al. [@Gupta2024] bcc and C15.) Because most alloys are single bcc, however, the accuracy is only slightly above that of always predicting bcc. The curation of the labels has little influence: with the original labels of the dataset, 52 instead of 53 alloys are right.

All nine misses are single bcc in the calculation. The papers attribute the additional phases to processes that an equilibrium calculation cannot describe:

- **Martensite (4).** HfTiZr and three Hf–Ta–Ti–Zr alloys contain hcp that forms from bcc without diffusion on cooling [@Huang2017].
- **Solidification segregation (4).** MoNbTaTiZr [@Todai2017; @WangXu2017], TaTiZr and two Nb–Ta–Ti–Zr alloys show two or more bcc phases with the composition of dendrites and interdendritic regions.
- **A metastable phase (1).** HfNbTiVZr contains an unidentified phase that dissolves within 600 s at 573 K [@Fazakas2014].

The martensitic cases can still be found with the same database (Fig. 3). *T*~0~ is 675–1165 K for the four alloys with hcp and at most 445 K for the 49 single-bcc alloys. Adding the condition *T*~0~ > 600 K finds all four without a false alarm. The threshold was chosen after seeing these data; any value between 450 and 670 K gives the same result.

![**Fig. 3.** As-cast alloys with curated labels: the 60 alloys of the ML set taken from Borg et al. and 22 newer alloys (Section 3.8). Shaded: predicted multiphase, by the window rule (left) or the *T*~0~ rule (top). The search for *T*~0~ ends at 300 K.](figures/fig3_ascast_map.png){width=13cm}

## 3.4 Heat-treated alloys

**Table 5.** Heat-treated alloys, current database.

| entries | scored | class accuracy | always single bcc | single bcc kept | multiphase found | type right |
|---|---|---|---|---|---|---|
| all | 92 | 0.89 (0.81–0.94) | 0.55 | 49/51 | 33/41 | 18/41 |
| first 45 | 42 | 0.79 (0.64–0.88) | 0.36 | 14/15 | 19/27 | 10/27 |
| later 58, labels fixed first | 50 | 0.98 (0.90–1.00) | 0.72 | 35/36 | 14/14 | 8/14 |

Here the equilibrium calculation is tested on its own ground, and it is far better than always predicting bcc (MCC 0.78). Counting each of the 30 alloy systems once gives 0.91.

The intervals of Table 5 treat all entries as independent, which they are not, because alloys of one system tend to be right or wrong together. If whole systems are resampled instead (bootstrap), the 95 % interval of the accuracy widens to 0.77–0.97. The advantage over always predicting bcc remains clear (+0.22 to +0.49).

*How independent is this test?* No parameter was fitted to these alloys, and only one of them, NbVZr, belongs to a system with ternary parameters. However, misses among the first 45 entries prompted the checks of V–Zr and Hf–Nb, so these entries are partly development data; the V–Zr change alone raised their accuracy from 0.69 to 0.81. The later entries are a cleaner test. In the first run on them 47 of 50 were right, and 40 of the 43 for which no result had existed. Two of the three misses have since become right in Table 5 and no longer count as blind: CrMoNbV at 1673 K, which prompted the check of Mo–V, and Ti~20~V~19~Cr~20~Nb~20~Ta~21~ at 1473 K, which the Cr–Nb–V parameter corrects. The change of Ti–W had the opposite effect and turned the borderline CrNbTiW into a miss. The later entries are also partly easy: 36 of the 50 belong to two ternary systems studied by one group.

Fig. 4 shows the errors against the distance from the calculated solvus. Of the 10 wrong entries, 3 lie within 35 K of it, which is within the numerical and thermodynamic uncertainty:

- HfNbTaTiZr at 1173 K is single bcc after 1000 h when protected from oxygen [@Poulain2024]; RHEA9 splits it into two bcc phases below 1208 K.
- The other two are Ti5Nb56Zr39 at 1173 K (solvus 1185 K) and CrNbTiW at 1673 K (1651 K).

Four more are V–Ti–Cr–Nb–Mo alloys at 1473 K whose reported hcp phase [@Liang2025] is doubtful at this temperature. The remaining three are NbTiV2Zr, HfNbTiVZr and NbTiVZr (1273 K). The first two lack a V-rich Laves phase or a second bcc phase; in the third the separation of the bcc phase is underestimated.

![**Fig. 4.** Heat-treated alloys: heat-treatment temperature minus the calculated bcc solvus. The vertical spread within each row has no meaning.](figures/fig4_annealed.png){width=14cm}

Twelve alloys were annealed at several temperatures and change from multiphase to single bcc between two of them. Their solvus is thus known within limits, which are 100 to 500 K apart. The calculated solvus lies between the limits for nine alloys. It is too high by at least 12 K for Ti5Nb56Zr39 and by at least 35 K for HfNbTaTiZr, and too low by at least 109 K for NbTiVZr.

Where phase compositions were measured, they can be compared directly (Table 6). In the Ti–Ta–Zr and Ti–Nb–Zr alloys the calculated compositions agree within 7 at.%, and the gaps are slightly too wide. None of these data were used in the database.

**Table 6.** Measured and calculated phase compositions (at.%).

| alloy, temperature | phase | measured | RHEA9 |
|--------------|--------|-------------|---------------|
| Ti45Ta25Zr30, 1173 K [@Whitfield2020] | Zr-rich bcc | Ti 46, Ta 21, Zr 33 | Ti 46.7, Ta 20.5, Zr 32.7 |
| | Ta-rich bcc | Ti 37, Ta 52, Zr 11 | Ti 31.9, Ta 58.9, Zr 9.2 |
| Ti5Nb40Zr55, 973 K [@Whitfield2021] | Zr-rich bcc | Ti 4.3, Nb 28.6, Zr 67.1 | Ti 6.0, Nb 24.5, Zr 69.5 |
| | Nb-rich bcc | Ti 4.8, Nb 82.7, Zr 12.5 | Ti 2.2, Nb 86.7, Zr 11.1 |

## 3.5 The type of the second phase, and what the V and W Laves phases cost

The type of the second phase is right in only 18 of 41 multiphase entries. There are two main reasons.

*Missing hcp (9 entries).* Five are Nb–Ti–V–Zr alloys. Their reported hcp regions contain 10–29 at.% Nb + V, and the anneals were above the transus of a Ti–Zr alloy with the same Ti:Zr ratio, so hcp cannot be an equilibrium phase of the four metals there. In three Nb–Ti–Zr entries the hcp is rich in oxygen and lies near grain boundaries [@Whitfield2021]. The ninth is nanocrystalline HfNbTaTiZr at 1073 K [@Schuh2018]. Oxygen and cooling are the likely origins, and the database contains no oxygen.

*Missing Laves phases (7 entries).* Laves phases with V or W are not stable enough. C15 is 2.9–3.5 kJ/mol of atoms short of stability in the CrTaVW alloys [@Waseem2018] at 1773 K, 1.0–1.3 in CrMoNbV [@Feng2021] at 1373–1473 K, and 1.1–1.6 in HfNbTiVZr (1173 K) and NbTiV2Zr (1473 K). The binary Laves phases ZrV~2~ and HfV~2~ are right, and lowering the binary endmembers would create false Laves phases in V–Nb and V–Ti. The missing stability is therefore a ternary effect. For Cr–Nb–V, measured tie-lines allowed us to fit it (Section 2.4). This corrected Ti~20~V~19~Cr~20~Nb~20~Ta~21~, and reduced the shortfall in CrMoNbV from about 4 kJ/mol to the value above. For the other systems we lack data. DFT cannot supply it either: on the assessed Laves phases our PBE energies deviate by up to 9–11 kJ/mol of atoms, in both directions.

To see how much this weakness matters, we added artificial three-element C15 interactions that leave all binaries unchanged, and rescored both sets (Table 7). Their sizes were chosen by hand to close the known gaps, so the result is a best case, not a proposal.

**Table 7.** Trial variants with more stable (Cr,V)~2~(Nb,Ta) (for Nb in place of the fitted value), (Cr,W)~2~(Nb,Ta) and V~2~(Zr,Hf,Nb,Ti) Laves phases.

| | RHEA9 | medium | strong |
|------------------------|--------|--------|--------|
| heat-treated: class accuracy | 0.89 (82/92) | 0.89 (82/92) | 0.90 (83/92) |
| heat-treated: type right | 18/41 | 21/41 | 25/41 |
| heat-treated: single bcc kept | 49/51 | 49/51 | 48/51 |
| as cast, 82 curated alloys: MCC of window or *T*~0~ rule | 0.61 | 0.61 | 0.61 |

The Laves phases limit mainly the type of the second phase, which could rise from 44 to about 61 %. The class accuracy hardly changes, and none of the 82 curated as-cast alloys changes class. The strong variant also forms Laves phases where none is observed, for example in single-bcc Ti~24~V~24~Cr~5~Nb~21~Ta~27~. Measured Laves compositions in V- and W-containing alloys would be needed for a real improvement.

## 3.6 Melting temperatures

Few melting temperatures have been published for alloys of three or more of the nine elements. We collected those we could find in papers and handbooks and compared them with the calculated solidus and liquidus (Fig. 5). None of them was used in building the database.

*Maps of ternary systems.* Two maps are reproduced in a report of 1963 [@English1963], from which we read them. We checked each on its binary edges first. The melting temperatures of Nb–Ti–Zr by Mikheev and Belousov [@Mikheev1961] agree there with the calculated solidus (rms 23 K, 20 points), so we read them as solidus temperatures. The liquidus map of Cr–Mo–Nb [@Goldschmidt1961] disagrees with the assessed binaries: its Cr–Nb edge lies 229 K below the liquidus on average, and in Mo–Nb it falls below the melting points of both metals, where the assessed diagram has no minimum. We did not use it. Its ternary points lie on average 234 K below the calculated liquidus and 16 K below the calculated solidus.

*Single alloys.* The liquidus of MoNbTaWZr was measured by electrostatic levitation [@Wang2016ESL] and the melting temperature of homogenized HfNbTiVZr with a pyrometer [@Feuerbacher2018]. Handbooks list melting points of eight commercial Nb and Ta alloys without naming the method [@Schmidt1963Nb; @Schmidt1963Ta]; we left out values marked as estimated or calculated.

**Table 8.** Calculated minus measured melting temperature (K).

| data | points | compared with | mean | rms |
|------------------------------|-------|-------------|------|------|
| Nb–Ti–Zr, binary edges | 20 | solidus | −17 | 23 |
| Nb–Ti–Zr, ternary alloys | 54 | solidus | −58 | 79 |
| – below 15 at.% Nb | 14 | solidus | +4 | 12 |
| – 15 to 50 at.% Nb | 30 | solidus | −68 | 80 |
| – above 50 at.% Nb | 10 | solidus | −117 | 121 |
| commercial alloys | 8 | solidus | −16 | 93 |
| HfNbTiVZr | 1 | solidus | −74 | |
| MoNbTaWZr | 1 | liquidus | +162 | |

![**Fig. 5.** Calculated minus measured melting temperature. (a) Solidus of Nb–Ti–Zr against the map of Mikheev and Belousov [@Mikheev1961]. (b) Solidus and liquidus of single alloys [@Wang2016ESL; @Feuerbacher2018; @Schmidt1963Nb; @Schmidt1963Ta]; for MoNbTaWZr only the liquidus was measured.](figures/fig5_melting.png)

The calculated solidus is mostly too low. In Nb–Ti–Zr it is right up to about 15 at.% Nb and then falls below the measured values by up to 150 K. Nearly all measured values (52 of 54) still lie between the calculated solidus and liquidus, if this interval is widened by 20 K on both sides. The commercial alloys and HfNbTiVZr show the same tendency, with one exception: for Nb–10Ti–5Zr (wt%) the handbook value lies 208 K below the calculated solidus. It is doubtful, because the Nb–Ti–Zr map gives a value more than 200 K higher at this composition. Without this alloy the mean deviation of the commercial alloys is −48 K and the rms deviation 61 K.

Three causes are possible. Nb–Ti–Zr has no ternary parameters in RHEA9, and an attractive interaction in the solid would raise the solidus. Melting that is noticed too late during heating gives too high a measured solidus, although this did not happen on the binary edges. Finally, the map itself rises by 100 K within about 4 wt% Nb near 30 wt% Nb, which is unusual for a continuous solid solution. We did not adjust the database, because one old map is not enough evidence.

For comparison, the average of the melting points of the elements is 176 K too high for the 54 ternary alloys (rms 188 K). For the dilute commercial alloys, however, this simple average is not clearly worse than the database (rms 90 K without Nb–10Ti–5Zr).

## 3.7 The first phase to solidify in alloys with Cr

Two recent papers report which phase solidifies first in arc-melted alloys, 19 of Cr–Nb–Ta [@Silveira2026] and 27 of Cr–Nb–V [@Luiz2026]. They give no liquidus temperatures, but the first phase tests the balance between the liquid, bcc and the Laves phases near the melting temperature. We wrote down the labels and the scoring rules before calculating these alloys, at a time when RHEA9 had no parameter for Cr–Nb–V. The first solid must be of the observed kind, bcc or Laves. Alloys with only a eutectic microstructure count as right if at most 10 mol% is solid when the second solid phase appears. Table 9 gives the result for the 38 ternary alloys. Of the eight binary entries (six different compositions), seven are right; the eighth misses the 10 % limit narrowly (10.5 %).

**Table 9.** First phase to solidify, and single bcc or not after casting (window rule); number of alloys right.

| | Cr–Nb–Ta | Cr–Nb–V, extrapolated (first run) | Cr–Nb–V, with ternary parameter |
|----------------------|--------|-------------|-------------|
| observed first phase: bcc | 1/1 | 12/12 | 11/12 |
| Laves | 9/9 | 3/9 | 5/9 |
| eutectic (bcc and Laves together) | 5/5 | 1/2 | 0/2 |
| **all** | **15/15** | **16/23** | **16/23** |
| cast alloy single bcc or not | 15/15 | 16/23 | 21/23 |

![**Fig. 6.** First phase to solidify in (a) Cr–Nb–Ta [@Silveira2026] and (b) Cr–Nb–V [@Luiz2026]. Symbols: observed. Shaded: composition range in which RHEA9 calculates a Laves phase as the first solid, on a grid of 2.5 at.%, which causes the steps in the outline. Dashed: the same without the ternary parameter.](figures/fig6_primary_phase.png)

In Cr–Nb–Ta every alloy is right, including the C14 type of the first Laves phase. This ternary, extrapolated from its binaries, needs no correction for this property. In Cr–Nb–V the extrapolation failed: the calculated Laves field ended at about 14 at.% V, while Laves phases solidify first up to 35 at.% V (Fig. 6), and seven cast alloys with Laves phase were predicted as single bcc. This is the weakness of Section 3.5 in its simplest form, and it prompted the ternary parameter of Section 2.4.

The parameter was fitted to other data, the tie-lines at 1623 K, so these alloys show how far it carries, although they are no longer an independent test of the database:

- *Cast phases.* The number of cast Cr–Nb–V alloys correctly predicted as single bcc or not rises from 16 to 21 of 23.
- *Laves phase at 1273 K.* Of 58 alloys with C15 in the section of Fedotov (redrawn in [@Luiz2026]), 56 are now right instead of 34. Of the six single-bcc alloys five are right instead of all six.
- *First phase.* There is no net gain. The Laves field now extends to 26 at.% V and includes two more Laves alloys, but also one bcc alloy, and both eutectic alloys miss the 10 % limit, one of them narrowly (11 %). The three alloys with the most V in the Laves field stay wrong. The authors attribute them to an unidentified phase, probably a C14 or C36 Laves phase, which transforms to C15 on cooling. Without these three, 16 of 20 are right.
- *A conflict.* In Fedotov's section at 1173 K, 29 alloys are given as single bcc, of which RHEA9 now reproduces only four (22 without the parameter). This section shows less C15 than the one 100 K higher, and at about 36 at.% Nb and 49 at.% V it disagrees with alloys annealed for 110 h at 1123 K, which contain C15 (cited in [@Luiz2026]). We did not use it, but we could not check the original paper. A new measurement at 1100–1200 K would settle the question.

## 3.8 Does machine learning improve the as-cast prediction?

We trained logistic regression and random forest models on 200 as-cast alloys: 60 from Borg et al., 118 from the compilation of Peivaste et al. [@Peivaste2023], and 22 from four recent papers. The features were the composition, empirical descriptors, and quantities from RHEA9, including *T*~0~ and a Scheil simulation. The logistic regression is regularized (*C* = 0.3), the forest has 200 trees with at least two alloys per leaf, and both weight the classes equally. We used five-fold cross-validation, repeated 20 times, in which all alloys of one element system stayed in the same fold. The labels of the 118 alloys were not checked, so these alloys served for training only; the scores refer to the other 82.

**Table 10.** Rules without training and the main trained models, on 82 as-cast alloys (26 multiphase).

| method | ROC AUC | balanced accuracy | MCC |
|------------------------|------|--------|------|
| RHEA9, window rule (AUC: solvus/solidus) | 0.68 | 0.65 | 0.48 |
| **RHEA9, window or *T*~0~ rule** | – | **0.73** | **0.61** |
| logistic regression, RHEA9 features | 0.78 | 0.65 | 0.34 |
| random forest, RHEA9 features | 0.71 | 0.65 | 0.44 |
| logistic regression, composition | 0.59 | 0.61 | 0.23 |
| logistic regression, empirical descriptors | 0.42 | 0.44 | −0.11 |

No trained model reaches the MCC of the simple rule. The best AUC difference to RHEA9 alone is +0.14 (95 % bootstrap interval +0.03 to +0.26), but it depends on yes/no features (which phase appears first below the solidus) that flip with small changes of the database, and it is not significant without the five doubtful alloys (AUC 0.81 against 0.76). The empirical descriptors do not transfer between the data sources.

On the 22 newer alloys, which were added after the rules had been fixed, the window rule finds 5 of 14 multiphase alloys, all with the right phase, and gives no false alarm on 8 single-bcc alloys. This is 13 of 22 right, clearly less than for the 62 alloys of Section 3.3. Five of the nine misses are V–Ti–Cr–Nb–Mo alloys whose second phase is doubtful. The *T*~0~ condition changes nothing here, because *T*~0~ is at most 300 K for all 22 alloys: it raises no false alarm, but its ability to find martensite remains untested outside the alloys on which it was chosen. The 22 alloys belong to only four composition series.

## 3.9 Alloys with aluminium

**Ternary systems.** Table 11 and Fig. 7a compare the calculated with the measured phase sets. Extrapolation from the binaries fails: 57 of 248 phase sets are right. With the ternary terms 151 are right. These data are largely those to which the assessments were fitted, so this is not an independent test. The systems in which the result stays poor are poor in the databases of the original authors as well. For Al–Cr–Ta, the first phase to solidify is right in 26 of 29 cast alloys [@Xia2024].

**Table 11.** Measured phase sets of ternary Al systems reproduced without and with the ternary terms. Sources: measured states, and the assessment used if it is a different paper. “Without” leaves out all ternary terms except those of the B2 order, and the phases that exist only in ternaries. The last column is the authors' own database, calculated with our procedure (–: not calculated, or no assessment).

| system | states | without ternary terms | RHEA10 | authors' database |
|------------------------------------|--------|--------|--------|--------|
| Al–Cr–Nb [@He2010] | 26 | 9 | 24 | 25 |
| Al–V–Zr [@Giesselmann2025] | 16 | 6 | 15 | – |
| Al–Nb–Zr [@Ye2026] | 46 | 11 | 31 | 39 |
| Al–Mo–Zr [@Chen2026] | 30 | 5 | 17 | 22 |
| Al–Nb–Ti [@Distl2022; @Witusiewicz2009] | 52 | 21 | 30 | – |
| Al–Ta–Ti [@Witusiewicz2011] | 32 | 0 | 13 | 14 |
| Al–Ti–Zr [@Kahrobaee2022; @Wang2020AlTiZr] | 18 | 0 | 9 | 8 |
| Al–Mo–Ti [@Witusiewicz2018] | 21 | 5 | 7 | 9 |
| Al–Cr–Ti [@Kainuma2000; @Witusiewicz2015] | 7 | 0 | 5 | – |
| **all** | **248** | **57** | **151** | |

![**Fig. 7.** Alloys with Al. (a) Share of the measured phase sets of Table 11 that is reproduced; the number of states is given in brackets. (b) Temperature at which bcc orders to B2. Of the alloys with two metals besides Al, those of Al–Nb–Ti (18 of 33) were used in the fit; the alloys with three or four metals [@Laube2020; @Laube2021; @Mueller2020; @Chen2019Acta; @Khanchych2025; @Radi2026] were not.](figures/fig7_aluminium.png){width=16cm}

**Single phase or not.** Table 12 shows the result for alloys with four or more elements. When the sets were first calculated, the database was no better than always answering "multiphase" (66 against 69 of 108 states). With version 11, 79 states are right (73 %; Matthews correlation coefficient, MCC, 0.44). This is less than for RHEA9 without Al (89 %, Section 3.4), and the lead over the fixed answer is not significant (*p* = 0.17, exact McNemar test). The states are not independent either: they come from 16 alloy systems, and resampling these gives a difference in accuracy of −0.10 to +0.33 (95 %). The gain is limited to alloys without Zr, where 31 of 39 states are right (always the more frequent answer: 20; *p* = 0.01, but these are only eight systems). With Zr there is no gain (48 of 69, against 49).

**Do the ternary terms help?** We calculated all 108 states again without them. Then 64 instead of 79 states are right (*p* = 0.006). Part of this gain is not blind, because misses decided which systems were added. In the last two sets, however, which were calculated with nearly final versions, the terms raise the score from 14 to 22 of 30 (*p* = 0.04). They therefore improve the prediction for alloys with more elements, but the database is still not clearly better than a fixed answer.

**Table 12.** Heat-treated alloys with Al and at least three other elements. Number of states that are right with the version first used and with the final version 11. Class: single-phase bcc or not; "fixed" always gives the more frequent answer of the set. Phase set: all phases right, for alloys not calculated before and where the source allows this decision. One series of [@Yurchenko2016] at three temperatures makes up about half of the sixth set.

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

**Whole phase set.** Of 93 states, 42 have all phases right, and 36 had them right at first. Always answering “one disordered bcc phase” would also be right in 36. RHEA10 therefore cannot be used to predict which phases form. The last two sets were blind tests of nearly final versions. The first of them failed clearly (2 of 14). The second gave 7 of 12, but did not pass the criterion set beforehand, because for one question, whether an Al–Zr compound is present, always giving the more frequent answer was better (10 against 9).

**B2 order.** This is the weakest point. Order was examined by diffraction or microscopy in 32 states. RHEA10 finds B2 in only 3 of the 22 states that contain it, and gives no false alarm in the other 10. Always answering "B2" would be right more often (22 against 13 of 32). Four of the 22 are furnace-cooled samples in which the order may have formed on cooling; without them the result is 3 of 18. The ordering temperatures show the reason (Fig. 7b). They agree with the measurements for Al–Nb–Ti (to which they were fitted; mean absolute error 27 K), and fairly well for Al–Mo–Ti and Al–Ta–Ti (82 and 68 K). In Al–Cr–Ti [@Kainuma2000] they are 280 K too high, and in ten alloys of Al with three or four metals they are on average 153 K too low (up to 345 K), without a positive correlation between calculated and measured values (rank correlation −0.38). In two further alloys, MoCrTi with 3 and 5 at.% Al, no transition was found, but RHEA10 gives one at 880 and 1000 K. For NbMoCrTiAl and TaMoCrTiAl the database of Müller et al. [@Mueller2020] is better: it gives 1333 K for both, RHEA10 1078 and 1286 K, and 1303 and 1382 K are measured.

**Cast alloys.** Of 22 as-cast alloys with Al from [@Borg2020], 21 are right. All but one are single-phase, so always answering “single phase” is right as often, and the test says little.

**Comparison with a commercial database.** Kozlík et al. [@Kozlik2026] list the phases calculated with TCHEA4 and TCHEA8 for their alloys at 1673 K. For the 26 alloys with Al, TCHEA8 answers the class question correctly in 25, TCHEA4 in 18 and RHEA10 in 17 cases; the whole phase set is right in 15, 8 and 12. In this comparison two bcc phases count as one, and oxygen and nitrogen are left out for all databases. RHEA10 was improved after its first result on these alloys (13 and 10), so its numbers are not blind. The study also has 16 alloys without Al. All are single bcc, and TCHEA4, TCHEA8 and RHEA9 all say so. These 16 are not part of the 92 entries of Section 3.4.

**Causes of the misses.** Three were identified after the scores:

- *Laves phases next to V, Mo and Zr.* In Al–Nb–Ti–V–Zr and Al–Mo–Nb–Ti–Zr alloys the measured Laves phase is not calculated. It is 0.4–3.0 kJ/mol of atoms short of stable. This is the weakness of Section 3.5 again.
- *Al–Ta–Zr.* The split into two bcc phases in Al–Ta–Ti–Zr alloys at 1173 K is missed by 50–100 K, because the calculated Al–Zr compound removes the Zr first. Without Al the calculated split agrees with the measured one. We know of no measured phase diagram of this ternary.
- *B2 with much Mo or Ta.* For Al–Mo–Ti and Al–Ta–Ti we found measured ordering temperatures only above 22 at.% Al, so the ordering energy at lower Al content is an extrapolation.

# 4. Discussion

## 4.1 Equilibrium, casting and what the database can answer

The two test sets measure different things. The database is the same in both, yet it is far better than always guessing single bcc after heat treatment and only slightly better as cast. The reason is that a cast alloy usually keeps the bcc phase in which it solidified, unless the second phase is already stable near the solidus, or forms without diffusion.

As-cast alloys, for which most data exist, are therefore a weak test of a thermodynamic database: a high score on them mainly shows that most cast alloys are single bcc. We recommend heat-treated alloys for such tests, although far fewer data exist.

The database can still say more about cast alloys than the equilibrium phases. The condition *T*~0~ > 600 K finds the martensitic alloys at almost no cost, because it needs only the Gibbs energies of bcc and hcp at the alloy composition. It rests on four alloys, however, which all contain Hf, Ti and Zr and come from two studies, and its threshold was chosen on them. The newer alloys contain no such case (Section 3.8), so a test on further Hf–Ti–Zr-rich alloys is needed. The trained classifiers did not improve on these two rules (Section 3.8). With 82 curated alloys, of which 26 are multiphase, a small gain could not be detected, so this result does not show that machine learning cannot help. Table 13 summarizes which questions the database can answer, judged by the tests of Section 3.

**Table 13.** Reliability of RHEA9-SGTE, and of its extension RHEA10-SGTE where stated, for different questions.

| question | reliability | evidence |
|----------------------------|-------------|--------------------------------|
| Is the alloy single bcc at a given temperature? | good | 82 of 92 heat-treated entries; 63 of 70 if more than 100 K from the calculated solvus |
| At which temperature does the single bcc phase end? | fair | inside the measured limits for 9 of 12 alloys; the others are off by at least 12, 35 and 109 K |
| Which compositions do two bcc phases have? | good for Ti–Ta–Zr and Ti–Nb–Zr | within 7 at.% (Table 6) |
| Which second phase forms? | poor | 18 of 41; Laves phases with V or W are not stable enough, and hcp stabilized by oxygen is outside the model |
| At which temperature does the alloy begin to melt? | fair | solidus 58 K too low on average in Nb–Ti–Zr (rms 79 K), up to 150 K in Nb-rich alloys (Table 8) |
| At which temperature is it fully molten? | hardly tested | one reliable measurement, 162 K below the calculated liquidus |
| Which phase solidifies first? | good for Cr–Nb–Ta, poor for V-rich Cr–Nb–V | 15 of 15 and 16 of 23 alloys (Table 9) |
| Alloys with Al (RHEA10): single phase or not? | fair without Zr, poor with Zr | 31 of 39 and 48 of 69 states; 66 of 108 when first calculated; a fixed answer gives 69 |
| Alloys with Al (RHEA10): is B2 present? | poor | found in 3 of 22 states |
| Is a cast alloy single bcc? | fair | 57 of 62 with the *T*~0~ rule, but 13 of the 22 newer alloys and 36 of 38 ternary Cr–Nb–(Ta,V) alloys (31 before the Cr–Nb–V parameter); solidification segregation is missed |

## 4.2 Comparison with other databases

RAPTOR [@Omprakash2026a; @Omprakash2026b] is open and covers the same elements, so it can be run on the same alloys. The comparison is not fully even, because misses in the test sets led to changes in RHEA9 but not in RAPTOR. We calculated all 92 heat-treated entries with its files and the solver and scoring of this work (Table 14). As a check, this procedure reproduces the result its authors report for 29 heat-treated and sintered alloys: 24 right. (For HfNbTiVZr we use the annealing temperatures of the original paper, which are 100 K higher than those in their table.)

**Table 14.** RHEA9 and RAPTOR on the same heat-treated alloys (class only).

| entries | database | class accuracy | single bcc kept | multiphase found | MCC |
|--------------|----------|--------------|---------|---------|------|
| all (92) | RHEA9 | 0.89 (82/92) | 49/51 | 33/41 | 0.78 |
| | RAPTOR | 0.79 (73/92) | 35/51 | 38/41 | 0.62 |
| first 45 (42 scored) | RHEA9 | 0.79 (33/42) | 14/15 | 19/27 | 0.61 |
| | RAPTOR | 0.83 (35/42) | 10/15 | 25/27 | 0.63 |
| later 58 (50 scored) | RHEA9 | 0.98 (49/50) | 35/36 | 14/14 | 0.95 |
| | RAPTOR | 0.76 (38/50) | 25/36 | 13/14 | 0.56 |

RHEA9 is right more often, but the two are wrong in different places. RAPTOR finds more of the multiphase alloys and predicts a second phase in 16 of the 51 single-bcc entries; RHEA9 does so in 2. Of the 29 entries on which they differ, RHEA9 is right in 19 and RAPTOR in 10 (*p* = 0.14, exact McNemar test). The overall difference is therefore not statistically significant. Resampling whole alloy systems leads to the same conclusion (difference in accuracy −0.06 to +0.23). It also depends on the choice of alloys: 8 of the 19 are Ti–Nb–Zr alloys, and on the first 45 entries RAPTOR is slightly better. No entry is wrong with both.

The Ti–Nb–Zr alloys show where the assessed binaries help. RAPTOR separates them into two bcc phases up to 1473 K, where single bcc is measured. In Section 2.3 we found the same tendency when the bcc enthalpy of Nb–Zr was shifted to the DFT value: the top of its miscibility gap rose from 1240 to 1710 K. RAPTOR is better where RHEA9 lacks stability, as in NbTiV2Zr, HfNbTiVZr and NbTiVZr. Because the errors differ, the two can be used together: in all 33 entries (20 alloys) for which both predict single bcc, single bcc was observed.

We could not run a commercial database, because we have no access to one. Besides the alloys of Section 3.9, published calculations exist for two alloys and one ternary system:

- *HfNbTaTiZr.* Ding et al. [@Ding2025] calculate a bcc solvus of 1303 K, and RHEA9 gives 1208 K. The alloy is single bcc at 1173 K [@Poulain2024], so both values are too high, that of RHEA9 by less. RAPTOR correctly predicts single bcc at 1173 K, but also at 1073 K, where a second phase is reported.
- *HfNbTaTiWZr.* With the commercial TCHEA1, Wang et al. [@Wang2019W] find that the bcc phase separates below 2013 K. In RHEA9 it does so from the solidus, at 2052 K. Both agree with the two bcc phases observed as cast.
- *Cr–Nb–V.* Luiz et al. [@Luiz2026] show the Laves field calculated with the commercial SSOL7. As read from their figure, none of the nine ternary alloys in which a Laves phase solidifies first lies clearly inside it (one lies on its boundary). Their own extrapolation from newer binary assessments contains four, and that of RHEA9 three (five with the ternary parameter). The missing stability with V is thus not specific to our database.

## 4.3 DFT as a test of assessed binaries

Four binaries were refitted and one was replaced because their bcc mixing enthalpy disagreed with DFT. In an isomorphous system the phase diagram fixes the difference between the solid and the liquid, but hardly the energy of either. An assessment can therefore reproduce the diagram and still have the wrong sign of the mixing enthalpy, as we found for Mo–Ti, Mo–V, V–W and Ti–W (Fig. 2). In the binary this has no visible consequence, or only a miscibility gap at temperatures where nobody has measured. In a multicomponent alloy the energies of all pairs add up and decide whether the bcc phase separates. A comparison with DFT is a quick way to find such cases, and we recommend it before binaries are combined into a multicomponent database.

DFT did not replace the assessment, for three reasons:

- Where measured miscibility gaps exist, as in Nb–Zr, the DFT enthalpy contradicts them.
- For Ti, Zr and Hf the reference state is a problem. Ideal bcc is unstable at 0 K, and for Ti the correction is 5.4 kJ/mol, as large as many of the mixing enthalpies.
- For the Laves phases the deviations between DFT and the assessed energies reach 9–11 kJ/mol of atoms, several times the 1–4 kJ/mol that separate right from wrong predictions (Section 3.5).

The adopted enthalpies also shift the difficulty to the entropy. With the DFT enthalpy fixed, the melting data require a large negative excess entropy in Mo–V, which leaves only 0.5 J/mol/K of mixing entropy at *x* = 0.5. In W-rich Ti–W the mixing entropy even becomes negative. Such values are unlikely for a random alloy. They may point to short-range order, to errors in the old melting data, or to an enthalpy that changes with temperature. Vibrational calculations or new calorimetry on these two systems could decide between these explanations.

## 4.4 How independent are the tests?

As described in Section 3.4, no parameter was fitted to the test alloys, but some misses prompted checks of binaries. A reader may fairly ask which score to trust. We suggest two values: 40 of 43 for the entries that were calculated for the first time after their labels had been fixed, and 0.79 for the first 45, which contain more multiphase alloys and more difficult systems. The first is flattered by the many alloys from two well-behaved ternaries, and the second by the changes it prompted. For a new alloy we would expect an accuracy between the two, and a lower one for alloys that contain V together with Cr, Hf or Zr.

The labels limit the test as well. Reported phases depend on annealing time, cooling rate and oxygen content, which are often not given. Several of the remaining misses may be errors of the observation rather than of the calculation, for example the hcp phase reported at 1473 K in V–Ti–Cr–Nb–Mo alloys. We kept such entries in the score, because removing them after the calculation would bias it.

## 4.5 What the extension with aluminium shows

The nine-element database works mainly because its binaries carry most of the information. With Al this is no longer so. The binaries alone reproduce a quarter of the ternary phase sets, and ternary descriptions are needed: they raise the class score for alloys with more elements from 64 to 79 of 108. They do not guarantee good predictions, however. Al forms strong bonds with Ti, Zr, Hf and Nb, so many compounds compete with bcc within a few kJ/mol, and an error of 1 kJ/mol can decide which phase appears.

The order of the bcc phase is a further problem. The assessed Gibbs energy of bcc already contains the effect of order in the binaries, so an ordering term cannot simply be added or changed: whatever stabilizes B2 also moves all other equilibria of bcc. For Al–Nb–Ti both could be corrected together; for Al–Cr–Ti this failed. DFT energies of ordered cells were of little help here. They give the right trend with the Al content, but ordering energies for Al–Nb–Ti that are too weak by about 15 kJ/mol.

The difference between the first and the final score, 61 and 73 %, is a warning for other work as well. If only the final score were given, the reader could not see that part of it was reached by adding the systems in which the test alloys had failed. For a new alloy with Al, we expect a result closer to the first score. We nevertheless publish the extension. To our knowledge it is the only open database that describes all binaries of Al and the nine metals, and its failures show which measurements are needed.

## 4.6 Limitations and further work

- **Ternary systems.** Only four of the 84 ternaries have parameters of their own; the others are extrapolated. The Cr–Nb–V parameter shows what a few tie-lines can achieve, but also that one constant does not describe solidification and the sections at 1123–1273 K equally well. Measured Laves compositions and phase fractions in Cr–V–Ta, Cr–W–Ta and Hf–V–Nb alloys would allow the same step there (Section 3.5). Two new assessments, of Cr–Hf–Nb [@deOliveira2026] and Al–Cr–Zr [@Ye2026AlCrZr], were found after the databases had been frozen and are not included.
- **Estimated Laves endmembers.** Of the 155 endmembers, 83 are estimates. Changing them by −15 or +30 kJ per mole of formula units moves the phase boundaries by at most 44 K (Section 2.2). This matters only for alloys close to their solvus. Measured solubilities of a third element in the Laves phases could replace the estimates.
- **Laves phase amounts.** For NbVZr at 1373 K, RHEA9 gives Laves phase only, where 28 % bcc is measured [@Li2021].
- **Melting range.** The solidus of multicomponent alloys is too low, mostly by 50 to 150 K in alloys with more than about 20 at.% Nb (Section 3.6). For choosing a homogenization temperature this error is on the safe side. The liquidus is tested by only one reliable measurement. New measurements of solidus and liquidus, first in Nb–Ti–Zr, would show whether ternary parameters are needed. For Cr-containing alloys we found no reliable melting temperatures; Section 3.7 tests only which phase solidifies first.
- **Uncertain binaries.** Besides the entropies of Mo–V and Ti–W, the bcc Gibbs energy of V–W is uncertain by about ±2.5 kJ/mol.
- **Alloys with Al.** RHEA10 is a first extension. About a quarter of its added parameters are estimates, and we have not tested how much the results depend on them. B2 is too weak in alloys rich in Mo or Ta and about 280 K too stable in Al–Cr–Ti. The Al–Nb–Ti correction was fitted between 1173 and 2600 K; below, it is an extrapolation. The most useful new data would be ordering temperatures of Al–Mo–Ti and Al–Ta–Ti alloys with 5 to 20 at.% Al, tie-lines in Al–Ta–Zr, and Laves phase compositions in Al–Nb–Ti–V–Zr.
- **Missing elements and phases.** Oxygen and nitrogen are not included, and RHEA9 has no B2 order. In RHEA10, the orthorhombic phases of Al–Nb–Ti are missing. Oxygen matters most for the comparison with experiments, because it can stabilize hcp and a second bcc phase in alloys with Hf, Ti and Zr [@Poulain2024].

Because every parameter has a documented source and the database is rebuilt by a script, such changes can be made one at a time, and their effect on all tests can be seen at once. We regard this as the main practical advantage of an open database.

# 5. Conclusions

RHEA9-SGTE is an open CALPHAD database for the nine refractory elements Cr, Hf, Mo, Nb, Ta, Ti, V, W and Zr. The three questions of the introduction can be answered as follows.

1. **Can published binaries be merged unchanged?** Largely yes. Of the 36 binaries, 27 were taken unchanged from the SGTE collection, and the merged database reproduces the phase sets and Gibbs energies of all 36 source files. For the merging, only the Laves phases needed work: three systems had to be adapted to a common convention, and 83 endmembers had to be estimated. The results depend little on these estimates.
2. **Which binaries are doubtful?** Five have a bcc mixing enthalpy that disagrees with DFT: Mo–Ta, Mo–Ti, Mo–V, V–W and Ti–W. Their phase diagrams hardly show this, but it matters in alloys with more elements. Hf–Nb, V–Zr and Cr–Ti were changed on phase-equilibrium evidence. DFT is a good detector of such cases, but it does not replace the assessment.
3. **How well are real alloys predicted?** After heat treatment, the database is right in 82 of 92 cases about whether an alloy is single bcc. No parameter was fitted to these alloys, but misses among them prompted the checks of V–Zr, Hf–Nb and Mo–V, and misses in cast Cr–Nb–V alloys prompted a ternary parameter. Of the 43 entries calculated for the first time after their labels had been fixed, 40 were right. The type of the second phase is not reliable (18 of 41). For as-cast alloys, equilibrium is only slightly better than always assuming single bcc (53 against 49 of 62), because the misses come from martensite, segregation and metastable phases. On 22 newer as-cast alloys only 13 are right, partly because the second phase of five of them is doubtful. A criterion based on *T*~0~ finds the martensitic alloys, but it needs a test on new alloys. The calculated solidus is mostly too low, on average by 58 K in Nb–Ti–Zr alloys. The first phase to solidify is right in all 15 ternary Cr–Nb–Ta alloys, but in only 16 of 23 Cr–Nb–V alloys.

Machine learning on the as-cast data available today did not reliably improve on these rules. Compared with the open DFT-based databases of RAPTOR [@Omprakash2026a; @Omprakash2026b], RHEA9 is right more often on the heat-treated alloys (82 against 73 of 92), but the difference is not statistically significant, and the two fail on different alloys.

The extension to Al, RHEA10-SGTE, shows how far the same approach carries. With parameters for ten ternary systems it reproduces 151 of 248 measured ternary phase sets. For alloys with more elements it decides correctly in 79 of 108 cases whether the alloy is a single bcc phase, but in only 66 when they were first calculated; a fixed answer gives 69. The ternary parameters account for 15 of the 79. B2 order is mostly missed. We regard the extension as a starting point for further assessment, not as a tool for design.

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
