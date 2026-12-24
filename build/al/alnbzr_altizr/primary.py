# primary phase and liquidus temperature:  prim.py DB [liq]
import sys,warnings; warnings.filterwarnings("ignore")
import numpy as np
from pycalphad import Database,equilibrium,variables as v
db=Database(sys.argv[1]); C=["AL","NB","ZR","VA"]; ph=[p for p in db.phases if p not in("A2_BCC","B2_BCC") and all({s.name for s in c}&set(C) for c in db.phases[p].constituents)]
A={6:(34,58,"b"),8:(42,40,"s"),9:(41,28,"s"),11:(33,45,"b"),12:(20,60,"b"),13:(20,70,"b"),14:(34,31,"b"),15:(20,50,"b"),16:(33,22,"b"),17:(6,61,"b"),18:(20,40,"b"),19:(20,30,"b"),20:(20,15,"b"),21:(30,10,"b"),22:(7,30,"b"),"U1 2167":(35.5,59.6,"b/s"),"E2 1751":(45.6,21.9,"t1,s,t2"),"E3 1699":(54.9,27.6,"a,t1"),"E4 1696":(49.4,4.8,"t1,Zr5Al4")}
i,n=(int(q) for q in sys.argv[2:4])
for k in list(A)[i::n]:
    a,b,m=A[k]
    def f(T):
        e=equilibrium(db,C,ph,{v.X("AL"):a/100,v.X("NB"):b/100,v.T:T,v.P:101325,v.N:1},calc_opts={"pdens":300}); return {p:q for p,q in zip(e.Phase.values.squeeze(),e.NP.values.squeeze()) if p and q>1e-4}
    lo,hi=800.,3000.
    while hi-lo>8:
        T=(lo+hi)/2
        if set(f(T))=={"LIQUID"}: hi=T
        else: lo=T
    s={str(p):round(float(q),2) for p,q in f(lo).items()}
    lo2,hi2=700.,lo
    while hi2-lo2>8:
        T=(lo2+hi2)/2
        if "LIQUID" in f(T): hi2=T
        else: lo2=T
    print(k,(a,b,100-a-b),"measured",m,"| liquidus",round(hi),s,"solidus",round(hi2),flush=True)
