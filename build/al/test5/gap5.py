"""Diagnosis after the scores: where do the alloys of Whi20 split into two bcc phases?   python gap5.py DB.tdb PART N"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "test"))
from pycalphad import Database
from robust import robust_eq
db = Database(sys.argv[1]); i, n = int(sys.argv[2]), int(sys.argv[3])
A = {"0Al": dict(Ti=44.4, Ta=27.5, Zr=27.4), "5Al": dict(Ti=41.7, Ta=27.0, Zr=25.6, Al=4.6), "10Al": dict(Ti=40.7, Ta=24.2, Zr=24.5, Al=9.8)}
L = [(a, T) for T in (1173., 1123., 1073., 1023., 973.) for a in A]
for a, T in L[i::n]:
    x = A[a]; t = sum(x.values()); r, _ = robust_eq(db, {e: 100 * q / t for e, q in x.items()}, T)
    print(a, int(T), [(p, round(100 * f), {e: round(v) for e, v in c.items() if v and v > .5}) for p, f, c, o in r], flush=True)
