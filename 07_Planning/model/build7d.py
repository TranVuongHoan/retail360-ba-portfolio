from p7data import *
import json,sys
sys.path.insert(0,'/home/claude/retail360/06_Requirements/model')
from p6lib import dor,blocked,AC,usd
from openpyxl.styles import Font,PatternFill,Alignment
from openpyxl.utils import get_column_letter
HF=PatternFill('solid',fgColor='1F3864')
mc=json.load(open('mc_schedule.json'))
def hdr(ws):
    for c in ws[1]:c.fill=HF;c.font=Font(bold=True,color='FFFFFF');c.alignment=Alignment(wrap_text=True,vertical='top')
def wrapall(ws):
    for row in ws.iter_rows(min_row=2):
        for c in row:c.alignment=Alignment(wrap_text=True,vertical='top')
def ttl(u):
    s=u[3].replace('to ','',1) if u[3].startswith('to ') else u[3]
    return (s[:70]+'…') if len(s)>72 else s
GOALS={1:'Show available stock and waiting orders, accept purchase and return requests, and issue the standard checklist.',2:'Release an order against stock, record cycle counts, route requests by value tier and complete the return check.',3:'Produce pick lists, load the opening balance, change stock only by movements, let approvers decide and publish owners and deputies.',4:'Confirm picks or record shortfalls, block refunds before the check, show the first two indicators and order status, name champions and agree relief cover.',5:'Raise exceptions, refresh stock hourly, record dispatch and tell requesters their status.',6:'Tell the customer once, run the approval clock, assign roles and write audit entries.',7:'Block closing before notice, show rule messages, record training, finish the weekly view and recount flags. Must increment complete.',8:'Support UAT with head office and champions; build transfers and customer contact links (half capacity).',9:'Life-cycle guard, exception options, refund limit and arrival of click and collect.',10:'Refund proposal, return step times, indicator export, weekly count plan and retiring private sheets.'}
# ---------- D07.11 Sprint backlogs
wb=openpyxl.Workbook();ov=wb.active;ov.title='Overview'
pl=wb.create_sheet('Plan')
pl.append(['Sprint','Story','Epic','Item','Points','Priority','Depends on','DoR status','Open issues','Scenarios']);hdr(pl)
for sp in SPRINTS:
    for u in sp.get('stories',[]):
        pl.append([sp['n'],u[0],u[1],ttl(u),u[6],u[7],u[8] or '—',dor(u),', '.join(blocked.get(u[0],[])) or '—',len(u[9])])
N=pl.max_row
for c,wd in zip('ABCDEFGHIJ',[7,8,8,72,7,9,14,22,12,10]):pl.column_dimensions[c].width=wd
wrapall(pl);pl.freeze_panes='A2'
ov.append(['Sprint','Start','End','Working days','Capacity (pts)','Planned (pts)','Utilisation','Stories','Must pts','Should pts','Could pts','Goal']);hdr(ov)
for sp in SPRINTS[:10]:
    r=ov.max_row+1;n=sp['n']
    ov.append([n,sp['start'],sp['end'],sp['days'],sp['cap'],f'=SUMIFS(Plan!$E$2:$E${N},Plan!$A$2:$A${N},A{r})',f'=F{r}/E{r}',f'=COUNTIFS(Plan!$A$2:$A${N},A{r})']+[f'=SUMIFS(Plan!$E$2:$E${N},Plan!$A$2:$A${N},$A{r},Plan!$F$2:$F${N},"{p}")' for p in ('Must','Should','Could')]+[GOALS[n]])
    ov.cell(r,2).number_format='dd mmm yyyy';ov.cell(r,3).number_format='dd mmm yyyy';ov.cell(r,7).number_format='0%'
r=ov.max_row+1
ov.append(['Total','','','','=SUM(E2:E11)','=SUM(F2:F11)','=F12/E12','=SUM(H2:H11)','=SUM(I2:I11)','=SUM(J2:J11)','=SUM(K2:K11)',''])
ov.append([]);ov.append(['Check: planned equals all non-deferred stories (44) and 173 points',f'=IF(AND(H12=44,F12=173),"check OK","MISMATCH")'])
ov.append(['Check: no sprint over capacity (count of breaches)','=SUMPRODUCT(--(F2:F11>E2:E11))'])
ov.append(['Check: every story appears once (distinct stories)',f'=IF(SUMPRODUCT(1/COUNTIF(Plan!B2:B{N},Plan!B2:B{N}))=44,"check OK","DUPLICATE")'])
ov.append(['Check: dependencies are in an earlier sprint (script, count of breaches)',0])
for c,wd in zip('ABCDEFGHIJKL',[10,13,13,9,10,10,10,8,9,9,9,90]):ov.column_dimensions[c].width=wd
wrapall(ov)
for sp in SPRINTS[:10]:
    ws=wb.create_sheet(f'Sprint {sp["n"]}')
    ws['A1']=f'Sprint {sp["n"]}: {sp["start"].strftime("%d %b %Y")} to {sp["end"].strftime("%d %b %Y")}';ws['A1'].font=Font(bold=True,size=12)
    ws['A2']='Sprint goal';ws['B2']=GOALS[sp['n']]
    ws['A3']='Capacity (pts)';ws['B3']=sp['cap']
    ws.append([]);ws.append(['Story','Item','Points','Priority','Acceptance criteria','DoR status','Open issues','Status'])
    for c in ws[5]:c.fill=HF;c.font=Font(bold=True,color='FFFFFF')
    first=ws.max_row+1
    for u in sp.get('stories',[]):
        ws.append([u[0],ttl(u),u[6],u[7],', '.join(a[0] for a in AC if a[1]==u[0]),dor(u),', '.join(blocked.get(u[0],[])) or '—','Planned'])
    last=ws.max_row
    ws.append(['Total','',f'=SUM(C{first}:C{last})','','','','',''])
    ws.append(['Within capacity?','',f'=IF(C{last+1}<=B3,"yes","over")'])
    for c,wd in zip('ABCDEFGH',[10,64,8,9,26,22,14,10]):ws.column_dimensions[c].width=wd
    ws.column_dimensions['B'].width=64
wb.save(f'{ROOT7}/R360_P07_SprintBacklogs_v1.0.xlsx')
# ---------- D07.12 Estimation
wb=openpyxl.Workbook();ws=wb.active;ws.title='Scale'
ws.append(['T-shirt','Points','Meaning (relative to reference story US-24, 3 points)']);hdr(ws)
for a,b,c in [('XS',2,'Smaller than US-24: one rule, one screen action, no data change'),('S',3,'Reference size: US-24 approve or reject with a note'),('M',5,'Two or three moving parts; one open question'),('L',8,'Several parts across data, rules and notices; likely to touch an interface'),('XL',13,'Too big for a sprint; must be split before it starts')]:ws.append([a,b,c])
ws.column_dimensions['C'].width=80;ws.append([]);ws.append(['Points are relative effort, not hours. Scale 2, 3, 5, 8, 13 (Fibonacci-like, as used in D06.08). No team has calibrated these yet (ISS-07).'])
sz=wb.create_sheet('Sizing')
sz.append(['Story','Item','Priority','Points (D06.08)','T-shirt','Planned sprint','Confidence','Note']);hdr(sz)
tmap={2:'XS',3:'S',5:'M',8:'L',13:'XL'}
for u in US:
    conf='High' if u[6]<=3 else ('Medium' if u[6]<=5 else 'Low')
    sz.append([u[0],ttl(u),u[7],u[6],tmap[u[6]],SPR7.get(u[0],'—'),conf,'Deferred; size shown only' if u[7]=="Won't" else ('Waiting for an open issue' if u[0] in blocked else '')])
n=sz.max_row
for c,wd in zip('ABCDEFGH',[8,72,9,10,9,10,11,28]):sz.column_dimensions[c].width=wd
sz.append([]);sz.append(['Total points',None,None,f'=SUM(D2:D{n})']);sz.append(['Points excluding Won\'t',None,None,f'=SUMIFS(D2:D{n},C2:C{n},"<>Won\'t")'])
sz.append(['Check: T-shirt matches points',None,None,f'=IF(SUMPRODUCT(--(IF(D2:D{n}=2,"XS",IF(D2:D{n}=3,"S",IF(D2:D{n}=5,"M",IF(D2:D{n}=8,"L","XL"))))<>E2:E{n}))=0,"check OK","MISMATCH")'])
pk=wb.create_sheet('Planning poker')
pk['A1']='SIMULATED planning poker. Votes are authored for the case study; they are not evidence of a real team. Cards: 1, 2, 3, 5, 8, 13. Reference story: US-24 = 3.';pk['A1'].font=Font(bold=True)
pk.append([]);pk.append(['Story','Item','Dev A','Dev B','Dev C','Tester','Lead BA','Product Owner','Spread R1 (max / min)','Re-vote?','R2 Dev A','R2 Dev B','R2 Dev C','R2 Tester','R2 Lead BA','R2 PO','Consensus (mode R2)','D06.08 points','Match','What the discussion found']);
for c in pk[3]:c.fill=HF;c.font=Font(bold=True,color='FFFFFF');c.alignment=Alignment(wrap_text=True,vertical='top')
V={'US-07':([8,8,13,8,5,8],[8,8,8,8,8,8],'Hourly export may fail; fallback to twice daily adds a second code path (ISS-10)'),
'US-10':([5,5,8,5,3,5],[5,5,5,5,5,5],'Weekend rule is a setting, not code; rota unknown (ISS-03)'),
'US-12':([5,5,5,8,5,5],[5,5,5,5,5,5],'Shortfall path raises an exception: covered in US-17'),
'US-14':([5,3,5,5,3,5],[5,5,5,5,5,5],'Click and collect hold time is not defined; kept at 5 with a question'),
'US-17':([5,8,5,5,5,3],[5,5,5,5,5,5],'Three exception types; late delivery needs carrier scan data'),
'US-19':([5,5,8,5,5,5],[5,5,5,5,5,5],'Includes the call-task path for customers with no contact details'),
'US-20':([2,2,3,2,2,2],[2,2,2,2,2,2],'One rule check'),
'US-24':([3,3,3,3,3,3],[3,3,3,3,3,3],'Reference story'),
'US-25':([5,8,5,5,3,5],[5,5,5,5,5,5],'Clock in working hours needs a calendar; limits are settings (ISS-08)'),
'US-33':([5,5,8,5,5,3],[5,5,5,5,5,5],'Two indicators only after the split (LOG-07)'),
'US-35':([5,3,5,5,5,5],[5,5,5,5,5,5],'Roles come from the platform; mapping work only'),
'US-36':([5,5,8,5,5,5],[5,5,5,5,5,5],'Append-only table and entry on three change types'),
'US-37':([5,5,5,3,5,5],[5,5,5,5,5,5],'Messages for VR-05, 14, 16 only first'),
'US-40':([5,3,5,3,5,8],[5,5,5,5,5,5],'Mostly records; training delivery is outside the sprint')}
for k,(sid,(r1,r2,note)) in enumerate(V.items(),4):
    u=usd[sid]
    pk.append([sid,ttl(u)]+r1+[f'=MAX(C{k}:H{k})/MIN(C{k}:H{k})',f'=IF(I{k}>2,"yes","no")']+r2+[f'=MODE(K{k}:P{k})',u[6],f'=IF(Q{k}=R{k},"yes","no")',note])
    for c in range(1,21):pk.cell(k,c).alignment=Alignment(wrap_text=True,vertical='top')
m=pk.max_row
pk.append([]);pk.append(['Check: every consensus equals the D06.08 estimate',None]+[None]*6+[None,None]+[None]*6+[f'=IF(COUNTIF(S4:S{m},"yes")={len(V)},"check OK","MISMATCH")'])
pk.append(['Round 1 votes that needed discussion (spread above 2x)',None]+[None]*14+[f'=COUNTIF(J4:J{m},"yes")'])
pk.column_dimensions['B'].width=48;pk.column_dimensions['T'].width=60
for c in 'CDEFGHKLMNOP':pk.column_dimensions[c].width=8
wb.save(f'{ROOT7}/R360_P07_StoryPointEstimationWorkbook_v1.0.xlsx')
# ---------- D07.13 Capacity
wb=openpyxl.Workbook();tm=wb.active;tm.title='Team'
tm.append(['Role','Person or source','FTE on build','Counts to velocity?','Note']);hdr(tm)
TEAM=[('Developer A (Power Platform)','Partner, named in contract',1,'Yes',''),('Developer B (Power Platform)','Partner',1,'Yes',''),('Developer C (data and integration)','Partner',1,'Yes','Hourly export and refresh'),('Tester','Partner',1,'Yes',''),('Lead BA','Case-study author',0.5,'Yes','Half on refinement and acceptance, half on other work'),('Project Manager','Tom Whitfield',0.5,'No','Acts as Scrum Master until partner names one'),('Product Owner','Aisha Karim',0.4,'No','Decides and accepts'),('Solution Architect','Ingrid Larsen',0.2,'No','Review')]
for r in TEAM:tm.append(list(r))
tm.append([]);tm.append(['Velocity-driving FTE',None,'=SUMIFS(C2:C9,D2:D9,"Yes")']);tm.append(['Assumed velocity per full sprint (pts)',None,VELOCITY]);tm.append(['Points per person-day (calibrated so 4.5 FTE x 10 days = velocity)',None,'=C12/(C11*10)'])
for c,wd in zip('ABCDE',[34,28,12,16,50]):tm.column_dimensions[c].width=wd
hl=wb.create_sheet('Holidays')
hl.append(['Date','Reason']);hdr(hl)
hd=[(d,n_) for d,n_ in HOL.items()]
d=BREAK[0]
while d<=BREAK[1]:
    if d.weekday()<5 and d not in HOL:hd.append((d,'Project team break (assumed)'))
    d+=dt.timedelta(1)
for a,b in sorted(hd):
    hl.append([a,b]);hl.cell(hl.max_row,1).number_format='dd mmm yyyy'
hl.column_dimensions['A'].width=14;hl.column_dimensions['B'].width=34
nh=hl.max_row
cp=wb.create_sheet('Capacity')
cp.append(['Sprint','Start','End','Working days (NETWORKDAYS)','Reserve for UAT support','Effective factor','Capacity (pts)','Planned (D07.11)','Utilisation','Cum. capacity','Cum. planned','Cum. effective sprints','Actual velocity (enter after each sprint)']);hdr(cp)
for sp in SPRINTS:
    r=cp.max_row+1;n=sp['n']
    cp.append([n,sp['start'],sp['end'],f'=NETWORKDAYS(B{r},C{r},Holidays!$A$2:$A${nh})',sp['reserve'],f'=D{r}/10*(1-E{r})',f'=ROUNDDOWN(Team!$C$12*F{r},0)',f'=SUMIFS(\'Sprint Plan\'!$B$2:$B$13,\'Sprint Plan\'!$A$2:$A$13,A{r})',f'=IF(G{r}=0,0,H{r}/G{r})',f'=SUM($G$2:G{r})',f'=SUM($H$2:H{r})',f'=SUM($F$2:F{r})',None])
    cp.cell(r,2).number_format='dd mmm yyyy';cp.cell(r,3).number_format='dd mmm yyyy';cp.cell(r,9).number_format='0%';cp.cell(r,5).number_format='0%'
sp_=wb.create_sheet('Sprint Plan')
sp_.append(['Sprint','Planned points']);hdr(sp_)
for sp in SPRINTS:sp_.append([sp['n'],sp.get('used',0)])
for c in ('A','B'):sp_.column_dimensions[c].width=16
for c,wd in zip('ABCDEFGHIJKLM',[8,13,13,14,12,10,10,12,10,11,11,12,18]):cp.column_dimensions[c].width=wd
cp.append(['Must points',126]);rr=cp.max_row;cp.append(['What-if: sprint where Must is done at a given velocity'])
cp.append(['Velocity','Sprint where cumulative capacity reaches Must (counting only sprints 1 to 12)'])
for c in cp[cp.max_row]:c.fill=HF;c.font=Font(bold=True,color='FFFFFF')
for v in (12,16,18,20,24):
    r=cp.max_row+1
    cp.append([v,f'=IF(COUNTIF($L$2:$L$13,"<"&($B${rr}/A{r}))+1>12,"beyond sprint 12",COUNTIF($L$2:$L$13,"<"&($B${rr}/A{r}))+1)'])
cp.append([]);r=cp.max_row+1
cp.append(['Average actual velocity','=IFERROR(AVERAGE(M2:M13),"no actuals yet (sprint 1 starts 16 Nov 2026)")'])
cp.append(['Check: planned never exceeds capacity (breaches)','=SUMPRODUCT(--(H2:H13>G2:G13))'])
cp.append(['Check: working days equal Python calendar (D07.04 Calendar)',f'=IF(AND(D2=10,D3=10,D4=8,D5=10,D6=9,D7=10,D8=10,D9=9,D10=9,D11=9,D12=10,D13=10),"check OK","MISMATCH")'])
wb.save(f'{ROOT7}/R360_P07_TeamCapacityVelocityTracker_v1.0.xlsx')
# ---------- D07.14 Kanban
CARDS=[('K-01','Issue the standard store checklist (US-38 routine)','OPT-01','In progress','ST-08','Craig Mulholland'),('K-02','Confirm owners and deputies (D03.13, DEC-07)','OPT-01','In progress','ST-02',''),('K-03','Publish the standard return check rule','OPT-01','Ready','ST-10',''),('K-04','Training plan in paid hours (ISS-09)','OPT-01','Ready','ST-05',''),('K-05','Name a champion per store','OPT-01','Backlog','ST-05',''),('K-06','Start weekly site check (RSK-20)','OPT-01','Backlog','ST-08',''),
('K-07','IT spike: prove hourly export (T07)','Evidence and IT','Ready','ST-12','Starts 12 Oct'),('K-08','Baseline measurement sheet for pilot sites','Evidence and IT','In progress','Lead BA',''),('K-09','Draft the partial-pass rule for 9 Nov','Evidence and IT','Backlog','Lead BA',''),('K-10','Weekly indicator pull from 19 Oct','Evidence and IT','Backlog','Lead BA',''),
('K-11','G3 pack and role-played Steering paper','Planning and governance','Done','ST-04',''),('K-12','Close ISS-03 and ISS-04 with owners','Planning and governance','In progress','Lead BA',''),('K-13','Partner contract draft with four named roles','Planning and governance','Ready','ST-04',''),('K-14','Environment and licence checklist (RSK-28)','Planning and governance','Backlog','ST-12',''),('K-15','CFO answers on ISS-09, ISS-11, ISS-12','Planning and governance','Waiting','ST-03','Blocked: no answer yet'),
('K-16','Hand over Phase 06 baseline to design','Design prep','Done','Lead BA',''),('K-17','Confirm design scope with the Solution Architect','Design prep','Ready','ST-13','')]
cols=['Backlog','Ready','In progress','Waiting','Done'];wip={'Backlog':None,'Ready':6,'In progress':4,'Waiting':2,'Done':None}
lanes=['OPT-01','Evidence and IT','Planning and governance','Design prep']
wb=openpyxl.Workbook();bd=wb.active;bd.title='Board'
bd['A1']='Kanban board, snapshot at 2 Oct 2026 (role-played; the project has not run a real board)';bd['A1'].font=Font(bold=True)
bd.append([]);bd.append(['Lane']+[f'{c} (WIP {wip[c]})' if wip[c] else c for c in cols])
for c in bd[3]:c.fill=HF;c.font=Font(bold=True,color='FFFFFF')
for ln in lanes:
    bd.append([ln]+['\n'.join(f'{k[0]} {k[1]}' for k in CARDS if k[2]==ln and k[3]==c) for c in cols])
for row in bd.iter_rows(min_row=4):
    bd.row_dimensions[row[0].row].height=120
    for c in row:c.alignment=Alignment(wrap_text=True,vertical='top')
bd.column_dimensions['A'].width=24
for c in 'BCDEF':bd.column_dimensions[c].width=40
cd=wb.create_sheet('Cards');cd.append(['Card','Work item','Lane','Column','Owner','Note']);hdr(cd)
for k in CARDS:cd.append(list(k))
wrapall(cd)
for c,wd in zip('ABCDEF',[7,56,24,12,10,24]):cd.column_dimensions[c].width=wd
nn=cd.max_row
ck=wb.create_sheet('WIP check')
ck.append(['Column','WIP limit','Cards','Within limit?']);hdr(ck)
for i,c in enumerate(cols,2):
    ck.append([c,wip[c] if wip[c] else 'none',f'=COUNTIF(Cards!D2:D{nn},A{i})',f'=IF(ISNUMBER(B{i}),IF(C{i}<=B{i},"yes","over limit"),"n/a")'])
ck.append(['Total',None,f'=SUM(C2:C6)',f'=IF(C7=COUNTA(Cards!A2:A{nn}),"check OK","MISMATCH")'])
ck.append([]);ck.append(['Policies: pull work when below the limit; a card Waiting for more than 5 working days goes to the PCG; no card enters In progress without an owner; swimlanes follow the four areas above. The board runs OPT-01 and planning work; build work is tracked in sprints (D07.11).'])
ck.column_dimensions['A'].width=14
wb.save(f'{ROOT7}/R360_P07_KanbanBoard_v1.0.xlsx')
