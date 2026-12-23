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
