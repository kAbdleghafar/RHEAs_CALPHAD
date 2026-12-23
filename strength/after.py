"""
Looked at AFTER the scores were known (not part of the rules in README.md): why did the gain of the exploratory run disappear, and how sure is the external difference?

    python after.py        (after train.py) -> results/AFTER.txt
"""
import os
from concurrent.futures import ProcessPoolExecutor

import numpy as np
import pandas as pd

import train as t


def main():
    rng, out = np.random.default_rng(1), []
    say = lambda s: (print(s, flush=True), out.append(s))
    d = t.table("train")
    d = d[d.T_K > 288].reset_index(drop=True)
    r = d[d.T_K < 303].reset_index(drop=True)
    r1 = r[r.route == "cast"].reset_index(drop=True)
    no = [c for c in t.BASE if c != "MC_MPa"]
    new = t.STATIC + t.HOT
    with ProcessPoolExecutor(4) as pool:
        for name, q in (("all temperatures", d), ("room temperature", r), ("room temperature, cast alloys only", r1)):
            y, g = q.YS_MPa.values, q.system.values
            say(f"\n{name}: {len(q)} values, {q.alloy.nunique()} alloys, {q.system.nunique()} systems")
            E = {}
            for k, c in (("descriptors", no), ("descriptors + Maresca-Curtin", t.BASE), ("descriptors + RHEA9", no + new), ("descriptors + Maresca-Curtin + RHEA9", t.BASE + new)):
                p = np.mean(list(pool.map(t.cv, [(q[c].values.astype(float), y, g, s) for s in range(t.REPEATS)])), axis=0)
                E[k] = np.abs(p[:, 0] - y)
                say(f"   {k:38s} MAE {E[k].mean():6.1f}")
            for a, b in (("descriptors", "descriptors + Maresca-Curtin"), ("descriptors", "descriptors + RHEA9"), ("descriptors + Maresca-Curtin", "descriptors + Maresca-Curtin + RHEA9")):
                lo, hi = t.interval(E[a] - E[b], g, rng)
                say(f"   gain from '{a}' to '{b}': {(E[a] - E[b]).mean():+.1f} MPa ({lo:+.1f} to {hi:+.1f})")
    x = pd.read_csv(os.path.join(t.HERE, "results", "external.csv"))
    x = x[x.test_type == "C"]
    s = x.alloy.str.replace(r"[\d.]+", "", regex=True).values
    gain = ((x.base - x.measured).abs() - (x["base + RHEA9"] - x.measured).abs()).values
    lo, hi = t.interval(gain, s, rng)
    say(f"\nexternal compression tests, gain by RHEA9: {gain.mean():+.1f} MPa ({lo:+.1f} to {hi:+.1f}), {len(x)} values, {len(set(s))} systems")
    open(os.path.join(t.HERE, "results", "AFTER.txt"), "w").write("\n".join(out).strip() + "\n")


if __name__ == "__main__":
    main()
