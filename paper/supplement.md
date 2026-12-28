---
title: "Supplementary material for: RHEA9-SGTE: an open CALPHAD database for refractory high-entropy alloys of Cr, Hf, Mo, Nb, Ta, Ti, V, W and Zr, tested against as-cast and annealed alloys, with a first extension to Al"
author: "[authors and affiliations: to be completed]"
bibliography: references.bib
csl: elsevier-with-titles.csl
link-citations: true
---

Sections, tables and figures whose number starts with S are in this file; all others are those of the paper. The references are numbered separately and listed at the end.

# S1. Laves phases: convention and estimated endmembers

The Laves phases are described as (A,B)~2~(A,B)~1~. A shared Laves phase requires that every source treats the pure endmembers alike. The LB datasets use *G*(*i*:*i*) = 3 *G*~*i*~^SER^ + 15 kJ per mole of formula units, and we adopted this convention throughout. Three sources had to be adapted:

- **Cr–Hf and Cr–Ti** use DFT-based endmembers. We replaced the pure and antisite endmembers by the convention, kept the energy of the stoichiometric compound, and refitted the antisite interactions to the Gibbs energy of the original phase. The rms deviation is 68 J/mol for Cr–Hf and 77–82 J/mol for Cr–Ti. The phase sets of the original and harmonized Cr–Hf diagrams agree at 99.7 % of the grid points; the polytype transitions of TiCr~2~ move by at most 32 K.
- **W–Zr** treats ZrW~2~ as a line compound. We folded it into the C15 phase, with antisite interactions that keep the composition within 1/3 ± 0.005.

Of the 155 endmembers of the merged C15, C14 and C36 phases, 83 have no source. The pure ones follow the convention. The mixed ones, for pairs without such a Laves phase, are set to 2 *G*~*i*~^SER^ + *G*~*j*~^SER^ + 60 kJ. The size was chosen on the binaries alone: +15 kJ makes a false Laves phase stable in six of them and +30 kJ in four, whereas with +45 kJ and above all 36 are reproduced. We took +60 kJ to leave a margin, because a Laves phase gains more configurational entropy in a multicomponent alloy than in a binary.

The results depend little on this choice. We rebuilt the database with +45 and +90 kJ. For the 33 as-cast alloys with Cr, V or W the solidus changes by at most 19 K and the solvus by at most 34 K, and no alloy changes class. Of the 92 scored heat-treated entries (Section 2.6), none changes its phases with +90 kJ. With +45 kJ two do, and one of them, CrNbTiW, whose temperature is close to the calculated solvus, forms the reported second phase (83 instead of 82 right). We kept +60 kJ, because choosing the value by this score would make the benchmark part of the fit.

# S2. Notes on the changed binaries

*Mo–Ta.* Six published assessments give excess Gibbs energies between −2 and −18 kJ/mol at 1800 K and *x* = 0.5. The three with a temperature-dependent bcc interaction (among them Xiong et al. [@Xiong2004] and Rajkumar et al. [@Rajkumar2020]) agree at 1200 K, where electromotive-force measurements exist, but they need excess entropies of −6 to −9 J/mol/K. These exceed the ideal mixing entropy. DFT gives about −11 kJ/mol for the random alloy and −18 kJ/mol for ordered B2, so the larger published enthalpies resemble the ordered compound. We could not obtain the original measurements; the agreement of the three assessments stands in for them.

*Mo–Ti.* The assessment of Saunders [@Saunders1998] is almost ideal in bcc, against −7 to −9 kJ/mol in two DFT sets. The refit has no bcc miscibility gap, in line with the ab initio diagram of Barzilai et al. [@Barzilai2017]. Its targets are calculated boundaries of published assessments, not raw data.

*Mo–V.* Yang et al. [@Yang2021] reported a bcc miscibility gap below 1124 K from alloys annealed for 70 days. Their own diffusion couple shows mixing over only 1–2 µm in that time, while the two regions in the alloys are 50–100 µm wide. We therefore read the two compositions as casting segregation and did not fit the gap. The fitted entropy term is large and rests on the width of the measured freezing range [@Rudy1969] alone. The "liquidus" points of that work are temperatures at which the specimen collapsed, so they are lower limits.

*V–W.* The assessment used before [@Bratberg2005] has a positive mixing enthalpy and an unmeasured bcc gap below 1070 K. All first-principles studies we found give a negative enthalpy, e.g. [@Muzyk2011]. The melting data do not fix the entropy term; the bcc Gibbs energy is uncertain by about ±2.5 kJ/mol at 1473 K.

*Ti–W.* This system has a measured bcc gap [@Rudy1969]. The older assessment [@Jonsson1996] and that of Spitaler and Romaner [@Spitaler2025] reproduce the gap and the solidus about equally well, but only the latter also agrees with DFT (rms 0.8 against 4.9 kJ/mol) and with the measured eutectoid temperature. Its mixing entropy becomes negative in W-rich alloys (−1.3 J/mol/K at 75 % W and 1500 K), which is doubtful.

*Reference state of Ti.* DFT mixing enthalpies are given relative to ideal bcc Ti, which is unstable at 0 K. Molecular dynamics places real bcc Ti 5.4 kJ/mol lower [@Angqvist2019], and our fitted reference gives 5.3 kJ/mol. At *x* = 0.5 the correction is +2.7 kJ/mol. It explains part of the remaining difference for Mo–Ti in Fig. 1.

*DFT calculations.* All our calculations were done with Quantum ESPRESSO [@Giannozzi2017] and projector-augmented-wave datasets of the PSlibrary [@DalCorso2014]. The 252 bcc cells (22 binary, 101 ternary, 99 quaternary and 30 with five or six elements) were not calculated for this work but taken from our earlier study [@Abdelghafar2026; @Abdelghafar2026data]. They are relaxed special quasirandom structures of 32–40 atoms, calculated with the PBEsol functional [@Perdew2008], cutoffs of 55 and 550 Ry, and a Gaussian smearing of 0.009 Ry. The 22 C15 cells of Section 3.4 are 6-atom cells, calculated with PBE [@Perdew1996], cutoffs of 60 and 650 Ry, an 8 × 8 × 8 *k*-point mesh, and without spin polarization. In the mixed C15 cells each composition is represented by one ordered arrangement only.

Over all 36 systems the changes lower the rms difference to DFT from 6.6 to 5.2 kJ/mol, and the median from 4.1 to 2.9 kJ/mol. This is partly by construction, because DFT values were used in the four refits. The largest remaining outliers are Cr–Zr (−21.6 kJ/mol) and V–Zr (−10.2 kJ/mol). Both have little mutual solubility in bcc, so neither experiment nor DFT (bcc Zr is unstable at 0 K) constrains the value well. The nine Hf and Zr binaries within the six-element subset were also tested with their bcc enthalpy shifted to DFT. This contradicts measured diagrams, e.g. it moves the top of the Nb–Zr bcc gap from 1240 to 1710 K (measured: about 1250 K), so the shift was not adopted.

Three further systems were changed on phase-equilibrium evidence:

- **Hf–Nb.** Ghosh et al. [@Ghosh2002] replaces Fernández Guillermet [@Guillermet1996], which forms hcp in Nb-rich alloys where three studies find single bcc.
- **V–Zr.** Cui et al. [@Cui2016] replaces Servant [@Servant2005], whose eutectoid is 24 K too low (1046 against 1070 K).
- **Cr–Ti.** Flores et al. [@Flores2024] replaces Saunders [@Saunders1998], which lacks the C36 phase and has a formation enthalpy of TiCr~2~ of only −0.6 kJ/mol-atom (−6.8 to −11.4 in the other assessments).

# S3. Ternary parameters of RHEA9

Published ternary parameters belong to the binaries they were fitted on. We therefore tested each candidate on the RHEA9 binaries, and adopted 29 parameters in four systems:

- **Ti–Mo–Ta:** a bcc interaction of +20 kJ/mol, fitted to the positive ternary excess in DFT and limited by the absence of a bcc gap at 873 K [@Nikitin1971]. The published value of −155 kJ/mol [@Marker2018] opens a false gap on our binaries.
- **Ti–V–Zr:** +26 kJ/mol in bcc and +13 kJ/mol in the liquid, fitted to 14 tie-lines and the ternary eutectic of Cui et al. [@Cui2016], and one C15 endmember for the solubility of Ti in V~2~Zr.
- **Nb–V–Zr:** 23 C14 and C15 parameters of Sun et al. [@Sun2024]. With them 9 of 11 measured phase sets at 1473 K are reproduced (none before).
- **Cr–Nb–V:** an interaction of −60 kJ per mole of formula units between Cr and V in (Cr,V)~2~Nb, fitted to the five C15–bcc tie-lines measured at 1623 K by Takasugi et al. [@Takasugi1995], as redrawn by Luiz et al. [@Luiz2026]. The rms deviation of the phase compositions falls from 7.8 to 3.2 at.%; values from −50 to −70 kJ fit almost equally well. C14 received the same value by assumption. The need for this parameter was shown by the tests of Section 3.5, which were not used in the fit.

A published Ti–Nb–Ta parameter [@Marker2018] was rejected for the same reason as that for Ti–Mo–Ta. All other ternaries are extrapolated.

**Table S1.** Measured phase sets reproduced, and rms error of the phase compositions (at.%). The parameters were fitted to, or taken from, these data, so this is not an independent test.

| | binaries before the V–Zr change | RHEA9 |
|---|---|---|
| Nb–V–Zr, 1473 K [@Sun2024] | 0/11, 7.6 | 9/11, 2.3 |
| Ti–V–Zr, 1073 K [@Cui2016] | 2/6, 11.9 | 5/6, 4.6 |
| Ti–V–Zr, 1273 K [@Cui2016] | 4/8, 11.6 | 6/8, 6.4 |

# S4. Labels of the test alloys

**As-cast alloys.** Sixty-two alloys of the dataset of Borg et al. [@Borg2020] lie within the nine elements. Each observation was traced to its paper (DOI). For 20 alloys the label was also checked in the paper, a full text where available; the other 42 labels are those of the dataset. The checks concentrated on labels that other sources contest and on papers we could obtain. All 13 multiphase alloys are among the checked ones, and all 42 unchecked alloys are listed as single bcc, so a second phase overlooked in the dataset would go unnoticed here. The class changed for five. For example, the two W-containing alloys listed as bcc + Laves have two bcc phases [@Wang2019W]. An alloy is *predicted single bcc* if its single-bcc window is at least 100 K wide. Any limit up to 200 K gives the same scores.

**Heat-treated alloys.** The second set has 103 entries (alloy and temperature) for annealed or sintered alloys. Of these, 29 come from the compilation of Omprakash et al. [@Omprakash2026b] and 74 from papers read in full, among them the Ti–Ta–Zr and Ti–Nb–Zr series of Whitfield et al. [@Whitfield2020; @Whitfield2021]. Eleven entries are listed but not scored: the paper shows remaining segregation, the second phase formed on cooling or through oxygen and nitrogen, the anneal was too short, the observation contradicts a longer one or is undecided, or the entry is a duplicate. The 92 scored entries cover 51 alloys in 30 systems between 773 and 2073 K.

# S5. Heat-treated alloys: errors, solvus temperatures and phase compositions

The intervals of Table 4 treat all entries as independent, which they are not, because alloys of one system tend to be right or wrong together. If whole systems are resampled instead (bootstrap), the 95 % interval of the accuracy widens to 0.77–0.97. The advantage over always predicting bcc remains clear (+0.22 to +0.49).

*How independent is this test?* No parameter was fitted to these alloys, and only one of them, NbVZr, belongs to a system with ternary parameters. However, misses among the first 45 entries prompted the checks of V–Zr and Hf–Nb, so these entries are partly development data; the V–Zr change alone raised their accuracy from 0.69 to 0.81. The later entries are a cleaner test. In the first run on them 47 of 50 were right, and 40 of the 43 for which no result had existed. Two of the three misses have since become right in Table 4 and no longer count as blind: CrMoNbV at 1673 K, which prompted the check of Mo–V, and Ti~20~V~19~Cr~20~Nb~20~Ta~21~ at 1473 K, which the Cr–Nb–V parameter corrects. The change of Ti–W had the opposite effect and turned the borderline CrNbTiW into a miss. The later entries are also partly easy: 36 of the 50 belong to two ternary systems studied by one group.

Fig. 4 shows the errors against the distance from the calculated solvus. Of the 10 wrong entries, 3 lie within 35 K of it, which is within the numerical and thermodynamic uncertainty:

- HfNbTaTiZr at 1173 K is single bcc after 1000 h when protected from oxygen [@Poulain2024]; RHEA9 splits it into two bcc phases below 1208 K.
- The other two are Ti5Nb56Zr39 at 1173 K (solvus 1185 K) and CrNbTiW at 1673 K (1651 K).

Four more are V–Ti–Cr–Nb–Mo alloys at 1473 K whose reported hcp phase [@Liang2025] is doubtful at this temperature. The remaining three are NbTiV2Zr, HfNbTiVZr and NbTiVZr (1273 K). The first two lack a V-rich Laves phase or a second bcc phase; in the third the separation of the bcc phase is underestimated.

Twelve alloys were annealed at several temperatures and change from multiphase to single bcc between two of them. Their solvus is thus known within limits, which are 100 to 500 K apart. The calculated solvus lies between the limits for nine alloys. It is too high by at least 12 K for Ti5Nb56Zr39 and by at least 35 K for HfNbTaTiZr, and too low by at least 109 K for NbTiVZr.

Where phase compositions were measured, they can be compared directly (Table S2). In the Ti–Ta–Zr and Ti–Nb–Zr alloys the calculated compositions agree within 7 at.%, and the gaps are slightly too wide. None of these data were used in the database.

**Table S2.** Measured and calculated phase compositions (at.%).

| alloy, temperature | phase | measured | RHEA9 |
|--------------|--------|-------------|---------------|
| Ti45Ta25Zr30, 1173 K [@Whitfield2020] | Zr-rich bcc | Ti 46, Ta 21, Zr 33 | Ti 46.7, Ta 20.5, Zr 32.7 |
| | Ta-rich bcc | Ti 37, Ta 52, Zr 11 | Ti 31.9, Ta 58.9, Zr 9.2 |
| Ti5Nb40Zr55, 973 K [@Whitfield2021] | Zr-rich bcc | Ti 4.3, Nb 28.6, Zr 67.1 | Ti 6.0, Nb 24.5, Zr 69.5 |
| | Nb-rich bcc | Ti 4.8, Nb 82.7, Zr 12.5 | Ti 2.2, Nb 86.7, Zr 11.1 |

# S6. The type of the second phase, and trials with more stable Laves phases

*Missing hcp (9 entries).* Five are Nb–Ti–V–Zr alloys [@King2019; @Yurchenko2016]. Their reported hcp regions contain 10–29 at.% Nb + V, and the anneals were above the transus of a Ti–Zr alloy with the same Ti:Zr ratio, so hcp cannot be an equilibrium phase of the four metals there. In three Nb–Ti–Zr entries the hcp is rich in oxygen and lies near grain boundaries [@Whitfield2021]. The ninth is nanocrystalline HfNbTaTiZr at 1073 K [@Schuh2018]. Oxygen and cooling are the likely origins, and the database contains no oxygen.

*Missing Laves phases (7 entries).* Laves phases with V or W are not stable enough. C15 is 2.9–3.5 kJ/mol of atoms short of stability in the CrTaVW alloys [@Waseem2018] at 1773 K, 1.0–1.3 in CrMoNbV [@Feng2021] at 1373–1473 K, and 1.1–1.6 in HfNbTiVZr (1173 K) and NbTiV2Zr (1473 K). The binary Laves phases ZrV~2~ and HfV~2~ are right, and lowering the binary endmembers would create false Laves phases in V–Nb and V–Ti. The missing stability is therefore a ternary effect. For Cr–Nb–V, measured tie-lines allowed us to fit it (Section 2.4). This corrected Ti~20~V~19~Cr~20~Nb~20~Ta~21~, and reduced the shortfall in CrMoNbV from about 4 kJ/mol to the value above. For the other systems we lack data. DFT cannot supply it either: on the assessed Laves phases our PBE energies deviate by up to 9–11 kJ/mol of atoms, in both directions.

To see how much this weakness matters, we added artificial three-element C15 interactions that leave all binaries unchanged, and rescored both sets (Table S3). Their sizes were chosen by hand to close the known gaps, so the result is a best case, not a proposal.

**Table S3.** Trial variants with more stable (Cr,V)~2~(Nb,Ta) (for Nb in place of the fitted value), (Cr,W)~2~(Nb,Ta) and V~2~(Zr,Hf,Nb,Ti) Laves phases.

| | RHEA9 | medium | strong |
|------------------------|--------|--------|--------|
| heat-treated: class accuracy | 0.89 (82/92) | 0.89 (82/92) | 0.90 (83/92) |
| heat-treated: type right | 18/41 | 21/41 | 25/41 |
| heat-treated: single bcc kept | 49/51 | 49/51 | 48/51 |
| as cast, 82 curated alloys: MCC of window or *T*~0~ rule | 0.61 | 0.61 | 0.61 |

The Laves phases limit mainly the type of the second phase, which could rise from 44 to about 61 %. The class accuracy hardly changes, and none of the 82 curated as-cast alloys changes class. The strong variant also forms Laves phases where none is observed, for example in single-bcc Ti~24~V~24~Cr~5~Nb~21~Ta~27~. Measured Laves compositions in V- and W-containing alloys would be needed for a real improvement.

# S7. Melting temperatures

Few melting temperatures have been published for alloys of three or more of the nine elements. We collected those we could find in papers and handbooks and compared them with the calculated solidus and liquidus (Fig. S1). None of them was used in building the database.

*Maps of ternary systems.* Two maps are reproduced in a report of 1963 [@English1963], from which we read them. We checked each on its binary edges first. The melting temperatures of Nb–Ti–Zr by Mikheev and Belousov [@Mikheev1961] agree there with the calculated solidus (rms 23 K, 20 points), so we read them as solidus temperatures. The liquidus map of Cr–Mo–Nb [@Goldschmidt1961] disagrees with the assessed binaries: its Cr–Nb edge lies 229 K below the liquidus on average, and in Mo–Nb it falls below the melting points of both metals, where the assessed diagram has no minimum. We did not use it. Its ternary points lie on average 234 K below the calculated liquidus and 16 K below the calculated solidus.

*Single alloys.* The liquidus of MoNbTaWZr was measured by electrostatic levitation [@Wang2016ESL] and the melting temperature of homogenized HfNbTiVZr with a pyrometer [@Feuerbacher2018]. Handbooks list melting points of eight commercial Nb and Ta alloys without naming the method [@Schmidt1963Nb; @Schmidt1963Ta]; we left out values marked as estimated or calculated.

**Table S4.** Calculated minus measured melting temperature (K).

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

![**Fig. S1.** Calculated minus measured melting temperature. (a) Solidus of Nb–Ti–Zr against the map of Mikheev and Belousov [@Mikheev1961]. (b) Solidus and liquidus of single alloys [@Wang2016ESL; @Feuerbacher2018; @Schmidt1963Nb; @Schmidt1963Ta]; for MoNbTaWZr only the liquidus was measured.](figures/figS1_melting.png)

The calculated solidus is mostly too low. In Nb–Ti–Zr it is right up to about 15 at.% Nb and then falls below the measured values by up to 150 K. Nearly all measured values (52 of 54) still lie between the calculated solidus and liquidus, if this interval is widened by 20 K on both sides. The commercial alloys and HfNbTiVZr show the same tendency, with one exception: for Nb–10Ti–5Zr (wt%) the handbook value lies 208 K below the calculated solidus. It is doubtful, because the Nb–Ti–Zr map gives a value more than 200 K higher at this composition. Without this alloy the mean deviation of the commercial alloys is −48 K and the rms deviation 61 K.

Three causes are possible. Nb–Ti–Zr has no ternary parameters in RHEA9, and an attractive interaction in the solid would raise the solidus. Melting that is noticed too late during heating gives too high a measured solidus, although this did not happen on the binary edges. Finally, the map itself rises by 100 K within about 4 wt% Nb near 30 wt% Nb, which is unusual for a continuous solid solution. We did not adjust the database, because one old map is not enough evidence.

For comparison, the average of the melting points of the elements is 176 K too high for the 54 ternary alloys (rms 188 K). For the dilute commercial alloys, however, this simple average is not clearly worse than the database (rms 90 K without Nb–10Ti–5Zr).

# S8. The first phase to solidify in alloys with Cr

Two recent papers report which phase solidifies first in arc-melted alloys, 19 of Cr–Nb–Ta [@Silveira2026] and 27 of Cr–Nb–V [@Luiz2026]. They give no liquidus temperatures, but the first phase tests the balance between the liquid, bcc and the Laves phases near the melting temperature. We wrote down the labels and the scoring rules before calculating these alloys, at a time when RHEA9 had no parameter for Cr–Nb–V. The first solid must be of the observed kind, bcc or Laves. Alloys with only a eutectic microstructure count as right if at most 10 mol% is solid when the second solid phase appears. Table S5 gives the result for the 38 ternary alloys. Of the eight binary entries (six different compositions), seven are right; the eighth misses the 10 % limit narrowly (10.5 %).

**Table S5.** First phase to solidify, and single bcc or not after casting (window rule); number of alloys right.

| | Cr–Nb–Ta | Cr–Nb–V, extrapolated (first run) | Cr–Nb–V, with ternary parameter |
|----------------------|--------|-------------|-------------|
| observed first phase: bcc | 1/1 | 12/12 | 11/12 |
| Laves | 9/9 | 3/9 | 5/9 |
| eutectic (bcc and Laves together) | 5/5 | 1/2 | 0/2 |
| **all** | **15/15** | **16/23** | **16/23** |
| cast alloy single bcc or not | 15/15 | 16/23 | 21/23 |

In Cr–Nb–Ta every alloy is right, including the C14 type of the first Laves phase. This ternary, extrapolated from its binaries, needs no correction for this property. In Cr–Nb–V the extrapolation failed: the calculated Laves field ended at about 14 at.% V, while Laves phases solidify first up to 35 at.% V (Fig. 5), and seven cast alloys with Laves phase were predicted as single bcc. The cause is the same as in Section 3.4: Laves phases with V are not stable enough. This prompted the ternary parameter of Section 2.4.

The parameter was fitted to other data, the tie-lines at 1623 K, so these alloys show how far it carries, although they are no longer an independent test of the database:

- *Cast phases.* The number of cast Cr–Nb–V alloys correctly predicted as single bcc or not rises from 16 to 21 of 23.
- *Laves phase at 1273 K.* Of 58 alloys with C15 in the section of Fedotov (redrawn in [@Luiz2026]), 56 are now right instead of 34. Of the six single-bcc alloys five are right instead of all six.
- *First phase.* There is no net gain. The Laves field now extends to 26 at.% V and includes two more Laves alloys, but also one bcc alloy, and both eutectic alloys miss the 10 % limit, one of them narrowly (11 %). The three alloys with the most V in the Laves field stay wrong. The authors attribute them to an unidentified phase, probably a C14 or C36 Laves phase, which transforms to C15 on cooling. Without these three, 16 of 20 are right.
- *A conflict.* In Fedotov's section at 1173 K, 29 alloys are given as single bcc, of which RHEA9 now reproduces only four (22 without the parameter). This section shows less C15 than the one 100 K higher, and at about 36 at.% Nb and 49 at.% V it disagrees with alloys annealed for 110 h at 1123 K, which contain C15 (cited in [@Luiz2026]). We did not use it, but we could not check the original paper. A new measurement at 1100–1200 K would settle the question.

# S9. Machine learning on as-cast alloys

We trained logistic regression and random forest models on 200 as-cast alloys: 60 from Borg et al., 118 from the compilation of Peivaste et al. [@Peivaste2023], and 22 from four recent papers. The features were the composition, empirical descriptors, and quantities from RHEA9, including *T*~0~ and a Scheil simulation. The logistic regression is regularized (*C* = 0.3), the forest has 200 trees with at least two alloys per leaf, and both weight the classes equally. We used five-fold cross-validation, repeated 20 times, in which all alloys of one element system stayed in the same fold. The labels of the 118 alloys were not checked, so these alloys served for training only; the scores refer to the other 82.

**Table S6.** Rules without training and the main trained models, on 82 as-cast alloys (26 multiphase).

| method | ROC AUC | balanced accuracy | MCC |
|------------------------|------|--------|------|
| RHEA9, window rule (AUC: solvus/solidus) | 0.68 | 0.65 | 0.48 |
| **RHEA9, window or *T*~0~ rule** | – | **0.73** | **0.61** |
| logistic regression, RHEA9 features | 0.78 | 0.65 | 0.34 |
| random forest, RHEA9 features | 0.71 | 0.65 | 0.44 |
| logistic regression, composition | 0.59 | 0.61 | 0.23 |
| logistic regression, empirical descriptors | 0.42 | 0.44 | −0.11 |

No trained model reaches the MCC of the simple rule. The best AUC difference to RHEA9 alone is +0.14 (95 % bootstrap interval +0.03 to +0.26), but it depends on yes/no features (which phase appears first below the solidus) that flip with small changes of the database, and it is not significant without the five doubtful alloys (AUC 0.81 against 0.76). The empirical descriptors do not transfer between the data sources.

On the 22 newer alloys, which were added after the rules had been fixed, the window rule finds 5 of 14 multiphase alloys, all with the right phase, and gives no false alarm on 8 single-bcc alloys. This is 13 of 22 right, clearly less than for the 62 alloys of Section 3.2. Five of the nine misses are V–Ti–Cr–Nb–Mo alloys whose second phase is doubtful. The *T*~0~ condition changes nothing here, because *T*~0~ is at most 300 K for all 22 alloys: it raises no false alarm, but its ability to find martensite remains untested outside the alloys on which it was chosen. The 22 alloys belong to only four composition series.

# S10. Construction of RHEA10-SGTE

RHEA10-SGTE keeps all 521 parameters of RHEA9 and adds 1471. Of these, 82 are copies of the bcc parameters that the B2 model needs, and 382 are estimates, most of them (224) endmembers of the σ phase. Without Al it gives the same result as RHEA9 from 500 to 2700 K (checked for the 36 binaries up to 900 K and for more than 300 random compositions).

*A corrected endmember.* In the Al–Nb–Ti assessment [@Witusiewicz2009] the Al~2~Ti phase without Al, with Nb and Ti on its two sublattices, lies only 0.1 kJ/mol of atoms above the elements. RHEA10 up to version 1.0.1 therefore formed an Al~2~Ti phase without Al in Nb–Ti alloys with 0 to 3 at.% Al below about 880 K. We raised this endmember by 5 kJ/mol of atoms. The false phase disappears, and no result of the tests in Section 3.7 changes. Thirteen similar endmembers were raised in a trial as well, but this lowered the number of correct phase sets in the ternary systems from 151 to 147 of 248, so they keep their published values.

*Binaries.* The nine Al binaries come from the SGTE collection: Al–Cr [@Witusiewicz2015], Al–Hf [@Wang2002AlHf], Al–Mo [@Cupid2010], Al–Nb [@Witusiewicz2009], Al–Ta [@Witusiewicz2010], Al–Ti [@Witusiewicz2008], Al–V [@Berche2018], Al–W [@Wang2017AlW] and Al–Zr [@Long2020]. They were chosen on binary evidence only. One was changed. The assessed Al–Ta has almost no bcc mixing enthalpy (−0.1 kJ/mol at *x* = 0.5), whereas our DFT cell for the random alloy gives −14.0 kJ/mol. The same method (an eight-atom special quasirandom structure) gives −28.4 kJ/mol for Al–Ti, where the assessments give −32 to −39. For Al with Nb, Hf, V, Zr and Cr, too, it gives values above most assessments, typically by 5 to 14 kJ/mol, so the correction is more likely too small than too large. We therefore set the bcc interaction to −60 000 + 26 *T* J/mol; the slope keeps the measured equilibria of the σ phase with the liquid.

*B2 order.* Bcc has two sublattices, and the ordering energy is added to the disordered description, as in the model of Ansara et al. [@Ansara1997]. The ordering terms for Al with Cr, Nb, Ta and Ti, and those of Al–Cr–Ti and Al–Mo–Ti, come from the assessments. For Al–Hf and Al–Zr we took −18 kJ/mol of atoms, the largest ordering energy that leaves the binary diagrams unchanged; with the DFT values (−20 and −25 kJ/mol), B2 would replace measured compounds. For Al–Nb–Ti, two terms were fitted to 18 measured ordering temperatures, mainly from Distl [@Distl2022] and Das and Das [@Das2003], and the ternary bcc term was adjusted to keep the other equilibria. This was the second attempt. The first failed limits that we had set beforehand; the second meets them, but one of them (10 K for the shift of an invariant reaction) by only 0.3 K. The same correction failed for Al–Cr–Ti and was not adopted.

*Ternary systems.* Ten systems have parameters of their own. Nine follow published assessments (Table S7 and Al–Cr–Ta [@Xia2024]). Because some of their binaries differ from ours, their terms were converted so that the energies in the ternary system stay close to the published ones. In Al–Nb–Zr, Al–Mo–Zr and Al–Ti–Zr this was not enough, and a few terms were refitted to the ternary data of the same sources; for Al–Ti–Zr these are the tie-lines and melting temperatures of Kahrobaee et al. [@Kahrobaee2022]. For Al–V–Zr we found no assessment and fitted two Laves-phase terms to 16 annealed alloys [@Giesselmann2025]. Our DFT cells give the opposite sign for this interaction, so the term may also absorb other errors. Al–Ta–Zr is an estimate by analogy with Al–Nb–Zr. Al in other Laves phases, and compounds without an assessment, rest on DFT cells calculated with the settings of the C15 cells in Section S2.

*Versions and tests.* No parameter was fitted to alloys with four or more elements. However, the misses in one test set decided what was added next. The extension therefore went through eleven versions, one of which was rejected before any test. Each new test set was calculated only after the current version had been committed to the version history. We report two scores for every set: the one of the version with which it was first calculated, which is blind, and the one of the final version 11, which is not (except for the last set, for which the two are the same). For two sets the first calculation was repeated with the same database, because an error of our solver routine had been found. All results given for version 11 were calculated once more with the final search described below; the first scores are those of the time. There are seven sets with 108 heat-treated states of 84 alloys, each counted once. The equilibria were calculated as in Section 2.5, but a phase counts from 1 mol% on. With the limit of 0.1 mol% used for RHEA9, the final class score would be 80 instead of 79. For the class, an alloy that consists only of B2 is a single-phase alloy.

*Search for the equilibrium.* With about 50 phases, coarse sampling is not safe enough. After each minimization, every phase, including those already present, was therefore tested against the chemical potentials of the solution. The composition with the largest driving force was found by random steps and then by steps along the gradient, from up to six different starting points. Any composition with a positive driving force was used to start a new minimization; if the solver did not accept it, a linear programme over tangent points supplied the start. This was repeated until no phase had a driving force above 0.1 J/mol of atoms, which is numerical evidence, although not a proof, that no more stable state was missed. The one exception among the states calculated with RHEA10 is a composition with exactly 75 at.% Al, at which the chemical potentials are not unique. Compared with our earlier routine, no phase set of the alloys with four or more elements changed, but 11 of the 248 ternary phase sets did, and their score went from 153 to 151. For RHEA9, the same test found no more stable state for any of the 103 heat-treated states.

# S11. Results for alloys with aluminium

Table S7 and Fig. 6a compare the calculated with the measured phase sets. Extrapolation from the binaries fails: 57 of 248 phase sets are right. With the ternary terms 151 are right. These data are largely those to which the assessments were fitted, so this is not an independent test. The systems in which the result stays poor are poor in the databases of the original authors as well. For Al–Cr–Ta, the first phase to solidify is right in 26 of 29 cast alloys [@Xia2024].

**Table S7.** Measured phase sets of ternary Al systems reproduced without and with the ternary terms. Sources: measured states, and the assessment used if it is a different paper. “Without” leaves out all ternary terms except those of the B2 order, and the phases that exist only in ternaries. The last column is the authors' own database, calculated with our procedure (–: not calculated, or no assessment).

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

**Do the ternary terms help?** We calculated all 108 states again without them. Then 64 instead of 79 states are right (*p* = 0.006). Part of this gain is not blind, because misses decided which systems were added. In the last two sets, however, which were calculated with nearly final versions, the terms raise the score from 14 to 22 of 30 (*p* = 0.04). They therefore improve the prediction for alloys with more elements, but the database is still not clearly better than a fixed answer.

**Whole phase set.** Of 93 states, 42 have all phases right, and 36 had them right at first. Always answering “one disordered bcc phase” would also be right in 36. RHEA10 cannot be used to predict which phases form. The last two sets were blind tests of nearly final versions. The first of them failed (2 of 14). The second gave 7 of 12, but did not pass the criterion set beforehand, because for one question, whether an Al–Zr compound is present, always giving the more frequent answer was better (10 against 9).

**B2 order.** Order was examined by diffraction or microscopy in 32 states. RHEA10 finds B2 in only 3 of the 22 states that contain it, and gives no false alarm in the other 10. Always answering "B2" would be right more often (22 against 13 of 32). Four of the 22 are furnace-cooled samples in which the order may have formed on cooling; without them the result is 3 of 18. The ordering temperatures show the reason (Fig. 6b). They agree with the measurements for Al–Nb–Ti (to which they were fitted; mean absolute error 27 K), and fairly well for Al–Mo–Ti and Al–Ta–Ti (82 and 68 K). In Al–Cr–Ti [@Kainuma2000] they are 280 K too high, and in ten alloys of Al with three or four metals they are on average 153 K too low (up to 345 K), without a positive correlation between calculated and measured values (rank correlation −0.38). In two further alloys, MoCrTi with 3 and 5 at.% Al, no transition was found, but RHEA10 gives one at 880 and 1000 K. For NbMoCrTiAl and TaMoCrTiAl the database of Müller et al. [@Mueller2020] is better: it gives 1333 K for both, RHEA10 1078 and 1286 K, and 1303 and 1382 K are measured.

**Cast alloys.** Of 22 as-cast alloys with Al from [@Borg2020], 21 are right. All but one are single-phase, so always answering “single phase” is right as often, so this set does not test the database.

**Comparison with a commercial database.** Kozlík et al. [@Kozlik2026] list the phases calculated with TCHEA4 and TCHEA8 for their alloys at 1673 K. For the 26 alloys with Al, TCHEA8 answers the class question correctly in 25, TCHEA4 in 18 and RHEA10 in 17 cases; the whole phase set is right in 15, 8 and 12. In this comparison two bcc phases count as one, and oxygen and nitrogen are left out for all databases. RHEA10 was improved after its first result on these alloys (13 and 10), so its numbers are not blind. The study also has 16 alloys without Al. All are single bcc, and TCHEA4, TCHEA8 and RHEA9 all say so. These 16 are not part of the 92 entries of Section 3.3.

**Causes of the misses.** Three were identified after the scores:

- *Laves phases next to V, Mo and Zr.* In Al–Nb–Ti–V–Zr and Al–Mo–Nb–Ti–Zr alloys the measured Laves phase is not calculated. It is 0.4–3.0 kJ/mol of atoms short of stable. This is the weakness of Section 3.4 again.
- *Al–Ta–Zr.* The split into two bcc phases in Al–Ta–Ti–Zr alloys at 1173 K is missed by 50–100 K, because the calculated Al–Zr compound removes the Zr first. Without Al the calculated split agrees with the measured one. We know of no measured phase diagram of this ternary.
- *B2 with much Mo or Ta.* For Al–Mo–Ti and Al–Ta–Ti we found measured ordering temperatures only above 22 at.% Al, so the ordering energy at lower Al content is an extrapolation.

# S12. Published calculations of single alloys

We could not run a commercial database, because we have no access to one. Besides the alloys of Section 3.7, published calculations exist for two alloys and one ternary system:

- *HfNbTaTiZr.* Ding et al. [@Ding2025] calculate a bcc solvus of 1303 K, and RHEA9 gives 1208 K. The alloy is single bcc at 1173 K [@Poulain2024], so both values are too high, that of RHEA9 by less. RAPTOR correctly predicts single bcc at 1173 K, but also at 1073 K, where a second phase is reported.
- *HfNbTaTiWZr.* With the commercial TCHEA1, Wang et al. [@Wang2019W] find that the bcc phase separates below 2013 K. In RHEA9 it does so from the solidus, at 2052 K. Both agree with the two bcc phases observed as cast.
- *Cr–Nb–V.* Luiz et al. [@Luiz2026] show the Laves field calculated with the commercial SSOL7. As read from their figure, none of the nine ternary alloys in which a Laves phase solidifies first lies clearly inside it (one lies on its boundary). Their own extrapolation from newer binary assessments contains four, and that of RHEA9 three (five with the ternary parameter). The missing stability with V is thus not specific to our database.

# References
