from p8data import *
import openpyxl
from openpyxl.styles import Font,PatternFill,Alignment
HF=PatternFill('solid',fgColor='1F3864')
def hdr(ws,r=1):
    for c in ws[r]:c.fill=HF;c.font=Font(bold=True,color='FFFFFF');c.alignment=Alignment(wrap_text=True,vertical='top')
P='r360_'
T=[t['logical'] for t in TABS]
R=[('SR-01','Store associate','ROL-01'),('SR-02','Store manager','ROL-02'),('SR-03','Warehouse picker/packer','ROL-03'),('SR-04','Warehouse supervisor','ROL-04'),('SR-05','Customer Service agent','ROL-05'),('SR-06','Customer Service manager','ROL-06'),('SR-07','Procurement officer/manager','ROL-07'),('SR-08','Finance approver','ROL-08'),('SR-09','Product owner','ROL-09'),('SR-10','IT administrator','ROL-10'),('SR-11','Executive viewer','ROL-11'),('SR-12','Security and compliance reviewer','ST-16 (added)')]
# access: role -> table -> (C,R,W,D) with - U B O  (None, User, Business unit, Organisation)
A={r[0]:{t:['-','-','-','-'] for t in T} for r in R}
def s(role,tabs,c='-',r='-',w='-',d='-'):
    for t in tabs.split():A[role][t]=[c,r,w,d]
ALLREAD='product location carrier supplier setting'
for role in A:s(role,ALLREAD if role!='SR-11' else 'product location',r='O')
for role in ['SR-01','SR-02','SR-03','SR-04','SR-05','SR-06','SR-09','SR-10']:s(role,'stock_level',r='O')
s('SR-07','stock_level',r='O');s('SR-08','stock_level',r='O');s('SR-12','stock_level',r='O')
# stock movement: append-only
for role,cc,rr in [('SR-01','B','B'),('SR-02','B','B'),('SR-03','B','B'),('SR-04','B','B'),('SR-09','-','O'),('SR-10','-','O'),('SR-12','-','O')]:s(role,'stock_movement',c=cc,r=rr)
for role,cc,rr,ww in [('SR-01','B','B','-'),('SR-02','B','B','B'),('SR-03','B','B','-'),('SR-04','B','B','B'),('SR-09','-','O','-'),('SR-10','-','O','-'),('SR-12','-','O','-')]:s(role,'stock_count',c=cc,r=rr,w=ww)
for role,rr,ww in [('SR-01','O','B'),('SR-02','O','B'),('SR-03','B','B'),('SR-04','B','B'),('SR-05','O','-'),('SR-06','O','-'),('SR-09','O','-'),('SR-10','O','-'),('SR-12','O','-')]:
    s(role,'customer_order order_line',r=rr,w=ww)
s('SR-05','customer_order',r='O');s('SR-06','customer_order',r='O')
for role,cc,rr,ww in [('SR-03','B','B','B'),('SR-04','B','B','B'),('SR-02','-','O','-'),('SR-05','-','O','-'),('SR-06','-','O','-'),('SR-09','-','O','-'),('SR-10','-','O','-'),('SR-12','-','O','-')]:s(role,'shipment',c=cc,r=rr,w=ww)
for role,cc,rr,ww in [('SR-02','B','O','B'),('SR-04','B','O','B'),('SR-03','-','B','-'),('SR-09','-','O','-'),('SR-10','-','O','-')]:s(role,'stock_transfer',c=cc,r=rr,w=ww)
for role,cc,rr,ww in [('SR-01','B','O','-'),('SR-03','B','O','-'),('SR-04','B','O','B'),('SR-02','B','O','B'),('SR-05','-','O','-'),('SR-06','-','O','-'),('SR-09','-','O','-'),('SR-10','-','O','-'),('SR-12','-','O','-')]:s(role,'exception_record',c=cc,r=rr,w=ww)
for role,rr in [('SR-04','O'),('SR-05','O'),('SR-06','O'),('SR-09','O'),('SR-10','O'),('SR-12','O')]:s(role,'notification',r=rr)
for role,cc,rr,ww in [('SR-01','B','B','B'),('SR-05','O','O','O'),('SR-06','O','O','O'),('SR-02','-','B','-'),('SR-09','-','O','-'),('SR-10','-','O','-'),('SR-12','-','O','-')]:s(role,'return_request',c=cc,r=rr,w=ww)
for role,cc,rr in [('SR-01','B','B'),('SR-05','O','O'),('SR-06','O','O'),('SR-09','-','O'),('SR-12','-','O')]:s(role,'return_step',c=cc,r=rr)
for role,cc,rr in [('SR-05','O','O'),('SR-06','O','O'),('SR-08','-','O'),('SR-09','-','O'),('SR-12','-','O'),('SR-10','-','O')]:s(role,'refund',c=cc,r=rr)
for role,cc,rr,ww in [('SR-02','B','U','U'),('SR-04','B','U','U'),('SR-07','O','O','O'),('SR-08','-','O','-'),('SR-09','-','O','-'),('SR-12','-','O','-'),('SR-10','-','O','-'),('SR-03','B','U','U'),('SR-01','B','U','U'),('SR-05','B','U','U')]:s(role,'purchase_request',c=cc,r=rr,w=ww)
for role,rr,ww in [('SR-07','O','U'),('SR-08','O','U'),('SR-09','O','-'),('SR-12','O','-'),('SR-10','O','-'),('SR-02','U','-'),('SR-04','U','-')]:s(role,'approval',r=rr,w=ww)
for role in ['SR-09','SR-10','SR-12','SR-08']:s(role,'audit_log',r='O')
for role,rr in [('SR-02','B'),('SR-04','B'),('SR-06','O'),('SR-08','O'),('SR-09','O'),('SR-11','O'),('SR-10','O')]:s(role,'weekly_indicator',r=rr)
for role in ['SR-09','SR-10']:s(role,'setting',c='O',r='O',w='O')
s('SR-10','product location carrier supplier',c='O',r='O',w='O')
s('SR-07','supplier',c='O',r='O',w='O');s('SR-09','product',c='-',r='O',w='O')
wb=openpyxl.Workbook();sm=wb.active;sm.title='Summary'
rs=wb.create_sheet('Roles');rs.append(['Security role','Name','From (D02.14 / stakeholder)','Users (D02.14)','Stories served','Notes']);hdr(rs)
USERS={r[0]:r[2] for r in ROLES}
STORIES={'SR-01':'US-01, 03, 17, 22, 27','SR-02':'US-01, 06, 22, 38, 43','SR-03':'US-11, 12, 17','SR-04':'US-02, 04, 10, 13, 18, 20','SR-05':'US-15, 21, 27, 28, 29','SR-06':'US-31, 33','SR-07':'US-23, 24','SR-08':'US-24, 31','SR-09':'US-33, 46, 16','SR-10':'US-07, 35, 36','SR-11':'US-33','SR-12':'US-36'}
NOTES={'SR-12':'Added in design: the security officer in US-36 is not a D02.14 role. Read-only.','SR-10':'Cannot approve, refund or release; sees audit.','SR-01':'Writes stock only through movements and counts at own site.'}
for sr,nm,src in R:rs.append([sr,nm,src,USERS.get(src,'n/a (new)'),STORIES[sr],NOTES.get(sr,'')])
rs.append(['SR-13','Flow service account','Application user','1 (non-human)','US-07, 10, 19, 25, 36','Writes stock levels, notifications, indicators and audit; no interactive sign-in'])
mx=wb.create_sheet('Matrix');mx.append(['Role','Role name','Table','Create','Read','Write','Delete','Note']);hdr(mx)
NOTE={('audit_log'):'Append-only: no user may write or delete (NFR-07); entries created by flows',('stock_level'):'No user write: changes only through movements (US-04); service account updates',('stock_movement'):'Append-only; corrections are new movements',('refund'):'Create needs a completed check (business rule BR-DV-02); above the limit goes to SR-06 (US-31)'}
for sr,nm,_ in R:
    for t in T:
        a=A[sr][t]
        mx.append([sr,nm,P+t]+a+[NOTE.get(t,'')])
n=mx.max_row
for row in mx.iter_rows(min_row=2):
    for c in row[3:7]:c.alignment=Alignment(horizontal='center')
for i,wd in enumerate([8,28,24,9,9,9,9,70]):mx.column_dimensions[openpyxl.utils.get_column_letter(i+1)].width=wd
for i,wd in enumerate([10,30,24,14,30,60]):rs.column_dimensions[openpyxl.utils.get_column_letter(i+1)].width=wd
mx.freeze_panes='D2'
sc=wb.create_sheet('Scope key');sc.append(['Code','Meaning']);hdr(sc)
for a,b in [('-','No access'),('U','User: only records the user owns'),('B','Business unit: records of the user\'s own site (store or warehouse)'),('O','Organisation: all records')]:sc.append([a,b])
sc.append([]);sc.append(['Business units','HQ (head office), one unit per store (12), one per warehouse (2). Orders and counts are owned by the site that created them.'])
sc.append(['Teams','Process owner teams from D03.13 get shared access to exceptions and returns at their site; deputies are team members (US-39).'])
sc.append(['Row sharing','Used only for temporary cover (relief cover, US-44); logged by the audit flow.'])
sc.column_dimensions['A'].width=18;sc.column_dimensions['B'].width=110
sm.append(['Check','Result']);hdr(sm)
M=f'Matrix!$C$2:$C${n}'
def cnt(tab,col,crit):return f'COUNTIFS(Matrix!$C$2:$C${n},"{P}{tab}",Matrix!${col}$2:${col}${n},"{crit}")'
sm.append(['Roles defined (SR-01 to SR-12 plus service account SR-13)',f'=COUNTA(Roles!A2:A{rs.max_row})'])
sm.append(['Tables covered',f'=SUMPRODUCT(1/COUNTIF({M},{M}))'])
sm.append(['Rows in matrix',f'=COUNTA(Matrix!A2:A{n})'])
sm.append(['Rule: no user role can Write or Delete audit_log (NFR-07)',f'=IF({cnt("audit_log","F","<>-")}+{cnt("audit_log","G","<>-")}+{cnt("audit_log","D","<>-")}=0,"check OK","BREACH")'])
sm.append(['Rule: no user role can Write or Delete stock_movement (append-only)',f'=IF({cnt("stock_movement","F","<>-")}+{cnt("stock_movement","G","<>-")}=0,"check OK","BREACH")'])
sm.append(['Rule: no user role can Write stock_level (US-04: movements only)',f'=IF({cnt("stock_level","F","<>-")}+{cnt("stock_level","D","<>-")}=0,"check OK","BREACH")'])
sm.append(['Rule: no user role has Delete on any table',f'=IF(COUNTIF(Matrix!G2:G{n},"<>-")=0,"check OK","BREACH")'])
sm.append(['Rule: refunds can be created only by SR-05 and SR-06',f'=IF(COUNTIFS(Matrix!C2:C{n},"{P}refund",Matrix!D2:D{n},"<>-")=2,"check OK","BREACH")'])
sm.append(['Rule: approvals can be written only by SR-07 and SR-08, own records only',f'=IF(AND(COUNTIFS(Matrix!C2:C{n},"{P}approval",Matrix!F2:F{n},"U")=2,COUNTIFS(Matrix!C2:C{n},"{P}approval",Matrix!F2:F{n},"<>-")=2),"check OK","BREACH")'])
sm.append(['Rule: stock lookup across sites: Read is organisation-wide for every role except the executive viewer (US-01)',f'=IF(COUNTIFS(Matrix!C2:C{n},"{P}stock_level",Matrix!E2:E{n},"O")=11,"check OK","CHECK")'])
sm.append(['Rule: no role has Organisation-scope Write on customer orders',f'=IF(COUNTIFS(Matrix!C2:C{n},"{P}customer_order",Matrix!F2:F{n},"O")=0,"check OK","BREACH")'])
sm.append(['Check: every Create-capable role has a Read on the same table (counts of exceptions, expect 0)',f'=SUMPRODUCT((Matrix!D2:D{n}<>"-")*(Matrix!E2:E{n}="-"))'])
sm.append([]);sm.append(['Honest limits: roles and scopes are design proposals traced to stories; nobody has confirmed them (ISS-16). Dataverse privilege names (Append, Append To, Assign, Share) are left at defaults for the pilot and to be reviewed by the Solution Architect. Not tested in a tenant.'])
sm.column_dimensions['A'].width=90;sm.column_dimensions['B'].width=18
for r in sm.iter_rows(min_row=2):
    for c in r:c.alignment=Alignment(wrap_text=True,vertical='top')
wb.save(f'{ROOT8}/R360_P08_SecurityRoleMatrix_v1.0.xlsx')
import json;json.dump(A,open('matrix.json','w'))
print(len(R),n)
