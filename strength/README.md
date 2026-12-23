# Can RHEA9 help to predict the strength of refractory alloys?

A separate study. It is not part of the database paper.

**Question.** The yield strength of an alloy can be estimated from its composition (atomic size mismatch, elastic moduli, melting temperatures). Do the calculated phases and
temperatures of RHEA9 make the estimate better, also at high temperature and for alloys measured later?

## Data (`build_data.py`)

| file | content | source |
|---|---|---|
| `data/train.csv` | 250 compressive yield strengths, 85 alloys, 48 alloy systems, 77–1873 K, published until 2019 | Borg et al., Sci. Data 7 (2020) 430 (CC BY 4.0) |
| `data/train_hardness.csv` | hardness of 46 alloys | the same |
| `data/external.csv` | 22 yield strengths published 2021–2026 (16 in compression, 6 in tension) | N. Yadav, Zenodo 10.5281/zenodo.25487473; de Queiroz et al., Zenodo 10.5281/zenodo.24642692 (both CC BY 4.0), with the DOI of each paper |
| `data/external_hardness.csv` | hardness and ductility rank of 15 arc-melted alloys, measured in one laboratory | Detor et al., Data Brief 45 (2022) 108582 (CC BY) |

The original papers were not checked again.

## Rules, written before any model was scored on these files (23 December 2026)

Known at this point: an exploratory run on 47 cast alloys of the same training data at room temperature (not in this folder) gave a mean error of 140 MPa with descriptors and 115 MPa
with descriptors and RHEA9 (95 % interval of the gain 0 to 47 MPa). The external values had been seen in the tables, but nothing had been predicted for them.

1. **Feature sets.**
   - `base`: the nine descriptors of `../ml/features.py`, the strength calculated with the Maresca–Curtin model for edge dislocations (as in ML_RHEAs `sigma_y.py`, with tabulated element data) at the
     test temperature, the test temperature, test temperature over average melting point, and the processing route.
   - `base + RHEA9`: also the quantities of `data/calphad.csv`, the phases at the test temperature (`data/at_T.csv`; below 1273 K the state at 1273 K), the distance of the test temperature to
     the solvus, and test temperature over solidus.
   - For comparison: `temperature` (test temperature and route only), `composition` (nine fractions, temperature, route), and the Maresca–Curtin value itself without any fit.
2. **Model.** The mean of a ridge regression and an extra-trees forest, with fixed settings (`train.py`). No tuning on the scores. Both parts are also listed alone.
3. **Internal test.** Five-fold cross-validation, whole alloy systems held out, 20 repeats, predictions averaged. Tests below 288 K are left out.
4. **Main result:** the mean absolute error of `base` minus that of `base + RHEA9` over all temperatures, with a 95 % interval from a bootstrap over alloy systems. RHEA9 helps if the interval
   excludes zero. The same numbers at room temperature, from 1073 K upwards, and for hardness are secondary.
5. **External test.** Models trained on all training data. Compression tests count; the six tension tests are listed only. The score is given with and without alloys that are also in the training
   data. For hardness, alloys that occur in the training data are left out.
6. Whatever the result is, it is reported here.

## Result (23 December 2026)

**RHEA9 does not make the strength estimate better.** Full tables: `results/RESULTS.txt`.

Internal test, whole alloy systems held out, mean absolute error:

| test | values / alloys | guessing the mean | composition | `base` | `base + RHEA9` | gain by RHEA9 (95 % interval) |
|---|---|---|---|---|---|---|
| **yield strength, all temperatures (main result)** | 245 / 85 | 433 MPa | 191 | 156 | 157 | **−1.0 MPa (−14.9 to +12.3)** |
| the same model, room temperature | 108 / 85 | 290 MPa | 205 | 171 | 176 | −5.4 MPa (−26.1 to +10.8) |
| the same model, 1073 K and above | 93 / 36 | 254 MPa | 172 | 142 | 138 | +4.4 MPa (−22.5 to +30.9) |
| hardness | 56 values / 46 alloys | 112 HV | 66 | 55 | 52 | +3.6 HV (−5.7 to +13.8) |

External test, alloys published later:

| test | values | composition | `base` | `base + RHEA9` |
|---|---|---|---|---|
| yield strength, compression | 16 | 208 MPa | 129 | 113 |
| the same, alloys not in the training data | 13 | 219 MPa | 135 | 115 |
| hardness, alloys not in the training data | 13 | 119 HV | 95 | 101 |

- The simple model (`base`) is useful by itself: R² 0.82 over all temperatures (0.57 at room temperature, also 0.57 from 1073 K upwards), and an error of 135 MPa for 13 new alloys with a mean
  strength of 1566 MPa.
- The Maresca–Curtin value without a fit is far too high for alloys with large size mismatch (error 608 MPa): it describes one solid solution, with elastic data by the rule of mixtures here.
- The external hardness of Hf–Ta–Zr and Hf–Mo–W is far too low in every model (for example 924 HV measured, 630 and 584 predicted for HfMoW).

### Looked at afterwards (`after.py`, not part of the rules)

- The exploratory run had shown a gain of 25 MPa for cast alloys at room temperature. With this protocol the gain for cast alloys is 11 MPa (−12 to +31): it shrank and is not distinguishable from zero.
- The external gain in compression is 16 MPa (−29 to +53; 16 values, 9 systems), also not distinguishable from zero.
- Adding the Maresca–Curtin value to the descriptors gains 5 MPa (−2 to +12).

### Limits

- The compiled data mix grain sizes, impurities (oxygen, nitrogen), strain rates and routes. These are mostly not reported per row, so no model here can use them.
- The data are few: an effect of about 10 MPa cannot be seen with 85 alloys.
- The phases are equilibrium phases. The real amount of second phase in a cast or briefly annealed alloy can be different.
- The external strengths come mainly from two alloy series (Cr–Hf–Mo–Ta–Ti–Zr and Cr–Mo–Nb–Ti).

## Run it again

    python build_data.py ...       # only to rebuild data/ from the sources
    python calphad_features.py     # about 40 minutes on 4 cores; the results are in data/
    python train.py                # about 1–2 minutes
    python after.py
