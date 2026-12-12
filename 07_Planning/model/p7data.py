from p7cal import *
import openpyxl
D=dt.date
ROOT7='/home/claude/retail360/07_Planning'
DATE7='1 October 2026'
FOOT='\n\n---\n> **Fictional case study.** Retail360 is an invented retailer. All figures are synthetic; meetings, estimates and sign-offs are simulated or role-played. AI use: see README, “How AI was used”.\n'
def head(code,title,deliv,applied,ev='Simulated',date=DATE7,extra=''):
    return f"# {deliv} — {title}\n\n`R360_P07_{code}_v1.0`\n**Date:** {date} · **Evidence type:** {ev} · **Owner:** Lead BA{extra}\n\n> `[Applied knowledge: {applied}]`\n\n"
def tbl(h,rows):
    e=lambda x:str(x).replace('|','/').replace('\n',' ')
    return '| '+' | '.join(h)+' |\n|'+'|'.join(['---']*len(h))+'|\n'+'\n'.join('| '+' | '.join(e(c) for c in r)+' |' for r in rows)+'\n'
def w(name,txt):
    open(f'{ROOT7}/{name}','w').write(txt+(FOOT if 'Fictional case study' not in txt else ''));print('wrote',name,len(txt))
f=lambda d:d.strftime('%-d %b %Y')
# ---- gates (re-baselined)
GATES=[('G3','Requirements baselined and plan approved',D(2026,9,18),D(2026,10,2),'CR-01','Approve the plan, governance and the re-baselined gates'),
('G4','Design approved and evidence check (OPT-02 release)',D(2026,10,9),D(2026,11,9),'CR-06','Evidence-check conditions (D05.13) met: release AUD 120,000; design and test approach approved; security sign-off of design'),
('G5','Build ready (Must increment complete)',D(2026,11,13),D(2027,2,26),'CR-06','All Must stories done to the Definition of Done in non-production'),
('G6','Pilot go / no-go',D(2027,1,29),D(2027,3,12),'CR-06','UAT exit; security sign-off; hypercare cover in place'),
('G7','Closure',D(2027,4,2),D(2027,6,4),'CR-06, CR-07','Accept handover; close the project')]
# ---- WBS / Gantt tasks: id, name, start, end, owner, predecessors, phase, kind
T=[
('T01','Phase 06 requirements engineering',D(2026,9,14),D(2026,9,18),'Lead BA','','P06','done'),
('T02','Phase 07 planning, agile and governance',D(2026,9,21),D(2026,10,2),'Lead BA / PM','T01','P07','task'),
('T03','Gate G3: plan approved (role-played)',D(2026,10,2),D(2026,10,2),'Steering','T02','Gate','milestone'),
('T04','OPT-01 policy and standards: checklist, owners, deputies, return check rule',D(2026,9,21),D(2026,11,6),'ST-08, ST-10','','OPT-01','task'),
('T05','OPT-01 training in paid hours, champions per store',D(2026,10,6),D(2026,11,6),'ST-05','T04','OPT-01','task'),
('T06','Phase 08 design and prototype (non-production)',D(2026,10,6),D(2026,11,6),'Lead BA / ST-13','T03','P08','task'),
('T07','IT spike: prove hourly stock export (ASM-03, ISS-10)',D(2026,10,12),D(2026,10,30),'ST-12','T03','Evidence','task'),
('T08','Measure evidence indicators at pilot sites',D(2026,10,19),D(2026,11,6),'Lead BA / ST-08','T04','Evidence','task'),
('T09','Gate G4: design approved and evidence check',D(2026,11,9),D(2026,11,9),'Steering','T06, T07, T08','Gate','milestone'),
('T10','Release of AUD 120,000; partner start; environments ready',D(2026,11,9),D(2026,11,13),'ST-03 / ST-12','T09','OPT-02','task'),
('T11','Sprints 1 to 7: Must increment build and test',D(2026,11,16),D(2027,2,26),'Delivery team','T10','P09','task'),
('T12','Peak trading freeze (no store or warehouse change)',D(2026,11,17),D(2027,1,31),'Steering','','Constraint','constraint'),
('T13','Project team break',D(2026,12,24),D(2027,1,3),'All','','Constraint','constraint'),
('T14','Gate G5: build ready',D(2027,2,26),D(2027,2,26),'Steering','T11','Gate','milestone'),
('T15','UAT with head office and champions (non-production)',D(2027,3,1),D(2027,3,12),'QA / ST-05','T14','P10','task'),
('T16','Sprints 8 to 10: Should and Could increment (half capacity in sprint 8)',D(2027,3,1),D(2027,4,9),'Delivery team','T14','P09','task'),
('T17','Gate G6: pilot go / no-go',D(2027,3,12),D(2027,3,12),'Steering','T15','Gate','milestone'),
('T18','Pilot: WH-01, Marion, Modbury',D(2027,3,15),D(2027,4,9),'ST-08 / ST-07','T17','P11','task'),
('T19','Rollout wave 1: 4 SA stores',D(2027,4,12),D(2027,4,30),'ST-07','T18','P11','task'),
('T20','Rollout wave 2: WH-02 and 4 VIC stores',D(2027,5,3),D(2027,5,14),'ST-07 / ST-08','T19','P11','task'),
('T21','Rollout wave 3: 2 NSW stores; hypercare',D(2027,5,17),D(2027,5,28),'ST-07','T20','P11','task'),
('T22','Benefits baseline, lessons learned, handover',D(2027,5,31),D(2027,6,4),'Lead BA / ST-04','T21','P12','task'),
('T23','Gate G7: closure',D(2027,6,4),D(2027,6,4),'Steering','T22','Gate','milestone'),
]
assert all(t[2]<=t[3] for t in T)
# ---- change requests continued from Phase 06
CR7=[
('CR-05','Re-plan sprints on the working calendar','Schedule','Lead BA','1 Oct 2026','D06.10 assumed flat 20 points and a 5 Oct start; DEC-08 releases build funds only after the evidence check, and holidays reduce capacity.','D06.10 sprint assignments superseded by D07.11. Requirements, points and priorities unchanged. Must finishes in sprint 7 (26 Feb 2027).','Low','Approved (role-played, G3 2 Oct 2026)'),
('CR-06','Re-baseline gates G4 to G7','Schedule','Tom Whitfield (ST-04)','1 Oct 2026','Gate dates in the charter (9 Oct, 13 Nov, 29 Jan, 2 Apr) assumed build from 12 Oct. DEC-08 moves build after the 9 Nov evidence check.','G4 9 Nov (was 9 Oct); G5 26 Feb (was 13 Nov); G6 12 Mar (was 29 Jan); G7 4 Jun (was 2 Apr). Pilot 15 Mar (was 1 Feb).','Medium. Later benefits; one more cost period','Approved (role-played Steering, 2 Oct 2026)'),
('CR-07','Extend the delivery window from 2 Apr to 4 Jun 2027','Schedule and cost','Daniel Nguyen (ST-02)','1 Oct 2026','CON-02 ends 2 Apr 2027; rollout to 14 sites cannot finish by then on the new plan.','CON-02; project team cost for about 9 more weeks is not estimated (ISS-11); a pro-rata of the charter team line is about AUD 14,000 (assumption).','Medium. Above the 15-working-day Sponsor limit, so Steering decides','Approved (role-played Steering, 2 Oct 2026), cost to be confirmed by CFO'),
]
# ---- new risks (id, risk, category, L, I, treatment, resL, resI, owner, source)
RISK_NEW=[
('RSK-21','Must scope is larger than the funded team can deliver at the assumed velocity (ISS-07)','Scope',4,3,'Measure velocity after sprint 2; Product Owner reviews demotion candidates (D06.07); weekly burn-up','3','3','ST-05 Aisha Karim','D06.07'),
('RSK-22','The evidence check fails or slips, so the AUD 120,000 is never released and nothing is built','Funding',3,4,'Measure indicators weekly from 19 Oct (T08); agree a partial-pass rule before 9 Nov; fall back to OPT-01 only','2','4','ST-02 Daniel Nguyen','D05.13, D07.02'),
('RSK-23','Christmas break and public holidays cut capacity; velocity is unproven','Schedule',4,3,'Calendar-based capacity (D07.13); re-forecast after each sprint; Should stories absorb shortfall','3','3','ST-04 Tom Whitfield','D07.13'),
('RSK-24','Partner team is not available from 16 Nov, or a developer leaves (ASM-04 said 12 Oct)','Resource',3,3,'Contract names the four roles and start date; one named backup developer; knowledge shared in pairs','2','3','ST-04 Tom Whitfield','ASM-04'),
('RSK-25','Rollout and closure slip beyond the extended window of 4 Jun 2027','Schedule',3,4,'Wave plan with go/no-go per wave; Should stories can be dropped; contingency trigger at 10 working days late','2','4','ST-02 Daniel Nguyen','CR-07'),
('RSK-26','Product Owner (40% available) cannot refine and accept 46 stories on time','Resource',4,3,'Two refinement sessions a week for 2 sprints ahead; BA acts as proxy for acceptance below 5 points; deputy PO named','3','3','ST-05 Aisha Karim','D07.15'),
('RSK-27','UAT users are not available in March (post-peak returns, stocktakes)','People',3,4,'UAT slots booked in October; relief cover (TR-05); head office users first','2','4','ST-07 store managers','D07.10'),
('RSK-28','Non-production environments, licences or POS export access not ready at sprint 1','Technology',3,4,'Environment checklist closed in the week 9 to 13 Nov; IT spike (T07) before the gate','2','4','ST-12 Vikram Desai','ASM-03, RSK-06'),
('RSK-29','Unconfirmed rule values (ISS-03 to ISS-10) change after build starts and cause rework','Requirements',4,3,'Close issues before the story enters a sprint (Definition of Ready); settings, not code (NFR-13)','2','3','Lead BA','D06.17'),
('RSK-30','Easter trading (26 to 29 Mar) and school holidays distort the pilot data and staff cover','Schedule',4,3,'Pilot measured with and without the Easter week; extra cover at pilot sites; no wave start in Easter week','3','2','ST-07 store managers','D07.04'),
('RSK-31','Pilot sites are not representative: WH-01 supplies both pilot stores and WH-02 performs worse (FND-04)','Benefits',3,3,'Wave 2 includes WH-02 as the second test; benefits claimed only from measured sites','2','3','Lead BA','FND-04, DEC-04'),
]
