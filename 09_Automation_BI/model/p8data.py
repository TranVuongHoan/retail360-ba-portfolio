"""Phase 08 single source: Dataverse schema derived from the Phase 04 model (p4model), plus roles and interfaces."""
import p4model as m
import datetime as dt, sys
sys.path.insert(0,'/home/claude/retail360/06_Requirements/model')
ROOT8='/home/claude/retail360/08_Design'
DATE8='6 November 2026'
FOOT='\n\n---\n> **Fictional case study.** Retail360 is an invented retailer. All figures are synthetic; meetings, walkthroughs and sign-offs are simulated or role-played. No Microsoft tenant, Power Apps Studio or Dataverse environment was used: designs and prototypes are specifications and HTML mock-ups. AI use: see README, “How AI was used”.'
def head(code,title,deliv,applied,ev='Design-only'):
    return f"# {deliv} — {title}\n\n`R360_P08_{code}_v1.0`\n**Date:** {DATE8} · **Evidence type:** {ev} · **Owner:** Lead BA\n\n> `[Applied knowledge: {applied}]`\n\n"
def tbl(h,rows):
    e=lambda x:str(x).replace('|','/').replace('\n',' ')
    return '| '+' | '.join(h)+' |\n|'+'|'.join(['---']*len(h))+'|\n'+'\n'.join('| '+' | '.join(e(c) for c in r)+' |' for r in rows)+'\n'
def w(name,txt):
    open(f'{ROOT8}/{name}','w').write(txt+(FOOT if 'Fictional case study' not in txt else ''));print('wrote',name,len(txt))
# ---- scope: which D04 entities become Dataverse tables for OPT-01/02 (DEC-08)
IN_SCOPE={'location','product','stock_level','stock_movement','stock_count','customer_order','order_line','carrier','shipment','stock_transfer','exception_record','return_request','refund','supplier','purchase_request','approval','notification','audit_log'}
# system-provided in Dataverse (not created): app_user -> systemuser, role -> security role
NATIVE={'app_user':'System user (systemuser)','role':'Security role (role)'}
# deferred by CR-02 / OPT-03
DEFERRED={'customer':'US-41 customer record deferred (CR-02); contact data stays in the web platform (NFR-06, RULE-18)','customer_contact':'FR-23 Should; contact history stays in the current service tool until OPT-03'}
# design additions not in D04 (design changes DC-01..03)
ADDED=[
 dict(t='setting',name='Setting',desc='Tier limits, clock limits, tolerances and refund limits as data, not code (NFR-13)',cols=[('setting_key','str(40)','N','UQ','Setting name, e.g. APPROVAL_TIER_1_LIMIT','','',''),('setting_value','str(60)','N','','Value as text; typed by the app','','',''),('unit','str(12)','Y','','AUD, hours, percent, units','','',''),('status','str(12)','N','','PROPOSED or CONFIRMED (owner confirmed)','','',''),('owner_note','str(120)','Y','','Who confirms it','','','')],why='NFR-13; RULE-05, 06, 12; ISS-03 to ISS-10 values unconfirmed'),
 dict(t='weekly_indicator',name='WeeklyIndicator',desc='One row per indicator, site and week, written by a scheduled flow',cols=[('week_start','date','N','','Monday of the week','','',''),('location_id','str(10)','Y','FK:location','Site, or null for company-wide','','',''),('indicator_code','str(20)','N','','COUNT_ACC, RELEASE_4H, RETURN_CHECK, APPROVAL_H, WISMO, WAU','','',''),('numerator','dec(12,2)','Y','','Numerator','','',''),('denominator','dec(12,2)','Y','','Denominator','','',''),('value','dec(12,4)','Y','','Result','','','')],why='US-33, US-46, FR-36 (adoption indicator); avoids heavy live calculation'),
 dict(t='return_step',name='ReturnStep',desc='Time-stamped step of a return (requested, checked, decided, refunded)',cols=[('return_id','str(12)','N','FK:return_request','Return','','',''),('step_code','str(12)','N','','REQUESTED, CHECKED, DECIDED, REFUNDED, REJECTED','','',''),('step_ts','ts','N','','When','','',''),('done_by','int','Y','FK:app_user','Who','','','')],why='US-32 (Should); also feeds the return check rate'),
]
def dvtype(t):
    if t.startswith('str'):return 'Text'
    if t=='int':return 'Whole number'
    if t.startswith('dec'):return 'Currency' if False else 'Decimal'
    if t=='bool':return 'Yes/No'
    if t=='ts':return 'Date and time'
    if t=='date':return 'Date only'
    return t
def inlist(s):
    s=s.strip()
    if s.startswith('IN ('):return [x.strip().strip("'") for x in s[4:-1].split(',')]
    return None
def build():
    """Return list of tables: dict(logical, display, ent, desc, owner, cols=[dict]) and relationships."""
    tabs=[];keep=set()
    for e in m.E:
        if e['t'] not in IN_SCOPE:continue
        keep.add(e['t'])
    for e in m.E:
        if e['t'] not in IN_SCOPE:continue
        cols=[]
        for a in e['attrs']:
            n,ty,nul,key,desc,src,pii,rules=a
            fk=None
            if key.startswith('PK') and 'FK' not in key and ',' not in key:role='Business ID (alternate key)'
            else:role=''
            for k in key.split(','):
                if k.startswith('FK:'):fk=k[3:]
            if fk in DEFERRED or (fk=='customer'):
                cols.append(dict(name=n,dv='(not created)',req='',note='Customer table deferred (CR-02); not stored in Dataverse',ent=e['t'],drop=True,pii=pii,rules=rules,src=src,desc=desc,key=key,fk=None,nul=nul,ty=ty));continue
            if fk in NATIVE:
                cols.append(dict(name=n,dv='Lookup to systemuser',req=('Required' if nul=='N' else 'Optional'),note='Native user table',ent=e['t'],drop=False,pii=pii,rules=rules,src=src,desc=desc,key=key,fk='systemuser',nul=nul,ty=ty));continue
            ch=m.CHECKS.get((e['t'],n))
            opts=inlist(ch) if ch else None
            dv='Choice' if opts else dvtype(ty)
            if fk and fk in IN_SCOPE:dv='Lookup'
            cols.append(dict(name=n,dv=dv,req=('Required' if nul=='N' else 'Optional'),note=role,ent=e['t'],drop=False,pii=pii,rules=rules,src=src,desc=desc,key=key,fk=fk if fk in IN_SCOPE else None,nul=nul,ty=ty,opts=opts,chk=ch))
        tabs.append(dict(logical=e['t'],display=e['name'],ent=e['id'],desc=e['desc'],owner=e['owner'],cols=cols,added=False))
    for a in ADDED:
        cols=[]
        for c in a['cols']:
            n,ty,nul,key,desc,src,pii,rules=c;fk=None
            for k in key.split(','):
                if k.startswith('FK:'):fk=k[3:]
            nat=fk in NATIVE
            dv='Lookup' if fk and not nat else ('Lookup to systemuser' if nat else dvtype(ty))
            cols.append(dict(name=n,dv=dv,req=('Required' if nul=='N' else 'Optional'),note='',ent=a['t'],drop=False,pii=pii,rules=rules,src=src,desc=desc,key=key,fk=('systemuser' if nat else fk),nul=nul,ty=ty,opts=None,chk=None))
        tabs.append(dict(logical=a['t'],display=a['name'],ent='DC',desc=a['desc'],owner='ST-05',cols=cols,added=True,why=a['why']))
    names={t['logical'] for t in tabs}
    rels=[]
    for (p,verb,c,card1,card2,fkc) in m.REL:
        if p in names and c in names:rels.append((p,verb,c,card1,card2,fkc))
    for a in ADDED:
        for c in a['cols']:
            if c[3].startswith('FK:') and c[3][3:] in names:rels.append((c[3][3:],'has',a['t'],'1','0..N',c[0]))
    return tabs,rels
TABS,RELS=build()
# ---- roles (ROL-01..12 from D02.14); customer is external and not a user
ROLES=[('ROL-01','Store associate',85),('ROL-02','Store manager',12),('ROL-03','Warehouse picker/packer',22),('ROL-04','Warehouse supervisor',4),('ROL-05','Customer Service agent',12),('ROL-06','Customer Service manager',1),('ROL-07','Procurement officer/manager',3),('ROL-08','Finance approver (CFO/COO)',2),('ROL-09','Product owner (Omnichannel)',1),('ROL-10','IT administrator',4),('ROL-11','Executive viewer',5)]
if __name__=='__main__':
    print(len(TABS),'tables',sum(len(t['cols']) for t in TABS),'cols',len(RELS),'rels')
    for t in TABS:print(t['logical'],len(t['cols']),sum(1 for c in t['cols'] if c['drop']))
    print(sum(r[2] for r in ROLES))
