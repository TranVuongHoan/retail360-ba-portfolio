import openpyxl, re, copy
from openpyxl.styles import Alignment
R='/home/claude/retail360/'
# ---------- Deliverable register
F={'D10.01':('MasterTestPlan_v1.0.md','Design-only','D07.16, D07.14, D06.09'),'D10.02':('TestDataWorkbook_v1.0.xlsx','Simulated','D10.04, D08.09, D02 data'),'D10.03':('TestScenarioCatalog_v1.0.xlsx','Design-only','D06.09, D06.07'),'D10.04':('FunctionalTestCases_v1.0.xlsx','Actual','D06.09, D10.03'),'D10.05':('NonFunctionalTestCases_v1.0.xlsx','Actual','D06.12, D08.07'),'D10.06':('IntegrationTestCases_v1.0.xlsx','Actual','D08.01, D09.02, D08.12'),'D10.07':('RegressionTestSuite_v1.0.xlsx (+ R360_P10_RegressionTestSuite_v1.0.md; automation/)','Actual','D10.04 to D10.06'),'D10.08':('DefectRegister_v1.0.xlsx','Actual','D10.04 to D10.07'),'D10.09':('TestEvidence_v1.0.md (+ evidence/)','Actual','D10.07'),'D10.10':('DailyTestReport_v1.0.md','Actual','D10.07, D10.08'),'D10.11':('DefectDensityReport_v1.0.md (+ R360_P10_DefectDensity_v1.0.svg)','Actual','D10.08'),'D10.12':('TestSummaryReport_v1.0.md','Actual','D10.04 to D10.08'),'D10.13':('TraceabilityMatrix_Updated_v1.0.xlsx','Actual','D06.16, D10.04'),'D10.14':('UATPlan_v1.0.md','Design-only','D10.01, D07.14'),'D10.15':('UATTestCases_v1.0.xlsx','Simulated','D10.14, D06.09'),'D10.16':('UATExecutionReport_v1.0.md','Simulated','D10.15'),'D10.17':('UATSignOffRecord_v1.0.md','Design-only','D10.16')}
REV={'Actual':'Self-reviewed; scripted checks and test runs on the mock-up (11 Dec 2026); not a build; G6 pending (12 Mar 2027)','Simulated':'Self-reviewed; synthetic data or proxy dry run; no user took part; G6 pending (12 Mar 2027)','Design-only':'Self-reviewed; plan or form only, nothing carried out; G6 pending (12 Mar 2027)'}
RP=R+'00_Project_Overview/Deliverable_Register.xlsx'
wb=openpyxl.load_workbook(RP);ws=wb['Register'];n=0
for r in ws.iter_rows(min_row=2):
    k=r[0].value
    if k in F:
        fl,ev,dep=F[k]; r[7].value=dep; r[9].value='Complete'; r[10].value='v1.0'; r[11].value=REV[ev]; r[12].value=ev
        r[13].value='10_Testing_UAT/R360_P10_'+fl.replace(' (+ ',' (+ R360_P10_') if not fl.startswith('MasterT') or True else fl; n+=1
        fv=r[13].value; r[13].value=fv.replace('(+ R360_P10_TestEvidence','(+ ')
wb.save(RP); print('register',n)
# ---------- RAID
RAIDP=R+'07_Planning/R360_P07_RAIDLog_v1.0.xlsx'
wb=openpyxl.load_workbook(RAIDP)
wb['Risks'].append(['RSK-42','Flow F-05 sends the customer more than one notice for one exception when the flow is retried or a button is pressed twice (DEF-05)',6,'Lead BA','Open'])
wb['Risks'].append(['RSK-43','Order status can be set outside the Release action because pickers and stores have table-level write on orders (DEF-12); only the real tenant can show it',12,'ST-12 IT Manager','Open'])
wb['Risks'].append(['RSK-44','Screens do not fit a 375 px phone: canvas 411, model-driven 493, dashboard 513 px (DEF-14)',6,'Lead BA','Open'])
wb['Risks'].append(['RSK-45','Real test execution has not started, no tester is named and UAT (1 to 12 Mar 2027) has no spare day; defects found late move G6',16,'ST-04 Tom Whitfield','Open'])
wb['Issues'].append(['ISS-23','No role exists to approve requests of AUD 8,000 to 25,000 (COO tier); 414 of 1,250 FY2026 requests fall there (DEF-06)','Sponsor and Product Owner name the approver before flow F-07 is built; add the role to D08.07','ST-02','Open'])
wb['Issues'].append(['ISS-24','Approval-clock boundary: the criterion says escalate at 24 hours, the rule function escalates above 24; US-16 "RELEASED to PAID" step is also open (DEF-09)','Product Owner decides the boundary and the US-16 question; update AC-25.2 or RULE-05','ST-05','Open'])
wb['Issues'].append(['ISS-25','Legacy orders fail the new rules: 546 have category Unknown (RULE-16) and 1,141 have no delivery time (DEF-10, DEF-11)','Decide in the data load plan: back-fill, flag or exclude before the import step','ST-12','Open'])
wb['Dependencies'].append(['DEP-15','Test environment ENV-02 with one test user per role and data set DS-06 loaded (D10.01, D10.02)','Sprint 3 reviews; SIT; UAT','ST-12','2027-01-18','Open'])
s=wb['Summary']
for row in s.iter_rows():
    for c in row:
        if isinstance(c.value,str) and c.value.startswith('='):
            c.value=c.value.replace('A2:A31','A2:A35').replace('E2:E31','E2:E35').replace('A2:A23','A2:A26').replace('F2:F23','F2:F26').replace('E2:E23','E2:E26').replace('A2:A15','A2:A16').replace('F2:F15','F2:F16')
# assumption sheet ranges: Assumptions untouched (A2:A23 range is for Assumptions and Issues alike)
wb.save(RAIDP)
# ---------- Risk register
RRP=R+'07_Planning/R360_P07_RiskRegister_v1.0.xlsx'
wb=openpyxl.load_workbook(RRP);ws=wb['Register']
new=[('RSK-42','Customer receives more than one notice for one exception (retry or double click in flow F-05)','Technical',3,2,'Guard in the app and a check for an existing notification row in F-05 (DEF-05)',2,2,'Lead BA','Open','Added in Phase 10 (v1.3)','D10.08'),
('RSK-43','Order status set outside the Release action because roles have table-level write on orders','Technical',3,4,'Column-level security on order status; test in ENV-02 with each role (DEF-12)',2,4,'ST-12 IT Manager','Open','Added in Phase 10 (v1.3); only verifiable in the tenant','D10.05'),
('RSK-44','Screens do not fit a 375 px phone (store associates use handheld devices)','Technical',3,2,'Fix layout rules; re-run the phone-width check (DEF-14)',2,2,'Lead BA','Open','Added in Phase 10 (v1.3)','D10.05'),
('RSK-45','Real test execution has not started, no tester is named, UAT has no spare day','Schedule',4,4,'Name the tester now; ENV-02 by sprint 3; SIT in February; do not start UAT with a Severity 1 or 2 open',3,4,'ST-04 Tom Whitfield','Open','Added in Phase 10 (v1.3)','D10.01')]
last=ws.max_row
for i,x in enumerate(new):
    r=last+1+i
    ws.append([x[0],x[1],x[2],x[3],x[4],f'=D{r}*E{r}',f'=IF(F{r}>=15,"High",IF(F{r}>=9,"Medium","Low"))',x[5],x[6],x[7],f'=I{r}*J{r}',f'=IF(K{r}>=15,"High",IF(K{r}>=9,"Medium","Low"))',x[8],x[9],x[10],x[11]])
    for c in ws[r]: c.alignment=copy.copy(ws[last][0].alignment)
end=ws.max_row
for sh in wb:
    for row in sh.iter_rows():
        for c in row:
            if isinstance(c.value,str) and c.value.startswith('=') and sh.title!='Register':
                c.value=re.sub(r'(Register!\$?[A-Z]+\$?2:\$?[A-Z]+\$?)42',lambda m:m.group(1)+str(end),c.value)
wb.save(RRP)
# ---------- Quality registers
QP=R+'07_Planning/R360_P07_QualityRegisters_v1.0.xlsx'
wb=openpyxl.load_workbook(QP)
dr=wb['Document Register']
for k,(fl,ev,dep) in F.items():
    nm=[r[1].value for r in openpyxl.load_workbook(RP)['Register'].iter_rows(min_row=2) if r[0].value==k][0]
    dr.append([k,nm,None,'P10','Complete','v1.0',ev,'10_Testing_UAT/R360_P10_'+fl.replace(' (+ ',' (+ R360_P10_').replace('(+ R360_P10_TestEvidence','(+ '),'Yes'])
nd=dr.max_row
nc=wb['Non-Conformance']
N=[('Flow specifications and connector inventory (D08.04, D09.02)','Flow specifications cite connector IDs that belong to other connectors (F-01, F-03, F-05, F-15) (DEF-17)','Consistency check of 17 flows against the inventory','3 Medium','IDs typed from memory when the flows were written','To correct in the flow specifications','Look connector IDs up from the inventory by script','Open'),
('Acceptance criteria D06.09 and design (D08.09)','AC-18.1 lists four resolutions and the mock-up offers a different four (DEF-04)','Browser case for AC-18.1','3 Medium','Criterion and design written at different times','Product Owner decides the list; patched copy shows six','Check each criterion against the design when the design changes','Open'),
('Acceptance criteria D06.09 and rule RULE-05','AC-25.2 says escalate at 24 hours; the rule function escalates above 24 (DEF-09)','Boundary test of the clock rule','4 Low','Boundary written two ways','Decision with ISS-24','Write every limit as "at or above" or "above" in one place','Open'),
('Security role matrix (D08.07) and mock-up','No COO approver role; wide write on orders for pickers and stores; stores can create purchase requests (DEF-06, DEF-12, DEF-13)','Role consistency checks in the test run','2 High','Matrix built from the role list, not from the approval tiers and table privileges','Raised as ISS-23 and RSK-43; matrix to be corrected','Test every role against every tier and every sensitive column','Open (ISS-23)')]
nn0=nc.max_row
for i,x in enumerate(N):
    nc.append([f'NCR-{29+i}','P10']+list(x))
    for c in nc[nc.max_row]: c.alignment=Alignment(wrap_text=True,vertical='top')
nn=nc.max_row
qe=wb['Quality Events']
qe.append(['QE-10','Phase 10 test runs (11 Dec 2026)','Browser, rule, data and consistency tests','146 cases designed; 81 run on the mock-up and files in two runs; earlier suites re-run','Found 17 defects (2 High); 7 verified fixed in a patched copy','NCR-29 to NCR-32','No build exists; results are for the mock-up'])
tr=wb['Test Register']
note=None
rows=list(tr.iter_rows(min_row=2))
for r in rows:
    if r[0].value and str(r[0].value).startswith('Product test cases'): note=r[0].row
if note: tr.delete_rows(note,1)
while tr.max_row>1 and tr.cell(tr.max_row,1).value is None: tr.delete_rows(tr.max_row,1)
T=[('TC-27','Functional (D10.04)','104 cases from the acceptance criteria, boundaries and negatives; 55 run on the mock-up and rule functions','Playwright, Python','Phase 10','Done','44 pass, 11 fail, 5 blocked, 44 not run (run 1); evidence/runs/run01.json'),
('TC-28','Non-functional (D10.05)','21 checks: roles, privacy, capacity, phone width, accessibility, settings','Playwright, axe-core, Python','Phase 10','Done','8 pass, 6 fail, 7 not run'),
('TC-29','Integration (D10.06)','21 checks: flows, connectors, rules, POS, finance, chain','Python','Phase 10','Done','11 pass, 1 fail, 9 not run'),
('TC-30','Regression (D10.07)','80 automated checks run on the original mock-up and a patched copy','Playwright','Phase 10','Done','Run 1: 58 pass, 18 fail, 5 blocked. Run 2: 65 / 11 / 5. No regressions'),
('TC-31','Earlier browser suites','Phase 08 canvas checks, Phase 09 report and chatbot suites re-run in scratch copies','Playwright','Phase 10','Pass','evidence/runs/prior_suites.json'),
('TC-32','Phase 10 workbooks','9 workbooks recalculated, 0 formula errors','LibreOffice recalc','Phase 10','Pass','All D10 xlsx files')]
for t in T: tr.append(list(t))
tr.append([]);tr.append(['The Power Platform solution does not exist yet. Phase 10 results are for the mock-ups, rule functions and files; UAT has not been held.'])
nt=len([1 for r in tr.iter_rows(min_row=2) if r[0].value and str(r[0].value).startswith('TC-')])+1
s=wb['Summary']
for row in s.iter_rows():
    for c in row:
        if isinstance(c.value,str) and c.value.startswith('='):
            v=c.value.replace('A2:A133',f'A2:A{nd}').replace('E2:E133',f'E2:E{nd}').replace('A2:A29',f'A2:A{nn}').replace('J2:J29',f'J2:J{nn}').replace('F2:F29',f'F2:F{nn}').replace('B2:B29',f'B2:B{nn}').replace('A2:A27',f'A2:A{nt}').replace('F2:F27',f'F2:F{nt}')
            c.value=v
s['A2'].value='Deliverables in register (P01 to P10)'
# add Phase 10 row
s.insert_rows(10)
s['A10'].value='Found in Phase 10 (test runs on the mock-up)'; s['B10'].value=f"=COUNTIF('Non-Conformance'!B2:B{nn},\"P10\")"
s['A13'].value='Check: every deliverable in P01 to P10 is Complete'
s['B13'].value='=IF(B3=B2,"check OK","Some deliverables not complete")'
# the previous B12 formula shifted: rewrite rows explicitly
s['B11'].value=f"=COUNTA('Test Register'!A2:A{nt})"; s['B12'].value=f"=COUNTIF('Test Register'!F2:F{nt},\"Pass\")+COUNTIF('Test Register'!F2:F{nt},\"Done\")"
wb.save(QP); print('quality',nd,nn,nt)
