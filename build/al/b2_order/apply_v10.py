"""
Version 10: writes the new B2 terms and the compensating terms of disordered bcc into ../b2_parameters.csv and ../al_ternary_parameters.csv (start from the version 8 tables).    python apply_v10.py Nb|Cr [Nb|Cr]
Terms of bcc from compensate_v10.py: a + b T + c/T for the orders of Al, X, Ti.
"""
import os, sys
H = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
COMP = {"Nb": [(229206.62, -53.867059, -2.3823977e8), (-362576.51, 86.972139, 3.6743263e8), (89385.012, -21.424644, -90648498)],
        "Cr": [(109507.25, -25.721294, -1.134039e8), (-24380.81, 5.5915895, 28159732), (417193.14, -100.89066, -4.1955607e8)]}
NOTE = "version 10 (b2_order/README.md)"
b = open(os.path.join(H, "b2_parameters.csv")).read(); t = open(os.path.join(H, "al_ternary_parameters.csv")).read().splitlines()
for X in sys.argv[1:]:
    if X == "Nb":
        k = '"AL,NB:TI",L,0,15164-6.694*T,09Wit,adopted,ternary\n'; assert k in b and "AL,TI:NB" not in b
        b = b.replace(k, k + f'"AL,TI:NB",L,0,-26800,this work,adopted,"ternary; {NOTE}: fitted to 18 measured ordering temperatures"\n"NB,TI:AL",L,0,6900,this work,adopted,"ternary; {NOTE}: as above"\n')
    else:
        k = '"AL,TI:CR",L,0,23400-12.5*T,15Wit,adopted,ternary\n'; assert k in b
        b = b.replace(k, f'"AL,TI:CR",L,0,-11400-12.5*T,15Wit + this work,adopted,"ternary; {NOTE}: 23400 in 15Wit, fitted to Kainuma et al. 2000"\n')
    for o, (p, q, c) in enumerate(COMP[X]):
        i = [j for j, l in enumerate(t) if l.startswith(f'BCC_A2,"AL,{X.upper()},TI:VA",L,{o},')]
        if i:
            h, r = t[i[0]].split('",'); ty, od, v, f, src, st, note = r.split(",", 6)
            t[i[0]] = f'{h}",{ty},{od},{v}{p:+.2f}{q:+.6f}*T{c:+.0f}*T**(-1),{f},{src if "this work" in src else src + " + this work"},{st},{(note + "; " if note else "")}{NOTE}'
        else:
            t.append(f'BCC_A2,"AL,{X.upper()},TI:VA",L,{o},{p:.2f}{q:+.6f}*T{c:+.0f}*T**(-1),1,this work,adopted,{NOTE}')
open(os.path.join(H, "b2_parameters.csv"), "w").write(b); open(os.path.join(H, "al_ternary_parameters.csv"), "w").write("\n".join(t) + "\n")
