import os,json,re
from r6data import *
ROOT='/home/claude/retail360/06_Requirements'
DATE='16 September 2026'
FOOT='\n\n---\n> **Fictional case study.** Retail360 is an invented retailer. All figures are synthetic; interviews, workshops and sign-offs are simulated or role-played. AI use: see README, “How AI was used”.\n'
def head(code,title,deliv,applied,ev='Simulated',date=DATE,extra=''):
    return f"# {deliv} — {title}\n\n`R360_P06_{code}_v1.0`\n**Date:** {date} · **Evidence type:** {ev} · **Owner:** Lead BA{extra}\n\n> `[Applied knowledge: {applied}]`\n\n"
def tbl(h,rows):
    e=lambda x:str(x).replace('|','/').replace('\n',' ')
    return '| '+' | '.join(h)+' |\n|'+'|'.join(['---']*len(h))+'|\n'+'\n'.join('| '+' | '.join(e(c) for c in r)+' |' for r in rows)+'\n'
def w(name,txt):
    open(f'{ROOT}/{name}','w').write(txt+(FOOT if 'Fictional case study' not in txt else ''))
    print('wrote',name,len(txt))
frs={f[0]:f for f in FR};trs={t[0]:t for t in TR};nfrs={n[0]:n for n in NFR};brs={b[0]:b for b in BR}
usd={u[0]:u for u in US}
# acceptance criteria ids
AC=[]  # (acid, us, given, when, then)
for u in US:
    for i,(g,wh,t) in enumerate(u[9],1):
        AC.append((f'AC-{u[0][3:]}.{i}',u[0],g,wh,t))
# release mapping
def release(pr,kind):
    if kind=='TR':return 'OPT-01 (policy and standards)'
    if pr=="Won't":return 'Deferred (OPT-03 scope, not committed)'
    if pr=='Could':return 'OPT-02 if capacity allows'
    return 'OPT-02 (light automation)'
# sprint plan
def plan(velocity=VELOCITY):
    items=[u for u in US if u[7]!="Won't"]
    rank={'Must':0,'Should':1,'Could':2}
    done={};sprint=1;order=[]
    left=list(items)
    while left:
        cap=velocity;progress=True;picked=[]
        while progress:
            progress=False
            ready=[u for u in left if all(d.strip() in done and done[d.strip()]<sprint for d in u[8].split(',') if d.strip())]
            ready.sort(key=lambda u:(rank[u[7]],u[0]))
            for u in ready:
                if u[6]<=cap:
                    cap-=u[6];picked.append(u);left.remove(u);done[u[0]]=sprint;progress=True;break
        if not picked: raise SystemExit('stuck '+str([u[0] for u in left]))
        for u in picked:order.append((u,sprint))
        sprint+=1
    return order
PLAN=plan()
SPR={u[0]:s for u,s in PLAN}
NSPR=max(SPR.values())
# open issues
ISS=[
('ISS-03','Who is the on-duty supervisor for weekend release at each of the 12 sites? A rota does not exist in the evidence.','US-10','ST-08','Open'),
('ISS-04','Count tolerance of 5% or 3 units (RULE-12) is a proposal; Warehouse Manager has not confirmed it.','US-03, US-05','ST-08','Open'),
('ISS-05','Agent refund limit of AUD 250 (RULE-10) is a proposal; Customer Service Manager has not confirmed it.','US-31','ST-10','Open'),
('ISS-06','Audit retention (7 years assumed, NFR-07) is not confirmed by Legal.','US-36','ST-12','Open'),
('ISS-07','Team velocity of 20 points per two-week sprint is an assumption; no delivery team exists yet.','Sprint plan','ST-04','Open'),
('ISS-08','Approval clock limits (RULE-06: 8 h, 24 h, 48 h) are proposals; approvers have not confirmed them.','US-25','ST-09','Open'),
('ISS-09','Training in paid hours (TR-01) is not an explicit cost line in the AUD 120,000 OPT-02 estimate (D05.07).','US-40','ST-03','Open'),
('ISS-10','The hourly stock export is unproven (ASM-03). FR-02 falls back to twice daily; the evidence check around 9 Nov decides.','US-07','ST-12','Open'),
]
blocked={}
for i in ISS:
    for x in re.findall(r'US-\d+',i[2]):blocked.setdefault(x,[]).append(i[0])
chk=json.load(open(f'{ROOT}/model/checks.json'))
def dor(u):
    ch=chk['invest'][u[0]]
    if u[7]=="Won't":return 'Not assessed (deferred)'
    if 'Fail' in ch.values():return 'Not ready'
    if len(u[9])<2:return 'Not ready'
    if u[0] in blocked:return 'Ready with open issue'
    return 'Ready'
