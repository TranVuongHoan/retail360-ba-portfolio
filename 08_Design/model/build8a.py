from p8data import *
import openpyxl,json
from openpyxl.styles import Font,PatternFill,Alignment
HF=PatternFill('solid',fgColor='1F3864')
def hdr(ws,r=1):
    for c in ws[r]:c.fill=HF;c.font=Font(bold=True,color='FFFFFF');c.alignment=Alignment(wrap_text=True,vertical='top')
def widths(ws,ws_):
    for i,wd in enumerate(ws_):ws.column_dimensions[openpyxl.utils.get_column_letter(i+1)].width=wd
def wrap(ws):
    for row in ws.iter_rows(min_row=2):
        for c in row:c.alignment=Alignment(wrap_text=True,vertical='top')
P='r360_'
# ================= D08.06 Dataverse schema
wb=openpyxl.Workbook();sm=wb.active;sm.title='Summary'
tb=wb.create_sheet('Tables');tb.append(['Table (logical)','Display name','Source','Description','Owner','Primary name column','Business key (alternate key)','Ownership','Audit on','Why or note']);hdr(tb)
cl=wb.create_sheet('Columns');cl.append(['Table','Column (logical)','Display type','Required','Source attribute type','Lookup target','Choice values','Contains personal data','Validation rule (D04)','Created in Dataverse','Description']);hdr(cl)
ch=wb.create_sheet('Choices');ch.append(['Table','Column','Option label','Option value']);hdr(ch)
rl=wb.create_sheet('Relationships');rl.append(['Parent table','Relationship','Child table','Parent side','Child side','Lookup column on child','Behaviour']);hdr(rl)
for t in TABS:
    pk=[c for c in t['cols'] if 'PK' in c['key']]
    pkn=', '.join(c['name'] for c in pk) if pk else '(surrogate key from Dataverse GUID)'
    own='Organisation-owned' if t['logical'] in('product','location','carrier','supplier','setting','weekly_indicator') else 'User or team owned (business unit)'
    aud='Yes (create, update, delete)' if t['logical'] not in('audit_log',) else 'No (it is the audit store)'
    tb.append([P+t['logical'],t['display'],t['ent'] if not t['added'] else 'Design addition',t['desc'],t['owner'],(pk[0]['name'] if len(pk)==1 else (t['cols'][0]['name'])),pkn,own,aud,t.get('why','Derived from Phase 04 model')])
    for c in t['cols']:
        cl.append([P+t['logical'],P+c['name'] if not c['drop'] else c['name'],c['dv'],c['req'],c['ty'],(P+c['fk'] if c['fk'] and c['fk']!='systemuser' else c['fk'] or ''),', '.join(c.get('opts') or []),'Yes' if c['pii'] else '',c['rules'],'No' if c['drop'] else 'Yes',c['desc']+(' — '+c['note'] if c['note'] else '')])
        for i,o in enumerate(c.get('opts') or []):ch.append([P+t['logical'],P+c['name'],o,100000000+i])
for (p,v,c,a,b,fk) in RELS:
    rl.append([P+p,v,P+c,a,b,P+fk,'Restrict delete (parent cannot be deleted while children exist)'])
widths(tb,[22,16,14,50,8,18,34,26,24,50]);widths(cl,[22,28,18,10,12,22,50,10,12,10,60]);widths(ch,[22,28,30,14]);widths(rl,[22,16,22,10,10,24,50])
for s in (tb,cl,ch,rl):wrap(s);s.freeze_panes='A2'
nt=tb.max_row;nc=cl.max_row;nr=rl.max_row
# import plan
ip=wb.create_sheet('Import plan');ip.append(['Step','Source (synthetic file)','Target table','Method','Transformations','Check']);hdr(ip)
for r in [('1','Location list (stakeholder register, 12 stores + 2 warehouses + online)','r360_location','Power Query in Dataverse dataflow, run once','Trim; map type to STORE, WAREHOUSE or ONLINE; state codes','14 sites + ONLINE = 15 rows'),('2','Product master from POS export','r360_product','Dataflow, scheduled with the hourly export (US-07)','Trim names; ABC class from count history; drop unmatched SKUs to an error list','Row count equals source minus errors'),('3','Opening balance from physical count (US-02)','r360_stock_level and r360_stock_movement (type ADJUSTMENT, reason OPENING)','One-off dataflow after the warehouse count','Negative or blank quantities rejected (VR-11); each row also writes one movement','Sum of movements equals stock level, per site'),('4','POS and web order feed (INT-08)','r360_customer_order, r360_order_line','Scheduled flow; Power Query shaping','Customer details are not copied (RULE-18, NFR-06)','No personal field in the table'),('5','Carrier list','r360_carrier','Manual entry by IT administrator','—','—')]:ip.append(list(r))
widths(ip,[6,50,40,40,60,40]);wrap(ip)
names={P+t['logical'] for t in TABS}
bad=[c for t in TABS for c in t['cols'] if c['fk'] and c['fk']!='systemuser' and P+c['fk'] not in names]
print('bad fk',bad)
sm.append(['Measure','Value']);hdr(sm)
sm.append(['D04 entities (all)',22]);sm.append(['Created as Dataverse tables from D04',f'=COUNTIFS(Tables!C2:C{nt},"ENT-*")'])
sm.append(['Native Dataverse tables used instead (users, roles)',2]);sm.append(['Deferred by CR-02 / OPT-03',2])
sm.append(['Design additions (not in D04)',f'=COUNTIF(Tables!C2:C{nt},"Design addition")'])
sm.append(['Tables in the design',f'=COUNTA(Tables!A2:A{nt})'])
sm.append(['Columns in the design (excluding system columns)',f'=COUNTIF(Columns!J2:J{nc},"Yes")'])
sm.append(['Source columns not created (customer link)',f'=COUNTIF(Columns!J2:J{nc},"No")'])
sm.append(['Choice columns',f'=COUNTIF(Columns!C2:C{nc},"Choice")'])
sm.append(['Lookup columns',f'=COUNTIF(Columns!C2:C{nc},"Lookup*")'])
sm.append(['Relationships',f'=COUNTA(Relationships!A2:A{nr})'])
sm.append(['Columns holding personal data (flagged in D04)',f'=COUNTIF(Columns!H2:H{nc},"Yes")'])
sm.append(['Check: 22 D04 entities = created + native + deferred','=IF(B3+B4+B5=22,"check OK","MISMATCH")'])
sm.append(['Check: lookups whose target is not a table in the design (script)',len(bad)]) if False else None
sm.append(['Check: no customer personal data; only the supplier order email (business contact) is flagged',f'=IF(AND(COUNTIFS(Columns!H2:H{nc},"Yes",Columns!J2:J{nc},"Yes",Columns!A2:A{nc},"<>r360_supplier")=0,COUNTIFS(Columns!H2:H{nc},"Yes",Columns!J2:J{nc},"Yes")=1),"check OK","Review personal data")'])
sm.append([]);sm.append(['Dataverse adds standard columns (owner, created on, modified on, status) to every table; they are not counted here. All names are design names; nothing was created in a tenant.'])
sm.append(['Check: lookups whose target is not a table in the design (script)',len(bad)])
widths(sm,[64,22]);wrap(sm)
wb.save(f'{ROOT8}/R360_P08_DataverseSchema_v1.0.xlsx')
# personal data columns kept?
pers=[(t['logical'],c['name']) for t in TABS for c in t['cols'] if c['pii'] and not c['drop']]
print('personal cols',pers)
json.dump({'tables':{t['logical']:[c['name'] for c in t['cols'] if not c['drop']] for t in TABS}},open('schema.json','w'))
