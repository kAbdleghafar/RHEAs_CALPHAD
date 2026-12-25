"""
Heat-treated alloys with Al from all test sets, each state once: single-phase bcc (ordered or not) or not? Same question as the class score of the nine-element paper.
    python pooled.py first              each test with the version that was frozen when it was calculated for the first time (trial 1, 49f0fac, version 3, 5, 10, 11)
    python pooled.py [VERSION]          reads the result files VERSION_*.csv of test, test2, test3, test4, test5 (default v11); writes pooled_VERSION.csv
Measured single: one bcc-type phase and nothing else. States whose source leaves this open (test2: Laves phase not decided; two sources that contradict each other) are left out.
A state of an alloy with the same formula, or within 1 at.% of every element, and less than 100 K from an earlier one is a duplicate and is left out. Order of the sets: test A, C, D, test2 to test5. Rows with extra = 1 of test5 are not used.
A calculated phase counts from 1 mol% on (as in the tests); with 0.1 mol%, the limit of the nine-element paper, in brackets.
"""
import json, os, re, sys
import numpy as np, pandas as pd
from sklearn.metrics import matthews_corrcoef as mcc
H = os.path.dirname(os.path.abspath(__file__)); V = sys.argv[1] if len(sys.argv) > 1 else "v11"; E = ["Al", "Cr", "Hf", "Mo", "Nb", "Ta", "Ti", "V", "W", "Zr"]
rd = lambda *p: pd.read_csv(os.path.join(H, *p)); R = []
F = dict(k="test/kozlik_trial1.csv", a="test/blind_annealed_robust.csv", s="test/blind_superalloys_robust.csv", p="test2/phases_result.csv", t="test3/v5_result.csv", test4="test4/v10_result.csv", test5="test5/v11_result.csv") if V == "first" else dict(
    k=f"test/kozlik_{V}.csv", a=f"test/{V}_annealed.csv", s=f"test/{V}_superalloys.csv", p=f"test2/{V}_phases_result.csv", t=f"test3/{V}_result.csv", test4=f"test4/{V}_result.csv", test5=f"test5/{V}_result.csv")


def add(s, name, T, x, obs, phases):
    """phases: list of (name, mol%)"""
    x = np.nan_to_num(np.array([float(x.get(e, 0) or 0) for e in E])); f = lambda lim: len([p for p, q in phases if q >= lim]) == 1 and [p for p, q in phases if q >= lim][0] == "B2_BCC"
    assert phases, name
    R.append(dict(set=s, alloy=name, T_K=float(T), **dict(zip(E, (100 * x / x.sum()).round(1))), obs_single=obs, calc_single=f(1), calc_single_01=f(.1), calculated=" + ".join(f"{q:.0f} {p}" for p, q in sorted(phases, key=lambda a: -a[1]))))


def nominal(n):
    p = re.findall(r"([A-Z][a-z]?)([0-9.]*)", n)
    if not n[0].isalpha() or "-" in n or "_" in n or any(e not in E for e, _ in p): return None
    f = {e: float(q or 1) for e, q in p}; return np.array([100 * f.get(e, 0) / sum(f.values()) for e in E])


ph = lambda d: list(zip(d.phase, d.mole_percent))
k, kc = rd("test", "kozlik2026_measured.csv"), rd(F["k"])
for a, q in k.groupby("alloy", sort=False):
    o = q[q.row == "valid"].iloc[0]
    if not o.Al > 1: continue
    lab = {w for l in q.label.dropna() for w in l.split() if w != "porosity"}; add("A", a, 1673, o.to_dict(), lab <= {"BCC", "B2"}, ph(kc[kc.alloy == a]))      # as score_kozlik.py: bcc and B2 are one phase
b, bc = rd("test", "borg_al.csv"), rd(F["a"]); b = b[(b.state == "annealed") & b["T_K"].notna()]
for (a, T), q in b.groupby(["alloy", "T_K"], sort=False):
    s = set(q.single.astype(str)); add("C", a, T, q.iloc[0].to_dict(), None if len(s) > 1 else s == {"True"}, ph(bc[(bc.alloy == a) & (abs(bc["T_K"] - T) < 1)]))
s, sc = rd("test", "superalloys_measured.csv"), rd(F["s"])
for (a, T), q in s.groupby(["alloy", "T_K"], sort=False):
    o = q[q.phase == "overall"].iloc[0]; add("D", a, T, o.to_dict(), len(q[q.phase != "overall"]) == 1 and "1673" in str(T) and a.startswith("Al0.5NbTa"), ph(sc[(sc.alloy == a) & (sc["T_K"] == T)]))
m, mc = rd("test2", "phases_measured.csv"), rd(F["p"])
for i, r in m.iterrows():
    c = mc[(mc.alloy == r.alloy) & (mc["T_K"] == r["T_K"])].iloc[0]
    o = False if (r.two_bcc == 1 or r.laves == 1 or r.a15 == 1) else (True if (r.two_bcc == 0 and r.laves == 0 and r.a15 == 0) else None)
    add("test2", r.alloy, r["T_K"], r.to_dict(), o, [(p[0], 100 * p[1]) for p in json.loads(c.phases)])
t, tc = rd("test3", "alloys.csv"), rd(F["t"])
for i, r in t.iterrows():
    add("test3", r.alloy, r["T_K"], r.to_dict(), False if r.AlZr == 1 or r.sigma_like == 1 or r.NbTa_bcc == 1 else None, ph(tc[(tc.alloy == r.alloy) & (tc["T_K"] == r["T_K"])]))
for n in ("test4", "test5"):
    t, tc = rd(n, "alloys.csv"), rd(F[n])
    for i, r in t.iterrows():
        if r.get("extra", 0) != 1: add(n, r.id, r["T_K"], r.to_dict(), bool(r.single), ph(tc[(tc.id == r.id) & (tc["T_K"] == r["T_K"])]))
d = pd.DataFrame(R); X = d[E].values; N = [nominal(a) for a in d.alloy]; d["use"] = d.obs_single.notna()
for i in range(len(d)):
    for j in range(i):
        if d.use[i] and d.use[j] and abs(d["T_K"][i] - d["T_K"][j]) < 100 and (np.abs(X[i] - X[j]).max() <= 1 or (N[i] is not None and N[j] is not None and np.abs(N[i] - N[j]).max() <= 1)):
            d.loc[i, "use"] = False; print("duplicate:", d.set[i], d.alloy[i], d["T_K"][i], "=", d.set[j], d.alloy[j], "" if d.obs_single[i] == d.obs_single[j] else "  LABELS DIFFER"); break
print("not decided:", "; ".join(f"{r.set} {r.alloy} {r['T_K']:.0f}" for _, r in d[d.obs_single.isna()].iterrows())); d.to_csv(os.path.join(H, f"pooled_{V}.csv"), index=False)
u = d[d.use].copy(); u["obs_single"] = u.obs_single.astype(bool)
def line(n, q, c="calc_single"):
    ok = q.obs_single == q[c]; o = q.obs_single; print(f"{n:28s} {len(q):3d} states, {q[E].round(0).drop_duplicates().shape[0]:3d} alloys | right {ok.sum()} = {ok.mean():.2f} | always the more frequent answer {max(o.sum(), (~o).sum())} = {max(o.mean(), 1 - o.mean()):.2f} | single found {(ok & o).sum()} of {o.sum()}, multiphase {(ok & ~o).sum()} of {(~o).sum()} | MCC {mcc(o, q[c]):.2f}")
print(); line("all", u); line("all, limit 0.1 mol%", u, "calc_single_01"); line("without Zr", u[u.Zr < 1]); line("with Zr", u[u.Zr >= 1])
for s, q in u.groupby("set", sort=False): line("  " + s, q)
