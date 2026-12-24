"""
Driving force of Nb(Cr,Al)2, Nb(V,Al)2, Zr(V,Al)2 and Ti(Cr,Al)2 against bcc at the equimolar composition, with the bcc excess energy of the pairs.
"""
import warnings; warnings.filterwarnings('ignore')
import numpy as np
from pycalphad import Database, calculate, variables as v
db=Database(__import__('sys').argv[1]); R=8.314462
def bcc(x,T):
    c=sorted(x)+['VA']; y=np.array([x[k] for k in sorted(x)]+[1.]); g=lambda q:float(calculate(db,c,'BCC_A2',T=T,P=101325,N=1,points=np.array([q]),output='GM').GM.values.squeeze())
    n=len(x); ref=sum(y[i]*g(np.append(np.eye(n)[i],1.)) for i in range(n)); sid=R*T*sum(q*np.log(q) for q in y[:-1]); G=g(y); return G,(G-ref-sid)/1000,sid/1000
def lav(p,small,large,T):
    con=db.phases[p].constituents; c=sorted(set(small)|set(large))+['VA']
    y=[]
    for sub,d in zip(con,(small,large)): y+= [d.get(q,0) for q in sorted(s.name for s in sub) if q in c]
    return float(calculate(db,c,p,T=T,P=101325,N=1,points=np.array([y]),output='GM').GM.values.squeeze())
print([ [sorted(s.name for s in q) for q in db.phases['C15_LAVES'].constituents], db.phases['C15_LAVES'].sublattices])
for T in (300,1473):
  for a,b,m in (('AL','CR','NB'),('AL','V','NB'),('AL','V','ZR'),('AL','CR','TI')):
    x={q:1/3 for q in (a,b,m)}; G,ex,sid=bcc(x,T)
    print(T,a,b,m,'bcc excess %.1f ideal %.1f'%(ex,sid),'pairs',{k[0]+'-'+k[1]:round(bcc({k[0]:.5,k[1]:.5},T)[1],1) for k in ((a,b),(a,m),(b,m))},'Laves minus bcc:',{p:round((lav(p,{a:.5,b:.5},{m:1.},T)-G)/1000,1) for p in ('C14_LAVES','C15_LAVES')})
