**[check: date]**

To the Editor-in-Chief, *Calphad*

Dear Editor,

We submit the manuscript "RHEA9-SGTE: an open CALPHAD database for refractory high-entropy alloys of Cr, Hf, Mo, Nb, Ta, Ti, V, W and Zr, tested against as-cast and annealed alloys, with a first extension to Al" for publication in *Calphad* as a research article.

Phase predictions for refractory high-entropy alloys usually rely on commercial databases, whose parameters cannot be inspected or corrected. We present an open database for nine refractory metals. It covers all 36 binary and four ternary systems. A script builds it from published assessments and records the source of every parameter.

We believe the work suits *Calphad* for three reasons:

- **An open database that others can extend.** 27 of the 36 binaries are taken unchanged from the SGTE collection. The database files, the build scripts and the test data are public.
- **A check of the binary assessments.** Comparison with density functional theory exposed five binaries with a doubtful bcc mixing enthalpy, which their phase diagrams hardly reveal. We corrected them.
- **A test that also shows the failures.** For 92 heat-treated states, the database decides correctly in 89 % whether the alloy is a single bcc phase. Of 43 states first calculated after their labels had been fixed, 40 are right. The type of the second phase is right in only 18 of 41 multiphase states.

A first extension to Al is included as a separate file. It is less reliable (73 % of 108 heat-treated states, and 61 % when they were first calculated), and the manuscript says so.

Details of the parameters, the test data and the individual results are given in a supplementary file. The databases and all results are available at https://github.com/kAbdleghafar/RHEAs_CALPHAD. Version 1.0.1 is archived at Zenodo (https://doi.org/10.5281/zenodo.25631712).

Part of the density functional theory data, 252 bcc cells, comes from our earlier article in *Materialia* (https://doi.org/10.1016/j.mtla.2026.102987), which is cited. That article is about elastic properties and contains no CALPHAD database.

A generative AI tool was used in the research and in preparing the manuscript. This is described in Section 2.8 and in the declaration before the references.

The manuscript has not been published before and is not under consideration by another journal. All authors have approved the submission. **[check: the authors confirm both sentences]**

Yours sincerely,

**[check: name, affiliation and contact details of the corresponding author]**
