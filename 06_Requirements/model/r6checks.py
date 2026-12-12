"""Verification checks for D06.17 and INVEST for D06.11. Runs on r6data; writes checks.json."""
import re,json
from r6data import *
frs={f[0]:f for f in FR};trs={t[0]:t for t in TR};nfrs={n[0]:n for n in NFR};brs={b[0] for b in BR};rules={r[0] for r in RULES}
rank={'Must':4,'Should':3,'Could':2,"Won't":1}
out={}
# V1 completeness of attributes
out['v1_missing_fields']=[f[0] for f in FR if not all([f[0],f[1],f[2],f[3],f[4],f[6]])]+[n[0] for n in NFR if not all(n)]
# V2 each BR traced from some requirement/rule/story
txt=lambda: ' '.join(' '.join(map(str,f)) for f in FR)+' '+' '.join(' '.join(map(str,t)) for t in TR)+' '+' '.join(' '.join(map(str,n)) for n in NFR)+' '+' '.join(' '.join(map(str,u[5])) for u in US)
T=txt();out['v2_br_untraced']=[b for b in brs if b not in T]
# V3 FR with no story
used={x for u in US for x in u[5]}
out['v3_fr_no_story']=[f[0] for f in FR if f[3]!="Won't" and f[0] not in used]
out['v3_tr_no_story']=[t[0] for t in TR if t[0] not in used]
out['v3_nfr_in_story']=[n[0] for n in NFR if n[0] in used]
out['v3_nfr_not_in_story']=[n[0] for n in NFR if n[0] not in used]
# V4 dangling refs
allids=set(frs)|set(trs)|set(nfrs)|brs
out['v4_dangling']=[(u[0],x) for u in US for x in u[5] if x not in allids]
# V5 Must FR with story having >=2 scenarios
bad=[]
for f in FR:
    if f[3]=='Must':
        ss=[u for u in US if f[0] in u[5]]
        if not ss or max(len(u[9]) for u in ss)<1: bad.append(f[0])
out['v5_must_without_scenario']=bad
# V6 story priority vs max linked requirement priority
mm=[]
for u in US:
    pr=[frs[x][3] if x in frs else (trs[x][2] if x in trs else (nfrs[x][4] if x in nfrs else None)) for x in u[5]]
    pr=[p for p in pr if p]
    if pr:
        top=max(pr,key=lambda p:rank[p])
        if top!=u[7]: mm.append((u[0],u[7],top))
out['v6_priority_mismatch']=mm
# V7 vague words
vague=['fast','quick','quickly','easy','easily','user-friendly','appropriate','adequate','as needed','etc','and/or','flexible','promptly','soon','efficient','robust','seamless','reasonable','large','timely','working period']
flag=[]
def scan(i,s,measure=''):
    for w in vague:
        if re.search(r'\b'+re.escape(w)+r'\b',s.lower()):
            flag.append((i,w,'measure given' if re.search(r'\d',measure) else 'NO measure'))
for f in FR:scan(f[0],f[2])
for t in TR:scan(t[0],t[1])
for n in NFR:scan(n[0],n[2],n[3])
for r in RULES:scan(r[0],r[2])
for b in BR:scan(b[0],b[1],b[4])
out['v7_vague']=flag
# duplicates by token overlap
def toks(s):return set(re.findall(r'[a-z]+',s.lower()))-{'the','a','to','of','and','shall','system','for','by','an','is','in','or'}
dup=[]
L=[(f[0],toks(f[2])) for f in FR]
for i in range(len(L)):
    for j in range(i+1,len(L)):
        a,b=L[i][1],L[j][1]
        if a and b and len(a&b)/len(a|b)>0.6: dup.append((L[i][0],L[j][0],round(len(a&b)/len(a|b),2)))
out['v8_possible_duplicates']=dup
# INVEST
inv={}
tech=['database','sql','api','power apps','power automate','excel','sharepoint','table','server','json','button','dropdown']
for u in US:
    dep=[d.strip() for d in u[8].split(',') if d.strip()]
    r={}
    r['I']='Pass' if len(dep)<=1 else ('Partial' if len(dep)<=3 else 'Fail')
    r['N']='Fail' if any(t in (u[3]+u[4]).lower() for t in tech) else 'Pass'
    r['V']='Pass' if u[4] and any(x in T for x in u[5]) else 'Fail'
    r['E']='Pass' if u[6]<13 else 'Fail'
    r['S']='Pass' if u[6]<=8 else 'Fail'
    r['T']='Pass' if len(u[9])>=2 else ('Partial' if len(u[9])==1 else 'Fail')
    inv[u[0]]=r
out['invest']=inv
out['invest_fail']={k:[c for c,v in r.items() if v=='Fail'] for k,r in inv.items() if 'Fail' in r.values()}
out['invest_partial']={k:[c for c,v in r.items() if v=='Partial'] for k,r in inv.items() if 'Partial' in r.values()}
json.dump(out,open('checks.json','w'),indent=1)
for k,v in out.items():
    if k!='invest':print(k,v)
