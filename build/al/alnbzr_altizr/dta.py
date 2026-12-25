"""Solidus and liquidus of the DTA alloys of 22Kah, all phases.   python dta.py DB.tdb [J added to the three ternary terms of the liquid]   (calculated [measured], K)"""
import os,sys,warnings,csv; warnings.filterwarnings("ignore")
import numpy as np
from pycalphad import Database,equilibrium,variables as v
db=Database(sys.argv[1]); dl=float(sys.argv[2]) if len(sys.argv)>2 else 0
C=["AL","TI","ZR","VA"]
for o in range(3 if dl else 0): 
    q=[r for r in db._parameters.all() if r["phase_name"]=="LIQUID" and r["parameter_order"]==o and sorted(s.name for s in r["constituent_array"][0])==["AL","TI","ZR"]]
    assert len(q)==1; db._parameters.remove(doc_ids=[q[0].doc_id]); q=dict(q[0]); q["parameter"]=q["parameter"]+dl; db._parameters.insert(q)
bcc="B2_BCC" if "B2_BCC" in db.phases else "BCC_A2"
ph=[p for p in db.phases if (p==bcc or p not in("A2_BCC","B2_BCC","BCC_A2")) and all({s.name for s in c}&set(C) for c in db.phases[p].constituents)]
out=[]
for r in csv.DictReader(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"kahrobaee22_dta.csv"))):
    def f(T):
        e=equilibrium(db,C,ph,{v.X("AL"):float(r["Al"])/100,v.X("ZR"):float(r["Zr"])/100,v.T:T,v.P:101325,v.N:1},calc_opts={"pdens":300}); return {str(p):float(q) for p,q in zip(e.Phase.values.squeeze(),e.NP.values.squeeze()) if p and q>1e-4}
    res=[]
    for t in ("sol","liq"):
        lo,hi=1000.,2300.
        while hi-lo>6:
            T=(lo+hi)/2; g=f(T)
            if ("LIQUID" in g) if t=="sol" else (set(g)=={"LIQUID"}): hi=T
            else: lo=T
        res.append(round(hi))
    out.append(f"{r['alloy']} {res[0]}/{res[1]} [{r['solidus_K'] or '>'+r['no_melting_up_to_K']}/{r['liquidus_K']}]")
print(sys.argv[1].split("/")[-1],dl,"  ".join(out),flush=True)
