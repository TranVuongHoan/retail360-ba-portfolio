from p6lib import *
import openpyxl
from openpyxl.styles import Font,PatternFill,Alignment
from openpyxl.utils import get_column_letter
from collections import Counter
WON="Won't"
OWN={'EP-01':'ST-08','EP-02':'ST-08','EP-03':'ST-10','EP-04':'ST-09','EP-05':'ST-10','EP-06':'ST-05','EP-07':'ST-16','EP-08':'ST-05','EP-09':'ST-05','EP-10':'ST-05'}
HF=PatternFill('solid',fgColor='1F3864');HFont=Font(bold=True,color='FFFFFF')
def sheet(wb,name,hdr,rows,widths):
    ws=wb.create_sheet(name)
    ws.append(hdr)
    for c in ws[1]:c.fill=HF;c.font=HFont;c.alignment=Alignment(wrap_text=True,vertical='top')
    for r in rows:ws.append(r)
    for i,wd in enumerate(widths,1):ws.column_dimensions[get_column_letter(i)].width=wd
    for row in ws.iter_rows(min_row=2):
        for c in row:c.alignment=Alignment(wrap_text=True,vertical='top')
    ws.freeze_panes='A2';return ws
story_of={}
for u in US:
    for x in u[5]:story_of.setdefault(x,[]).append(u[0])
# ---------- D06.06 catalog xlsx
rows=[]
for b in BR:rows.append((b[0],'Business',b[1],f'{b[3]}; {b[2]}',b[2],b[6],'OPT-01/02' if b[6]!=WON else 'Deferred',b[5],'Analysis',', '.join(story_of.get(b[0],[])) or '—','Baselined','v1.0'))
for f in FR:rows.append((f[0],'Functional',f[2],f[4],brs_ := f[4].split(';')[0].strip(),f[3],release(f[3],'FR'),OWN[f[1]],f[6],', '.join(story_of.get(f[0],[])) or '—','Baselined','v1.0'))
for t in TR:rows.append((t[0],'Transition',t[1],t[3],t[3].split(';')[0].strip(),t[2],release(t[2],'TR'),'ST-05' if t[0]!='TR-05' else 'ST-10',t[4],', '.join(story_of.get(t[0],[])) or '—','Baselined','v1.0'))
for n in NFR:rows.append((n[0],'Non-functional',f'{n[2]} Measure: {n[3]}',n[5],n[5].split(';')[0].strip(),n[4],release(n[4],'NFR'),'ST-12',n[6],', '.join(story_of.get(n[0],[])) or 'Cross-cutting (see D06.16)','Baselined','v1.0'))
wb=openpyxl.Workbook();wb.remove(wb.active)
ws=sheet(wb,'Catalog',['ID','Type','Statement','Source / basis','Linked item','Priority','Release','Owner','Verification','Stories','Status','Version'],rows,[9,13,70,34,14,9,26,8,14,18,11,8])
n=len(rows)+1
sm=wb.create_sheet('Summary',0)
sm['A1']='Retail360 Requirements Catalog (D06.06) — counts by type and priority (live formulas)';sm['A1'].font=Font(bold=True,size=12)
pr=['Must','Should','Could',WON];types=['Business','Functional','Transition','Non-functional']
sm.append([]);sm.append(['Type']+pr+['Total'])
for c in sm[3]:c.fill=HF;c.font=HFont
for i,ty in enumerate(types):
    r=4+i;sm.cell(r,1,ty)
    for j,p in enumerate(pr):
        sm.cell(r,2+j,f'=COUNTIFS(Catalog!$B$2:$B${n},$A{r},Catalog!$F$2:$F${n},{get_column_letter(2+j)}$3)')
    sm.cell(r,6,f'=SUM(B{r}:E{r})')
sm.cell(8,1,'Total');
for j in range(2,7):sm.cell(8,j,f'=SUM({get_column_letter(j)}4:{get_column_letter(j)}7)')
sm.cell(10,1,'Check: total equals catalog rows');sm.cell(10,2,f'=IF(F8=COUNTA(Catalog!A2:A{n}),"check OK","MISMATCH")')
sm.cell(12,1,'Business rules (RULE-01..22) are held in D06.05; epics, stories and criteria in D06.08, D06.09.')
sm.column_dimensions['A'].width=34
wb.save(f'{ROOT}/R360_P06_RequirementsCatalog_v1.0.xlsx')
# ---------- D06.07 MoSCoW
mu=Counter(f[3] for f in FR);pts=Counter()
for _u in US: pts[_u[7]]+=_u[6];live=sum(pts.values())-pts[WON]
cand=[('US-37','Entry-rule messages',5,'Controls are partly in the database (VR rules) without a screen message; staff see a plain error'),('US-15','Service view of order status',3,'Agents can ask the warehouse by phone as today; but it feeds BR-03'),('US-46','Second half of the weekly view',3,'Return check, approval time, contacts and adoption can be pulled by hand from the audit data at first')]
t=head('MoSCoWPrioritizationMatrix','MoSCoW Prioritization Matrix','D06.07','MoSCoW · Prioritisation criteria · Capacity check',extra='')
t+="""## 1. Criteria (written before ranking)
"""
t+=tbl(['Class','Test','Example from this project'],[('Must','Without it the DEC-08 evidence-check conditions or a charter control cannot be met, and there is no workable manual route','FR-32: refund blocked until the standard check is done (RULE-08)'),('Should','Important to a business objective, but a manual workaround exists for the pilot','FR-34: refunds above the agent limit go to a supervisor; a manual sign-off can cover it'),('Could','Useful, cheap, no objective depends on it','FR-08: weekly count plan'),("Won't (this release)",'Not committed under DEC-08; recorded for OPT-03','FR-43, FR-44: customer record and chatbot')])
t+="\n## 2. Result by requirement type\n"
cnt=lambda lst,i:Counter(x[i] for x in lst)
rowsA=[('Business requirements',)+tuple(cnt(BR,6).get(p,0) for p in ['Must','Should','Could',WON]),('Functional',)+tuple(mu.get(p,0) for p in ['Must','Should','Could',WON]),('Transition',)+tuple(cnt(TR,2).get(p,0) for p in ['Must','Should','Could',WON]),('Non-functional',)+tuple(cnt(NFR,4).get(p,0) for p in ['Must','Should','Could',WON]),('User stories (count)',)+tuple(sum(1 for u in US if u[7]==p) for p in ['Must','Should','Could',WON]),('User story points',)+tuple(pts.get(p,0) for p in ['Must','Should','Could',WON])]
t+=tbl(['Type','Must','Should','Could',"Won't"],rowsA)
mp=pts['Must'];sp=pts['Should'];cp=pts['Could']
t+=f"\n## 3. Full matrix\nEvery FR, TR and NFR with its class and reason is in D06.06 (filter by Priority). The reasons for the classes that were argued are below.\n\n"
t+=tbl(['Item','Class','Reason'],[('FR-02 hourly refresh','Must','ASM-03 / DEC-08 condition: IT proves the export; fallback twice daily keeps the item deliverable'),('FR-03 cycle count','Must','Count accuracy above 85% is a DEC-08 condition; counts are the only way to measure it'),('FR-16 dispatch record','Must','On-time delivery (KPI-04) needs a dispatch time; UC-06 was already Must'),('FR-24 submit request','Must','UC-12 was Should; the approval clock starts at submission, so BR-04 cannot be measured without it'),('FR-30 record return','Must','UC-09 was Should; the return check rate needs every return recorded'),('FR-36 six-indicator view','Must','The evidence check needs the D05.09 indicators (count accuracy, return check, release within 4 h, adoption) plus approval time and contacts; export (FR-37) is Should'),('FR-15 life-cycle guard','Should','RULE-22 can be enforced by process in the pilot and by the database later'),('FR-35 return step times','Should','Return cycle (KPI-11) is not one of the five evidence-check indicators'),('FR-38 owner beside indicator','Could','Owners are in D03.13; display only'),('FR-41 assign roles','Should','FR-39 role limits are Must; a manual role set-up by IT works at pilot size')])
t+=f"""
## 4. D04.13 use case drafts against this matrix
D04.13 gave draft classes marked "drafts for Phase 06". Four were changed; the rest stand.
"""
t+=tbl(['Use case','Draft (D04.13)','Final (D06.07)','Reason','Change'],[('UC-07 Cycle count','Should','Must (FR-03)','DEC-08 condition: count accuracy above 85%','CR-03'),('UC-09 Request return','Should','Must (FR-30)','Return check rate cannot be measured without recorded returns','CR-03'),('UC-12 Submit purchase request','Should','Must (FR-24)','The approval clock starts at submission','CR-03'),('UC-14 View KPI dashboard','Should','Must (FR-36, reduced to six indicators)','The evidence check needs the indicators','CR-03'),('UC-15 Manage users and roles','Could','Should (FR-41)','Role limits need an administrator route','CR-03'),('UC-01..06, 10, 11, 13, 16','Must','Must (UC-06 FR-16 raised to Must after review)','Consistent','—'),('UC-08 Transfer stock','Should','Should (FR-07)','Consistent','—')])
t+=f"""
## 5. Capacity check
- Story points excluding Won't: **{live}**. Must **{mp}** ({mp*100//live}%), Should **{sp}**, Could **{cp}**.
- The usual guide is that Must should not exceed about 60% of effort. Here it is **{mp*100//live}%**, so the guide is **not met**. This is flagged as RSK-21 rather than hidden.
- At the assumed velocity of {VELOCITY} points per sprint (ISS-07), Must alone needs about {mp/VELOCITY:.1f} sprints and all live items {live/VELOCITY:.1f}. The plan in D06.10 takes {NSPR} sprints because of dependencies.
- Why Must is high: DEC-08 already narrowed the scope to five functions (stock record, release, exceptions, approvals, return check), and the DEC-08 conditions and the charter controls (audit trail, approval tiers) are not optional.
- **Demotion candidates** if velocity measured after sprint 2 is below the assumption (Product Owner decides, not me):
"""
t+=tbl(['Story','Title','Points','Effect of demotion'],cand)
t+=f"\nDemoting all three would release {sum(c[2] for c in cand)} points and bring Must to {(mp-sum(c[2] for c in cand))*100//live}%. It would not reach 60%; the honest reading is that the scope or funding must also be reviewed at the next gate if velocity is low. Whether AUD 120,000 can buy this scope is **untested**: no estimate exists until Phase 08.\n"
w('R360_P06_MoSCoWPrioritizationMatrix_v1.0.md',t)

# ---------- D06.08 epics & stories
CONV={'US-01':'What does a picker do today when two sites hold stock? Which sites may see each other\'s stock?','US-02':'Who runs the opening count and when, given peak weeks?','US-03':'Do pickers or a stock controller do counts? What device is used?','US-04':'Which reasons are allowed? (count, damage, theft, transfer)','US-05':'Is 5% or 3 units right for each product group? (ISS-04)','US-06':'Who confirms receipt at the destination site?','US-07':'Can IT export hourly? What time do stores close? (ISS-10)','US-08':'Which products should be counted weekly, which monthly?','US-09':'Should a list be per site or for all sites?','US-10':'Who is on duty at weekends at each site? (ISS-03)','US-11':'Pick by order or by wave?','US-12':'What does a picker do when the product is on another shelf?','US-13':'Which carriers need which tracking format?','US-14':'How long is a click and collect order held?','US-15':'Which roles in Customer Service may see order detail?','US-16':'Which backward moves are allowed (for example RELEASED to PAID)?','US-17':'Who may raise a late-delivery exception?','US-18':'Who decides between transfer and refund?','US-19':'What wording and which channel does the customer prefer?','US-20':'Can a supervisor override with a reason?','US-21':'Does a contact always link to one order?','US-22':'Which reason codes for expedited freight? (Procurement to list)','US-23':'Who is the delegate for each tier? (D03.13)','US-24':'Is a note required on approval or only on rejection?','US-25':'Are limits in working hours? (ISS-08)','US-26':'Email or in-app message?','US-27':'What is the return window? (policy not in evidence)','US-28':'Which proofs are accepted?','US-29':'Can the check be waived for low value?','US-30':'How are partial returns of bundles priced?','US-31':'Is AUD 250 right? (ISS-05)','US-32':'Which timestamps already exist in the return data?','US-33':'Which week starts the view, Monday?','US-34':'Which export format do managers use today?','US-35':'How many roles, and who approves a role? (D04.13 UC-15)','US-36':'How long must entries be kept? (ISS-06)','US-37':'Which messages are needed first (VR-05, VR-14, VR-16)?','US-38':'Who writes and owns the checklist?','US-39':'Does the COO accept the deputy list as drafted?','US-40':'How many hours per user, and who covers the shift? (ISS-09)','US-41':'Which systems hold customer records today?','US-42':'Which questions does the chatbot answer?','US-43':'How is the champion released from normal duties?','US-44':'Which agents are taken off the phones, when?','US-45':'Who checks the private sheets are retired?','US-46':'Is a week with no returns shown as no data or as 100%?'}
assert set(CONV)=={u[0] for u in US},set(u[0] for u in US)^set(CONV)
t=head('EpicUserStoryCatalog','Epic and User Story Catalog','D06.08','Ch 19 User story · Three Cs (Card, Conversation, Confirmation) · Epic')
t+=f"> {len(EPICS)} epics, {len(US)} stories. Story points use a simple 2, 3, 5, 8, 13 scale and are my relative estimates (no team exists to estimate; ISS-07). Won't stories keep an estimate only to show size.\n\n## Epics\n"
t+=tbl(['Epic','Title','Modules','Business req.','Capability','Priority','Stories','Points'],[(e[0],e[1],e[2],e[3],e[4],e[5],sum(1 for u in US if u[1]==e[0]),sum(u[6] for u in US if u[1]==e[0])) for e in EPICS])
t+="\n## The Three Cs\n**Card:** the one-line story. **Conversation:** the question to settle with the owner before the sprint. **Confirmation:** the acceptance criteria (D06.09).\n"
for e in EPICS:
    t+=f"\n### {e[0]} — {e[1]}\n"
    ss=[u for u in US if u[1]==e[0]]
    t+=tbl(['ID','Card','Pts','Priority','Conversation (open question)','Confirmation','Requirements'],[(u[0],f'As a {u[2]}, I want {u[3]}, so that {u[4]}.',u[6],u[7],CONV[u[0]],', '.join(a[0] for a in AC if a[1]==u[0]) or 'to write when promoted',', '.join(u[5])) for u in ss])
w('R360_P06_EpicUserStoryCatalog_v1.0.md',t)

# ---------- D06.09 AC
t=head('AcceptanceCriteria','Acceptance Criteria','D06.09','Ch 19 Acceptance criteria · Given–When–Then')
t+=f"> {len(AC)} scenarios for {sum(1 for u in US if u[9])} stories. Each states one starting state (Given), one action (When) and one observable result (Then). Numbers such as 5% or AUD 250 are the proposed values in the rules catalog; they change if the owner changes them (ISS-04, 05, 08).\n\n"
t+="""## Writing rules
1. One behaviour per scenario. 2. Observable result only, with no screen layout. 3. Include at least one negative or boundary scenario for every Must story. 4. Name the rule it tests where one applies.

"""
for e in EPICS:
    rs=[a for a in AC if usd[a[1]][1]==e[0]]
    if not rs:continue
    t+=f"## {e[0]} — {e[1]}\n"+tbl(['AC','Story','Given','When','Then'],[(a[0],a[1],a[2],a[3],a[4]) for a in rs])+'\n'
t+="""## Not written
US-41 and US-42 (Won't) have no scenarios. They are written when promoted.
"""
w('R360_P06_AcceptanceCriteria_v1.0.md',t)

# ---------- D06.10 Backlog xlsx
wb=openpyxl.Workbook();wb.remove(wb.active)
order=sorted(PLAN,key=lambda x:(x[1],{'Must':0,'Should':1,'Could':2}[x[0][7]],x[0][0]))
rows=[]
for k,(u,s) in enumerate(order,1):
    rows.append((f'PB-{k:03d}',u[0],u[1],f'As a {u[2]}, I want {u[3]}',u[6],u[7],u[8] or '—',s,dor(u),', '.join(blocked.get(u[0],[])) or '—',', '.join(u[5])))
k=len(rows)
for u in US:
    if u[7]==WON:
        k+=1;rows.append((f'PB-{k:03d}',u[0],u[1],f'As a {u[2]}, I want {u[3]}',u[6],u[7],u[8] or '—','—','Not assessed (deferred)','—',', '.join(u[5])))
ws=sheet(wb,'Backlog',['Rank','Story','Epic','Item','Points','Priority','Depends on','Sprint','DoR status','Open issues','Requirements'],rows,[9,8,8,70,7,9,14,7,22,14,18])
N=len(rows)+1
ws2=wb.create_sheet('Sprint plan',0)
ws2['A1']=f'Retail360 Product Backlog plan (D06.10). Assumed velocity (points per 2-week sprint):';ws2['A1'].font=Font(bold=True)
ws2['F1']=VELOCITY;ws2['G1']='ASSUMPTION (ISS-07); change this cell to test the plan';
ws2.append([]);ws2.append(['Sprint','Points planned','Stories','Must pts','Should pts','Could pts','Within velocity?','Cumulative pts'])
for c in ws2[3]:c.fill=HF;c.font=HFont
for s in range(1,NSPR+1):
    r=3+s;ws2.cell(r,1,s)
    ws2.cell(r,2,f'=SUMIFS(Backlog!$E$2:$E${N},Backlog!$H$2:$H${N},A{r})')
    ws2.cell(r,3,f'=COUNTIFS(Backlog!$H$2:$H${N},A{r})')
    for j,p in enumerate(['Must','Should','Could']):
        ws2.cell(r,4+j,f'=SUMIFS(Backlog!$E$2:$E${N},Backlog!$H$2:$H${N},$A{r},Backlog!$F$2:$F${N},"{p}")')
    ws2.cell(r,7,f'=IF(B{r}<=$F$1,"yes","over")')
    ws2.cell(r,8,f'=SUM($B$4:B{r})')
last=3+NSPR
ws2.cell(last+2,1,'Total planned');ws2.cell(last+2,2,f'=SUM(B4:B{last})');ws2.cell(last+2,3,f'=SUM(C4:C{last})')
ws2.cell(last+3,1,"Deferred (Won't)");ws2.cell(last+3,2,f'=SUMIFS(Backlog!$E$2:$E${N},Backlog!$F$2:$F${N},"{WON}")')
ws2.cell(last+4,1,'Check: planned + deferred = all items');ws2.cell(last+4,2,f'=IF(B{last+2}+B{last+3}=SUM(Backlog!E2:E{N}),"check OK","MISMATCH")')
ws2.cell(last+6,1,'Sprint dates (assumed): DEC-08 releases the AUD 120,000 for OPT-02 only after the evidence check (about 9 Nov 2026), so sprint 1 starts about 16 Nov 2026 at the earliest; two-week sprints; a break 24 Dec to 4 Jan. Build is not live, so RULE-19 (freeze) is respected. Must items finish in sprint 8 (about mid-March 2027) and pilot go-live is about April 2027. Before 16 Nov only refinement work (closing ISS items, DoR) and OPT-01 happen.')
ws2.column_dimensions['A'].width=26
for c in 'BCDEFGH':ws2.column_dimensions[c].width=15
wb.save(f'{ROOT}/R360_P06_ProductBacklog_v1.0.xlsx')
# ---------- D06.11 INVEST
inv=chk['invest']
t=head('INVESTChecklist','INVEST Checklist','D06.11','Ch 19 INVEST · Story quality · Splitting')
t+="""## Criteria and how each was checked
"""
t+=tbl(['Letter','Question','Check applied'],[('I Independent','Can it be built and released without another story?','Pass: 0 or 1 dependency; Partial: 2 to 3; Fail: more (script)'),('N Negotiable','Does it state need, not design?','Fail if it names a technology or screen element (script on a word list)'),('V Valuable','Does it say who benefits and why, and link to a requirement?','Script: "so that" present and a linked requirement exists'),('E Estimable','Can the team size it?','Fail at 13 points or more (too uncertain)'),('S Small','Fits one sprint with room to spare?','Fail above 8 points'),('T Testable','Are there enough scenarios to confirm it?','Pass: 2 or more; Partial: 1; Fail: none')])
t+=f"\n> The checks are mechanical and catch form, not truth. Passing INVEST does not show the story is right (validation, D06.17).\n\n## Result by story\n"
t+=tbl(['Story','Pts','I','N','V','E','S','T','Action'],[(u[0],u[6])+tuple(inv[u[0]][c] for c in 'INVEST')+(('Deferred; split before promotion' if u[7]==WON else ('Add a second scenario before sprint' if inv[u[0]]['T']=='Partial' else ('Keep dependencies visible in backlog' if inv[u[0]]['I']!='Pass' else '—'))),) for u in US])
cnt=Counter(v for r in inv.values() for v in r.values())
t+=f"\n## Summary\nChecks: {sum(cnt.values())} ({len(US)} stories × 6). Pass {cnt['Pass']}, Partial {cnt['Partial']}, Fail {cnt['Fail']}. All Fails belong to the two Won't stories (13 points each, no scenarios).\n\n## What the check changed\n1. **US-33 was too big (8 points) and depended on four stories.** It was split into US-33 (count accuracy and release delay, 5 points) and US-46 (the other three indicators, 3 points).\n2. **Four Must stories had one scenario** (US-11, US-15, US-38, US-39). A second scenario was written for each.\n3. **Eight Should or Could stories still have one scenario** (US-08, 13, 18, 21, 26, 31, 32, 34); they stay Partial and cannot enter a sprint until fixed (D06.12).\n4. **Story US-10 keeps two dependencies** (US-01, US-09); it is Partial on Independence and accepted because release needs both.\n"
w('R360_P06_INVESTChecklist_v1.0.md',t)
# ---------- D06.12 DoR
st=Counter(dor(u) for u in US)
t=head('DefinitionOfReady','Definition of Ready','D06.12','Ch 19 Definition of Ready · Sprint entry criteria')
t+="""A story enters a sprint only if every item below is true.
"""
t+=tbl(['#','Criterion','Where it is checked'],[(1,'Written as a user story with role, want and benefit','D06.08'),(2,'Linked to at least one requirement and a business objective','D06.16'),(3,'At least two Given–When–Then scenarios, one negative or boundary','D06.09'),(4,'INVEST has no Fail','D06.11'),(5,'Size of 8 points or less, estimated by the team','D06.10'),(6,'Dependencies are finished or in an earlier sprint','D06.10'),(7,'Every rule value it uses is confirmed by its owner (no open ISS)','D06.17 issue list'),(8,'Data it needs exists (entity, attribute, rule VR) or a task to create it is in the backlog','D04.05, D04.11'),(9,'Product Owner has accepted the priority','D06.07'),(10,'No live change is needed during the freeze','RULE-19')])
t+=f"\nCriteria 1 to 6 and 9 are checked by script on the data; 7 uses the issue list; 8 and 10 are judgements from the data model (D04.05) and the freeze rule, not scripted. Result:\n\n"
t+=tbl(['Status','Stories','Meaning'],[('Ready',st['Ready'],'May enter a sprint now'),('Ready with open issue',st['Ready with open issue'],'Owner must confirm a value first; sprint entry waits for the issue'),('Not ready',st['Not ready'],'One scenario only; needs rewriting before its sprint'),('Not assessed (deferred)',st['Not assessed (deferred)'],"Won't stories")])
t+="\n## Stories with open issues\n"+tbl(['Story','Issue','Owner','Sprint planned'],[(s,', '.join(i),next(x[3] for x in ISS if x[0]==i[0]),SPR.get(s,'—')) for s,i in blocked.items()])
t+="\n## Sprint 1 and 2 readiness\n"+tbl(['Sprint','Story','DoR status'],[(SPR[u[0]],u[0],dor(u)) for u in US if u[0] in SPR and SPR[u[0]]<=2])
t+="\nSprint 1 and 2 stories with an open issue: US-03 (ISS-04), US-07 (ISS-10). Both issues have a fallback value, so work can begin with the proposed value and a flag.\n"
w('R360_P06_DefinitionOfReady_v1.0.md',t)
