# Measured melting temperatures against RHEA9

The paper listed the untested liquid as a limitation. This folder compares calculated solidus and
liquidus temperatures with published measurements on alloys of three or more of the nine elements.
Nothing was fitted to these data.

| file | content |
|---|---|
| `make_points.py` | The measured values, their sources and how the maps were read. Writes `measured_points.csv`. |
| `calculate.py` | Solidus and liquidus with the routines of `calphad_screen.py` (about 2 minutes on 4 cores). Writes `calculated.csv`. |
| `compare.py` | Deviations, calculated minus measured. Its output is `comparison.txt`. |

## Sources

- **Nb–Ti–Zr**, map of melting temperatures by Mikheev and Belousov (1961), reproduced in DMIC Report 183 (AD0407987, page 80 of the PDF).
  54 points read from the isotherms up to 2150 °C inside the triangle; the dashed isotherms above were left out.
  A reading error of 1 wt% changes the temperature by up to about 15 K. The original paper was not seen.
- **Cr–Mo–Nb**, liquidus isotherms by Goldschmidt and Brand (1961), same report, page 71. 53 points. *Not used as a test, see below.*
- **MoNbTaWZr**, liquidus 2686 ± 10 K, electrostatic levitation (Wang et al. 2016, doi 10.1038/srep37191).
- **HfNbTiVZr**, homogenised, 1863 ± 20 K, pyrometer during induction heating (Feuerbacher et al. 2018, doi 10.1016/j.scriptamat.2018.04.009, read as arXiv:1803.07798).
- **Eight commercial Nb and Ta alloys**, handbook melting points (DMIC Reports 188 and 189, AD0426255 and AD0426344, 1963).
  The method is not given. Values marked "estimated" or "calculated" in the reports (F-48, F-50, T-111, Ta-12.5W) were left out.

## Are the maps themselves reliable?

Each map was first checked on its binary edges, where the database reproduces assessed diagrams.

- Nb–Ti–Zr: the edges agree with the calculated **solidus** (rms 23 K, 20 points), and the Nb–Zr edge excludes the liquidus
  (about 200 K higher). The map is therefore read as a solidus map.
- Cr–Mo–Nb: the edges fit neither boundary. Cr–Mo agrees with the liquidus (rms 27 K), but the Cr–Nb edge lies 229 K below it on average,
  and at Mo–Nb the map gives 2400 °C at 50 at.% Mo, below the melting points of both metals, where the assessed diagram has no minimum.
  The map was not used. Its 53 points are kept in the files: they lie 234 K below the calculated liquidus and 16 K below the solidus on average (rms 255 and 92 K).

## Result

| data | n | calculated solidus minus measured: mean / rms (K) |
|---|---|---|
| Nb–Ti–Zr, binary edges | 20 | −17 / 23 |
| Nb–Ti–Zr, ternary | 54 | −58 / 79 |
| – below 15 at.% Nb | 14 | +4 / 12 |
| – 15–30 at.% Nb | 21 | −57 / 70 |
| – 30–50 at.% Nb | 9 | −92 / 99 |
| – above 50 at.% Nb | 10 | −117 / 121 |
| commercial alloys | 8 | −16 / 93 |
| commercial alloys without D-36 | 7 | −48 / 61 |

- HfNbTiVZr: measured 1863 K, calculated 1789 (solidus) to 1948 K (liquidus).
- MoNbTaWZr: the measured liquidus is 162 K below the calculated one (2686 against 2848 K).
- D-36 (Nb-10Ti-5Zr, wt%): the handbook gives 2200 K, 208 K below the calculated solidus. The Nb–Ti–Zr map gives about 2420–2470 K at this composition,
  so the handbook value is doubtful. It is still counted in the table.
- 52 of the 54 ternary points lie inside the calculated melting interval, widened by 20 K on both sides.
- The average of the elemental melting points is 176 K too high for the 54 ternary points. For the dilute commercial alloys it is
  not clearly worse than the database (without D-36: mean +43, rms 90 K).

**Reading.** The calculated solidus of the multicomponent alloys is too low, mostly by 50–130 K, except in Nb-poor Nb–Ti–Zr, where it is right.
The binary edges of the same map agree much better, so the difference probably comes at least in part from missing ternary interactions
(Nb–Ti–Zr has none in RHEA9). A melting temperature read too late during heating would give the same sign. The map itself may also contribute: its isotherms from 1640 to 1740 °C crowd together
near 30 wt% Nb (100 K within about 4 wt%), which is unusual for a continuous solid solution, and the deviation appears just there. One old map is not enough
evidence for a ternary parameter, so the database was left as it is. The liquidus rests on one measurement only.
