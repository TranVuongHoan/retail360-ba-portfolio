import openpyxl, collections
from p12data import *
wb=openpyxl.load_workbook(R+'/00_Project_Overview/Deliverable_Register.xlsx',data_only=True)
rows=[r for r in wb['Register'].iter_rows(min_row=2,values_only=True) if r[0]]
norm=lambda e:'Actual' if str(e).startswith('Actual') else e
ev=collections.Counter(norm(r[12]) for r in rows); ph=collections.defaultdict(collections.Counter)
for r in rows: ph[r[3]][norm(r[12])]+=1
q=openpyxl.load_workbook(R+'/07_Planning/R360_P07_QualityRegisters_v1.0.xlsx',data_only=True)['Summary']
qv={r[0]:r[1] for r in q.iter_rows(min_row=2,values_only=True) if r[0]}
g=lambda k:[v for kk,v in qv.items() if kk.startswith(k)][0]
rd=openpyxl.load_workbook(R+'/07_Planning/R360_P07_RAIDLog_v1.0.xlsx',data_only=True)['Summary']
rv={r[0][:5]:(r[1],r[2]) for r in rd.iter_rows(min_row=3,values_only=True) if r[0]}
print(ev,rv)
evs=sorted(ev); 
t=head('ProjectClosureReport','Project Closure Report','D12.09','Ch 20 Closure · Handover · Benefits evaluation · Lessons learned · Honest status reporting','Simulated')
t+=f"""> **Verdict.** The documentation baseline for Retail360 is complete: {len(rows)} of 174 deliverables exist. **The solution has not been built, tested with users, approved or deployed.** There is no tenant, no go/no-go record and no sign-off. Closure is therefore **conditional and not signed**: this report states what is finished, what is only designed, what a real closure would still need, and who would have to accept each handover. Gate G7 (4 June 2027) has not been held.

## 1. What the project was

Retail360 is an invented Australian omnichannel retailer. The project set out to replace spreadsheet and email handling of stock, fulfilment, returns and service requests with a Power Platform solution (Dataverse, model-driven and canvas apps, Power Automate, Power BI, a chatbot), reached through a staged route: OPT-01 (AUD 20,000), then OPT-02 (AUD 120,000) if the evidence supports it (D05.13). The work done here is the business analysis, design and planning for that solution, plus mock-ups, rule functions and rehearsals that run on synthetic files.

## 2. Deliverables by phase and evidence type

"""
hdr=['Phase','Deliverables']+evs
t+=tbl(hdr,[[p,sum(ph[p].values())]+[ph[p][e] for e in evs] for p in sorted(ph)]+[['Total',len(rows)]+[ev[e] for e in evs]])
t+="""
Four documents mix real calculation and assumptions (Phase 02) and are counted as Actual. Evidence types: **Actual** = built from project records or real calculations on the synthetic data; **Simulated** = depends on stated assumptions or on events that have not happened; **Design-only** = a design or plan for something that does not exist yet. A design is not a result. Phase 12 itself adds 6 Simulated and 6 Actual documents.

## 3. Gate status

"""
t+=tbl(['Gate','Planned','Status in the record','What the record contains'],[
['G0','17 Jul 2026','Passed (recorded at the Phase 01 completion check)','Charter and initial scope'],
['G1','14 Aug 2026','Passed (recorded at the Phase 02 completion check)','Investigation findings and baselines'],
['G2','11 Sep 2026 (moved from 28 Aug)','Passed, role-played','Business case and requirements baseline; the vote was simulated'],
['G3','2 Oct 2026 (moved from 18 Sep)','Role-played approval','Design approach; no real approver'],
['G4','9 Nov 2026','Not recorded as held','ISS-15 to ISS-18 still to be reviewed'],
['G5','Not held','Not held','Test exit and UAT; UAT was never run'],
['G6','12 Mar 2027','Not held','Readiness: 2 of 38 items met, 0 of 5 conditions met (D11.10)'],
['G7','4 Jun 2027','Not held','This report would be its evidence; it is a draft']])
t+=f"""
Gates marked "role-played" were written as if held so the later work had a baseline; they are not real approvals and nobody signed them.

## 4. Budget

DEC-08 commits AUD 200,000 of the AUD 450,000 envelope. **No actual spend is claimed**: no invoices, timesheets or licences exist. The business case (D05.13) gives a base-case 3-year NPV of AUD 54,467 at 10%. The Phase 12 simulation (D12.01) gives a mean NPV of AUD 35,732, a 64.4% chance that NPV is above zero, and a break-even recovery share of 19.1% of the cashable leakage pool. The maintenance and run budget is not set (ISS-28, RSK-50).

## 5. Objectives against simulated outcomes

None of the following is a measured outcome. They are the simulated first-year results from D12.01 and D12.02, set against the baselines measured on the synthetic data in Phase 02.

"""
t+=tbl(['Objective area','Measured baseline (Phase 02)','Target','Simulated first-year reading','Reading'],[
['KPI-01 inventory accuracy','80.3%','See D01.07','About a quarter of the gap closes, scaled by ASM-03','Does not reach target in any simulated draw'],
['KPI-02 stock-out rate','14.4%','See D01.07','About a quarter of the gap closes','Does not reach target'],
['KPI-03 order processing time','29.6 h','See D01.07','About a quarter of the gap closes','Does not reach target'],
['KPI-04 on-time delivery','75.2%','85% (DEC-06)','About a quarter of the gap closes','Does not reach target'],
['KPI-07 satisfaction','56.3% (response rate 44.7%)','See D01.07','Pilot gives about 280 replies; about 1,520 per group are needed to see +5 points','Cannot be judged at the pilot'],
['KPI-09, 10, 12, 13','No baseline','See D01.07','Not simulated','Baseline must be set first']])
t+=f"""
Reading: no KPI reaches its target in the simulated first year. That is a plain result of the model (about a quarter of each gap closes), not a failure to be explained away; D12.02 therefore judges KPIs by evaluation bands (ahead of, on, behind plan) rather than by target alone.

## 6. Quality management summary

- Documents in the register: {g('Deliverables in register')}, all complete; every document carries a header and the fictional-case footer.
- Non-conformances logged: {g('Non-conformances')}; open: {g('Open non')}; Critical or High found: {g('Critical')}. Phase 12 found 4 (NCR-35 to NCR-38), all closed.
- Tests recorded: {g('Tests recorded')}; passed or done: {g('Tests passed')}. These are checks on documents, workbooks, rules and the mock-up. They are **not** user acceptance tests.
- Phase 10 test results: 146 cases designed, 81 run (63 pass, 18 fail), 5 blocked, 60 not run; 17 defects (2 High, 9 Medium, 6 Low), 10 open.
- Cause analysis (D12.03, D12.07): the 34 earlier NCRs fall into five groups: typed or recalled instead of linked (10), text, criteria or design written at different times (6), plan or date logic (4), built from a list or template (8), calculation or check too narrow (6).

## 7. Open items at closure

"""
t+=tbl(['Item','Count or reference','Where it is tracked'],[
['Risks open (score 12 or more)',f"{rv['Risks'][1]} of {rv['Risks'][0]}",'D07.08 RAID log; full list in D07.07 (53 risks)'],
['Issues open',f"{rv['Issue'][1]} of {rv['Issue'][0]}",'D07.08 RAID log; new in Phase 12: ISS-28 to ISS-30'],
['Dependencies open',f"{rv['Depen'][1]} of {rv['Depen'][0]}",'D07.08; new: DEP-18'],
['Defects open','10 (DEF-06, 09 to 17)','D10.08; classified by maintenance type in D12.04'],
['Non-conformances open','6 (NCR-19, 29 to 33)','D07 quality registers'],
['Improvement backlog','39 items; 15 before the pilot; 9 need a decision','D12.06'],
['Decisions proposed, not agreed','DEC-15 (Phase 11), DEC-16 (yearly peak-trading freeze)','D12.04, D11.12'],
['Readiness for G6','2 of 38 met; 0 of 5 conditions','D11.10'],
['Requirements without a business problem','FR-45, FR-46, TR-05 (62 of 68 trace to one)','D12.08']])
t+="""
## 8. Handover (task 12.9)

Each group of deliverables would pass to a named receiver, who must accept it in writing. **Nothing has been handed over; every acceptance cell is blank.** Receivers are the roles named in the stakeholder register (D01.05), proposed here and not confirmed with anyone.

"""
t+=tbl(['Deliverable group','Proposed receiver','What they must accept','Accepted'],[
['Requirements, RTM, backlog (D06, D12.06, D12.08)','Product Owner (ST-05)','Baseline, change control, ranked backlog','Blank — not accepted'],
['Solution design, mock-ups, data model (D04, D08)','IT Manager (ST-02)','Design as the build specification; open defects','Blank — not accepted'],
['Workflows, reports, chatbot design (D09)','IT Manager (ST-02)','Designs; no flows or reports exist','Blank — not accepted'],
['Test cases, results, defect log (D10)','Test lead (to be named)','146 cases, 60 not run, 10 open defects','Blank — not accepted'],
['Deployment, cutover, support, training plans (D11)','Operations lead (ST-08)','Plans only; nothing rehearsed on a tenant','Blank — not accepted'],
['Maintenance plan, SLA draft, improvement backlog (D12.04 to D12.06)','Named maintenance analyst (not named, RSK-51)','Service levels, routines, cost gap','Blank — not accepted'],
['Benefits measures and evaluation (D12.01 to D12.03)','CFO delegate (ST-03) and benefit owners (ISS-30)','Owners, measures and dates','Blank — not accepted'],
['Business case and budget (D05)','CFO delegate (ST-03)','Staged route; AUD 200k committed','Blank — not accepted']])
t+="""
## 9. Role-played decisions

DEC-01 to DEC-14 were written as decisions so that later phases had a baseline. They were not taken by real people. DEC-15 and DEC-16 are proposals. Anyone using this project as evidence of governance should read them as the author's reasoning on the record, not as stakeholder agreement.

## 10. Closure criteria

"""
t+=tbl(['Criterion','Status','Evidence'],[
['All planned deliverables exist','✅ Met','174 of 174 in the deliverable register'],
['Deliverables self-checked (header, links, formulas, IDs)','✅ Met','Scripted checks; 0 formula errors; Phase 12 completion check'],
['Registers current (RAID, risk, quality, deliverables)','✅ Met','Updated 11 Dec 2026'],
['Lessons recorded','✅ Met (draft)','D12.07: 22 lessons; the retrospective was not held'],
['Solution built and tested with users','❌ Not met','No tenant; UAT not run'],
['Go/no-go held and go-live signed','❌ Not met','Records blank'],
['Benefits measured on live data','❌ Not met','Only simulated results exist'],
['Maintenance owner named and budget set','❌ Not met','ISS-28, RSK-51'],
['Handover accepted by receivers','❌ Not met','Section 8 blank'],
['Sponsor accepts closure','❌ Not met','Sign-off below blank']])
t+="""
Closure would be recommended only when the five unmet technical and governance criteria are met on real evidence. Until then the project is **documented and designed, not delivered**.

## 11. Sign-off

"""
t+=tbl(['Role','Name','Decision','Signature','Date'],[['Project Sponsor','','','NOT SIGNED',''],['Product Owner','','','NOT SIGNED',''],['IT Manager','','','NOT SIGNED',''],['CFO delegate','','','NOT SIGNED','']])
w('R360_P12_ProjectClosureReport_v1.0.md',t)
