"""python hfnb_choice.py -> hfnb_choice.txt : the two SGTE assessments of Hf-Nb against Hf-Nb data only.
Data: phase sets of Carpenter et al. 1971; the beta/(alpha+beta) boundary of Taylor & Doyle 1964, read off Carpenter's Fig. 2(b)."""
import os
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
from multiprocessing import Pool
import numpy as np
from pycalphad import Database, equilibrium, variables as v
import hf_binaries as h
from bcc import BASE, HERE, Bcc
TD = [(839, 29.4), (1199, 40), (1385, 50), (1502, 60), (1575, 70), (1625, 80)]      # deg C, at.% Hf+Zr
L = {"96Fer (RHEA9 now)": {"BCC_A2": ["22713.5", "184.1"], "HCP_A3": ["21866.6"], "LIQUID": ["11082.8", "-966.8"]},
     "02Gho": {"BCC_A2": ["-5835.23+16.32278*T", "-3660.25+6.44118*T"], "HCP_A3": ["16841.99+4.94863*T"], "LIQUID": ["20430.77", "12945.54"]},
     # control without excess entropy: 96Fer with bcc, hcp and liquid all shifted by the same amount (keeps the melting range)
     "96Fer, all L0 -9 kJ/mol": {"BCC_A2": ["13713.5", "184.1"], "HCP_A3": ["12866.6"], "LIQUID": ["2082.8", "-966.8"]}}


def text(m):
    s = h.RAW
    for ph, ls in L[m].items():
        for i, new in enumerate(ls):
            va = "" if ph == "LIQUID" else ":VA"
            a = f"PARAMETER L({ph},HF,NB{va};{i}) 0.01 {L['96Fer (RHEA9 now)'][ph][i]}; ,"
            assert s.count(a) == 1, a
            s = s.replace(a, f"PARAMETER L({ph},HF,NB{va};{i}) 0.01 {new}; ,")
    return s


def bcc_add(m):
    a = {}
    for i, e in enumerate(L[m]["BCC_A2"]):
        f = lambda T: eval(e, {"T": T})
        o = BASE[("HF", "NB"), i]
        a[("HF", "NB"), i] = (f(0.) - o[0], f(1.) - f(0.) - o[1])
    return a


def run(m):
    db, o = Database(text(m)), []
    pts = [p for p in h.PTS if p["system"] == "Hf-Nb"]
    st = [h.state(db, "NB", float(p["x5_at"]), float(p["zr_at"]), float(p["T_C"])) for p in pts]
    bad = [f"{p['hf_plus_zr_at']} Hf {p['T_C']}C saw {p['observed']} calc {s}" for p, (s, _) in zip(pts, st) if s != p["observed"]]
    o.append(f"{m}: Carpenter phase sets {len(pts) - len(bad)}/{len(pts)}; wrong: {'; '.join(bad) or 'none'}")
    dT = []
    xs = np.arange(.02, .99, .02)
    for T, x in TD:
        Ts = np.arange(700, 1800, 10) + 273.15
        q = equilibrium(db, ["HF", "NB", "VA"], ["BCC_A2", "HCP_A3"], {v.X("HF"): x / 100, v.T: Ts, v.P: 101325, v.N: 1})
        a = (q.Phase.values.reshape(len(Ts), -1) == "HCP_A3").any(1)
        dT.append(round(Ts[a].max() - 273.15 - T) if a.any() else -999)
    o.append(f"   transus minus Taylor & Doyle at {[x for _, x in TD]} at.% Hf: {dT} K; rms {np.sqrt(np.mean(np.square(dT))):.0f}")
    q = equilibrium(db, ["HF", "NB", "VA"], ["BCC_A2", "HCP_A3", "LIQUID"], {v.X("HF"): xs, v.T: np.arange(2200, 2800, 10), v.P: 101325, v.N: 1})
    P = q.Phase.values.squeeze()
    P = P if P.shape[0] == 60 else P.transpose(1, 0, 2)
    liq = (P == "LIQUID").any(-1).argmax(0)
    o.append(f"   solidus minimum {np.arange(2200, 2800, 10)[liq.min()]} K at {100 * xs[liq.argmin()]:.0f} at.% Hf")
    b = Bcc(["HF", "NB"], bcc_add(m))
    g = [(b.solvus([z, 1 - z], lo=300), z) for z in np.arange(.1, .95, .1)]
    o.append(f"   bcc gap top (metastable) {max(g)[0]:.0f} K at {100 * max(g)[1]:.0f} at.% Hf")
    for n, els in (("HfNbTaTiZr", h.E), ("HfNbTiZr", ["HF", "NB", "TI", "ZR"]), ("HfNbTaTi", ["HF", "NB", "TA", "TI"]), ("HfNbTaZr", ["HF", "NB", "TA", "ZR"])):
        o.append(f"   {n} bcc solvus {Bcc(els, bcc_add(m)).solvus([1] * len(els)):.0f} K")
    return o


if __name__ == "__main__":
    out = open(os.path.join(HERE, "hfnb_choice.txt"), "w")
    with Pool(3) as pool:
        for r in pool.map(run, list(L)):
            for l in r:
                print(l); print(l, file=out)
