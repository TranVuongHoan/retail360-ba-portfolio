import sys,json,os;sys.path.insert(0,'.')
from p9data import *
import flowspec9 as FS, openpyxl
from openpyxl.styles import Font,PatternFill,Alignment
R=json.load(open('results9.json'))
# ---------- D09.01 workbook
CRIT=[('Volume',0.20),('Rule clarity',0.20),('Data readiness',0.15),('Risk if wrong (5 = low)',0.15),('Few blockers (5 = none)',0.15),('Link to a leakage line or KPI',0.15)]
A=[ # id, name, flows, volume text, vol source, scores
('A-01','Approval routing, clock and reminders','F-07, F-08, F-09',f"{R['approval']['n']:,} requests a year",[4,5,4,4,3,5],'RULE-05/06 confirmed values for tiers; clock limits proposed; mean approval 58.8 h (KPI-06)'),
('A-02','Return check and refund guard','F-10, F-11',f"{R['refund']['n']:,} returns a year",[5,4,5,4,3,5],'RULE-08 firm; AUD 250 limit proposed (ISS-09); 31% of returns had no check'),
('A-03','Exception notice and close guard','F-05, F-06',f"{R['exception']['orders']:,} stock-issue orders a year",[5,4,4,3,2,5],'Provider not chosen (ISS-15); contact stays in web platform'),
('A-04','Order release check and reserve','F-04',"180,000 orders a year",[5,5,4,3,3,5],'RULE-01/02; release a supervisor action (BR-DV-11)'),
('A-05','Stock movement apply','F-02',"about 200,000 movements a year (orders plus walk-in sales)",[5,5,4,2,3,5],'Concurrency risk RSK-33; must refuse below zero'),
('A-06','Count variance flag','F-13, F-17',f"{R['count']['n']:,} count lines in the sample",[3,4,5,4,5,4],'RULE-12 proposed values; 1.5% of lines would be flagged'),
('A-07','Weekly indicators','F-14',"52 weeks by 6 indicators",[2,4,4,5,3,5],'Contacts and active users need source exports (ISS-18)'),
('A-08','Hourly stock load from POS export','F-01',"8,760 runs a year",[4,4,2,3,1,5],'T07 export proof not done; fallback twice daily (CR-04)'),
('A-09','Order feed import','F-03',"96 runs a day",[4,3,2,3,2,4],'Feed format unconfirmed (ISS-10)'),
('A-10','Finance export','F-15',"365 files a year",[2,4,4,4,4,2],'Should; format with finance not agreed'),
('A-11','Role sync from Entra groups','F-16',"joiners and leavers only",[1,5,5,3,4,3],'Low volume, high control value (BR-08)'),
('A-12','Legacy POS export by desktop flow','D09.05',"8,760 runs a year if no file drop",[4,3,2,2,1,5],'Only if the POS has no export or API; unattended runs need a licence'),
('A-13','AI Builder classification of contacts','optional',f"{R['weekly']['contacts']:,} contacts a year",[5,2,2,3,2,3],'Reason already recorded in the service tool; low added value'),
('A-14','Chatbot for where-is-my-order','D09.13 to D09.16',f"{R['weekly']['wismo']:,} contacts a year",[5,3,2,3,1,4],'Deferred by CR-02 (EP-09); needs customer record and order status lookup'),
]
wb=openpyxl.Workbook();ws=wb.active;ws.title='Scoring'
hdr=['ID','Candidate','Flows','Volume (FY2026 synthetic)']+[c for c,_ in CRIT]+['Weighted score (of 5)','Rank','Wave','Basis']
ws.append(['Weights']+['']*3+[w for _,w in CRIT]+['=SUM(E1:J1)']);ws.append(hdr)
for i,(a,n,f,v,sc,b) in enumerate(A,3):
    ws.append([a,n,f,v]+sc+[f'=SUMPRODUCT(E{i}:J{i},$E$1:$J$1)',f'=RANK(K{i},$K$3:$K${2+len(A)})',f'=IF(AND(K{i}>=4,N{i}<>"x"),"Wave 1",IF(K{i}>=3.4,"Wave 2","Not now"))',b])
for i,(a,*_) in enumerate(A,3): ws.cell(i,14).value=None
# wave rule needs blockers: score 1 on blockers cannot be Wave 1
for i,(a,n,f,v,sc,b) in enumerate(A,3):
    ws.cell(i,13).value=f'=IF(AND(K{i}>=4,I{i}>=2),"Wave 1",IF(K{i}>=3.4,"Wave 2","Not now"))'
for c in ws[2]: c.font=Font(bold=True,color='FFFFFF');c.fill=PatternFill('solid',fgColor='1F3864');c.alignment=Alignment(wrap_text=True,vertical='top')
for c in ws[1][4:10]: c.fill=PatternFill('solid',fgColor='FFF2CC')
for col,wd in zip('ABCDEFGHIJKLMN',[7,38,16,34,9,9,9,10,10,10,11,7,10,60]): ws.column_dimensions[col].width=wd
ws.freeze_panes='C3'
s=wb.create_sheet('Summary')
n=len(A)
for r in [['Opportunity assessment summary'],['Candidates',f'=COUNTA(Scoring!A3:A{2+n})'],['Wave 1',f'=COUNTIF(Scoring!M3:M{2+n},"Wave 1")'],['Wave 2',f'=COUNTIF(Scoring!M3:M{2+n},"Wave 2")'],['Not now',f'=COUNTIF(Scoring!M3:M{2+n},"Not now")'],['Weights add to 1','=IF(ABS(Scoring!K1-1)<0.0001,"check OK","CHECK")'],
 ['Scores are the BA\'s judgement on a 1 to 5 scale (yellow weights can be changed). Volumes come from the synthetic FY2026 data; no time saving is claimed because unit times were not measured for these steps.']]: s.append(r)
s.column_dimensions['A'].width=30;s['A1'].font=Font(bold=True,size=13);s['A7'].alignment=Alignment(wrap_text=True)
wb.save(f'{ROOT9}/R360_P09_AutomationOpportunityAssessment_v1.0.xlsx')
os.system(f'cd {ROOT9} && soffice --headless --calc --convert-to xlsx --outdir /tmp/rc R360_P09_AutomationOpportunityAssessment_v1.0.xlsx >/dev/null 2>&1 && cp /tmp/rc/R360_P09_AutomationOpportunityAssessment_v1.0.xlsx .')
v=openpyxl.load_workbook(f'{ROOT9}/R360_P09_AutomationOpportunityAssessment_v1.0.xlsx',data_only=True)
sc=[(r[0].value,r[1].value,r[10].value,r[11].value,r[12].value,r[3].value,r[13].value) for r in v['Scoring'].iter_rows(min_row=3)]
print([x[:5] for x in sc]);print([c.value for c in v['Summary']['B'][:6]])
json.dump(sc,open('opp.json','w'))
rows=sorted(sc,key=lambda x:x[3])
md=head('AutomationOpportunityAssessment','Automation Opportunity Assessment','D09.01','Ch 43 Power Automate · Analyze–Act–Automate · automation fit (volume, rules, risk) · AI Builder fit','Actual (volumes from synthetic data); scores are judgement')
md+=f"""> Fourteen candidates for automation are scored on six criteria. Five reach Wave 1, three Wave 2 and six are not now. Weights and scores are in `R360_P09_AutomationOpportunityAssessment_v1.0.xlsx` (formulas live; yellow weights can be changed). No time saving is claimed, because the time per step was not measured.

## 1. Method

Each candidate is scored 1 to 5 on: {', '.join(f'{c} ({int(w*100)}%)' for c,w in CRIT)}. A candidate is **Wave 1** when the weighted score is 4.0 or more and it has at least some chance of starting (blocker score 2 or more); **Wave 2** at 3.4 or more; otherwise **Not now**. Volumes are counted from the FY2026 synthetic data (D02.02), so they are as reliable as that data and no more.

## 2. Ranking

"""+tbl(['Rank','ID','Candidate','Volume','Score','Wave','Basis'],[(x[3],x[0],x[1],x[5],f'{x[2]:.2f}',x[4],x[6]) for x in rows])+f"""
## 3. What the ranking says

- **Wave 1 is returns, release, stock movement, approvals and count variance.** These have firm rules, high volume or low blockers, and carry Must stories (D07.11).
- **The score measures readiness to automate, not importance.** The exception notice (Wave 2), hourly stock load and order feed (Not now) still carry Must stories. They are built anyway, but each has an open blocker: the notice provider (ISS-15), the export proof (T07, CR-04) and the feed format (ISS-10). The score shows why they are risky, not that they can be skipped.
- **The desktop flow, the chatbot and AI Builder classification are Not now.** The desktop flow is only needed if the POS has no export or API. The chatbot is deferred by CR-02 (EP-09). Classifying contacts adds little, because the service tool already records the reason (28,612 contacts a year, 34% "where is my order").
- **Replays on FY2026 data show where the rules bite** (D09.03): {R['refund']['no_check']:,} of {R['refund']['n']:,} refunds had no standard check; {R['approval']['delegate_total']:,} of {R['approval']['n']:,} approvals ran past their proposed clock when measured in elapsed hours; {R['count']['flag']} of {R['count']['n']:,} count lines exceed the proposed tolerance.

## 4. Limits

- Scores are judgement. A different reader could move a candidate by one place; the weights are open in the workbook.
- The approval clock replay uses elapsed hours, not working hours, because the working-hours calendar is unconfirmed (ISS-08). It overstates breaches.
- Volumes of stock movements outside the dataset (about 200,000) are an estimate: orders plus walk-in sales lines.
- AI Builder was assessed from its description only; no tenant or Copilot Studio was available.
"""
w('R360_P09_AutomationOpportunityAssessment_v1.0.md',md)
# ---------- D09.02 specs
md=head('FlowSpecifications','Power Automate Flow Specifications','D09.02','Ch 43 Power Automate · Triggers & Actions · connection references · error handling · test cases','Design-only')
md+="> Seventeen flows (F-01 to F-17 from D08.01) specified as a developer would build them: trigger, connections, ordered actions, failure handling and test cases. Nothing here was imported into a tenant. Test cases marked **replayed** were run in Python against the same rules (D09.03).\n\n## 1. Summary\n\n"
md+=tbl(['Flow','Name','Type','Trigger','Connections','Test cases'],[(k,[f for f in __import__('flows8').FLOWS if f[0]==k][0][1],v[0],v[1],', '.join(v[2]),len(v[5])) for k,v in FS.S.items()])
md+="\n## 2. Standards for every flow\n\n- **Names:** `R360-<ID>-<Name>`; actions are named for what they do, not the default name.\n- **Connections:** connection references in a solution; the flow service account SR-13 owns them; no personal accounts.\n- **Solutions:** all flows live in one managed solution moved DEV, TEST, PROD (D08.03); environment variables for site, URLs and the drop folder.\n- **Failure:** every flow has a failure branch (run after Failed or TimedOut) that writes a run row and alerts the owner; guard flows fail closed.\n- **Data rules:** no customer personal data written (RULE-18); notification rows hold no message text; audit entries hold no customer names (NFR-07).\n- **Freeze:** no change to live flows 17 Nov 2026 to 31 Jan 2027 except by change request (RULE-19).\n\n## 3. Specifications\n\n"
for k,v in FS.S.items():
    nm=[f for f in __import__('flows8').FLOWS if f[0]==k][0]
    md+=f"### {k} {nm[1]}\n\n**Type:** {v[0]} · **Trigger:** {v[1]} · **Stories:** {nm[3]} · **Connections:** {', '.join(v[2])}\n\n"
    md+=tbl(['#','Action','Kind','What it does'],[(i,a,b,c) for i,(a,b,c) in enumerate(v[3],1)])
    md+=f"\n**Failure handling:** {v[4]}\n\n**Note from D08:** {nm[5]}\n\n"+tbl(['Test','Given','Expect'],v[5])+"\n"
md+="## 4. Limits\n\n- Connector licence classes and premium use are unverified (ISS-16); Dataverse actions and HTTP are assumed premium.\n- Working-hours logic in F-08 depends on a calendar nobody has confirmed (ISS-08).\n- Throughput figures such as the 10-minute run time (NFR-03) are targets, not measured.\n"
w('R360_P09_FlowSpecifications_v1.0.md',md)
