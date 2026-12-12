import json, openpyxl
from openpyxl.styles import Font, PatternFill, Alignment
from p12data import *
Q=json.load(open(M12+'/qms_out.json'))
# ---------------- CI backlog data ----------------
# id, title, description, source, type, theme, link, value, effort, risk, window, owner, status
B=[
('DEF-06 No approver role for the COO tier (AUD 8,000 to 25,000)','Add a role and route for the COO tier or change the tier rule (ISS-23)','DEF-06, ISS-23','Corrective','Security and control','BR-04, RULE-05',5,2,5,'Before pilot','ST-02 / ST-05','Decision needed'),
('DEF-12 Table-level write on orders lets pickers and stores change order status','Column-level or action-level security on order status; verify in ENV-02','DEF-12, NCR-20, RSK-43','Corrective','Security and control','BR-08, NFR-05',4,3,5,'Before pilot','ST-12','Open'),
('DEF-13 Pickers, supervisors and agents can create purchase requests','Limit create on purchase requests to Procurement and store managers','DEF-13','Corrective','Security and control','NFR-05',3,1,4,'Before pilot','ST-12','Open'),
('DEF-09 Approval clock exactly at the limit: criterion and rule differ','Product Owner decides 24 hours inclusive or not; align AC-25.2 and RULE-06','DEF-09, NCR-31, ISS-24','Corrective','Process rules','BR-04, KPI-06',2,1,3,'Before pilot','ST-05','Decision needed'),
('NCR-30 Resolution list in AC-18.1 differs from the design','Decide the four resolutions; align criterion, screen and flow','NCR-30, DEF-04','Corrective','Process rules','BR-03',3,1,3,'Before pilot','ST-05 / ST-10','Decision needed'),
('DEF-10 546 FY2026 orders have category Unknown (RULE-16)','Decide legacy treatment (DEC-15 proposed: history not loaded) and fix the 4 open orders','DEF-10, ISS-25','Corrective','Data quality','BR-09, KPI-01',3,2,4,'Before pilot','ST-12','Decision needed'),
('DEF-11 1,141 FY2026 orders have no delivery time','Same decision as DEF-10; carrier data request for on-time delivery baseline','DEF-11, ISS-25','Corrective','Data quality','KPI-04',3,2,3,'Before pilot','ST-12','Decision needed'),
('ISS-26 Six required Dataverse columns have no source','Get a POS and web feed sample with order lines and product names; rehearsal 2','ISS-26, RSK-48, NCR-33','Corrective','Data quality','FR-42, BR-09',5,3,5,'Before pilot','ST-12','Open'),
('DEF-14 Three screens overflow a 375 px phone','Re-test the built app on phones; fix layout','DEF-14','Corrective','Usability','NFR-09',3,2,3,'Before pilot','ST-13','Open'),
('DEF-16 Settings screen omits the clock limits','Add clock limits to the settings screen (NFR-13)','DEF-16','Corrective','Process rules','NFR-13, RULE-06',2,1,2,'Wave 1','ST-13','Open'),
('DEF-17 Connector IDs in flow specifications are wrong','Correct the 17 flow specifications against the connector inventory','DEF-17, NCR-29','Corrective','Documentation','NFR-15',2,1,3,'Before pilot','Lead BA','Open'),
('NCR-19 Phase 08 to 12 documents quote old gate dates','Update gate dates after CR-06 and CR-07 are final','NCR-19, ISS-14','Corrective','Documentation','D07.04',1,1,2,'Before pilot','Lead BA','Open'),
('Approval clock limits not agreed: 89% of FY2026 requests exceed them','Steering decides limits; re-test with FY2026 data','ISS-20, ISS-08','Perfective','Process rules','BR-04, KPI-06',4,2,4,'Before pilot','ST-02 / ST-09','Decision needed'),
('Purchase request records a unit, not a person, as requester','Add a requester person field so that routing and the audit trail work','D11.04, ISS-26','Corrective','Data quality','BR-08',3,2,3,'Before pilot','ST-12','Open'),
('Opening count covers about 8% of site and SKU combinations','Plan cycle counts by ABC class from the first week; first full count at pilot sites','D11.03, RSK-47','Preventive','Data quality','KPI-01',4,3,4,'Pilot','ST-08','Open'),
('Cycle-count programme by ABC class','Weekly count plan per site (FR-08, Could) and a standing cycle-count rota','FR-08, KPI-01','Perfective','Data quality','KPI-01',4,3,3,'Wave 2','ST-08','Open'),
('Return standard check compliance report each week','Weekly share of returns with the check done, by store (RULE-10 and US-31)','KPI-11, D09.10','Preventive','Process rules','KPI-11, BR-05',4,2,3,'Wave 1','ST-10','Open'),
('Link service contacts to orders and sites (31% have no order)','Capture order number at first contact so contacts can be tied to a site','ISS-22','Perfective','Customer service','KPI-07, KPI-08',4,3,3,'Wave 3','ST-10','Open'),
('Weekly where-is-my-order contact count needs an export','Confirm the export from the service tool','ISS-18','Perfective','Customer service','KPI-08',2,1,2,'Wave 1','ST-10','Open'),
('Define the store process checklist (KPI-13)','Write and agree the checklist; first measurement','TR-03, US-38, KPI-13','Perfective','Process rules','BO-06, KPI-13',4,2,3,'Pilot','ST-07','Open'),
('First measurement of reporting time (KPI-09)','Log period close to published pack time for three closes','KPI-09','Perfective','Reporting','BO-05, KPI-09',3,1,2,'Wave 2','ST-03','Open'),
('Audit-trail coverage report (KPI-12)','Report the share of stock, price and refund changes with a user ID','KPI-12, NFR-07','Perfective','Reporting','BO-05, KPI-12',3,2,4,'Wave 1','ST-12','Open'),
('Show process owner and benefit owner beside each indicator','FR-38 (Could): add owners to the report pages','FR-38, DEC-09','Perfective','Reporting','BR-07',2,2,2,'Post-closure','ST-05','Open'),
('Accessibility to WCAG 2.1 AA','Fix contrast and unlabelled controls; user test with staff','DEF-15, NFR-10','Perfective','Usability','NFR-10',2,3,2,'Post-closure','ST-13','Open'),
('Single customer record matched across channels','FR-43 (Won\'t): re-assess after benefits review','FR-43, BR-12, US-41','Perfective','Scope deferred','BR-12',3,5,2,'Post-closure','ST-05','Deferred'),
('Order-status chatbot','FR-44 (Won\'t): needs verification, order lookup and a decision on ISS-19','FR-44, ISS-19','Perfective','Scope deferred','BR-12, KPI-08',3,4,2,'Post-closure','ST-10','Deferred'),
('Carrier tracking events in real time','FR-45 (Won\'t, INT-10): re-assess after on-time baseline','FR-45, INT-10','Perfective','Scope deferred','KPI-04',3,5,2,'Post-closure','ST-12','Deferred'),
('Forecasts and advanced analytics','FR-46 (Won\'t, M-06): needs 12 months of clean data first','FR-46, M-06','Perfective','Scope deferred','BO-01',3,5,1,'Post-closure','ST-05','Deferred'),
('Review Microsoft release plan twice a year','Check each release wave for changes to features used; test in Test before Production','D12.04','Adaptive','Platform','NFR-14',3,2,4,'Post-closure','ST-12','Open'),
('Licence, capacity and Power BI viewer licences decided and priced','Confirm Dataverse capacity, API and flow runs, viewer licences','ISS-17, ISS-21','Adaptive','Platform','BR-11',4,2,5,'Before pilot','ST-12 / ST-03','Open'),
('Watch the POS export interface for change','Hourly export (ASM-03) breaks if the POS changes; monitor and keep the twice-daily fallback','ASM-03, ISS-10, RSK-06','Adaptive','Platform','NFR-03',4,2,4,'Pilot','ST-12','Open'),
('Make the change freeze a yearly rule','NFR-14 names one freeze (17 Nov 2026 to 31 Jan 2027): decide a recurring freeze and emergency route (DEC-16 proposed)','NFR-14, RULE-19','Adaptive','Platform','NFR-14',3,1,4,'Post-closure','ST-02','Decision needed'),
('Re-run the regression suite in the tenant before every release','Port the 80 checks of D10.07 to the built system; run before each release','D10.07, TC-27','Preventive','Quality','NFR-13',4,3,4,'Pilot','Lead BA','Open'),
('Quarterly access review and monthly leaver check','Run the role review against the role matrix; remove leavers (ISS-16)','NFR-05, ISS-16','Preventive','Security and control','NFR-05',4,1,4,'Pilot','ST-12 / ST-16','Open'),
('Yearly restore test','Restore from backup to a test copy; confirm the 24 hour and 4 hour limits (NFR-04)','NFR-04, ISS-17','Preventive','Platform','NFR-04',3,2,4,'Post-closure','ST-12','Open'),
('Refresher training for new starters and casual staff','Keep the paid-hours routine for each new starter and champion; check adoption monthly','US-40, US-43, RSK-01','Preventive','Adoption','KPI-10',5,2,4,'Wave 1','ST-07','Open'),
('Switch off manual fallback routines after the rollback window','Confirm per site that OPT-01 manual routines end after 5 working days (D11.06)','D11.06','Perfective','Process rules','BO-06',3,1,3,'Wave 1','ST-07','Open'),
('Name the maintenance analyst after the project closes','The Lead BA role ends at closure; name who triages change requests and keeps the traceability matrix','D12.04, D12.09','Preventive','Governance','BR-06',4,1,5,'Post-closure','ST-02','Decision needed'),
('Measure maintenance effort and set a maintenance budget line','The AUD 15,000 a year in D05.07 has no split; licences unpriced','D05.07, ISS-17, RSK-50','Preventive','Governance','BR-11',4,1,5,'Before pilot','ST-03','Decision needed'),
]
wb=openpyxl.Workbook()
ws=wb.active; ws.title='About'
for t in ['D12.06 Continuous Improvement Backlog (R360_P12_ContinuousImprovementBacklog_v1.0)','Evidence type: Actual (items come from the project registers; scores are the author\'s judgement).','Date: 11 December 2026. Owner: Lead BA. Status: first version; to be owned by the maintenance analyst after closure (CI-038).','Every item has a source in the registers. Type follows ISO/IEC 14764 (D12.04): Corrective, Preventive, Adaptive, Perfective. Score = (Value + Risk reduction) / Effort, each 1 to 5 (live formula). Rank is by score, ties by Value, then by order in the list. Rank ignores timing: items marked Before pilot are settled first whatever their rank.','Value, effort and risk reduction are judgement, not measurement. The Product Owner re-scores in the first backlog refinement after go-live.','Fictional case study. Retail360 is an invented retailer. Nothing is built: "Before pilot" items must be settled before 15 March 2027 for the pilot date to hold.']:
    ws.append([t])
ws.column_dimensions['A'].width=140
bl=wb.create_sheet('Backlog')
H=['ID','Title','What to do','Source','ISO 14764 type','Theme','Linked requirement or KPI','Value (1-5)','Effort (1-5)','Risk reduction (1-5)','Score','Rank','When','Owner','Status']
bl.append(H)
for i,x in enumerate(B,1):
    r=i+1
    bl.append([f'CI-{i:03d}',x[0],x[1],x[2],x[3],x[4],x[5],x[6],x[7],x[8],f'=ROUND((H{r}+J{r})/I{r},2)',f'=RANK(K{r},$K$2:$K${len(B)+1})+COUNTIFS($K$2:$K${len(B)+1},K{r},$H$2:$H${len(B)+1},">"&H{r})+COUNTIFS($K$1:K{r-1},K{r},$H$1:H{r-1},H{r})',x[9],x[10],x[11]])
hf=PatternFill('solid',fgColor='1F4E79')
for c in bl[1]: c.font=Font(bold=True,color='FFFFFF'); c.fill=hf; c.alignment=Alignment(wrap_text=True,vertical='top')
for col,wd in zip('ABCDEFGHIJKLMNO',[8,52,60,24,13,20,22,8,8,9,8,7,13,16,15]): bl.column_dimensions[col].width=wd
for row in bl.iter_rows(min_row=2):
    for c in row: c.alignment=Alignment(wrap_text=True,vertical='top')
bl.freeze_panes='C2'; bl.auto_filter.ref=f'A1:O{len(B)+1}'
n=len(B)+1
sm=wb.create_sheet('Summary')
sm.append(['Measure','Value']); 
sm.append(['Items',f"=COUNTA(Backlog!A2:A{n})"])
for t in ['Corrective','Preventive','Adaptive','Perfective']: sm.append([f'ISO 14764 type: {t}',f'=COUNTIF(Backlog!E2:E{n},"{t}")'])
sm.append(['Check: types add up to items','=IF(SUM(B3:B6)=B2,"check OK","MISMATCH")'])
sm.append([])
sm.append(['When','Items'])
for wn in ['Before pilot','Pilot','Wave 1','Wave 2','Wave 3','Post-closure']: sm.append([wn,f'=COUNTIF(Backlog!M2:M{n},"{wn}")'])
sm.append(['Check: windows add up to items','=IF(SUM(B10:B15)=B2,"check OK","MISMATCH")'])
sm.append([])
sm.append(['Status','Items'])
for s_ in ['Open','Decision needed','Deferred']: sm.append([s_,f'=COUNTIF(Backlog!O2:O{n},"{s_}")'])
sm.append(['Check: status adds up to items','=IF(SUM(B19:B21)=B2,"check OK","MISMATCH")'])
sm.append([])
sm.append(['Top 10 by rank','Title'])
for k in range(1,11): sm.append([k,f'=INDEX(Backlog!B2:B{n},MATCH({k},Backlog!L2:L{n},0))'])
sm.column_dimensions['A'].width=40; sm.column_dimensions['B'].width=95
for c in sm[1]: c.font=Font(bold=True)
wb.save(ROOT12+'/R360_P12_ContinuousImprovementBacklog_v1.0.xlsx')
json.dump(dict(n=len(B),types={t:sum(1 for x in B if x[3]==t) for t in ['Corrective','Preventive','Adaptive','Perfective']},before=sum(1 for x in B if x[9]=='Before pilot'),dec=sum(1 for x in B if x[11]=='Decision needed')),open(M12+'/ci_out.json','w'))
print(len(B),json.load(open(M12+'/ci_out.json')))
