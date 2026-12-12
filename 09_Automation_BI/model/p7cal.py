"""Phase 07 calendar, capacity and sprint re-plan. Holidays: SA public holidays per SafeWork SA / Fair Work lists (checked by web search 11 Dec 2026)."""
import sys,datetime as dt
sys.path.insert(0,'/home/claude/retail360/06_Requirements/model')
from r6data import *
D=dt.date
HOL={D(2026,10,5):'Labour Day',D(2026,12,25):'Christmas Day',D(2026,12,28):'Proclamation Day holiday',D(2027,1,1):"New Year's Day",D(2027,1,26):'Australia Day',D(2027,3,8):'Adelaide Cup Day',D(2027,3,26):'Good Friday',D(2027,3,29):'Easter Monday',D(2027,6,14):"King's Birthday"}
BREAK=(D(2026,12,24),D(2027,1,3))  # ASSUMED project team break
def workday(d):
    return d.weekday()<5 and d not in HOL and not(BREAK[0]<=d<=BREAK[1])
def wdays(a,b):
    n=0;d=a
    while d<=b:
        n+=workday(d);d+=dt.timedelta(1)
    return n
SP_START=[D(2026,11,16),D(2026,11,30),D(2026,12,14),D(2027,1,4),D(2027,1,18),D(2027,2,1),D(2027,2,15),D(2027,3,1),D(2027,3,15),D(2027,3,29),D(2027,4,12),D(2027,4,26)]
SPRINTS=[]
for i,s in enumerate(SP_START,1):
    e=s+dt.timedelta(11) if i not in(3,) else D(2026,12,23)
    SPRINTS.append(dict(n=i,start=s,end=e,days=wdays(s,e)))
BASE=VELOCITY
for sp in SPRINTS:
    sp['reserve']=0.5 if sp['n']==8 else 0.0  # sprint 8 half capacity for UAT support (assumption)
    sp['cap']=int(BASE*sp['days']/10*(1-sp['reserve']))
def replan():
    items=[u for u in US if u[7]!="Won't"]
    rank={'Must':0,'Should':1,'Could':2}
    deps={u[0]:[d.strip() for d in u[8].split(',') if d.strip()] for u in US}
    import functools
    @functools.lru_cache(None)
    def depth(x):
        kids=[k for k,v in deps.items() if x in v and k in {i[0] for i in items}]
        return 1+max([depth(k) for k in kids],default=0)
    done={};left=list(items);out=[]
    for sp in SPRINTS:
        if not left:break
        cap=sp['cap'];picked=[]
        prog=True
        while prog:
            prog=False
            ready=[u for u in left if all(d.strip() in done and done[d.strip()]<sp['n'] for d in u[8].split(',') if d.strip())]
            ready.sort(key=lambda u:(rank[u[7]],-depth(u[0]),u[0]))
            for u in ready:
                if u[6]<=cap:
                    cap-=u[6];picked.append(u);left.remove(u);done[u[0]]=sp['n'];prog=True;break
        sp['stories']=picked;sp['used']=sum(u[6] for u in picked)
    assert not left,[u[0] for u in left]
    return done
SPR7=replan()
if __name__=='__main__':
    for sp in SPRINTS:
        print(sp['n'],sp['start'],sp['end'],sp['days'],sp['cap'],sp.get('used'),[u[0]+u[7][0] for u in sp.get('stories',[])])
    must=max(SPR7[u[0]] for u in US if u[7]=='Must');print('last must sprint',must)
