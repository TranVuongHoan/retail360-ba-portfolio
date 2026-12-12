import openpyxl, re, json, collections
from openpyxl.styles import Font, PatternFill, Alignment
from p12data import *
P=R+'/13_Knowledge_Coverage/R360_KnowledgeCoverageMatrix_v1.0.xlsx'
wb=openpyxl.load_workbook(P); m=wb['Matrix']
APPLIED=['Ch.1 – Business Analyst Role','Non-functional Requirements','Ch.2 – Financial Analysis','KPI','CSF Data Collection & Reporting','Best-case / Worst-case','Active / Passive Data Dictionary','Gap Analysis','Ch.16 – Impact Analysis','Management','Ch.18 – Requirements Change Management','Traceability','Product Backlog','Ch.20 – Five Project Management Phases','BA–PM Collaboration','RAID Log','Ch.23 – SDLC','V-model','Agile Change Control','Ch.26 – QMS','Non-Conformance Register','Quality Event Register','Test Register','Daily Test Report','Defect Density Report','Traceability Matrix','ISO 14764 Maintenance','SLA','Career Development']
DEL={'ISO 14764 Maintenance':('R360_P12_MaintenancePlan_v1.0.md','D12.04: four ISO/IEC 14764 types, classification rule, 10 open defects classified, routines. A plan for a system not yet live.'),
'SLA':('R360_P12_ServiceLevelAgreement_v1.0.md','D12.05: 11 service levels from NFRs and the support plan; draft, not agreed or signed.'),
'Traceability Matrix':('R360_P12_FinalRTM_v1.0.xlsx','D12.08: problem to objective to KPI to requirement to test to operation; 68 requirements.'),
'Traceability':('R360_P12_FinalRTM_v1.0.xlsx','D12.08 completes the chain started in D06.16 and D10.13.'),
'KPI':('R360_P12_KPIEvaluationDashboard_v1.0.html','D12.02: baseline, target, simulated range and evaluation bands; post-go-live values are simulated.'),
'Career Development':('R360_P12_PortfolioCaseStudy_v1.0.md','D12.11 section "Career development: next steps". PL-900 itself stays outside the project.'),
'Ch.26 – QMS':('R360_P12_PostImplementationReview_v1.0.md','D12.03 section 5: QMS review from the registers (34 NCRs, 5 cause groups).')}
changed=0
idx={}
for r in m.iter_rows(min_row=2):
    nm=r[1].value
    if nm in APPLIED and r[4].value!='Applied':
        r[4].value='Applied'; changed+=1
        note=(r[6].value+' ' if r[6].value else '')+'Final reconciliation (Phase 12): all planned deliverables exist in the repository.'
        r[6].value=note
    if nm in DEL:
        r[5].value=DEL[nm][0]; r[6].value=((r[6].value+' ') if r[6].value and 'Final reconciliation' not in str(r[6].value) else (r[6].value or ''))+DEL[nm][1] if 'Final reconciliation' not in str(r[6].value or '') else (r[6].value+' '+DEL[nm][1])
    if r[4].value=='Planned':
        r[4].value='Not demonstrated'
        base=r[6].value or ''
        if 'Not demonstrated' not in base: r[6].value=(base+' ' if base else '')+'Final reconciliation (Phase 12): not demonstrated in the project; see lesson LL-21 in D12.07.'
print('changed to Applied',changed)
# chapter column
m.cell(1,8).value='Chapter'
cur=None; chap_rows=collections.OrderedDict()
for r in m.iter_rows(min_row=2):
    nm=r[1].value
    mt=re.match(r'(Ch\.\d+)',str(nm))
    if mt: cur=mt.group(1); chap_rows[cur]=nm
    r[7].value=cur
for c in m[1]: 
    c.font=Font(bold=True,color='FFFFFF'); c.fill=PatternFill('solid',fgColor='1F4E79')
m.column_dimensions['H'].width=9
# dashboard
d=wb['Dashboard']
for row in d.iter_rows():
    for c in row:
        if isinstance(c.value,str):
            c.value=c.value.replace('"Planned"','"Not demonstrated"')
d['E1'].value='Not demonstrated'; d['G1'].value='% applied or in progress'
for row in d.iter_rows(min_row=1):
    for c in row:
        if isinstance(c.value,str) and c.value.startswith('Reading note'):
            c.value='Reading note (final, 11 Dec 2026): this is a coverage tracker, not a claim of mastery. "Applied" means the planned deliverable exists in this repository and does not need a build, real users or a real decision to count. "In progress" means a plan or design exists but a tenant, real users or a real decision is still needed. "Not demonstrated" means the technique was planned and not done in this project.'
# chapters sheet
if 'Chapters' in wb.sheetnames: del wb['Chapters']
ch=wb.create_sheet('Chapters',1)
ch.append(['Chapter','Title','Rows','Applied','In progress','Not demonstrated','Not forced','Reading','Planned deliverable(s) of the chapter row'])
n=m.max_row
for i,(k,title) in enumerate(chap_rows.items(),2):
    prow=[r for r in m.iter_rows(min_row=2) if r[1].value==title][0]
    ch.append([k,title.split('–',1)[1].strip() if '–' in title else title,f'=COUNTIF(Matrix!$H$2:$H${n},A{i})',f'=COUNTIFS(Matrix!$H$2:$H${n},A{i},Matrix!$E$2:$E${n},"Applied")',f'=COUNTIFS(Matrix!$H$2:$H${n},A{i},Matrix!$E$2:$E${n},"In progress")',f'=COUNTIFS(Matrix!$H$2:$H${n},A{i},Matrix!$E$2:$E${n},"Not demonstrated")',f'=COUNTIFS(Matrix!$H$2:$H${n},A{i},Matrix!$E$2:$E${n},"Not forced")',
      f'=IF(D{i}=C{i},"All applied",IF(F{i}=C{i},"Not demonstrated",IF(F{i}>0,"Partly: some not demonstrated",IF(E{i}>0,"Design or plan; needs build or real use","Applied"))))',prow[3].value])
e=len(chap_rows)+1
ch.append([]); ch.append(['Total','',f'=SUM(C2:C{e})',f'=SUM(D2:D{e})',f'=SUM(E2:E{e})',f'=SUM(F2:F{e})',f'=SUM(G2:G{e})'])
ch.append(['Check: chapter rows equal matrix rows',f'=IF(C{e+2}=COUNTA(Matrix!B2:B{n}),"check OK","MISMATCH")'])
ch.append(['Chapters with every row applied',f'=COUNTIF(H2:H{e},"All applied")'])
ch.append(['Chapters partly or wholly not demonstrated',f'=COUNTIF(H2:H{e},"Partly*")+COUNTIF(H2:H{e},"Not demonstrated")'])
ch.append(['Chapters at design or plan level',f'=COUNTIF(H2:H{e},"Design or plan*")'])
ch.append(['Check: chapters add up to 49',f'=IF(B{e+4}+B{e+5}+B{e+6}=COUNTA(A2:A{e}),"check OK","MISMATCH")'])
for c in ch[1]: c.font=Font(bold=True,color='FFFFFF'); c.fill=PatternFill('solid',fgColor='1F4E79'); c.alignment=Alignment(wrap_text=True,vertical='top')
for col,wd in zip('ABCDEFGHI',[9,38,7,9,11,16,10,38,30]): ch.column_dimensions[col].width=wd
wb.save(P)
