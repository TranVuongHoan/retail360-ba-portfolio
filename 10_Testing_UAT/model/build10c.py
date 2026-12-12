import openpyxl, json, re, shutil
from collections import Counter, defaultdict
from p10data import *
import merge10 as M, xl10 as X, catalog10 as C, defects10 as DF
F=M.functional(); N=M.nfr(); I=M.integ(); epic=story_epic(); s2fr,s2ru,s2pr=story_maps()
# story text and points
st={}
for l in open(R+'/06_Requirements/R360_P06_EpicUserStoryCatalog_v1.0.md'):
    m=re.match(r'\| (US-\d+) \| (.*?) \| (\d+) \| (Must|Should|Could|Won\'t) \|',l)
    if m: st[m[1]]=(m[2],int(m[3]),m[4])
SCR={'US-01':'SCR-01','US-09':'SCR-02','US-10':'SCR-02','US-11':'SCR-03','US-12':'SCR-03','US-17':'SCR-03','US-18':'SCR-04','US-19':'SCR-04','US-20':'SCR-04','US-23':'SCR-05','US-24':'SCR-05','US-25':'SCR-05','US-27':'SCR-06','US-28':'SCR-06','US-29':'SCR-06','US-31':'SCR-06','US-33':'SCR-07','US-46':'SCR-07','US-35':'SCR-08','US-36':'SCR-08'}
FL={'US-07':'F-01','US-04':'F-02','US-02':'F-02','US-10':'F-04','US-19':'F-05','US-20':'F-06','US-23':'F-07','US-25':'F-08','US-26':'F-09','US-29':'F-10','US-30':'F-10','US-31':'F-10','US-32':'F-11','US-36':'F-12','US-05':'F-13','US-33':'F-14','US-46':'F-14','US-34':'F-15','US-35':'F-16','US-08':'F-17','US-09':'F-03'}
NFRD={'NFR-01':'Indexed alternate key on stock level (D08.04); SAD NFR table (D08.12)','NFR-02':'Platform service level (D08.12)','NFR-03':'F-01 hourly import, F-03 feed','NFR-04':'Platform backup (D08.06)','NFR-05':'Security roles SR-01..13 (D08.07); DLP groups (D08.05)','NFR-06':'ADR-04; schema personal-data flag (D08.04)','NFR-07':'r360_audit_log; F-12','NFR-08':'SCR-03 canvas app (D08.09)','NFR-09':'Canvas and model-driven apps (D08.09, D08.10)','NFR-10':'Staff screens (D08.09, D08.10)','NFR-11':'Business rules (D08.04); F-14','NFR-12':'Capacity estimate (D08.12)','NFR-13':'r360_setting (D08.11)','NFR-14':'Release plan (D07.14)','NFR-15':'Connector inventory (D08.12)','NFR-16':'F-05'}
byst=defaultdict(list)
for c in F: byst[c['story']].append(c)
# -------- D10.03 scenario catalog
rows=[]
def risk(s):
    t,pts,mo=st[s]; imp={'Must':3,'Should':2,'Could':1}.get(mo,1); lik=3 if (pts>=8 or len(s2ru.get(s,[]))>=2) else (2 if pts>=5 else 1); return imp,lik
for s in sorted(byst,key=lambda x:int(x[3:])):
    cs=byst[s]; imp,lik=risk(s); ex=[c for c in cs if c['status'] in('Pass','Fail')]
    rows.append([f'SC-{s}',st[s][0][:140],epic.get(s,''),s,', '.join(s2fr.get(s,[])),', '.join(sorted(s2ru.get(s,[]))),', '.join(sorted({c['ac'] for c in cs})),', '.join(c['id'] for c in cs),st[s][2],imp,lik,imp*lik,'Single story',len(cs),len(ex),sum(1 for c in ex if c['status']=='Pass'),sum(1 for c in ex if c['status']=='Fail')])
E2E=[('E2E-01','Customer order with a short pick, from release to a closed exception',['US-10','US-11','US-12','US-17','US-18','US-19','US-20'],['TC-I-05','TC-I-06','TC-I-07','TC-I-20'],'High'),
('E2E-02','Return, standard check, refund and supervisor step',['US-27','US-28','US-29','US-30','US-31','US-32'],['TC-I-10','TC-I-11'],'High'),
('E2E-03','Purchase request routed by value, reminded, approved or escalated',['US-22','US-23','US-24','US-25','US-26'],['TC-I-08','TC-I-09'],'High'),
('E2E-04','Weekly count with tolerance flag and recount',['US-03','US-04','US-05'],['TC-I-13'],'Medium'),
('E2E-05','Stock record freshness from POS export to lookup',['US-01','US-07'],['TC-I-01','TC-I-02','TC-I-04'],'High'),
('E2E-06','Person leaves: role removed, audit kept',['US-35','US-36'],['TC-I-12','TC-I-16'],'Medium')]
for e in E2E:
    ids=[c['id'] for s_ in e[2] for c in byst.get(s_,[])]+e[3]
    rows.append([e[0],e[1],'End to end',', '.join(e[2]),'','','',', '.join(ids),e[4],3 if e[4]=='High' else 2,3,(9 if e[4]=='High' else 6),'End to end',len(ids),sum(1 for i_ in ids for c in F+N+I if c['id']==i_ and c['status'] in('Pass','Fail')),sum(1 for i_ in ids for c in F+N+I if c['id']==i_ and c['status']=='Pass'),sum(1 for i_ in ids for c in F+N+I if c['id']==i_ and c['status']=='Fail')])
wb=openpyxl.Workbook(); X.about(wb,'About',['D10.03 Test Scenario Catalog',f'{len(st and byst)} single-story scenarios (one for each story that has acceptance criteria) and {len(E2E)} end-to-end scenarios. Each scenario lists its criteria, its test cases and its risk.','Risk score = impact (Must 3, Should 2, Could 1) x likelihood of defects (3 when the story has 8 or more points or 2 or more rules; 2 when 5 or more points; else 1). Use it to order test effort: the highest scores first.','Counts of cases and results come from D10.04. The end-to-end scenarios are chains of those cases; only E2E-01 can run today (TC-I-20).','The end-to-end rows list the cases of their stories plus the integration cases (D10.06).',X.ABOUT_FOOT])
X.sheet(wb,'Scenarios',['Scenario','Description (story)','Epic','Story','Requirements','Rules','Acceptance criteria','Test cases','Priority','Impact','Likelihood','Risk score','Kind','Cases','Executed','Pass','Fail'],rows,[11,70,8,8,16,16,24,34,9,8,9,8,14,7,9,7,7],freeze='C2')
ws=wb.create_sheet('Top risk'); top=sorted([r for r in rows if r[11]],key=lambda r:-r[11])[:12]
ws.append(['Scenario','Risk score','Cases','Executed','Fail','Why it ranks high']); X.hdr(ws)
for r in top: ws.append([r[0],r[11],r[13],r[14],r[16],'Must story with several rules' if r[8]=='Must' else 'Should story, large or rule-heavy'])
ws.column_dimensions['F'].width=40
wb.save(f'{ROOT10}/R360_P10_TestScenarioCatalog_v1.0.xlsx')
# -------- D10.13 RTM updated
src=R+'/06_Requirements/R360_P06_TraceabilityMatrix_Initial_v1.0.xlsx'; wb=openpyxl.load_workbook(src); ws=wb['RTM']
tcs_by_story={s:[c['id'] for c in cs] for s,cs in byst.items()}
status_of={c['id']:(c['status'],c['status2'],c['defect']) for c in F+N+I}
flow2tc=defaultdict(list)
for c in I:
    for f in re.findall(r'F-\d+',c['flows']): flow2tc[f].append(c['id'])
for c in N: pass
nfr2=defaultdict(list)
for c in N: nfr2[c['nfr']].append(c['id'])
hdrs=['Cases designed','Cases executed','Worst result run 1','Result run 2','Open defects']
for j,h in enumerate(hdrs): ws.cell(1,13+j,h)
X.hdr(ws); out=[]
for r in range(2,ws.max_row+1):
    rid=ws.cell(r,1).value; stories=re.findall(r'US-\d+',str(ws.cell(r,6).value))
    if rid.startswith('NFR'):
        de=NFRD.get(rid,''); tc=list(nfr2.get(rid,[]))
    else:
        de=', '.join(sorted({SCR[s] for s in stories if s in SCR}|{FL[s] for s in stories if s in FL})) or 'Pending: no screen or flow cites this story'
        tc=[t for s in stories for t in tcs_by_story.get(s,[])]
        for f in {FL[s] for s in stories if s in FL}: tc+=flow2tc.get(f,[])
    tc=sorted(set(tc)); ws.cell(r,11,de); ws.cell(r,12,', '.join(tc) if tc else 'None designed (see note)')
    st1=[status_of[t][0] for t in tc]; st2=[status_of[t][1] for t in tc]; ex=[s for s in st1 if s in('Pass','Fail')]
    worst='Fail' if 'Fail' in st1 else ('Pass' if 'Pass' in st1 else ('Blocked' if 'Blocked' in st1 else 'Not run'))
    r2='Fail' if 'Fail' in st2 else ('Pass' if 'Pass' in st2 else ('Blocked' if 'Blocked' in st2 else 'Not run'))
    od=[status_of[t][2] for t in tc if status_of[t][2].startswith('DEF')]; od=[d for d in od if DF.BYID[d][-2].startswith('Open')] if False else od
    openl=[d for d in od if next(v for v in DF.D.values() if v[0]==d)[10].startswith('Open')]
    ws.cell(r,13,len(tc)); ws.cell(r,14,len(ex)); ws.cell(r,15,worst); ws.cell(r,16,r2); ws.cell(r,17,', '.join(sorted(set(openl))))
    out.append((rid,ws.cell(r,2).value,ws.cell(r,4).value,len(tc),len(ex),worst,r2))
n=ws.max_row
for c,wd in zip('KLMNOPQ',[36,60,9,9,12,11,16]): ws.column_dimensions[c].width=wd
cov=wb['Coverage']; wb.remove(cov); cv=wb.create_sheet('Coverage',0)
cv.append(['Updated RTM (D10.13): coverage checks, live formulas over the RTM sheet. Design and test columns were filled in Phase 10.']); cv.append([])
cv.append(['Check','Result','Note']); X.hdr(cv,3)
L=lambda c:f'RTM!{c}2:{c}{n}'
cv.append(['Requirements traced (FR, TR, NFR)',f'=COUNTA({L("A")})','68 in D06.16'])
cv.append(['With a design element',f'=COUNTA({L("A")})-COUNTIF({L("K")},"Pending*")','Derived by the BA from screen headers, flow specifications and the NFR design table; the maker should confirm'])
cv.append(['With at least one test case designed',f'=COUNTIF({L("M")},">0")',''])
cv.append(['With at least one case executed',f'=COUNTIF({L("N")},">0")','Executed = run on the mock-up, rule functions, data or files; not on a real build'])
cv.append(['Must requirements',f'=COUNTIF({L("D")},"Must")',''])
cv.append(['Must requirements with a case executed',f'=COUNTIFS({L("D")},"Must",{L("N")},">0")',''])
cv.append(['Must requirements whose worst executed result is Fail',f'=COUNTIFS({L("D")},"Must",{L("O")},"Fail")',''])
cv.append(['Must requirements with every linked case Pass (run 1)',f'=SUMPRODUCT(({L("D")}="Must")*({L("O")}="Pass"))','Worst result Pass means no linked executed case failed; other cases may be Not run'])
cv.append(['Requirements with no case designed',f'=COUNTIF({L("M")},0)','Won\'t and Could items; see D10.12'])
cv.append(['Requirements with an open defect',f'=COUNTIF({L("Q")},"DEF*")',''])
cv.column_dimensions['A'].width=58; cv.column_dimensions['B'].width=10; cv.column_dimensions['C'].width=90
ab=wb.create_sheet('About',0)
for i,t in enumerate(['D10.13 Requirements Traceability Matrix – Updated','Built from the initial matrix (D06.16). The columns Design element and Test case are now filled; five result columns are added.','A requirement is "covered" when a test case is designed for it and "verified" only when an executed case passes on a real build. Today no requirement is verified on a real build: results come from a mock-up, rule functions and files.',X.ABOUT_FOOT],1): ab.cell(i,1,t)
ab['A1'].font=openpyxl.styles.Font(bold=True,size=13); ab.column_dimensions['A'].width=130
wb.save(f'{ROOT10}/R360_P10_TraceabilityMatrix_Updated_v1.0.xlsx')
json.dump(out,open(ROOT10+'/model/rtm_out.json','w'))
print('rtm rows',len(out),Counter(o[5] for o in out),sum(1 for o in out if o[3]==0))
