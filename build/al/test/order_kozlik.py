"""Ordering of the bcc phase of the S1 alloys at 900-1500 K, bcc alone: (phase fraction, order). python order_kozlik.py DATABASE.tdb PART(0-2)"""
import sys,warnings; warnings.filterwarnings('ignore')
import pandas as pd
from pycalphad import Database, equilibrium, variables as v
db=Database(sys.argv[1]); m=pd.read_csv('kozlik2026_measured.csv'); m=m[(m.row=='valid')&m.alloy.str.startswith('S1')]
for _,r in m.iloc[int(sys.argv[2])::3].iterrows():
    x={e.upper():max(float(r[e]) if pd.notna(r[e]) else 0,.01) for e in ('Al','Ti','Zr','Nb','Ta')}; s=sum(x.values()); x={k:q/s for k,q in x.items()}; dep=max(x,key=x.get); o=[]
    for T in (900.,1100.,1300.,1500.):
        e=equilibrium(db,sorted(x)+['VA'],['B2_BCC'],{**{v.X(k):q for k,q in x.items() if k!=dep},v.T:T,v.P:101325,v.N:1},calc_opts={'pdens':200})
        P=e.Phase.values.squeeze();N=e.NP.values.squeeze();Y=e.Y.values.squeeze(); o.append((int(T),[(round(float(N[k]),2),round(float(max(abs(Y[k][:5]-Y[k][5:10]))),2)) for k in range(len(P)) if P[k] and N[k]>.01]))
    print(r.alloy,o,flush=True)
