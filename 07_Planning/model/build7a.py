from p7data import *
from openpyxl.styles import Font,PatternFill,Alignment
from openpyxl.utils import get_column_letter
from openpyxl.formatting.rule import FormulaRule
import subprocess
# ---------- D07.01 Governance
t=head('ProjectGovernanceFramework','Project Governance Framework','D07.01','Ch 20 Project governance · Scrum roles (Ch 25) · RACI · Decision rights · Gate control')
t+="> Built on the charter (D01.09 section 8). This version adds Scrum roles, the re-baselined gates (CR-06) and the evidence-check rule from DEC-08.\n\n## 1. Principles\nDecisions are made at the lowest level that has the authority and the evidence. Every gate has written criteria. Nothing is called done without evidence. Anything that touches customer data or access control goes to Security first.\n\n## 2. Bodies and cadence\n"
t+=tbl(['Body','Members','Purpose','Cadence'],[('Steering Committee','Daniel Nguyen (chair, ST-02), Rebecca Holloway (ST-01), Priya Raman (ST-03), Aisha Karim (ST-05)','Gates, budget release, scope and risk decisions, window changes','Monthly and at each gate (G3 2 Oct, G4 9 Nov, G5 26 Feb, G6 12 Mar, G7 4 Jun)'),('Project Control Group','Tom Whitfield (ST-04, chair), Lead BA, Aisha Karim, Vikram Desai (ST-12), Craig Mulholland (ST-08)','Weekly status, RAID, change requests within delegated limits','Weekly, 30 minutes'),('Scrum team','Product Owner, Scrum Master, partner developers and tester, Lead BA','Deliver the sprint goal','Two-week sprints from 16 Nov (D07.15)'),('Security and Compliance review','Marcus Oyelaran (ST-16)','Security and privacy sign-off','At G4 and G6, and for any change to customer data or access control'),('Process owners forum','Owners named in D03.13','Keep the new routines running (OPT-01)','Fortnightly from 5 Oct')])
t+="\n## 3. Roles\n"
t+=tbl(['Role','Person','Accountabilities','Notes'],[('Sponsor','Daniel Nguyen (ST-02)','Outcome, funds, decisions beyond the Project Manager','Chair of Steering'),('Product Owner','Aisha Karim (ST-05)','Backlog order, acceptance, value','Assumed 40% of time (RSK-26)'),('Project Manager','Tom Whitfield (ST-04)','Schedule, cost, RAID, change control, gate packs','Also acts as Scrum Master until the partner names one (assumption)'),('Scrum Master','Partner delivery lead (to be named, ASM-04)','Process, impediments, ceremonies','Replaces the PM in this role at partner start'),('Lead BA','Case-study author','Requirements, traceability, evidence standard, refinement, UAT support','Single point of failure for requirements (RSK-11 related)'),('Solution Architect','Ingrid Larsen (ST-13)','Design authority, feasibility','Part-time'),('IT Manager','Vikram Desai (ST-12)','Environments, POS export, access','Owner of ISS-06, ISS-10, RSK-28'),('Security','Marcus Oyelaran (ST-16)','Security sign-off','At G4 and G6'),('Developers and tester','Partner team of four (ASM-04)','Build and test increments','From 16 Nov (ASM-04 updated)')])
t+="\n## 4. Decision rights\nThe charter table stands and is extended:\n\n"
t+=tbl(['Decision','Decides','Notes'],[('Spend within a stage budget line up to AUD 5,000; schedule change up to 5 working days','Project Manager','Charter'),('Contingency use up to AUD 20,000; schedule change up to 15 working days','Sponsor, CFO informed','Charter'),('Contingency above AUD 20,000; any change to scope, gate date or stage budget','Steering Committee','Charter. CR-06 and CR-07 fall here'),('Story order and acceptance','Product Owner','Not a change request unless it moves a Must item to Won\'t'),('Release of the AUD 120,000','Steering on the CFO\'s check of the five conditions','DEC-08'),('Anything touching customer data or access control','Security review first','Charter'),('Definition of Done and quality standards','Product Owner with the Lead BA','D07.16')])
t+="\n## 5. Gate criteria (re-baselined by CR-06)\n"
t+=tbl(['Gate','Date','Was','Criteria'],[(g[0]+' '+g[1],f(g[3]),f(g[2]),g[5]) for g in GATES])
t+="\nThe evidence check at G4 needs all of: IT proves the hourly export; count accuracy above 85% at pilot sites; return check rate above 90%; orders released within 4 h rising from 14.8%; process owners named (D05.13).\n\n## 6. RACI for main activities\n"
t+=tbl(['Activity','Sponsor','PM','PO','Lead BA','IT','Security','Process owners'],[('Approve gates and budget','A','R','C','C','C','C','I'),('Maintain the backlog','I','I','A','R','C','I','C'),('Accept stories','I','I','A','R','C','C','C'),('Manage change requests','A','R','C','R','C','C','I'),('Manage risks and RAID','A','R','C','R','C','C','C'),('Environments and POS export','I','C','I','C','A/R','C','I'),('Security sign-off','I','C','I','C','C','A/R','I'),('Training and adoption','I','C','A','R','I','I','R'),('Benefits measurement','A','C','R','R','C','I','R')])
t+="\n## 7. Escalation\nTeam impediment to Scrum Master (same day); to Project Manager (next day); to Sponsor if it needs a decision above the PM limits (three working days); to Steering at the next meeting or by circulation for a gate-critical item.\n\n## 8. Reporting\nWeekly one-page status (RAG on schedule, cost, scope, risk, quality) from the PM; sprint review notes; monthly Steering pack with burn-up, risk heat map and benefits indicators.\n\n## 9. BA and PM working agreement\nThe BA owns what is needed and why; the PM owns when and with whom. Change requests are written by the BA, scheduled by the PM, decided by the owner of the authority (section 4). The RAID log (D07.08) is shared and reviewed weekly. Both attend refinement and gate preparation.\n\n## 10. Decision DEC-12\nThis governance framework, with the re-baselined gates, is adopted for the rest of the project (role-played approved at G3, 2 Oct 2026).\n"
w('R360_P07_ProjectGovernanceFramework_v1.0.md',t)

# ---------- D07.02 PMP
t=head('ProjectManagementPlan','Project Management Plan','D07.02','Ch 20 Project plan · Scope, schedule, cost, resources, communication, procurement · Baselines')
t+="## 1. Objectives and success criteria\nDeliver the OPT-01 and OPT-02 scope (BRD, D06.02) to 14 sites, and measure the benefits against the baselines in D05.07: count accuracy, release within 4 h, return check rate, approval time and active use of the new routines. Success is judged by the evidence indicators, not by go-live alone.\n\n## 2. Scope baseline\n**In:** 8 epics (EP-01 to EP-08), 44 of the 46 stories (the other two are deferred). **Out:** customer record, chatbot, integration, analytics (CR-02). Scope changes follow D06.01 section 8.\n\n## 3. Work breakdown (summary)\n"
t+=tbl(['WBS','Work package','Deliverables','Owner'],[('1','Initiation and analysis (P01 to P05)','68 deliverables, complete','Lead BA'),('2','Requirements and planning (P06, P07)','35 deliverables','Lead BA / PM'),('3','OPT-01 policy and standards','Checklist, owners, training, return check rule','ST-08, ST-10, ST-05'),('4','Design and prototype (P08)','12 deliverables','Lead BA / ST-13'),('5','Build and automation (P09)','Sprints 1 to 10 increments','Delivery team'),('6','Quality assurance and UAT (P10)','17 deliverables','QA / ST-05'),('7','Deployment and rollout (P11)','Pilot and three waves','ST-07, ST-08'),('8','Benefits and closure (P12)','12 deliverables','Lead BA / PM')])
t+="\n## 4. Schedule baseline\n"
t+=tbl(['Milestone','Baseline','Charter date','Change'],[(g[0]+' '+g[1],f(g[3]),f(g[2]),g[4]) for g in GATES]+[('Build sprint 1','16 Nov 2026','12 Oct 2026','CR-05, DEC-08'),('Pilot start','15 Mar 2027','1 Feb 2027','CR-06'),('Last rollout wave ends','28 May 2027','26 Mar 2027','CR-06')])
t+="\nThe full schedule is in D07.04 and the roadmap in D07.03. The freeze (17 Nov to 31 Jan) stops live change only. Non-production build and sprint reviews continue.\n\n## 5. Cost baseline (AUD)\n"
t+=tbl(['Item','Amount','Status'],[('Charter envelope','450,000','CON-01'),('Stage 1 (G0)','60,000','Spent'),('OPT-01 policy and standards','20,000','Released at G2 (DEC-08)'),('OPT-02 light automation','120,000','Conditional on the evidence check, 9 Nov'),('Committed if both go ahead','200,000','Stage 1 + 140,000'),('Stage 2 held back','90,000','Not released'),('Stage 3 (charter) and contingency','120,000 and 40,000','Not released; contingency by joint decision'),('Window extension (CR-07)','not estimated','ISS-11; pro-rata of the charter team line is about 14,000 (assumption)')])
t+="\nAll build costs are the Phase 05 estimates (±25%, assumed). No bottom-up estimate by the partner exists yet. Ongoing run cost (AUD 15,000 a year for OPT-02) is outside the envelope and is in the business case.\n\n## 6. Resources\nTeam and capacity are in D07.13: partner team of four from 16 Nov, Lead BA 50% on build, PM 50%, Product Owner 40%, Solution Architect part-time. Process owners spend time on OPT-01 routines.\n\n## 7. Communication plan\n"
t+=tbl(['Audience','What','How','When','Owner'],[('Steering','Gate and monthly pack','Meeting and pack','Monthly and gates','PM'),('Project Control Group','Status, RAID, changes','Meeting','Weekly','PM'),('Store managers and staff','What changes, when, training','Store briefings, champion, one-page notes','Fortnightly in OPT-01; before each wave','ST-05'),('Customer Service','Relief cover and notices','Team meeting','Before every workshop','ST-10'),('Suppliers (five key)','Order format notice (ASM-05)','Letter and call','60 days before change','ST-09'),('Security','Design and release review','Review','G4, G6','ST-16')])
t+="\n## 8. Stakeholder engagement\nThe stakeholder register (D01.08) is the authority. Highest attention: ST-07 store managers (adoption), ST-10 (capacity), ST-08 (owner of four processes, now split), ST-12 (export and environments), ST-03 (cash). Engagement actions are in D07.15 (refinement and review invitations) and the communication plan.\n\n## 9. Procurement\nThe implementation partner contract names four roles, a start date of 16 Nov 2026, a stage release tied to G4, and acceptance by the Definition of Done. Licences and environments are confirmed by IT before G4 (RSK-28).\n\n## 10. Risk, quality and change\nRisk: D07.06 to D07.09. Quality: D07.16 and D07.17. Change: D06.13 to D06.15 with CR-05 to CR-07 added. Issues and assumptions: D07.08.\n\n## 11. Assumptions and constraints\nCharter ASM-01 to ASM-07 and CON-01 to CON-05 stand, with CON-02 extended by CR-07 and ASM-04 moved to 16 Nov. New: project team break 24 Dec to 3 Jan; holidays as listed in D07.13; velocity of 20 points per full sprint (ISS-07).\n\n## 12. Baseline control\nBaselines (scope D06, schedule D07.04, cost section 5) change only through an approved change request. Version 1.0 is baselined at G3 (role-played).\n"
w('R360_P07_ProjectManagementPlan_v1.0.md',t)

# ---------- D07.03 Roadmap with Mermaid
M="gantt\n    dateFormat YYYY-MM-DD\n    axisFormat %d %b\n    title Retail360 roadmap (re-baselined, CR-06)\n"
M+="    section Plan and OPT-01\n    Requirements P06 :done, a1, 2026-09-14, 2026-09-18\n    Planning P07 :a2, 2026-09-21, 2026-10-02\n    OPT-01 policy, owners, training :a3, 2026-09-21, 2026-11-06\n"
M+="    section Evidence\n    IT export spike :b1, 2026-10-12, 2026-10-30\n    Measure indicators :b2, 2026-10-19, 2026-11-06\n    G4 evidence check :milestone, m1, 2026-11-09, 0d\n"
M+="    section Design\n    Design and prototype P08 :c1, 2026-10-06, 2026-11-06\n"
M+="    section Build\n    Sprints 1 to 7 (Must) :d1, 2026-11-16, 2027-02-26\n    Sprints 8 to 10 (Should) :d2, 2027-03-01, 2027-04-09\n    G5 build ready :milestone, m2, 2027-02-26, 0d\n"
M+="    section Constraints\n    Peak freeze :crit, e1, 2026-11-17, 2027-01-31\n    Team break :e2, 2026-12-24, 2027-01-03\n"
M+="    section Test and go-live\n    UAT :f1, 2027-03-01, 2027-03-12\n    G6 pilot go-no-go :milestone, m3, 2027-03-12, 0d\n    Pilot 3 sites :f2, 2027-03-15, 2027-04-09\n    Rollout wave 1 :f3, 2027-04-12, 2027-04-30\n    Rollout wave 2 :f4, 2027-05-03, 2027-05-14\n    Rollout wave 3 and hypercare :f5, 2027-05-17, 2027-05-28\n    Closure :f6, 2027-05-31, 2027-06-04\n    G7 closure :milestone, m4, 2027-06-04, 0d\n"
open('/tmp/roadmap.mmd','w').write(M)
r=subprocess.run(['/tmp/mm/node_modules/.bin/mmdc','-p','/tmp/mm/pp.json','-i','/tmp/roadmap.mmd','-o','/tmp/roadmap.svg'],capture_output=True,text=True)
print('mmdc',r.returncode,r.stderr[:200])
t=head('ProjectRoadmap','Project Roadmap','D07.03','Roadmap · Increments and iterations · Release milestones · Gates')
t+="> One-page view. Detail is in D07.04 (Gantt) and D07.10 (release plan).\n\n```mermaid\n"+M+"```\n\n## What changed from the charter\n"
t+=tbl(['Item','Charter','Now','Why'],[('Build starts','12 Oct 2026','16 Nov 2026','DEC-08: funds after the evidence check'),('Peak freeze','17 Nov to 31 Jan','Same','DEC-03 unchanged'),('Pilot','1 Feb 2027','15 Mar 2027','Build after the check; calendar capacity'),('Rollout','1 to 26 Mar','12 Apr to 28 May','Three waves after the pilot'),('Closure','2 Apr 2027','4 Jun 2027','CR-07')])
t+="\n## Increments\n"
t+=tbl(['Increment','Content','Ready','Used by'],[('I0 OPT-01','Checklist, owners and deputies, return check rule, training','6 Nov 2026','All 14 sites'),('I1 Pilot (Must)','Stock record, counts, release, exceptions, approval, return check, basic indicators, roles and audit','26 Feb 2027 (G5)','WH-01, Marion, Modbury'),('I2 Rollout (Should, Could)','Transfers, life-cycle guard, refund limits, exports, extras','9 Apr 2027','Waves 1 to 3')])
t+="\n## Reading the roadmap with the other phases\nThe repository phases follow this schedule: Phase 08 design 6 Oct to 6 Nov; Phase 09 build 16 Nov to 9 Apr (chatbot items are design-only because M-05 is deferred, ISS-13); Phase 10 testing runs inside sprints and as UAT on 1 to 12 Mar; Phase 11 pilot and rollout 15 Mar to 28 May; Phase 12 benefits and closure 31 May to 4 Jun, with the benefits review continuing after closure under the benefit owners (DEC-09).\n"
w('R360_P07_ProjectRoadmap_v1.0.md',t)
import shutil;shutil.copy('/tmp/roadmap.svg',f'{ROOT7}/R360_P07_ProjectRoadmap_v1.0.svg')

# ---------- D07.04 Gantt xlsx
wb=openpyxl.Workbook();ws=wb.active;ws.title='Gantt'
H=['ID','Task','Start','End','Working days','Owner','Predecessors','Kind']
start=D(2026,9,14);weeks=[start+dt.timedelta(7*i) for i in range(42)]
ws.append(H+[wk for wk in weeks])
HF=PatternFill('solid',fgColor='1F3864')
for c in ws[1]:c.fill=HF;c.font=Font(bold=True,color='FFFFFF')
for i in range(9,9+len(weeks)):
    ws.cell(1,i).number_format='dd mmm';ws.cell(1,i).alignment=Alignment(textRotation=90)
    ws.column_dimensions[get_column_letter(i)].width=3.2
for k,t_ in enumerate(T,2):
    ws.append([t_[0],t_[1],t_[2],t_[3],f'=NETWORKDAYS(C{k},D{k})',t_[4],t_[5] or '—',t_[7]])
    ws.cell(k,3).number_format='dd mmm yyyy';ws.cell(k,4).number_format='dd mmm yyyy'
    for i in range(9,9+len(weeks)):
        col=get_column_letter(i)
        ws.cell(k,i,f'=IF(AND($C{k}<={col}$1+6,$D{k}>={col}$1),1,"")')
n=len(T)+1
rng=f'I2:{get_column_letter(8+len(weeks))}{n}'
ws.conditional_formatting.add(rng,FormulaRule(formula=['AND(I2=1,$H2="milestone")'],fill=PatternFill('solid',bgColor='C00000')))
ws.conditional_formatting.add(rng,FormulaRule(formula=['AND(I2=1,$H2="constraint")'],fill=PatternFill('solid',bgColor='ED7D31')))
ws.conditional_formatting.add(rng,FormulaRule(formula=['AND(I2=1,$H2="done")'],fill=PatternFill('solid',bgColor='7F7F7F')))
ws.conditional_formatting.add(rng,FormulaRule(formula=['I2=1'],fill=PatternFill('solid',bgColor='2E75B6')))
for c,wd in zip('ABCDEFGH',[6,64,13,13,9,16,12,11]):ws.column_dimensions[c].width=wd
ws.freeze_panes='C2'
# calendar sheet
cs=wb.create_sheet('Calendar')
cs.append(['Date','Day','Public holiday or break'])
for c in cs[1]:c.fill=HF;c.font=Font(bold=True,color='FFFFFF')
for d,n_ in sorted(HOL.items()):cs.append([d,d.strftime('%A'),n_])
cs.append([BREAK[0],'Thursday','Project team break starts (assumed)']);cs.append([BREAK[1],'Sunday','Project team break ends (assumed); work resumes Mon 4 Jan'])
for r in cs.iter_rows(min_row=2):r[0].number_format='dd mmm yyyy'
cs.column_dimensions['A'].width=14;cs.column_dimensions['B'].width=12;cs.column_dimensions['C'].width=60
cs.cell(cs.max_row+2,1,'Holidays: SA public holidays 2026 and 2027 from SafeWork SA and Fair Work lists (checked by web search, 11 Dec 2026). Anzac Day 2027 falls on a Sunday with no substitute in SA, so it is not listed. The team break is an assumption.')
sm=wb.create_sheet('Checks',0)
sm['A1']='Gantt checks (live formulas)';sm['A1'].font=Font(bold=True)
rows=[('Tasks',f'=COUNTA(Gantt!A2:A{n})'),('Milestones',f'=COUNTIF(Gantt!H2:H{n},"milestone")'),('Tasks that start after they end (expect 0)',f'=SUMPRODUCT(--(Gantt!C2:C{n}>Gantt!D2:D{n}))'),('First start',f'=MIN(Gantt!C2:C{n})'),('Last end',f'=MAX(Gantt!D2:D{n})'),('Last end is the G7 closure date (4 Jun 2027)',f'=IF(MAX(Gantt!D2:D{n})=DATE(2027,6,4),"check OK","MISMATCH")'),('Build working days (sprints 1 to 7, T11)',f'=INDEX(Gantt!E2:E{n},MATCH("T11",Gantt!A2:A{n},0))')]
for i,(a,b) in enumerate(rows,3):sm.cell(i,1,a);sm.cell(i,2,b)
sm['B6'].number_format='dd mmm yyyy';sm['B7'].number_format='dd mmm yyyy';sm.column_dimensions['A'].width=50;sm.column_dimensions['B'].width=14
sm.cell(11,1,'Working days in the Gantt use NETWORKDAYS (weekends only). Holidays and the team break are in the Calendar sheet and are applied to sprint capacity in D07.13, not here.')
wb.save(f'{ROOT7}/R360_P07_Gantt_v1.0.xlsx')
