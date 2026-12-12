from p6lib import *
import openpyxl,re
from openpyxl.styles import Font,PatternFill,Alignment
from openpyxl.utils import get_column_letter
from collections import Counter
WON="Won't"
inv=chk['invest']
# ---------- D06.13 Change request form
CR=[
('CR-01','Move Gate G3 from 18 Sep to 2 Oct 2026','Schedule','Tom Whitfield (ST-04)','14 Sep 2026','Phases 06 and 07 hold 35 deliverables; G2 itself moved from 28 Aug to 11 Sep. Eighteen days are not enough for both phases with checks.','Roadmap P06, P07, G3. No cost change. Build sprints are not affected: they wait for the evidence check (about 9 Nov) anyway.','Low. A shorter window would force thinner checks.','Approved (role-played Steering, 18 Sep 2026)','D06.14, Master Roadmap v1.0'),
('CR-02','Defer customer record, chatbot, integration and analytics to OPT-03','Scope','Daniel Nguyen (ST-02)','14 Sep 2026','DEC-08 commits OPT-01 and OPT-02 only; M-05, the rest of M-06 and INT-10 are OPT-03 scope.','BR-12; FR-43 to FR-46; EP-09, EP-10; US-41, US-42 (26 points). Recorded, not built.','Low. Benefits of those modules are not in the staged NPV.','Approved (role-played, follows DEC-08)','D06.06, D06.08'),
('CR-03','Raise four use case priorities and one more','Priority','Aisha Karim (ST-05)','15 Sep 2026','D04.13 drafts classed UC-07, 09, 12, 14 as Should and UC-15 as Could; DEC-08 conditions and the approval clock need them.','FR-03, FR-30, FR-24, FR-36 to Must; FR-41 to Should. About 21 more points in Must (US-03, 22, 27, 33, 46).','Medium. Raises Must share (RSK-21).','Approved (role-played, Product Owner)','D06.07 section 4'),
('CR-04','Fall back to twice-daily stock refresh if the hourly export is not proven','Technical','Vikram Desai (ST-12)','15 Sep 2026','ASM-03 is unproven; the FR-02 hourly refresh depends on it.','FR-02, NFR-03, US-07; the 4 h release measure is less precise with twice-daily data.','Medium. Stock lag raises short picks.','Raised; decision at the evidence check, about 9 Nov 2026','D06.14'),
]
t=head('ChangeRequestForm','Change Request Form','D06.13','Change management · Change request · Impact analysis · Approval')
t+="## 1. Blank form\n"+tbl(['Field','Content'],[('CR ID','CR-nn, next free number'),('Title','One line'),('Type','Schedule, Scope, Priority, Technical, Rule value, Emergency'),('Raised by / date','Name and ST- ID; date'),('Reason','What problem the change solves, with evidence'),('Items affected','IDs of requirements, stories, rules, deliverables'),('Impact','Time, cost (compare AUD 140,000 envelope), quality, risk, benefits (D05.09)'),('Freeze check','Does it touch live operations between 17 Nov 2026 and 31 Jan 2027? (RULE-19)'),('Options','Do nothing, as proposed, alternative'),('Recommendation','Lead BA'),('Decision body','Per D06.01 section 8'),('Decision / date / conditions','Approved, rejected, deferred; date; conditions'),('Baseline effect','New versions and log entries (D06.15)')])
t+="\n## 2. Completed forms\n> Forms are filled from this phase's own work. Approvals are role-played.\n"
for c in CR:
    t+=f"\n### {c[0]} — {c[1]}\n"+tbl(['Field','Content'],[('Type',c[2]),('Raised by / date',f'{c[3]}, {c[4]}'),('Reason',c[5]),('Items affected and impact',c[6]),('Risk',c[7]),('Freeze check','No live change. Build work is not live (RULE-19 respected).' if c[0]!='CR-04' else 'No live change until the pilot; go-live about April 2027.'),('Decision',c[8]),('Recorded in',c[9])])
w('R360_P06_ChangeRequestForm_v1.0.md',t)
# ---------- D06.14 register
t=head('ChangeRegister','Change Register','D06.14','Change register · Status tracking · Impact')
t+=tbl(['CR','Title','Type','Raised','Affected','Status','Decision date','Decided by','Baseline effect'],[(c[0],c[1],c[2],c[4],c[6][:70]+'…' if len(c[6])>70 else c[6],c[8].split(' (')[0],{'CR-01':'18 Sep 2026','CR-02':'18 Sep 2026','CR-03':'18 Sep 2026','CR-04':'about 9 Nov 2026'}[c[0]],{'CR-01':'Steering (role-played)','CR-02':'Sponsor (role-played)','CR-03':'Product Owner (role-played)','CR-04':'Steering at evidence check'}[c[0]],{'CR-01':'Roadmap v1.0 updated','CR-02':'Catalog v1.0 marks items Won\'t','CR-03':'Matrix v1.0','CR-04':'None yet; FR-02 wording unchanged'}[c[0]]) for c in CR])
t+="\nStatus count: 3 Approved, 1 Raised. No change has been rejected. No change was needed during the freeze.\n"
w('R360_P06_ChangeRegister_v1.0.md',t)
# ---------- D06.15 log
LOG=[
('LOG-01','14 Sep','Draft v0.1 of FR and NFR created','All','Pre-baseline',''),
('LOG-02','15 Sep','FR-15 and FR-35 lowered from Must to Should; US-16 and US-32 follow','FR-15, FR-35, US-16, US-32','Pre-baseline','Not on a DEC-08 indicator; a process workaround exists'),
('LOG-03','15 Sep','RULE-02 "within the next working period" replaced by 4 trading hours and 12 hours at weekends','RULE-02','Pre-baseline','Vague word; now measurable'),
('LOG-04','16 Sep','FR-21 extended: call task when the customer has no email or phone','FR-21, US-19','Pre-baseline','Conflict C2 (D06.17)'),
('LOG-05','16 Sep','NFR-07 now says audit entries hold IDs, not customer contact details','NFR-07','Pre-baseline','Conflict C5'),
('LOG-06','16 Sep','FR-16 and US-13 raised from Should to Must','FR-16, US-13','Pre-baseline','UC-06 was Must in D04.13'),
('LOG-07','16 Sep','US-33 split into US-33 and US-46','US-33, US-46','Pre-baseline','INVEST: too large, four dependencies'),
('LOG-08','16 Sep','Second scenario added to US-11, US-15, US-38, US-39; call-task scenario added to US-19','US-11, 15, 19, 38, 39','Pre-baseline','Testable'),
('LOG-09','16 Sep','New stories US-43, US-44, US-45 for TR-02, TR-05, TR-06','TR-02, 05, 06','Pre-baseline','Coverage check: three transition requirements had no story'),
('LOG-10','17 Sep','FR-36 and US-46 extended with weekly active users','FR-36, US-46, AC-46.1','Pre-baseline','Walk-through against DEC-08: the adoption indicator was missing'),
('LOG-11','18 Sep','CR-01, CR-02, CR-03 approved (role-played); CR-04 raised','CR-01..04','Change request','D06.14'),
('LOG-12','18 Sep','Requirements baseline v1.0 declared (role-played sign-off)','All','Baseline','D06.18'),
]
t=head('ChangeLog','Change Log','D06.15','Change log · Version history · Baseline')
t+="> Edits before baseline did not need a change request but are logged so the history is not lost. From LOG-12 onward every edit needs a CR.\n\n"
t+=tbl(['Log','Date (2026)','Change','Items','Control','Reason'],LOG)
t+="\n## Version history\n"+tbl(['Version','Date','Content'],[('v0.1','14 Sep','Draft requirement set'),('v0.9','17 Sep','After checks and walk-through; ready for sign-off'),('v1.0','18 Sep','Baseline (role-played sign-off)')])
w('R360_P06_ChangeLog_v1.0.md',t)
# ---------- D06.16 RTM
NP={'NFR-01':'BR-02','NFR-02':'BR-02','NFR-03':'BR-01','NFR-04':'BR-11','NFR-05':'BR-08','NFR-06':'BR-08','NFR-07':'BR-08','NFR-08':'BR-10','NFR-09':'BR-10','NFR-10':'BR-10','NFR-11':'BR-09','NFR-12':'BR-11','NFR-13':'BR-04','NFR-14':'BR-11','NFR-15':'BR-07','NFR-16':'BR-03'}
story_of={};
for u in US:
    for x in u[5]:story_of.setdefault(x,[]).append(u[0])
acs={};
for a in AC:acs.setdefault(a[1],[]).append(a[0])
def ids(s,pat):return ', '.join(sorted(set(re.findall(pat,s)),key=lambda x:(len(x),x)))
rows=[]
def add(rid,typ,parent,pr,src,rules,ver):
    st=story_of.get(rid,[])
    a=[x for s in st for x in acs.get(s,[])]
    ep=sorted({usd[s][1] for s in st})
    rows.append((rid,typ,parent,pr,', '.join(ep) or '—',', '.join(st) or '—',', '.join(a) or '—',ids(src,r'(?:UC|PRC|ENT|VR|INT|KPI|TB|ASM|RSK|DEC|CAP|FR|RULE)-\d+|D\d\d\.\d\d|FND|POPIT|L\d') or '—',rules or '—',ver,'Pending (Phase 08)','Pending (Phase 10)'))
for f in FR:add(f[0],'FR',f[4].split(';')[0].split(',')[0].strip(),f[3],f[4],f[5],f[6])
for t_ in TR:add(t_[0],'TR',t_[3].split(';')[0].split(',')[0].strip(),t_[2],t_[3],'',t_[4])
for n in NFR:add(n[0],'NFR',NP[n[0]],n[4],n[5],'',n[6])
wb=openpyxl.Workbook();ws=wb.active;ws.title='RTM'
H=['Requirement','Type','Business req.','Priority','Epic','Stories','Acceptance criteria','Upstream trace (UC, PRC, ENT, VR, INT, D-docs, ...)','Rules','Verification','Design element','Test case']
ws.append(H)
HF=PatternFill('solid',fgColor='1F3864')
for c in ws[1]:c.fill=HF;c.font=Font(bold=True,color='FFFFFF');c.alignment=Alignment(wrap_text=True,vertical='top')
for r in rows:ws.append([x for x in r[:10]]+list(r[10:]))
for i,wd in enumerate([11,6,12,9,9,18,26,34,16,13,18,16],1):ws.column_dimensions[get_column_letter(i)].width=wd
for row in ws.iter_rows(min_row=2):
    for c in row:c.alignment=Alignment(wrap_text=True,vertical='top')
ws.freeze_panes='B2'
N=len(rows)+1
cv=wb.create_sheet('Coverage',0)
cv['A1']='Initial RTM (D06.16): coverage checks (live formulas). Design and test columns are filled in Phases 08 and 10.';cv['A1'].font=Font(bold=True)
cv.append([]);cv.append(['Check','Result','Expected'])
for c in cv[3]:c.fill=HF;c.font=Font(bold=True,color='FFFFFF')
R=lambda col:f'RTM!${col}$2:${col}${N}'
chk_rows=[('Requirements traced (FR, TR, NFR)',f'=COUNTA({R("A")})',f'{len(rows)}'),
('Must requirements without a business requirement',f'=COUNTIFS({R("D")},"Must",{R("C")},"")','0'),
('Must FR or TR without a story',f'=COUNTIFS({R("D")},"Must",{R("B")},"<>NFR",{R("F")},"—")','0'),
('Must FR or TR without acceptance criteria',f'=COUNTIFS({R("D")},"Must",{R("B")},"<>NFR",{R("G")},"—")','0'),
("Won't items with a story (should be recorded only)",f'=COUNTIFS({R("D")},"{WON}",{R("F")},"<>—")','2 (US-41, US-42 as placeholders)'),
('Should or Could FR/TR without a story',f'=COUNTIFS({R("D")},"Should",{R("B")},"<>NFR",{R("F")},"—")+COUNTIFS({R("D")},"Could",{R("B")},"<>NFR",{R("F")},"—")','1 (FR-38, Could)'),
('NFR without a story (verified directly)',f'=COUNTIFS({R("B")},"NFR",{R("F")},"—")','14 (cross-cutting quality items, verified directly)'),
('Requirements with no upstream trace',f'=COUNTIFS({R("H")},"—")','9: new in Phase 06, explained in D06.17')]
for r in chk_rows:cv.append(list(r))
cv.column_dimensions['A'].width=58;cv.column_dimensions['B'].width=12;cv.column_dimensions['C'].width=34
cv.append([]);cv.append(['Business requirement','Linked FR/TR/NFR (count)']);
for c in cv[cv.max_row]:c.fill=HF;c.font=Font(bold=True,color='FFFFFF')
for b in BR:
    r=cv.max_row+1;cv.cell(r,1,b[0]);cv.cell(r,2,f'=COUNTIFS({R("C")},A{r})')
wb.save(f'{ROOT}/R360_P06_TraceabilityMatrix_Initial_v1.0.xlsx')
print('rtm rows',len(rows))
