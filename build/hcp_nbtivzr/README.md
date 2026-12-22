# The hcp phase reported in annealed Nb–Ti–V–Zr alloys

Question (TASKS.md item 3): five annealed NbTiVZr-type alloys are reported as bcc + hcp. RHEA9 gives a second bcc instead. Does it need an
hcp parameter?

**Answer: no. RHEA9 is unchanged.** The reported hcp phases cannot be equilibrium phases of the four metals at the anneal temperatures.
A parameter that forces them in contradicts the measured Nb–Ti–Zr section at 973 K. RHEA9's second bcc is the better description
of the pure-metal equilibrium. The earlier description of this as a RHEA9 error is withdrawn.

## 1. The reported compositions are bcc at temperature (`hcp_stability.py` → `hcp_stability.csv`; `real_hcp.py` → `real_hcp.txt`)

| reported hcp phase (at.%) | T | Nb + V | same Ti:Zr ratio without Nb and V becomes hcp only below | RHEA9: hcp above bcc by |
|---|---|---|---|---|
| NbTiVZr₀.₅: Nb13 Ti40 V16 Zr31 (King 2019) | 973 K | 29 | 883 K | 6.5 kJ/mol |
| NbTiVZr: Nb13 Ti43 V14 Zr30 (King 2019) | 973 K | 27 | 891 K | 5.8 |
| NbTiVZr₂: Nb13 Ti43 V12 Zr33 (King 2019) | 973 K | 25 | 883 K | 5.2 |
| NbTiVZr: Nb9 Ti8 V12 Zr71 (Yurchenko 2016) | 1073 K | 22 | 1070 K | 5.6 |
| NbTiVZr: Nb8 Ti10 V2 Zr80 (Yurchenko 2016) | 1273 K | 10 | 1056 K | 2.4 |

- **The Ti–Zr column needs no ternary model.** Pure Ti and Zr are bcc above 1155 and 1136 K, and mixing them lowers the
  transus to a minimum near 878 K (RHEA9: 874 K). Nb and V lower it further. All five phases were annealed above their Ti–Zr transus;
  for the Zr71 phase the margin is only 3 K, and its 22 % Nb + V removes any doubt.
- **hcp Ti and Zr dissolve little Nb or V:** at most 0.7–3.3 at.% in the RHEA9 binaries. The reported phases have 10–29 %.
- King et al. did not identify the phase by diffraction on the measured region. hcp peaks are in the XRD pattern, and the regions rich in Ti and Zr
  were "attributed to the HCP phase" because these elements stabilise hcp.

## 2. Forcing the phase in breaks a measured section (`forced_hcp.py` → `forced_hcp.csv`; `nbtizr_check.py` → `nbtizr_check.txt`)

The weakest hcp ternary term that puts hcp into NbTiVZr at 973 K:

| term | value | consequence |
|---|---|---|
| Ti–V–Zr | −240 kJ/mol | hcp at 35 of 36 grid points of the Ti–V–Zr section at 1073 K; measured phase sets fall from 5/6 to 0/6 |
| Nb–Ti–Zr | −120 kJ/mol | hcp in most of Nb–Ti–Zr at 973 K, and in a closed island at 1073 K that touches no pure metal; NbTiZr hcp up to 1289 K |

- The Nb–Ti–Zr term passes the Ti–V–Zr tie-lines and King's own 1473 K anneals, and puts only 2 % hcp in HfNbTiZr at 1073 K (single bcc observed).
  Those tests alone would not have rejected it.
- The Nb–Ti–Zr section does. At 700 °C (973 K), the published section reproduced in US patent 6,238,491, Fig. 7b, has hcp only near the Ti and Zr
  corners and bcc elsewhere. Unmodified RHEA9 gives the same.
- Ti-13Nb-13Zr (wt.%) has a β transus of about 1008–1015 K. RHEA9 gives 977 K, 31–38 K low. The forced term gives 1029 K. This one alloy would
  favour a much smaller hcp term, but it lies at the Ti corner and says nothing about the equiatomic region.

## 3. Where the hcp probably comes from

- **Oxygen.** Poulain et al., Acta Mater. 280 (2024) 120295, show it for HfNbTaTiZr at 1173 K. Aged 1000 h in Ar with a Ti getter, it stays single bcc.
  Aged in vacuum, or doped with 3 at.% O, it forms an oxygen-enriched (Hf,Zr)-rich hcp phase and a second, (Nb,Ta)-rich bcc. Dickes et al., Appl. Phys. Lett.
  124 (2024) 071903, measure about 20 at.% O in such an hcp phase by atom probe.
- **Cooling.** The 1273 K phase of Yurchenko was air cooled, and Zr-rich bcc can transform on the way down.
- **Neither is proven for these alloys.** King and Yurchenko do not report oxygen contents. King sealed the samples in Ar with Mo foil and does not mention
  a getter, or how the 973 K samples were cooled.

## Effect on the benchmark (`../../validation/annealed/`)

- **Labels are not changed.** The second-phase score stays 11/27. If the Zr-rich phase of these five entries is read as bcc at temperature, it is 14/27.
- **Poulain's clean HfNbTaTiZr anneal was added** (1173 K, single bcc). RHEA9 fails it: it gives 31 % of a (Nb,Ta)-rich second bcc, with a solvus of 1288 K. This is
  RHEA9's first false second phase in the benchmark, and class accuracy falls from 0.83 (41 entries) to 0.81 (42).
- That error is in the bcc phase, not in hcp. It is the most useful target that came out of this check (TASKS.md item 1).

## Limits

- The Nb–Ti–Zr section comes from a drawing in a patent, not from the original experimental paper.
- RHEA9 has no oxygen, so it cannot predict phases caused by contamination.
