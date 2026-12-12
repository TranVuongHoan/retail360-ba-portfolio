import json
from collections import Counter, defaultdict
from p10data import *
import merge10 as M, defects10 as DF, catalog10 as C
F=M.functional(); N=M.nfr(); I=M.integ(); ALLC=F+N+I
epic=story_epic()
def cnt(L,field='status'): return Counter(c[field] for c in L)
S=dict(F=cnt(F),N=cnt(N),I=cnt(I),F2=cnt(F,'status2'),total=len(ALLC),exec=sum(1 for c in ALLC if c['status'] in('Pass','Fail')),
 execpass=sum(1 for c in ALLC if c['status']=='Pass'),execfail=sum(1 for c in ALLC if c['status']=='Fail'),blocked=sum(1 for c in ALLC if c['status']=='Blocked'),notrun=sum(1 for c in ALLC if c['status']=='Not run'))
r1=json.load(open(f'{EV}/runs/run01.json')); r2=json.load(open(f'{EV}/runs/run02.json'))
S['checks']=len({x['key'] for x in r1['results']}-{'AC-23.2'}); S['run1']=Counter(x['status'] for x in r1['results']); S['run2']=Counter(x['status'] for x in r2['results'])
S['meta1']=r1['meta']; S['meta2']=r2['meta']
rtm=json.load(open(ROOT10+'/model/rtm_out.json')); S['rtm']=rtm
defs=sorted(DF.D.items(),key=lambda x:x[1][0]); S['defs']=defs
S['sev']=Counter(v[2] for k,v in defs); S['open']=sum(1 for k,v in defs if v[10].startswith('Open')); S['fixed']=sum(1 for k,v in defs if v[10].startswith('Fixed'))
S['origin']=Counter(v[3] for k,v in defs)
def case_of(k): return next((c for c in ALLC if c.get('key')==k),None)
def dep(k,v):
    c=case_of(k); 
    if c and c.get('story'): return epic.get(c['story'],'Cross-cutting')
    return 'Cross-cutting'
S['byepic']=Counter(dep(k,v) for k,v in defs)
S['cases_by_epic']=Counter(epic.get(c['story'],'') for c in F); S['exec_by_epic']=Counter(epic.get(c['story'],'') for c in F if c['status'] in('Pass','Fail'))
if __name__=='__main__':
    for k,v in S.items():
        if k not in('rtm','defs','meta1','meta2'): print(k,v)
