"""
Al-Nb-Ti: the ternary terms of 09Wit were fitted with another Nb-Ti interaction (L0 in J/mol: bcc 8900, hcp 13150, liquid 3000) than the one of RHEA9 (13045.3, 11742.4, 7406.1). RHEA9 stays. As in the other ternaries
(../almoti_altati/make_rows.py) the difference is added to the ternary terms: 4 x for the orders of Nb and Ti, 1 x for the order of Al.     python shift_nbti.py [write]
"""
import os, sys
P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "al_ternary_parameters.csv")
Q = {"BCC_A2": 8900 - 13045.3, "HCP_A3": 13150 - 11742.4, "LIQUID": 3000 - 7406.1}
L = open(P).read().splitlines()
for i, l in enumerate(L):
    ph = l.split(",")[0]
    if ph in Q and l.split('"')[1:2] and l.split('"')[1].replace(":VA", "") == "AL,NB,TI" and l.endswith(",09Wit,adopted,"):
        a, b = l.split('",'); t, o, v, f, *_ = b.split(",")
        L[i] = f'{a}",{t},{o},{v}{(1 if o == "0" else 4) * Q[ph]:+.1f},{f},09Wit + this work,adopted,4 or 1*(difference of the binary L0) added'
        print(l, "->", L[i])
if sys.argv[1:] == ["write"]: open(P, "w").write("\n".join(L) + "\n")
