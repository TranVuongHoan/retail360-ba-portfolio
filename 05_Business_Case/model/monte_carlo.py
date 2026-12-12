"""Phase 05 Monte Carlo on option NPV. Seed fixed. Inputs are assumptions (see p5inputs.py and D05.10)."""
import numpy as np, json
from scipy.stats import spearmanr
from p5inputs import *
rng=np.random.default_rng(360); N=10000
def tri(a,m,b,u): # inverse cdf triangular with common random number u
    c=(m-a)/(b-a)
    return np.where(u<c, a+np.sqrt(u*(b-a)*(m-a)), b-np.sqrt((1-u)*(b-a)*(b-m)))
U=lambda: rng.random(N)
# line values
grade_rng={'H':(0.95,1.0,1.05),'M':(0.7,1.0,1.2),'L':(0.3,0.8,1.2)}
pool=np.zeros(N); lines={}
for k,(nm,v,g,cf) in LEAK.items():
    a,m,b=grade_rng[g]; mult=tri(a,m,b,U())
    cfv=tri(0.2,cf,0.8,U()) if k in('L3','L5') else cf
    lines[k]=v*mult*cfv; pool+=lines[k]
u_share=U()              # common adoption/recovery quantile across options
asm=(rng.random(N)<P_ASM03)
asm_mult=np.where(asm,1.0,tri(0.4,M_ASM03,0.8,U()))
cost_mult=tri(0.9,1.0,1.4,U())
delay=rng.random(N)<0.25
rate=tri(0.08,0.10,0.14,U())
res={};drivers={}
for o,(nm,c,og,w,l,b,dep,fz) in OPTS.items():
    if o=='OPT-00':continue
    share=tri(w,l,b,u_share)
    ben=pool*share*(asm_mult if dep else 1.0)
    out={}
    for yrs in (3,5):
        v=-c*cost_mult
        for t in range(1,yrs+1):
            ramp=np.where(delay,[0.25,1,1,1,1][t-1],RAMP[t-1])
            v=v+(ben*ramp-og*cost_mult)/(1+rate)**t
        out[yrs]=v
    v3=out[3]
    res[o]=dict(mean=float(v3.mean()),p5=float(np.percentile(v3,5)),p50=float(np.percentile(v3,50)),p95=float(np.percentile(v3,95)),
      prob_pos=float((v3>0).mean()),mean5=float(out[5].mean()),prob_pos5=float((out[5]>0).mean()),prob_loss_over_50k=float((v3<-50000).mean()))
    X={'Leakage pool value':pool,'Recovery share (adoption)':share,'ASM-03 export holds':asm_mult,'Cost overrun':cost_mult,'Delay to benefits':delay.astype(float),'Discount rate':rate}
    drivers[o]={k:float(spearmanr(x,v3)[0]) if np.std(x)>0 else 0.0 for k,x in X.items()}
res['pool']=dict(mean=float(pool.mean()),p5=float(np.percentile(pool,5)),p95=float(np.percentile(pool,95)))
json.dump(dict(n=N,seed=360,results=res,drivers=drivers),open('results_mc.json','w'),indent=1)
for o,v in res.items():print(o,{k:round(x,3) if abs(x)<10 else round(x) for k,x in v.items()})
for o,d in drivers.items():print(o,{k:round(x,2) for k,x in d.items()})
