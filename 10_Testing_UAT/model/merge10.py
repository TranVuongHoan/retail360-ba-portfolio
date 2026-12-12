import json,os
import p10data as P, catalog10 as C, defects10 as DF
def runs():
    a=C.load_results('run01'); b=C.load_results('run02'); return a,b
def functional():
    a,b=runs(); out=[]
    for c in C.functional():
        k=c['key']; r1=a.get(k); r2=b.get(k)
        c=dict(c); c['level']='Functional'; c['sut']=C.sut_of(k) if r1 else 'None'
        c['status']=r1['status'] if r1 else 'Not run'; c['observed']=r1['observed'] if r1 else C.nr_reason(c['ac']); c['shot']=r1['shot'] if r1 else ''
        c['status2']=r2['status'] if r2 else 'Not run'; c['observed2']=r2['observed'] if r2 else ''
        c['defect']=DF.D[k][0] if k in DF.D else ''
        out.append(c)
    return out
def nfr():
    a,b=runs(); out=[]
    for (i,n,t,tech,k,sut,reason) in C.NFR:
        r1=a.get(k) if k else None; r2=b.get(k) if k else None
        out.append(dict(id=i,key=k,nfr=n,title=t,technique=tech,sut=sut,status=r1['status'] if r1 else 'Not run',observed=r1['observed'] if r1 else reason,shot=(r1 or {}).get('shot') or '',
          status2=r2['status'] if r2 else 'Not run',observed2=r2['observed'] if r2 else '',defect=DF.D[k][0] if k in DF.D else ('known: RSK-32, ISS-17' if k=='N-12' else ''),level='Non-functional'))
    return out
def integ():
    a,b=runs(); out=[]
    for (i,fl,t,k,sut,reason) in C.INTEG:
        r1=a.get(k) if k else None; r2=b.get(k) if k else None
        out.append(dict(id=i,key=k,flows=fl,title=t,sut=sut,status=r1['status'] if r1 else 'Not run',observed=r1['observed'] if r1 else reason,shot=(r1 or {}).get('shot') or '',
          status2=r2['status'] if r2 else 'Not run',observed2=r2['observed'] if r2 else '',defect=DF.D[k][0] if k in DF.D else '',level='Integration'))
    return out
