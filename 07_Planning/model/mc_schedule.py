"""Schedule risk: can the Must increment finish by G5 (end sprint 7) and G6? Velocity per full sprint is uncertain: triangular(12,20,24) (ASSUMPTION, no delivery history). Seed 370, 10,000 trials. Capacity scales with working days; sprint 8 is half capacity."""
import numpy as np,json
from p7cal import *
rng=np.random.default_rng(370)
N=10000
must=sum(u[6] for u in US if u[7]=='Must');should=sum(u[6] for u in US if u[7]=='Should');could=sum(u[6] for u in US if u[7]=='Could')
days=np.array([s['days'] for s in SPRINTS[:10]]);res=np.array([s['reserve'] for s in SPRINTS[:10]])
v=rng.triangular(12,20,24,size=(N,10))
cap=v*days/10*(1-res)
cum=np.cumsum(cap,axis=1)
# a trial finishes Must in the first sprint where cumulative capacity >= must (dependency chain forces at least sprint 7 anyway)
ms=np.array([ (np.argmax(c>=must)+1 if (c>=must).any() else 11) for c in cum])
ms=np.maximum(ms,7)
tot=must+should+could
ts=np.array([ (np.argmax(c>=tot)+1 if (c>=tot).any() else 11) for c in cum])
out=dict(must_points=int(must),all_points=int(tot),mean_velocity=float(v.mean()),
 p_must_by_s7=float((ms<=7).mean()),p_must_by_s8=float((ms<=8).mean()),p_must_by_s9=float((ms<=9).mean()),
 p_all_by_s10=float((ts<=10).mean()),median_must_sprint=int(np.median(ms)),p90_must_sprint=int(np.percentile(ms,90)),
 plan_cap_s1_7=int(sum(s['cap'] for s in SPRINTS[:7])))
json.dump(out,open('mc_schedule.json','w'),indent=1);print(out)
