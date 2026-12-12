"""Simulated post-implementation results for the staged route (OPT-01 then OPT-02).
Every number here is a draw from stated assumptions, not an observation."""
import numpy as np, json, openpyxl
R='/home/claude/retail360/'
rng=np.random.default_rng(20261211)
N=20000
# --- inputs (all from D05.07 / D05.10 / D02.18) ---
kp=openpyxl.load_workbook(R+'02_Business_Investigation/R360_P02_KPI-Baseline-Update_v1.0.xlsx',data_only=True)['Baselines']
cat=openpyxl.load_workbook(R+'01_Strategic_Analysis/R360_P01_CSF-KPI-Framework_v1.0.xlsx',data_only=True)['KPI-Catalogue']
tg={r[0]:(r[5],r[1],r[3],r[2]) for r in cat.iter_rows(min_row=2,values_only=True) if r[0]}
kpis=[]
for r in kp.iter_rows(min_row=2,values_only=True):
    if r[0] and str(r[0]).startswith('KPI-'):
        k=r[0]; unit=r[2]; base=float(r[5]); t=tg[k][0]
        scale=100 if unit=='%' else 1
        target=float(t)*scale if unit=='%' else float(t)
        if k=='KPI-04': target=85.0        # DEC-06: staged target 85% first
        kpis.append(dict(id=k,name=tg[k][1],unit=unit,base=base,target=target,lo=float(r[6]),hi=float(r[7]),n=int(r[8]),asserted=(float(r[4]) if r[4] not in (None,'') else None),higher=(r[3]=='Higher')))
# share of the gap closed ~ triangular(0.10,0.25,0.40) (D05.07 OPT-02 worst/likely/best recovery); common draw = adoption
g=rng.triangular(0.10,0.25,0.40,N)
asm=np.where(rng.random(N)<0.70,1.0,0.6)       # ASM-03 holds with p 0.7, else benefit x0.6
STOCK={'KPI-01','KPI-02'}
out={'N':N,'seed':20261211,'kpis':[]}
for k in kpis:
    f=g*(asm if k['id'] in STOCK else 1.0)
    sim=k['base']+f*(k['target']-k['base'])
    reach=np.mean((sim>=k['target']) if k['higher'] else (sim<=k['target']))
    p=np.percentile(sim,[10,50,90])
    gap=(k['target']-k['base'])
    k.update(p10=float(p[0]),p50=float(p[1]),p90=float(p[2]),reach=float(reach),gapclosed=float(np.median(f)),
             base_ci_ok=True)
    out['kpis'].append(k)
# --- money: staged route, D05.07 conventions ---
pool=rng.normal(476835.96,30150,N)               # D05.10 simulated cashable pool
cost0=140000.0; run=15000.0; r=0.10; ramp=[0.5,1,1]
ben=[pool*g*asm*ramp[t] for t in range(3)]
net=[ben[t]-run for t in range(3)]
npv=-cost0+sum(net[t]/(1+r)**(t+1) for t in range(3))
cum=np.cumsum(np.vstack([-cost0*np.ones(N),net[0],net[1],net[2]]),axis=0)
out['money']=dict(npv_mean=float(npv.mean()),npv_p10=float(np.percentile(npv,10)),npv_p50=float(np.percentile(npv,50)),npv_p90=float(np.percentile(npv,90)),p_pos=float((npv>0).mean()),
 cum_p10=[float(np.percentile(cum[i],10)) for i in range(4)],cum_p50=[float(np.percentile(cum[i],50)) for i in range(4)],cum_p90=[float(np.percentile(cum[i],90)) for i in range(4)],
 year2_benefit_p10=float(np.percentile(ben[1],10)),year2_benefit_p50=float(np.percentile(ben[1],50)),year2_benefit_p90=float(np.percentile(ben[1],90)))
# base-case check against D05.13 (staged route NPV 54,467)
def npv_fixed(pool_,g_,a_):
    b=[pool_*g_*a_*x for x in ramp]; return -cost0+sum((b[t]-run)/(1+r)**(t+1) for t in range(3))
out['money']['base_check']=npv_fixed(518376.5,0.25,0.88)
# break-even recovery share at base pool and expected ASM-03 factor
lo,hi=0.0,1.0
for _ in range(60):
    m=(lo+hi)/2
    if npv_fixed(518376.5,m,0.88)>0: hi=m
    else: lo=m
out['money']['breakeven_share']=hi
lo,hi=0.0,1.0
for _ in range(60):
    m=(lo+hi)/2
    if npv_fixed(476835.96,m,0.88)>0: hi=m
    else: lo=m
out['money']['breakeven_share_sim_pool']=hi
# payback (undiscounted) year at base
# leakage lines
wb=openpyxl.load_workbook(R+'05_Business_Case/R360_P05_CostBenefit_v1.0.xlsx',data_only=True)['Pool']
lines=[]
for rr in wb.iter_rows(min_row=2,max_row=9,values_only=True):
    lines.append(dict(id=rr[0],line=rr[1],ph02=float(rr[2]),grade=rr[3],factor=float(rr[4]),cashable=float(rr[5])))
for l in lines:
    full=l['cashable']*0.25*0.88
    l['y2_base']=full
out['lines']=lines
out['pool_total']=sum(l['cashable'] for l in lines)
# sensitivity: P(NPV>0) vs recovery share if g fixed
sens=[]
for gg in [0.05,0.10,0.15,0.17,0.20,0.25,0.30,0.40]:
    v=-cost0+sum((pool*gg*asm*ramp[t]-run)/(1+r)**(t+1) for t in range(3))
    sens.append((gg,float((v>0).mean()),float(v.mean())))
out['sens']=sens
json.dump(out,open('/home/claude/retail360/12_Evaluation_Closure/model/sim_out.json','w'),indent=1)
print(json.dumps(out['money'],indent=1))
for k in out['kpis']: print(k['id'],k['name'],k['base'],'->',round(k['p10'],1),round(k['p50'],1),round(k['p90'],1),'target',k['target'],'reach',round(k['reach'],3))
for s in sens: print(s)
