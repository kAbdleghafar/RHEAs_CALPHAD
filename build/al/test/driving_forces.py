"""
Driving force (kJ/mol of atoms) of C14, C15 and Al3M5 against the calculated bcc phase, with the composition of the best sampled point; > 0: more stable than bcc.

    python driving_forces.py DB.tdb
"""
import warnings,sys; warnings.filterwarnings('ignore')
import numpy as np
from pycalphad import Database, equilibrium, calculate, variables as v
db=Database(sys.argv[1])
def go(n,x,T):
    s=sum(x.values()); x={k:q/s for k,q in x.items()}; comps=sorted(x)+['VA']; dep=max(x,key=x.get)
    e=equilibrium(db,comps,['BCC_A2'],{**{v.X(k):q for k,q in x.items() if k!=dep},v.T:T,v.P:101325,v.N:1},calc_opts={'pdens':300}); mu=dict(zip([str(q) for q in e.component.values],e.MU.values.squeeze())); out=[]
    for p in ('C14_LAVES','C15_LAVES','AL3M5_D88'):
        if not all({q.name for q in c}&set(comps) for c in db.phases[p].constituents): continue
        c=calculate(db,comps,p,T=T,P=101325,N=1,pdens=3000,output='GM'); m=[str(q) for q in c.component.values]; X=c.X.values.reshape(-1,len(m)); D=X@np.array([mu[q] for q in m])-c.GM.values.ravel(); i=int(np.nanargmax(D)); out.append((p,round(float(D[i])/1000,2),{q:round(100*float(X[i,j])) for j,q in enumerate(m) if X[i,j]>.02}))
    print(n,T,*out)

for a in (.25,.5,1): go(f'Al{a}CrNbTiV',dict(AL=a,CR=1,NB=1,TI=1,V=1),1473)
go('AlCr1.5NbTiV',dict(AL=1,CR=1.5,NB=1,TI=1,V=1),1473); go('AlCrNb',dict(AL=1,CR=1,NB=1),1473); go('AlNbTiVZr',dict(AL=1,NB=1,TI=1,V=1,ZR=1),1473)
go('CrNbTiV',dict(CR=1,NB=1,TI=1,V=1),1473)
