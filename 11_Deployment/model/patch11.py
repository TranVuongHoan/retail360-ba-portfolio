import openpyxl, re, copy
from openpyxl.styles import Alignment
R='/home/claude/retail360/'
F={'D11.01':('DeploymentStrategyAssessment_v1.0.md','Design-only','D10.17, D07.10'),'D11.02':('GoLivePlan_v1.0.md','Design-only','D11.01, D07.10'),'D11.03':('DataMigrationPlan_v1.0.md','Actual','D08.06, D10.17'),'D11.04':('DataMappingReconciliationWorkbook_v1.0.xlsx','Actual','D11.03, D08.06'),'D11.05':('CutoverPlan_v1.0.md','Design-only','D11.03, D11.02'),'D11.06':('RollbackPlan_v1.0.md','Design-only','D11.05, D07.10'),'D11.07':('ProductionSupportPlan_v1.0.md','Design-only','D07.16, D10.08'),'D11.08':('UserTrainingPlan_v1.0.md','Design-only','D06.09, D11.02'),'D11.09':('UserManuals_v1.0.md','Design-only','D06.09, D08.09'),'D11.10':('DeploymentReadinessChecklist_v1.0.xlsx','Actual','D11.01 to D11.09'),'D11.11':('GoNoGoDecisionRecord_v1.0.md','Design-only','D11.10, D10.17'),'D11.12':('GoLiveSignOff_v1.0.md','Design-only','D11.11'),'D11.13':('HypercarePlan_v1.0.md','Design-only','D11.07, D11.02')}
REV={'Actual':'Self-reviewed; scripted checks and a migration rehearsal on synthetic files (11 Dec 2026); not a build; G6 pending (12 Mar 2027)','Design-only':'Self-reviewed; plan or form only, nothing carried out or signed; G6 pending (12 Mar 2027)'}
RP=R+'00_Project_Overview/Deliverable_Register.xlsx'
wb=openpyxl.load_workbook(RP);ws=wb['Register'];n=0
for r in ws.iter_rows(min_row=2):
    k=r[0].value
    if k in F:
        fl,ev,dep=F[k]; r[7].value=dep; r[9].value='Complete'; r[10].value='v1.0'; r[11].value=REV[ev]; r[12].value=ev; r[13].value='11_Deployment/R360_P11_'+fl; n+=1
wb.save(RP); print('register',n)
# RAID
RAIDP=R+'07_Planning/R360_P07_RAIDLog_v1.0.xlsx'
wb=openpyxl.load_workbook(RAIDP)
wb['Risks'].append(['RSK-46','Pilot training (22 Feb to 12 Mar) overlaps UAT and both need the Test environment; no practice copy confirmed',12,'ST-04 Tom Whitfield','Open'])
wb['Risks'].append(['RSK-47','Opening count at WH-01, Marion and Modbury is not finished in the cutover weekend; no count teams or weekend rota (ISS-03)',12,'ST-08 Craig Mulholland','Open'])
wb['Risks'].append(['RSK-48','Order lines and product names are not available from the POS and web feed, so open orders cannot be loaded or stock reserved correctly (D11.04)',16,'ST-12 IT Manager','Open'])
wb['Risks'].append(['RSK-49','Production support is not rostered: five IT staff cover three waves and normal work; partner on-call is not in the contract',12,'ST-12 IT Manager','Open'])
wb['Issues'].append(['ISS-26','Six required Dataverse columns have no source in the files: product name, four order-line fields, urgent flag; the requester on a purchase request is a unit, not a person (D11.04)','Get a sample of the POS and web feed with order lines and product names; prove it in rehearsal 2','ST-12','Open'])
wb['Issues'].append(['ISS-27','Support hours, on-call and a ticket tool are not decided; the partner contract names roles but not support hours (D11.07)','Add hypercare on-call to the contract; choose a ticket tool by G6','ST-12','Open'])
wb['Dependencies'].append(['DEP-16','POS and web feed sample with order lines and product names; a practice copy of the Test environment for training (D11.03, D11.08)','Rehearsal 2; pilot training','ST-12','2027-02-01','Open'])
wb['Dependencies'].append(['DEP-17','Partner on-call during hypercare in the contract (D11.07, D11.13)','G6','ST-04','2027-03-05','Open'])
s=wb['Summary']
for row in s.iter_rows():
    for c in row:
        if isinstance(c.value,str) and c.value.startswith('='):
            c.value=c.value.replace('A2:A35','A2:A39').replace('E2:E35','E2:E39').replace('A2:A26','A2:A28').replace('F2:F26','F2:F28').replace('E2:E26','E2:E28').replace('A2:A16','A2:A18').replace('F2:F16','F2:F18')
wb.save(RAIDP)
# Risk register
RRP=R+'07_Planning/R360_P07_RiskRegister_v1.0.xlsx'
wb=openpyxl.load_workbook(RRP);ws=wb['Register']
new=[('RSK-46','Pilot training overlaps UAT and both need the Test environment','Schedule',3,4,'Separate practice copy or sequence the sessions; decide by January',2,3,'ST-04 Tom Whitfield','Open','Added in Phase 11 (v1.4)','D11.08'),
('RSK-47','Opening count not finished in the cutover weekend','Operational',3,4,'Name count teams in February; time a sample at WH-01; stores may follow one day later',2,3,'ST-08 Craig Mulholland','Open','Added in Phase 11 (v1.4)','D11.05'),
('RSK-48','Order lines and product names not available from the POS and web feed','Technical',4,4,'Get a feed sample now; prove in rehearsal 2; no pilot without it',3,3,'ST-12 IT Manager','Open','Added in Phase 11 (v1.4)','D11.04'),
('RSK-49','Production support not rostered; five IT staff for three waves; partner on-call not contracted','People',3,4,'Roster by G6; add on-call to contract; space waves if needed',2,3,'ST-12 IT Manager','Open','Added in Phase 11 (v1.4)','D11.07')]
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
                c.value=re.sub(r'(Register!\$?[A-Z]+\$?2:\$?[A-Z]+\$?)46',lambda m:m.group(1)+str(end),c.value)
wb.save(RRP)
# Quality registers
QP=R+'07_Planning/R360_P07_QualityRegisters_v1.0.xlsx'
wb=openpyxl.load_workbook(QP)
dr=wb['Document Register']
nm={r[0].value:r[1].value for r in openpyxl.load_workbook(RP)['Register'].iter_rows(min_row=2)}
for k,(fl,ev,dep) in F.items(): dr.append([k,nm[k],None,'P11','Complete','v1.0',ev,'11_Deployment/R360_P11_'+fl,'Yes'])
nd=dr.max_row
nc=wb['Non-Conformance']
N=[('Data mapping (D11.04) against the Dataverse schema (D08.06)','Six required columns have no source in the files (product name, four order-line fields, urgent flag); the plan assumed the files were enough','Mapping check of every required column','3 Medium','Import plan in D08.06 listed sources by table, not by column','Raised as ISS-26 and RSK-48; sources to come from the POS feed','Map every required column before a data plan is accepted','Open (ISS-26)'),
('Go-live plan (D11.02)','The wave 1 briefing date (2 weeks before 12 Apr) was set on Easter Monday 29 March','Calendar check of every date in the plan','4 Low','Date counted back without checking public holidays','Moved to Tuesday 30 March','Check every plan date against the holiday calendar','Closed')]
for i,x in enumerate(N):
    nc.append([f'NCR-{33+i}','P11']+list(x))
    for c in nc[nc.max_row]: c.alignment=Alignment(wrap_text=True,vertical='top')
nn=nc.max_row
qe=wb['Quality Events']
qe.append(['QE-11','Phase 11 rehearsal and checks (11 Dec 2026)','Migration rehearsal, mapping check, calendar check','Import plan run on FY2026 synthetic files; 67 target columns checked against the schema; plan dates checked','Control totals agree; 6 required columns without a source; 1 date corrected','NCR-33, NCR-34','No build; no tenant'])
tr=wb['Test Register']
note=None
for r in tr.iter_rows(min_row=2):
    if r[0].value and str(r[0].value).startswith('The Power Platform solution does not exist'): note=r[0].row
if note: tr.delete_rows(note,1)
while tr.max_row>1 and tr.cell(tr.max_row,1).value is None: tr.delete_rows(tr.max_row,1)
T=[('TC-33','Migration rehearsal 1 (D11.03)','Locations, products, opening stock, open orders, requests, returns loaded in Python; source = rejected + loaded for each; movements = stock level at 14 sites','Python, pandas','Phase 11','Pass','D11.04 Rehearsal 1 sheet'),
('TC-34','Reject path (D11.03)','5 placed faults in 201 opening lines all rejected','Python','Phase 11','Pass','D11.04'),
('TC-35','Mapping against schema (D11.04)','67 target columns exist in the schema; required flags agree; no required column missing from the mapping','Python and workbook','Phase 11','Pass','D11.04 Mapping summary'),
('TC-36','Mapping completeness (D11.04)','Every required target column has a source','Workbook','Phase 11','Done','6 gaps found (ISS-26)'),
('TC-37','Strategy sensitivity (D11.01)','5,000 random weight sets; ranking of four options','Python','Phase 11','Done','Phased option first in all draws; scores are judgement'),
('TC-38','Phase 11 workbooks','Readiness checklist and mapping workbook recalculated, 0 formula errors','LibreOffice recalc','Phase 11','Pass','D11.04, D11.10')]
for t in T: tr.append(list(t))
tr.append([]);tr.append(['The Power Platform solution does not exist yet. Phase 10 and 11 results are for the mock-ups, rule functions and files; UAT and go/no-go have not been held.'])
nt=len([1 for r in tr.iter_rows(min_row=2) if r[0].value and str(r[0].value).startswith('TC-')])+1
s=wb['Summary']
for row in s.iter_rows():
    for c in row:
        if isinstance(c.value,str) and c.value.startswith('='):
            c.value=re.sub(r"A2:A\d+'?",lambda m:m.group(0),c.value)
# rewrite explicit rows
rows={r[0].value:r[0].row for r in s.iter_rows(min_row=2) if r[0].value}
def setrow(label,formula): s.cell(rows[label],2).value=formula
setrow('Deliverables in register (P01 to P10)',f"=COUNTA('Document Register'!A2:A{nd})")
s.cell(rows['Deliverables in register (P01 to P10)'],1).value='Deliverables in register (P01 to P11)'
setrow('Complete',f"=COUNTIF('Document Register'!E2:E{nd},\"Complete\")")
setrow('Non-conformances logged',f"=COUNTA('Non-Conformance'!A2:A{nn})")
setrow('Open non-conformances',f"=COUNTIF('Non-Conformance'!J2:J{nn},\"Open*\")")
setrow('Critical or High found',f"=COUNTIF('Non-Conformance'!F2:F{nn},\"1*\")+COUNTIF('Non-Conformance'!F2:F{nn},\"2*\")")
for lab,ph in [("Found in Phase 07 (by this phase's own checks)",'P07'),('Found in Phase 08 (browser and script tests)','P08'),('Found in Phase 09 (model, role and chatbot checks)','P09'),('Found in Phase 10 (test runs on the mock-up)','P10')]:
    setrow(lab,f"=COUNTIF('Non-Conformance'!B2:B{nn},\"{ph}\")")
r10=rows['Found in Phase 10 (test runs on the mock-up)']
s.insert_rows(r10+1)
s.cell(r10+1,1).value='Found in Phase 11 (migration rehearsal and plan checks)'; s.cell(r10+1,2).value=f"=COUNTIF('Non-Conformance'!B2:B{nn},\"P11\")"
rows={r[0].value:r[0].row for r in s.iter_rows(min_row=2) if r[0].value}
setrow('Tests recorded',f"=COUNTA('Test Register'!A2:A{nt})")
setrow('Tests passed or done',f"=COUNTIF('Test Register'!F2:F{nt},\"Pass\")+COUNTIF('Test Register'!F2:F{nt},\"Done\")")
lab=[k for k in rows if str(k).startswith('Check: every deliverable')][0]
s.cell(rows[lab],1).value='Check: every deliverable in P01 to P11 is Complete'
s.cell(rows[lab],2).value='=IF(B3=B2,"check OK","Some deliverables not complete")'
wb.save(QP); print('quality',nd,nn,nt)
