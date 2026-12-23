"""
Largest B2 ordering parameter of Al-Zr and Al-Hf that leaves the binary phase diagram unchanged (added on top of the assessed bcc phase).

    python check_b2_limit.py ZR|HF RHEA10_without_that_parameter.tdb G_J_per_mol T1,T2,...

2026-12: Zr 1300-1650 K, Hf 1500-1900 K, 35 compositions each. -16000 and -18000: no change; -20000: Zr 3 of 140 points, Hf 7 of 140. Adopted: -18000 for both (b2_parameters.csv).
"""
import sys,warnings; warnings.filterwarnings('ignore')
import numpy as np, symengine
from pycalphad import Database, equilibrium, variables as v
M=sys.argv[1]; R=sys.argv[2]; A=Database(R); comps=['AL',M,'VA']; x=np.linspace(.04,.72,35); Ts=tuple(float(q) for q in sys.argv[4].split(','))
base=[p for p in A.phases if p not in('A2_BCC','B2_BCC','BCC_A2') and all({q.name for q in c}&set(comps) for c in A.phases[p].constituents)]
def run(db,p):
    r={}
    for T in Ts:
        e=equilibrium(db,comps,base+[p],{v.X('AL'):x,v.T:T,v.P:101325,v.N:1},calc_opts={'pdens':200}); P=e.Phase.values.squeeze();N=e.NP.values.squeeze();Y=e.Y.values.squeeze()
        for j in range(len(x)):
            k=[i for i in range(P.shape[1]) if P[j,i] and N[j,i]>1e-4]; r[T,round(float(x[j]),2)]=(tuple(sorted({str(P[j,i]).replace('B2_BCC','BCC_A2') for i in k})), max([abs(Y[j,i][0]-Y[j,i][2]) for i in k if P[j,i]=='B2_BCC'] or [0])>.05)
    return r
a=run(A,'BCC_A2')
for g in (float(sys.argv[3]),):
    B=Database(R)
    for s,t in (('AL',M),(M,'AL')): B.add_parameter('G','B2_BCC',[[s],[t],['VA']],0,symengine.Piecewise((float(g),v.T>0.01),(0,True)))
    b=run(B,'B2_BCC'); ch=[(k,'+'.join(a[k][0]),'->','+'.join(b[k][0])) for k in a if a[k][0]!=b[k][0]]
    print(M,g,'ordered',[k for k in b if b[k][1]],'changed',len(ch),ch[:5],flush=True)
