"""
Al content at the first phase boundary seen from the metal side, for every Al-X dataset of the SGTE collection.

    python al_solubility.py SGTE_DATASET_DIR

Each cell: phase and at.% Al of the metal | phase and at.% Al of its partner. Ordering models (B2, L1_2, D0_19 as ordered solutions) are left out.
"""
import sys,os,glob,warnings; warnings.filterwarnings('ignore')
import numpy as np
from concurrent.futures import ProcessPoolExecutor
from pycalphad import Database, equilibrium, variables as v
D=sys.argv[1]; T=[1073.,1273.,1473.,1673.,1873.]; X=np.r_[0.005,0.02:0.62:0.02]
def job(f):
    n=os.path.basename(f)[:-4]; m=n[2:].split('-')[0].upper()
    try:
        db=Database(f); ph=list(db.phases)
        ph=[p for p in ph if p not in('A2_BCC','B2_BCC','BCC_4SL','A1_FCC','FCC_4SL','A3_HCP','HCP_4SL') and not p.startswith('SIG2') and p!='SIGMA_DIS']
        if 'HCP_4SL' in db.phases: return n,'4SL model: skipped'
        e=equilibrium(db,['AL',m,'VA'],ph,{v.T:T,v.P:101325,v.X('AL'):X,v.N:1},calc_opts={'pdens':300})
        P=e.Phase.values.squeeze(); N=e.NP.values.squeeze(); XX=e.X.sel(component='AL').values.squeeze(); out=[]
        for i,t in enumerate(T):
            # first two-phase point coming from the metal side
            r='-'
            for j in range(len(X)):
                q=[(P[i,j,k],XX[i,j,k]) for k in range(P.shape[2]) if P[i,j,k] not in('','_FAKE_') and N[i,j,k]>1e-4]
                if len({a for a,_ in q})>1 or (len(q)==1 and q[0][0] not in('BCC_A2','HCP_A3')):
                    q=sorted(q,key=lambda z:z[1]); r=f"{q[0][0][:3]} {100*q[0][1]:.0f}|{q[-1][0][:9]} {100*q[-1][1]:.0f}"; break
            out.append(r)
        return n,out
    except Exception as ex: return n,'ERR '+str(ex)[:80]
if __name__=='__main__':
    F=[f for x in "Cr Hf Mo Nb Ta Ti V W Zr".split() for f in sorted(glob.glob(f"{D}/Al{x}-*.tdb")) if not f.endswith(('87Sau.tdb','23Fio.tdb','92Kat.tdb','incomplete.tdb'))]
    print('%-14s'%'at.% Al',*(f'{t:>22.0f}' for t in T))
    with ProcessPoolExecutor(4) as p:
        for n,o in p.map(job,F): print(f'{n:14s}',*( [f'{q:>22s}' for q in o] if isinstance(o,list) else [o]),flush=True)
