import openpyxl, re, copy
from openpyxl.styles import Alignment
R='/home/claude/retail360/'
F={'D12.01':('12_Evaluation_Closure/R360_P12_BenefitsRealisationReport_v1.0.md','Simulated','D11.12, D05.07, D02.18'),
'D12.02':('12_Evaluation_Closure/R360_P12_KPIEvaluationDashboard_v1.0.html','Simulated','D12.01, D01.07'),
'D12.03':('12_Evaluation_Closure/R360_P12_PostImplementationReview_v1.0.md','Simulated','D12.01, D12.02, D07.17'),
'D12.04':('12_Evaluation_Closure/R360_P12_MaintenancePlan_v1.0.md','Actual','D11.07, D10.08'),
'D12.05':('12_Evaluation_Closure/R360_P12_ServiceLevelAgreement_v1.0.md','Actual','D11.07, D06.04'),
'D12.06':('12_Evaluation_Closure/R360_P12_ContinuousImprovementBacklog_v1.0.xlsx','Actual','D10.08, D07.08'),
'D12.07':('12_Evaluation_Closure/R360_P12_LessonsLearnedRegister_v1.0.md','Simulated','D07.17, D10.12'),
'D12.08':('12_Evaluation_Closure/R360_P12_FinalRTM_v1.0.xlsx','Actual','D10.13, D12.02'),
'D12.09':('12_Evaluation_Closure/R360_P12_ProjectClosureReport_v1.0.md','Simulated','D12.01 to D12.08'),
'D12.10':('13_Knowledge_Coverage/R360_KnowledgeCoverageMatrix_v1.0.xlsx','Actual','D12.01 to D12.09'),
'D12.11':('14_Portfolio_Showcase/R360_P12_PortfolioCaseStudy_v1.0.md','Actual','D12.08, D12.10'),
'D12.12':('12_Evaluation_Closure/R360_P12_SolutionDemoVideo_v1.0.mp4','Simulated','D12.01, D12.02, D09.17')}
REV={'Actual':'Self-reviewed; scripted checks; built from the project registers (11 Dec 2026); no independent review; G7 pending (4 Jun 2027)','Simulated':'Self-reviewed; results after go-live are simulated from stated assumptions or the event is not held; G7 pending (4 Jun 2027)'}
RP=R+'00_Project_Overview/Deliverable_Register.xlsx'
wb=openpyxl.load_workbook(RP);ws=wb['Register'];n=0
for r in ws.iter_rows(min_row=2):
    k=r[0].value
    if k in F:
        fl,ev,dep=F[k]; r[7].value=dep; r[9].value='Complete'; r[10].value='v1.0'; r[11].value=REV[ev]; r[12].value=ev; r[13].value=fl; n+=1
wb.save(RP); print('register',n)
# RAID
RAIDP=R+'07_Planning/R360_P07_RAIDLog_v1.0.xlsx'
wb=openpyxl.load_workbook(RAIDP)
wb['Risks'].append(['RSK-50','Maintenance and run costs exceed the AUD 15,000 a year in the business case: licences unpriced, partner support hours not in the contract (D12.04)',12,'ST-03 CFO delegate','Open'])
wb['Risks'].append(['RSK-51','No named maintenance analyst after the Lead BA role ends; traceability, manuals and backlog go stale (D12.04)',12,'ST-02 Daniel Nguyen','Open'])
wb['Risks'].append(['RSK-53','The funded route recovers less than the break-even share (about 19% of leakage); about one simulated run in three loses money over three years (D12.01)',12,'ST-05 Aisha Karim','Open'])
wb['Issues'].append(['ISS-28','Maintenance budget and capacity are not set; the AUD 15,000 a year in D05.07 has no split between licences, partner and maintenance (D12.04)','CFO delegate and IT Manager to set a maintenance line before G6','ST-03','Open'])
wb['Issues'].append(['ISS-29','Trading hours per site are not in the project record, so the 99.0% availability target cannot be turned into minutes (D12.05)','Store and warehouse managers list hours per site','ST-07 / ST-08','Open'])
wb['Issues'].append(['ISS-30','Benefit owners in D12.01 are proposals; DEC-09 asks for named owners and a monthly measure','Product Owner confirms owners with the CFO delegate','ST-05','Open'])
wb['Dependencies'].append(['DEP-18','A named maintenance analyst and partner support hours in the contract before G7 (D12.04, D12.05)','G7','ST-02','2027-05-28','Open'])
s=wb['Summary']
for row in s.iter_rows():
    for c in row:
        if isinstance(c.value,str) and c.value.startswith('='):
            if 'Risks!' in c.value: c.value=c.value.replace('A2:A39','A2:A42').replace('E2:E39','E2:E42')
            if 'Issues!' in c.value: c.value=c.value.replace('A2:A28','A2:A31').replace('E2:E28','E2:E31')
            if 'Dependencies!' in c.value: c.value=c.value.replace('A2:A18','A2:A19').replace('F2:F18','F2:F19')
wb.save(RAIDP)
# Risk register
RRP=R+'07_Planning/R360_P07_RiskRegister_v1.0.xlsx'
wb=openpyxl.load_workbook(RRP);ws=wb['Register']
new=[('RSK-50','Maintenance and run costs exceed AUD 15,000 a year','Financial',3,4,'Price licences (ISS-17); set a maintenance line (ISS-28); partner support hours in contract',2,3,'ST-03 CFO delegate','Open','Added in Phase 12 (v1.5)','D12.04'),
('RSK-51','No named maintenance analyst after closure','People',4,3,'Name the role before G7; handover of D12.06 and D12.08',2,3,'ST-02 Daniel Nguyen','Open','Added in Phase 12 (v1.5)','D12.04'),
('RSK-52','Benefit evidence arrives too late or too thin: the pilot is read as success or failure on about 280 survey replies','Governance',3,3,'Use the evaluation bands; judge satisfaction at PIR-2 with all sites live (D12.03)',2,2,'ST-05 Aisha Karim','Open','Added in Phase 12 (v1.5)','D12.03'),
('RSK-53','Funded route recovers less than the break-even share (about 19%)','Financial',3,4,'Track recovery share monthly from the pilot; evidence check before each stage',2,4,'ST-05 Aisha Karim','Open','Added in Phase 12 (v1.5)','D12.01')]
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
                c.value=re.sub(r'(Register!\$?[A-Z]+\$?2:\$?[A-Z]+\$?)50',lambda m:m.group(1)+str(end),c.value)
wb.save(RRP); print('risk end row',end)
# Quality registers
QP=R+'07_Planning/R360_P07_QualityRegisters_v1.0.xlsx'
wb=openpyxl.load_workbook(QP)
dr=wb['Document Register']
nm={r[0].value:r[1].value for r in openpyxl.load_workbook(RP)['Register'].iter_rows(min_row=2)}
for k,(fl,ev,dep) in F.items(): dr.append([k,nm[k],None,'P12','Complete','v1.0',ev,fl,'Yes'])
nd=dr.max_row
nc=wb['Non-Conformance']
N=[('KPI dashboard note (D12.02)','Said inventory accuracy was one of four baselines that differ from the asserted ones; Phase 02 shows four differ by more than 10% (satisfaction, processing, approval, first response) and inventory accuracy by about 2%','Comparison with the Phase 02 workbook','3 Medium','Written from memory of a summary, not from the source file','Rewritten from the workbook','Quote from the source file; generate the table','Closed'),
('KPI dashboard logic (D12.02)','Status rule treated the 10th and 90th percentile the same way for KPIs where lower is better, so a result at the worst plausible value could show as "Ahead of plan"','Browser test with a value in each band for a lower-is-better KPI','3 Medium','Direction of improvement not handled in the first version','Bands use plausible worst and best by direction; retested at five values','Test each band for one higher-is-better and one lower-is-better KPI','Closed'),
('Continuous improvement backlog (D12.06)','Rank formula gave tied ranks (24 distinct ranks for 39 items) and two summary check ranges pointed at the wrong rows','Recalculation and scan of check cells','4 Low','Formula written without a tie-break; row numbers counted by hand','Tie-break added; ranges corrected; 39 unique ranks','Run a uniqueness check on every rank column','Closed'),
('Lessons learned register (D12.07)','Said 27 issues were open at the end of Phase 11; the RAID log has 27 issues of which 25 are open','Comparison with the RAID summary','4 Low','Total quoted instead of the open count','Corrected to 25','Quote counts from the register summary','Closed')]
for i,x in enumerate(N):
    nc.append([f'NCR-{35+i}','P12']+list(x))
    for c in nc[nc.max_row]: c.alignment=Alignment(wrap_text=True,vertical='top')
nn=nc.max_row
qe=wb['Quality Events']
qe.append(['QE-12','Phase 12 checks (11 Dec 2026)','Simulation reproduction, browser test, recalculation, matrix reconciliation','Benefit model against the D05.13 base case; dashboard bands in a browser; Phase 12 workbooks recalculated; knowledge matrix chapters reconciled','Base case NPV matched AUD 54,467; 4 faults found and fixed','NCR-35 to NCR-38','Simulated results rest on stated assumptions'])
tr=wb['Test Register']
note=None
for r in tr.iter_rows(min_row=2):
    if r[0].value and str(r[0].value).startswith('The Power Platform solution does not exist'): note=r[0].row
if note: tr.delete_rows(note,1)
while tr.max_row>1 and tr.cell(tr.max_row,1).value is None: tr.delete_rows(tr.max_row,1)
T=[('TC-39','Benefit simulation (D12.01)','Base case (pool 518,376.5; share 25%; ASM-03 factor 0.88) reproduces the staged-route NPV of AUD 54,467 in D05.13','Python','Phase 12','Pass','D12.01 section 3'),
('TC-40','KPI dashboard (D12.02)','Status at five values for a lower-is-better KPI: ahead, on plan, behind, no improvement, target met; no browser errors','Playwright','Phase 12','Pass','After the fix of NCR-36'),
('TC-41','Improvement backlog (D12.06)','39 ranks unique; type, window and status counts add up; 0 formula errors','LibreOffice recalc','Phase 12','Pass','D12.06 Summary'),
('TC-42','Final RTM (D12.08)','68 requirements; status groups add up to 68; every business problem has a KPI and a requirement; 0 formula errors','LibreOffice recalc','Phase 12','Pass','D12.08 Coverage'),
('TC-43','Knowledge coverage matrix (D12.10)','345 rows assigned to 49 chapters; chapter totals equal matrix rows; 0 formula errors','LibreOffice recalc','Phase 12','Pass','Chapters sheet'),
('TC-44','Phase 12 documents','Header and footer present; every cited RSK, ISS, DEP, NCR and CI ID exists; links resolve','Python scan','Phase 12','Done','Run at the end of Phase 12')]
for t in T: tr.append(list(t))
tr.append([]);tr.append(['The Power Platform solution does not exist yet. Phase 10 to 12 results are for the mock-ups, rule functions, files and simulations; UAT and go/no-go have not been held.'])
nt=len([1 for r in tr.iter_rows(min_row=2) if r[0].value and str(r[0].value).startswith('TC-')])+1
s=wb['Summary']
rows={r[0].value:r[0].row for r in s.iter_rows(min_row=2) if r[0].value}
def setrow(label,formula): s.cell(rows[label],2).value=formula
s.cell(rows['Deliverables in register (P01 to P11)'],1).value='Deliverables in register (P01 to P12)'
setrow('Deliverables in register (P01 to P12)',f"=COUNTA('Document Register'!A2:A{nd})")
setrow('Complete',f"=COUNTIF('Document Register'!E2:E{nd},\"Complete\")")
setrow('Non-conformances logged',f"=COUNTA('Non-Conformance'!A2:A{nn})")
setrow('Open non-conformances',f"=COUNTIF('Non-Conformance'!J2:J{nn},\"Open*\")")
setrow('Critical or High found',f"=COUNTIF('Non-Conformance'!F2:F{nn},\"1*\")+COUNTIF('Non-Conformance'!F2:F{nn},\"2*\")")
for lab,ph in [("Found in Phase 07 (by this phase's own checks)",'P07'),('Found in Phase 08 (browser and script tests)','P08'),('Found in Phase 09 (model, role and chatbot checks)','P09'),('Found in Phase 10 (test runs on the mock-up)','P10'),('Found in Phase 11 (migration rehearsal and plan checks)','P11')]:
    setrow(lab,f"=COUNTIF('Non-Conformance'!B2:B{nn},\"{ph}\")")
r11=rows['Found in Phase 11 (migration rehearsal and plan checks)']
s.insert_rows(r11+1)
s.cell(r11+1,1).value='Found in Phase 12 (simulation, dashboard and workbook checks)'; s.cell(r11+1,2).value=f"=COUNTIF('Non-Conformance'!B2:B{nn},\"P12\")"
rows={r[0].value:r[0].row for r in s.iter_rows(min_row=2) if r[0].value}
setrow('Tests recorded',f"=COUNTA('Test Register'!A2:A{nt})")
setrow('Tests passed or done',f"=COUNTIF('Test Register'!F2:F{nt},\"Pass\")+COUNTIF('Test Register'!F2:F{nt},\"Done\")")
lab=[k for k in rows if str(k).startswith('Check: every deliverable')][0]
s.cell(rows[lab],1).value='Check: every deliverable in P01 to P12 is Complete'
s.cell(rows[lab],2).value='=IF(B3=B2,"check OK","Some deliverables not complete")'
wb.save(QP); print('quality',nd,nn,nt)
