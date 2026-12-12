import json, openpyxl
from collections import Counter
from openpyxl.styles import Font,PatternFill,Alignment
from openpyxl.formatting.rule import CellIsRule
from p11data import *
from ready11 import READY
import sys; sys.path.insert(0,'/home/claude/retail360/10_Testing_UAT/model')
from xl10 import sheet, about, hdr, L
re=json.load(open(M11+'/rehearsal1.json'))
FOOTX='Fictional case study. All data is synthetic; rehearsals, go/no-go meetings and sign-offs are simulated or not yet held. AI use: see README, “How AI was used”.'
# ---------------- D11.10 readiness checklist
wb=openpyxl.Workbook()
ws=about(wb,'About',['D11.10 — Deployment Readiness Checklist','R360_P11_DeploymentReadinessChecklist_v1.0 · '+DATE11+' · Evidence type: Actual (status as found today) · Owner: Lead BA',
'Purpose: one list of what must be true before the pilot (15 March 2027) and what is true today. It feeds the Go/No-go Decision Record (D11.11).',
'Status values: Met (evidence exists) · Partly (written but not tested or approved) · Not met (a decision or work is missing and known) · Not started.',
'Today the pilot is 94 days away. Nearly everything is still open because no build exists; that is expected at this point and is why this is a checklist, not a verdict. Statuses are set from the registers and phase documents named in the Evidence column.',
'The Summary sheet counts the statuses live. The five G6 conditions in the release plan are marked in the Gate sheet column.',
ABOUT_FOOT if (ABOUT_FOOT:=FOOTX) else ''])
rows=[list(r) for r in READY]
for r in rows:
    if r[4] in('Not met','Not started') and r[0] in('R-27',): pass
sh=sheet(wb,'Checklist',['ID','Category','Item','Requirement source','Status','Evidence today','Owner','Due'],rows,[7,13,60,22,12,60,24,18])
n=len(rows)+1
for txt,color in [('Met','C6EFCE'),('Partly','FFEB9C'),('Not met','FFC7CE'),('Not started','D9D9D9')]:
    sh.conditional_formatting.add(f'E2:E{n}',CellIsRule(operator='equal',formula=[f'"{txt}"'],fill=PatternFill('solid',bgColor=color,fgColor=color)))
s=wb.create_sheet('Summary')
s.append(['Category','Items','Met','Partly','Not met','Not started','% met']); hdr(s)
cats=[]
for r in READY:
    if r[1] not in cats: cats.append(r[1])
for i,c in enumerate(cats,2):
    s.append([c,f'=COUNTIF(Checklist!$B$2:$B${n},A{i})']+[f'=COUNTIFS(Checklist!$B$2:$B${n},$A{i},Checklist!$E$2:$E${n},"{st}")' for st in ['Met','Partly','Not met','Not started']]+[f'=C{i}/B{i}'])
t=len(cats)+2
s.append(['Total']+[f'=SUM({c}2:{c}{t-1})' for c in 'BCDEF']+[f'=C{t}/B{t}'])
s.append([]);s.append(['Check: all items counted',f'=IF(B{t}=COUNTA(Checklist!A2:A{n}),"check OK","MISMATCH")'])
s.append(['Check: statuses add up',f'=IF(C{t}+D{t}+E{t}+F{t}=B{t},"check OK","MISMATCH")'])
s.append([]);
s.append(['G6 conditions from the release plan (D07.10 section 3)'])
g=[('UAT exit','R-02'),('Security sign-off','R-05'),('Training records for pilot users','R-24'),('Support roster','R-28'),('Rollback ready','R-30')]
s.append(['Condition','Checklist item','Status']);hdr(s,s.max_row)
for nm,i in g:
    s.append([nm,i,f'=INDEX(Checklist!$E$2:$E${n},MATCH(B{s.max_row+1},Checklist!$A$2:$A${n},0))'])
s.append(['G6 conditions met',None,f'=COUNTIF(C{s.max_row-4}:C{s.max_row},"Met")&" of 5"'])
for c,wd in zip('ABCDEFG',[52,16,10,10,10,12,10]): s.column_dimensions[c].width=wd
for r in s.iter_rows(min_row=2,max_row=t):
    r[6].number_format='0%'
wb.save(ROOT11+'/R360_P11_DeploymentReadinessChecklist_v1.0.xlsx')
json.dump(dict(items=len(READY),**{k:sum(1 for r in READY if r[4]==k) for k in ['Met','Partly','Not met','Not started']}),open(M11+'/ready_out.json','w'))
print('D11.10',Counter(r[4] for r in READY))
