import openpyxl, os
from collections import Counter
from p10data import *
import merge10 as M, xl10 as X, catalog10 as C, defects10 as DF
epic=story_epic()
def dsref(c):
    return {'Canvas app mock-up':'DS-01','Rule functions':'DS-02','FY2026 clean data':'DS-03'}.get(c['sut'],'DS-06 (tenant, to be built)')
def tag(c):
    if c['status'] in('Not run','Blocked'): return 'Not executable yet'
    if c['key'] in SMOKE: return 'Smoke + regression'
    return 'Regression'
def summary(ws,n,col_status,col_status2,extra=None):
    ws.append(['Measure','Value'])
    X.hdr(ws,1)
    for lab in ['Pass','Fail','Blocked','Not run']:
        ws.append([f'Run 1: {lab}',f"=COUNTIF(Cases!{col_status}2:{col_status}{n+1},\"{lab}\")"])
    ws.append(['Cases total',f'=COUNTA(Cases!A2:A{n+1})'])
    ws.append(['Executed (pass + fail)',f'=B2+B3'])
    ws.append(['Pass rate of executed','=IF(B7=0,"n/a",B2/B7)'])
    ws.append(['Share of cases executed',f'=B7/B6'])
    for lab in ['Pass','Fail','Blocked','Not run']:
        ws.append([f'Run 2 (retest on patched copy): {lab}',f"=COUNTIF(Cases!{col_status2}2:{col_status2}{n+1},\"{lab}\")"])
    ws['B9'].number_format='0.0%'; ws['B10'].number_format='0.0%'; ws.column_dimensions['A'].width=48; ws.column_dimensions['B'].width=14
# ---------------- D10.04 functional
F=M.functional(); n=len(F)
rows=[]
for c in F:
    rows.append([c['id'],'SC-'+c['story'],epic.get(c['story'],''),c['story'],c['ac'],', '.join(c['frs']),', '.join(c['rules']),c['prio'],c['technique'],c['title'],c['given'],c['when'],c['then'],dsref(c),c['sut'],c['status'],c['observed'],c['shot'],c['status2'],c['defect'],tag(c)])
wb=openpyxl.Workbook(); X.about(wb,'About',['D10.04 Functional Test Cases',
 f'{n} cases: one per acceptance criterion of D06.09 (81) plus {sum(1 for c in F if c["extra"])} added boundary and negative cases. Every case names its story, requirement, rules, test data set and the system under test.',
 'Run 1 ran on the Canvas app mock-up (D08.09), on the rule functions used for the flow tests (D09.03) and on the FY2026 clean data. Run 2 re-ran everything on a patched copy of the mock-up after the defects of run 1 were fixed there.',
 'Results: Pass / Fail = executed. Blocked = the thing to test is not in the system under test (stated in the observed column). Not run = no system exists to run it on; the reason is given. Not run is not a pass.',
 'No Power Apps, Dataverse or Power Automate environment exists, so none of these results shows that the real build works. Evidence type: Actual for the executed rows (a real run, on a mock-up), Design-only for the rest.',
 'Evidence: evidence/runs/run01.json and run02.json; screenshots under evidence/screens/. Defects are in D10.08.',X.ABOUT_FOOT])
X.sheet(wb,'Cases',['Test ID','Scenario','Epic','Story','Acceptance criterion','Requirements','Rules','Priority','Technique','Test (expected result)','Given (precondition)','When (action)','Then (expected)','Test data set','System under test','Run 1 result','Run 1 observed','Evidence (screenshot)','Run 2 result','Defect','Suite'],rows,[10,13,8,8,10,14,14,9,18,44,38,34,40,16,18,10,60,28,10,9,18],freeze='C2',status_cols=(16,19))
ws=wb.create_sheet('Summary'); summary(ws,n,'P','S')
ws.append([]); ws.append(['By priority (cases / executed / failed)','']); 
for p in ['High','Medium','Low']:
    ws.append([f'{p} priority cases',f'=COUNTIF(Cases!H2:H{n+1},"{p}")'])
    ws.append([f'{p} priority executed',f'=COUNTIFS(Cases!H2:H{n+1},"{p}",Cases!P2:P{n+1},"Pass")+COUNTIFS(Cases!H2:H{n+1},"{p}",Cases!P2:P{n+1},"Fail")'])
    ws.append([f'{p} priority failed',f'=COUNTIFS(Cases!H2:H{n+1},"{p}",Cases!P2:P{n+1},"Fail")'])
nr=Counter(c['observed'] for c in F if c['status']=='Not run')
X.sheet(wb,'Not run reasons',['Reason','Cases'],[[k,v] for k,v in sorted(nr.items(),key=lambda x:-x[1])],[100,10])
wb.save(f'{ROOT10}/R360_P10_FunctionalTestCases_v1.0.xlsx')
# ---------------- D10.05 NFR
N=M.nfr(); rows=[[c['id'],c['nfr'],c['title'],c['technique'],c['sut'],c['status'],c['observed'],c['shot'],c['status2'],c['defect']] for c in N]
wb=openpyxl.Workbook(); X.about(wb,'About',['D10.05 Non-functional Test Cases',f'{len(N)} cases, one or more per non-functional requirement NFR-01 to NFR-16 (D06.12).',
 'Seven cases cannot be run without a real build or real users (load, availability, freshness, recovery, review, training time, notice time). They are written as cases with their method and are marked Not run.',
 'The others were run on what exists: the role matrix and schema (security, privacy), the mock-ups (action counts, phone widths, accessibility scan), the data (quality) and the capacity estimate.','Phone and tablet results come from Chromium device emulation only; no real device and no second browser was used, so NFR-09 is not met as written ("latest two versions of browsers").',X.ABOUT_FOOT])
X.sheet(wb,'Cases',['Test ID','Requirement','Test','Technique','System under test','Run 1 result','Run 1 observed','Evidence','Run 2 result','Defect'],rows,[10,12,52,22,22,10,90,28,10,18],status_cols=(6,9))
ws=wb.create_sheet('Summary'); ws.append(['Measure','Value']); X.hdr(ws)
for lab in ['Pass','Fail','Not run']: ws.append([lab,f'=COUNTIF(Cases!F2:F{len(N)+1},"{lab}")'])
ws.append(['Cases',f'=COUNTA(Cases!A2:A{len(N)+1})']); ws.column_dimensions['A'].width=30
wb.save(f'{ROOT10}/R360_P10_NonFunctionalTestCases_v1.0.xlsx')
# ---------------- D10.06 integration
I=M.integ(); rows=[[c['id'],c['flows'],c['title'],c['sut'],c['status'],c['observed'],c['shot'],c['status2'],c['defect']] for c in I]
wb=openpyxl.Workbook(); X.about(wb,'About',['D10.06 Integration Test Cases',f'{len(I)} cases: one for each flow F-01 to F-17 (D08.01, D09.02), plus checks across flows and interfaces.',
 'Twelve cases ran on rule functions, sample files, the draft flow files and the mock-up (some checks serve more than one case). Nine need a tenant, a feed or a provider and are Not run.','The chain case (short pick, exception, notice, close, audit) ran on the mock-up and is the one end-to-end path that can be run today.',X.ABOUT_FOOT])
X.sheet(wb,'Cases',['Test ID','Flow or interface','Test','System under test','Run 1 result','Run 1 observed','Evidence','Run 2 result','Defect'],rows,[10,24,60,22,10,90,28,10,10],status_cols=(5,8))
ws=wb.create_sheet('Summary'); ws.append(['Measure','Value']); X.hdr(ws)
for lab in ['Pass','Fail','Not run']: ws.append([lab,f'=COUNTIF(Cases!E2:E{len(I)+1},"{lab}")'])
ws.append(['Cases',f'=COUNTA(Cases!A2:A{len(I)+1})']); ws.column_dimensions['A'].width=30
wb.save(f'{ROOT10}/R360_P10_IntegrationTestCases_v1.0.xlsx')
print('built',n,len(N),len(I))
