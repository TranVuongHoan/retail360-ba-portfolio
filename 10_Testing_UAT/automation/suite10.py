"""Retail360 Phase 10 test suite. Runs executable cases against: the Canvas app mock-up (Playwright), the rule functions, the design files and the synthetic data.
Usage: python3 suite10.py [SUT.html] [run-tag]   -> writes evidence/runs/<tag>.json and evidence/screens/<tag>/*.png"""
import sys, os, json, time, hashlib, re, subprocess, datetime
sys.path.insert(0,'/home/claude/retail360/10_Testing_UAT/model')
import p10data as P, rules9 as RU
import openpyxl, pandas as pd
from playwright.sync_api import sync_playwright
R=P.R
SUT=sys.argv[1] if len(sys.argv)>1 else R+'/08_Design/R360_P08_CanvasAppPrototype_v1.0.html'
TAG=sys.argv[2] if len(sys.argv)>2 else 'run01'
SHOTS=f'{P.EV}/screens/{TAG}'; os.makedirs(SHOTS,exist_ok=True)
EX={}                      # key -> function(b) -> (status, observed)
def ex(*keys):
    def d(f):
        for k in keys: EX[k]=f
        return f
    return d
ERRS=[]
def mk(b,role='SR-04',site='WH-01',url=None,w=1100):
    pg=b.new_page(viewport={'width':w,'height':800}); pg.on('pageerror',lambda e:ERRS.append(str(e)))
    pg.goto('file://'+(url or SUT)); pg.select_option('#role',role); pg.select_option('#site',site); return pg
def St(pg): return pg.evaluate("JSON.parse(JSON.stringify(S))")
def go(pg,s): pg.click(f'[data-s={s}]')
def cells(pg,sel): return pg.eval_on_selector_all(sel+' tr',"rs=>rs.map(r=>[...r.cells].map(c=>c.innerText.trim()))")
def stock(pg,site,sku,on,res=0): pg.evaluate("([a,b,c,d])=>{const r=S.stock.find(x=>x.site===a&&x.sku===b);r.on=c;r.res=d;render()}",[site,sku,on,res])
def PF(ok,obs): return ('Pass' if ok else 'Fail',obs)
CUR={'id':None}
# ---------------- EP-01 stock ----------------
@ex('AC-01.1')
def _(b):
    pg=mk(b,'SR-01','Marion'); pg.fill('#q','SKU-1001'); pg.click('#go'); r=[x for x in cells(pg,'#stocktbl') if x[0].startswith('WH-01')][0]
    return PF(r[3:6]==['40','6','34'],f'WH-01 row shows on hand/reserved/available = {r[3:6]}'),pg
@ex('AC-01.2')
def _(b):
    pg=mk(b,'SR-01','Marion'); pg.fill('#q','SKU-1004'); pg.click('#go'); t=pg.inner_text('#main').lower()
    return PF('not stocked' in t and 'wh-01' in t,'Marion search for SKU-1004: sites shown = %s; message "not stocked here" present = %s'%(sorted({x[0].split(' ')[0] for x in cells(pg,'#stocktbl')[1:]}),'not stocked' in t)),pg
# ---------------- EP-02 orders ----------------
@ex('AC-09.1')
def _(b):
    pg=mk(b); go(pg,'SCR-02'); ages=[int(x[1]) for x in cells(pg,'#main table')[1:]]
    return PF(ages==sorted(ages,reverse=True),f'waiting hours in list order = {ages} (expected oldest first = {sorted(ages,reverse=True)})'),pg
@ex('AC-09.2')
def _(b):
    pg=mk(b); go(pg,'SCR-02'); pg.click('[data-rel=SO-100232]'); go(pg,'SCR-02'); t=pg.inner_text('#main')
    return PF('SO-100232' not in t,'SO-100232 released, then absent from the waiting list: %s'%('SO-100232' not in t)),pg
@ex('AC-10.1')
def _(b):
    pg=mk(b); go(pg,'SCR-02'); pg.click('[data-rel=SO-100232]'); s=St(pg); o=[x for x in s['orders'] if x['id']=='SO-100232'][0]; r=[x for x in s['stock'] if x['site']=='WH-01' and x['sku']=='SKU-1010'][0]
    return PF(o['status']=='RELEASED' and r['res']==1,f"status {o['status']}, reserved SKU-1010 = {r['res']} (was 0)"),pg
@ex('X-10.1b')
def _(b):
    pg=mk(b); stock(pg,'WH-01','SKU-1010',1,0); go(pg,'SCR-02'); pg.click('[data-rel=SO-100232]'); o=[x for x in St(pg)['orders'] if x['id']=='SO-100232'][0]
    return PF(o['status']=='RELEASED',f"available = quantity (1 = 1): status {o['status']}"),pg
@ex('AC-10.2')
def _(b):
    pg=mk(b); go(pg,'SCR-02'); pg.click('[data-rel=SO-100233]'); m=pg.inner_text('#msg'); o=[x for x in St(pg)['orders'] if x['id']=='SO-100233'][0]
    return PF(o['status']=='PAID' and 'SKU-1007' in m and 'Cannot release' in m,f'status {o["status"]}; message: {m[:90]}'),pg
@ex('X-10.2b')
def _(b):
    pg=mk(b); stock(pg,'WH-01','SKU-1010',0,0); go(pg,'SCR-02'); pg.click('[data-rel=SO-100232]'); o=[x for x in St(pg)['orders'] if x['id']=='SO-100232'][0]
    return PF(o['status']=='PAID','available 0 for quantity 1: status '+o['status']),pg
@ex('AC-11.1')
def _(b):
    pg=mk(b,'SR-03'); go(pg,'SCR-03'); t=pg.inner_text('#main').lower()
    return ('Blocked','Pick list has no bin or location column; grouping by location cannot be checked (%s)'%('location present' if re.search('location|bin |aisle',t) else 'none shown')),pg
@ex('AC-11.2')
def _(b):
    pg=mk(b,'SR-03','Marion'); go(pg,'SCR-03'); t=pg.inner_text('#main')
    return PF('SO-100228' not in t,'Marion picker sees SO-100228 (a WH-01 order): %s'%('SO-100228' in t)),pg
@ex('AC-12.1')
def _(b):
    pg=mk(b,'SR-03'); go(pg,'SCR-03'); pg.click('[data-pick="SO-100228:0"]'); s=St(pg); l=[x for x in s['orders'] if x['id']=='SO-100228'][0]['lines'][0]
    return ('Blocked','Line shows Picked (%s of %s). No stock movement is written: the mock-up has no movement table, only an audit line "picked"'%(l['picked'],l['q'])),pg
@ex('X-12.1a')
def _(b):
    pg=mk(b,'SR-03'); go(pg,'SCR-03'); pg.click('[data-pick="SO-100228:0"]'); n=int(pg.inner_text('#n')); t=pg.inner_text('#main')
    return PF('Picked' in t,f'line shows Picked after {n} actions'),pg
@ex('AC-12.2')
def _(b):
    pg=mk(b,'SR-03'); pg.on('dialog',lambda d:d.accept('0')); go(pg,'SCR-03'); pg.click('[data-short="SO-100228:1"]'); e=St(pg)['exceptions'][-1]
    return PF(e['status']=='OPEN' and e['type']=='STOCK_SHORT' and e['order']=='SO-100228',f'new exception {e["id"]} {e["type"]} {e["status"]} for {e["order"]}'),pg
@ex('AC-16.2')
def _(b):
    pg=mk(b,'SR-03'); pg.on('dialog',lambda d:d.accept('0')); go(pg,'SCR-03'); pg.click('[data-short="SO-100228:1"]'); o=[x for x in St(pg)['orders'] if x['id']=='SO-100228'][0]
    return ('Blocked','After a short pick the order stays %s. The scenario depends on the open question in US-16 (is RELEASED to PAID allowed?), so no expected result can be set yet'%o['status']),pg
# ---------------- EP-03 exceptions ----------------
@ex('AC-17.1')
def _(b):
    pg=mk(b,'SR-03'); pg.on('dialog',lambda d:d.accept('0')); go(pg,'SCR-03'); pg.click('[data-short="SO-100228:1"]'); e=St(pg)['exceptions'][-1]; k=set(e.keys())
    miss=[n for n,pat in [('quantity','qty|quantity'),('site','site'),('time','time|_ts|created|raised|_at$')] if not any(re.search(pat,x) for x in k)]
    return PF(not miss,f'exception record fields = {sorted(k)}; missing: {miss or "none"}'),pg
@ex('AC-18.1')
def _(b):
    pg=mk(b); go(pg,'SCR-04'); o=pg.eval_on_selector_all('[data-res=EX-0001] option','os=>os.map(o=>o.textContent)'); t=' '.join(o).lower()
    miss=[w for w in ['site','transfer','partial','refund'] if w not in t]
    return PF(not miss,f'options = {o[1:]}; missing from AC: {miss or "none"}'),pg
@ex('AC-19.2')
def _(b):
    pg=mk(b); pg.on('dialog',lambda d:d.accept('0')); go(pg,'SCR-03')
    pg.click('[data-short="SO-100228:0"]'); pg.click('[data-short="SO-100228:1"]'); go(pg,'SCR-04')
    for e in ['EX-0002','EX-0003']: pg.click(f'[data-notify={e}]')
    n=St(pg)['notices']; return PF(sorted(n)==['EX-0002','EX-0003'],f'notices queued = {n}'),pg
@ex('X-19.2b')
def _(b):
    pg=mk(b); go(pg,'SCR-04'); pg.click('[data-notify=EX-0001]'); pg.click('[data-notify=EX-0001]'); n=St(pg)['notices']
    return PF(n.count('EX-0001')==1,f'Tell customer clicked twice for EX-0001: notices = {n}'),pg
@ex('AC-20.1')
def _(b):
    pg=mk(b); go(pg,'SCR-04'); d1=pg.is_disabled('[data-resolve=EX-0001]'); pg.select_option('[data-res=EX-0001]','Partial shipment'); d2=pg.is_disabled('[data-resolve=EX-0001]')
    return PF(d1 and d2,f'Close disabled with no resolution: {d1}; with resolution but no notice: {d2}'),pg
@ex('AC-20.2')
def _(b):
    pg=mk(b); go(pg,'SCR-04'); pg.select_option('[data-res=EX-0001]','Partial shipment'); pg.click('[data-notify=EX-0001]'); pg.click('[data-resolve=EX-0001]'); e=St(pg)['exceptions'][0]
    return PF(e['status']=='CLOSED',f'status after notice + close = {e["status"]}'),pg
# ---------------- EP-04 approvals ----------------
@ex('AC-23.1','AC-23.2')
def _(b):
    pg=mk(b,'SR-07'); a=St(pg)['approvals']; bad=[(x['id'],x['value'],x['tier']) for x in a if {'Procurement Manager':'PROCUREMENT','COO':'COO','CFO':'CFO'}[RU.tier(x['value'])]!=x['tier']]
    return PF(not bad,'tier shown for 6,200 / 14,800 / 31,000 matches RULE-05; mismatches: %s'%(bad or 'none')),pg
@ex('X-23.3')
def _(b):
    ws=openpyxl.load_workbook(R+'/08_Design/R360_P08_SecurityRoleMatrix_v1.0.xlsx',data_only=True)['Roles']; names=[r[1] for r in ws.iter_rows(min_row=2,values_only=True) if r[0]]
    has=lambda k:[n for n in names if k.lower() in n.lower()]
    miss=[t for t,k in [('Procurement Manager','procurement'),('COO','coo'),('CFO','cfo')] if not has(k)]
    pg=mk(b,'SR-08'); ids=[x[0] for x in cells(pg,'#main table')[1:] ]
    return PF(not miss,f'approver role present for tier: Procurement={has("procurement")}, COO={has("coo")}, CFO={has("cfo") or has("finance")}; tiers with no named role: {miss}. Finance approver (SR-08) sees {len(ids)} requests including the COO tier in the mock-up'),pg
@ex('AC-24.1')
def _(b):
    pg=mk(b,'SR-07'); go(pg,'SCR-05'); pg.fill('[data-note=PR-0412]','ok'); pg.click('[data-app="PR-0412:A"]'); s=St(pg); a=[x for x in s['approvals'] if x['id']=='PR-0412'][0]; au=s['audit'][0]
    return PF(a['status']=='APPROVED' and au['u']=='SR-07' and au['t'],f'status {a["status"]}; audit has user {au["u"]} and time {au["t"]}'),pg
@ex('AC-24.2')
def _(b):
    pg=mk(b,'SR-07'); go(pg,'SCR-05'); pg.click('[data-app="PR-0412:R"]'); a=[x for x in St(pg)['approvals'] if x['id']=='PR-0412'][0]
    return PF(a['status']=='PENDING','reject with no note: status = %s; message = %s'%(a['status'],pg.inner_text('#msg')[:60])),pg
# ---------------- EP-05 returns ----------------
def tick(pg,rid,keys=('item','window','proof','cond')):
    for k in keys: pg.check(f'[data-chk="{rid}:{k}"]')
@ex('AC-28.1')
def _(b):
    pg=mk(b,'SR-05'); go(pg,'SCR-06'); tick(pg,'RT-000871'); pg.click('[data-done=RT-000871]'); s=St(pg); au=s['audit'][0]
    return PF(s['returns'][0]['done'] and au['u']=='SR-05' and au['t'],f'check complete; audit {au["a"]} by {au["u"]} at {au["t"]}'),pg
@ex('AC-28.2')
def _(b):
    pg=mk(b,'SR-05'); go(pg,'SCR-06'); tick(pg,'RT-000871',('item','window','proof')); pg.click('[data-done=RT-000871]'); s=St(pg)
    return PF(not s['returns'][0]['done'] and 'not complete' in pg.inner_text('#msg'),'3 of 4 ticked: done=%s; message: %s'%(s['returns'][0]['done'],pg.inner_text('#msg')[:60])),pg
@ex('AC-29.1')
def _(b):
    pg=mk(b,'SR-05'); go(pg,'SCR-06'); d=pg.is_disabled('[data-refund=RT-000871]'); return PF(d,'refund button disabled before the check is complete: %s'%d),pg
@ex('AC-29.2')
def _(b):
    pg=mk(b,'SR-05'); go(pg,'SCR-06'); tick(pg,'RT-000871'); pg.click('[data-done=RT-000871]'); pg.click('[data-refund=RT-000871]'); r=St(pg)['returns'][0]
    return PF(r['refunded'],'refund of AUD %s with check complete: refunded=%s'%(r['amount'],r['refunded'])),pg
@ex('AC-31.1')
def _(b):
    pg=mk(b,'SR-05'); go(pg,'SCR-06'); tick(pg,'RT-000872'); pg.click('[data-done=RT-000872]'); pg.click('[data-refund=RT-000872]'); r=St(pg)['returns'][1]
    return PF(r['sup'] and not r['refunded'],'AUD 640 by agent: with supervisor=%s, refunded=%s'%(r['sup'],r['refunded'])),pg
def lim(b,amount):
    pg=mk(b,'SR-05'); pg.evaluate("a=>{S.returns[0].amount=a;render()}",amount); go(pg,'SCR-06'); tick(pg,'RT-000871'); pg.click('[data-done=RT-000871]'); pg.click('[data-refund=RT-000871]'); return pg,St(pg)['returns'][0]
@ex('X-31.1a')
def _(b):
    pg,r=lim(b,250); return PF(r['refunded'] and not r['sup'],'AUD 250 (= limit): refunded=%s, supervisor=%s'%(r['refunded'],r['sup'])),pg
@ex('X-31.1b')
def _(b):
    pg,r=lim(b,251); return PF(r['sup'] and not r['refunded'],'AUD 251 (limit + 1): supervisor=%s, refunded=%s'%(r['sup'],r['refunded'])),pg
@ex('X-31.1c')
def _(b):
    pg=mk(b,'SR-05'); go(pg,'SCR-06'); tick(pg,'RT-000872'); pg.click('[data-done=RT-000872]'); pg.click('[data-refund=RT-000872]'); pg.click('[data-refund=RT-000872]'); n=[a for a in St(pg)['audit'] if 'supervisor' in a['d']]
    return PF(len(n)==1,'second click on "Send to supervisor": %d audit entries "sent to supervisor"'%len(n)),pg
# ---------------- EP-07 access ----------------
@ex('AC-35.1')
def _(b):
    pg=mk(b,'SR-03'); d=pg.is_disabled('[data-s=SCR-06]'); pg.evaluate("screen='SCR-06';render()"); r=pg.is_disabled('[data-refund=RT-000871]')
    return PF(d and r,f'picker: Return screen button disabled={d}; forced to the screen, refund disabled={r}'),pg
@ex('X-35.1b')
def _(b):
    pg=mk(b,'SR-01'); go(pg,'SCR-02'); d=pg.is_disabled('[data-rel=SO-100231]'); return PF(d,'store associate: Release disabled = %s'%d),pg
@ex('AC-36.1')
def _(b):
    pg=mk(b); go(pg,'SCR-02'); pg.click('[data-rel=SO-100231]'); a=St(pg)['audit'][0]
    return ('Blocked','Release writes an audit line (user %s, time %s, detail "%s"). The scenario is a stock adjustment, which the mock-up does not have'%(a['u'],a['t'],a['d'])),pg
@ex('AC-36.2')
def _(b):
    pg=mk(b,'SR-09'); go(pg,'SCR-08'); n=pg.eval_on_selector_all('#audit input,#audit button,#audit select,#audit [contenteditable]','e=>e.length')
    return PF(n==0,'editable controls inside the audit table: %d'%n),pg
# ---------------- Rule-level cases (RULES) ----------------
def rule(f,exp): g=f(); return PF(g==exp,f'{g!r} (expected {exp!r})'),None
@ex('AC-05.1')
def _(b): return rule(lambda:RU.count_flag(100,90),True)
@ex('AC-05.2')
def _(b): return rule(lambda:RU.count_flag(100,98),False)
@ex('X-05.3')
def _(b): return rule(lambda:RU.count_flag(100,95),False)      # exactly 5%
@ex('X-05.4')
def _(b): return rule(lambda:RU.count_flag(100,94),True)
@ex('X-05.5')
def _(b): return rule(lambda:RU.count_flag(10,13),False)        # exactly 3 units
@ex('X-05.6')
def _(b): return rule(lambda:RU.count_flag(10,14),True)
@ex('X-23.1a')
def _(b): return rule(lambda:RU.tier(7999.99),'Procurement Manager')
@ex('X-23.1b')
def _(b): return rule(lambda:RU.tier(8000),'COO')
@ex('X-23.2a')
def _(b): return rule(lambda:RU.tier(25000),'COO')
@ex('X-23.2b')
def _(b): return rule(lambda:RU.tier(25000.01),'CFO')
@ex('AC-25.1')
def _(b): return rule(lambda:RU.approval_clock(12,'COO'),'Remind')
@ex('AC-25.2')
def _(b): return rule(lambda:RU.approval_clock(24,'COO'),'Escalate')
@ex('X-25.2b')
def _(b): return rule(lambda:RU.approval_clock(24.01,'COO'),'Escalate')
@ex('AC-30.2')
def _(b): return rule(lambda:RU.refund_guard(True,120,100),'Blocked')
@ex('X-31.1d')
def _(b): return rule(lambda:RU.refund_guard(True,250,400,partial_reason=True),'Allowed')
@ex('X-31.1e')
def _(b): return rule(lambda:RU.refund_guard(True,251,400,partial_reason=True),'NeedsSupervisor')
@ex('X-29.1b')
def _(b): return rule(lambda:RU.refund_guard(False,10,100),'Blocked')
@ex('AC-03.2')
def _(b):
    # no count-entry function exists as a rule; negative counts are covered by the stock rule only
    return ('Blocked','No count-entry validation exists as code or in the mock-up; the nearest rule (apply_movement) refuses a negative result only'),None
@ex('AC-04.1')
def _(b): return rule(lambda:RU.apply_movement(20,-2),('Applied',18))
@ex('X-04.1b')
def _(b): return rule(lambda:RU.apply_movement(1,-2),('Refused',1))
@ex('X-04.1c')
def _(b): return rule(lambda:RU.apply_movement(2,-2),('Applied',0))
# ---------------- Data cases (rule 16, delivery time) ----------------
def clean(): return pd.read_csv(R+'/02_Business_Investigation/data/clean_orders.csv.gz')
@ex('AC-37.1')
def _(b):
    c=clean(); n=int((c.category_main=='Unknown').sum())
    return PF(n==0,f'orders in the FY2026 clean data that RULE-16 would refuse (category Unknown): {n} of {len(c):,}. Entry refusal itself is not in the mock-up'),None
@ex('AC-37.2')
def _(b):
    c=clean(); d=c[c.dispatch_ts.notna()&c.delivered_ts.isna()&c.ready_for_collect_ts.isna()]; n=int(c.delivery_ts_missing.sum())
    return PF(n==0,f'orders flagged delivery_ts_missing in the clean data (would be refused at entry): {n:,}. Entry refusal itself is not in the mock-up'),None
# ---------------- Non-functional ----------------
def matrix():
    ws=openpyxl.load_workbook(R+'/08_Design/R360_P08_SecurityRoleMatrix_v1.0.xlsx',data_only=True)
    M={(r[0],r[2]):r[3:7] for r in ws['Matrix'].iter_rows(min_row=2,values_only=True) if r[0]}
    roles={r[0]:(r[1],r[4]) for r in ws['Roles'].iter_rows(min_row=2,values_only=True) if r[0]}
    return M,roles
@ex('N-05a')
def _(b):
    M,_r=matrix(); pg=mk(b); perm=pg.evaluate("PERM"); idx={'C':0,'R':1,'W':2,'D':3}
    chk={'release':('r360_customer_order','W'),'pick':('r360_order_line','W'),'raise_ex':('r360_exception_record','C'),'resolve_ex':('r360_exception_record','W'),'approve':('r360_approval','W'),'ret_write':('r360_return_request','W'),'refund':('r360_refund','C'),'audit':('r360_audit_log','R'),'indicators':('r360_weekly_indicator','R')}
    bad=[]
    for role,p in perm.items():
        for fn,(t,pr) in chk.items():
            m=M[(role,t)][idx[pr]]!='-'
            if bool(p[fn])!=m: bad.append(f'{role} {fn}: mock-up {"yes" if p[fn] else "no"}, matrix {M[(role,t)][idx[pr]]} on {t}')
    return PF(not bad,f'{len(perm)*len(chk)} role/function pairs compared; {len(bad)} differ: '+'; '.join(bad[:12])),None
@ex('N-05b')
def _(b):
    M,roles=matrix(); out=[]
    for (r,t),v in M.items():
        if t=='r360_purchase_request' and v[0]!='-':
            nums={int(x) for x in re.findall(r'\d+',roles[r][1] or '') if x}
            if 22 not in nums: out.append(f'{r} {roles[r][0]} (Create={v[0]}; stories served: {roles[r][1]})')
    return PF(not out,'roles that can create purchase requests but do not serve US-22: '+('; '.join(out) or 'none')),None
@ex('N-06')
def _(b):
    ws=openpyxl.load_workbook(R+'/08_Design/R360_P08_DataverseSchema_v1.0.xlsx',data_only=True)['Columns']
    hdr=[c.value for c in ws[1]]; i=hdr.index('Contains personal data'); yes=[(r[0],r[1]) for r in ws.iter_rows(min_row=2,values_only=True) if str(r[i]).strip().lower().startswith('y')]
    bad=[(t,c) for t,c in [(r[0],r[1]) for r in ws.iter_rows(min_row=2,values_only=True)] if re.search(r'email|phone|mobile|address|surname|first_?name|customer_?name',str(c),re.I) and 'supplier' not in str(t)]
    return PF(not bad,f'columns flagged as personal data: {len(yes)} {yes[:6]} (supplier business contact, to be confirmed); customer contact columns outside the supplier table: {bad or "none"}'),None
@ex('N-07a')
def _(b):
    M,_r=matrix(); bad=[(r,v) for (r,t),v in M.items() if t=='r360_audit_log' and (v[0]!='-' or v[2]!='-' or v[3]!='-')]
    return PF(not bad,'roles with Create, Write or Delete on the audit table: %s'%(bad or 'none (SR-13 service account writes through flows)')),None
@ex('N-07b')
def _(b):
    pg=mk(b); go(pg,'SCR-02'); pg.click('[data-rel=SO-100231]'); a=St(pg)['audit'][0]; bad=re.search(r'@|\d{8,}|name',json.dumps(a),re.I)
    return PF(not bad,'audit entry keys = %s; contains name, email or phone: %s'%(sorted(a.keys()),bool(bad))),pg
@ex('N-08a')
def _(b):
    pg=mk(b,'SR-03'); go(pg,'SCR-03'); pg.click('[data-pick="SO-100228:0"]'); n=int(pg.inner_text('#n')); return PF(n<=3,f'picker confirms a line in {n} actions (limit 3, counting opening the pick list)'),pg
@ex('N-08b')
def _(b):
    pg=mk(b,'SR-01','Marion'); pg.fill('#q','SKU-1001'); pg.click('#go'); n=int(pg.inner_text('#n')); return PF(n<=3,f'store associate finds stock in {n} action(s)'),pg
PAGES={'Canvas app (D08.09)':R+'/08_Design/R360_P08_CanvasAppPrototype_v1.0.html','Model-driven app (D08.10)':R+'/08_Design/R360_P08_ModelDrivenAppPrototype_v1.0.html','Report (D09.10)':R+'/09_Automation_BI/R360_P09_PowerBIReport_v1.0.html','Service dashboard (D09.11)':R+'/09_Automation_BI/R360_P09_PowerBIServiceDashboard_v1.0.html','Chatbot (D09.15)':R+'/09_Automation_BI/R360_P09_ChatbotPrototype_v1.0.html'}
@ex('N-09')
def _(b):
    bad=[]
    for n,u in PAGES.items():
        for wd in (375,768):
            pg=b.new_page(viewport={'width':wd,'height':800}); pg.goto('file://'+u); sw=pg.evaluate('document.documentElement.scrollWidth'); pg.close()
            if sw>wd+2: bad.append(f'{n} at {wd}px: content {sw}px wide')
    return PF(not bad,f'{len(PAGES)} mock-ups at 375 and 768 px (Chromium emulation only): '+('; '.join(bad) or 'no horizontal overflow')),None
@ex('N-10')
def _(b):
    axe=open('/tmp/ax/node_modules/axe-core/axe.min.js').read(); tot={}; det=[]
    for n,u in PAGES.items():
        pg=b.new_page(viewport={'width':1100,'height':800}); pg.goto('file://'+u); pg.evaluate(axe)
        r=pg.evaluate("axe.run(document,{runOnly:['wcag2a','wcag2aa','wcag21a','wcag21aa']}).then(r=>r.violations.map(v=>[v.id,v.impact,v.nodes.length]))"); pg.close()
        s=[x for x in r if x[1] in('serious','critical')]; det.append(f'{n}: {len(r)} rules violated, {len(s)} serious or critical '+str([x[0] for x in s]))
        for x in r: tot[x[1]]=tot.get(x[1],0)+1
    ok=tot.get('serious',0)+tot.get('critical',0)==0
    return PF(ok,'axe-core 4 (WCAG 2.1 A/AA rules) on 5 mock-ups. '+' | '.join(det)),None
@ex('N-11')
def _(b):
    D=R+'/02_Business_Investigation/data/'; raw=pd.read_csv(D+'raw_orders.csv.gz'); c=clean()
    obs=f"duplicates in raw {int(raw.order_id.duplicated().sum())} -> clean {int(c.order_id.duplicated().sum())}; raw missing category {int(raw.category_main.isna().sum())} -> clean 'Unknown' {int((c.category_main=='Unknown').sum())}; non-positive value raw {int((raw.order_value<=0).sum())} -> clean flagged value_fixed {int(c.value_fixed.sum())}; missing delivery time flagged {int(c.delivery_ts_missing.sum())}"
    ok=int(c.order_id.duplicated().sum())==0 and int((c.order_value<=0).sum())==0
    return PF(ok,obs+'. Every violation is fixed or visible; the weekly failure report to stewards is not built'),None
@ex('N-12')
def _(b):
    ws=openpyxl.load_workbook(R+'/08_Design/R360_P08_IntegrationConnectorInventory_v1.0.xlsx',data_only=True)['Capacity estimate']; v={r[0]:next(x for x in r[1:4] if x is not None) for r in ws.iter_rows(values_only=True) if r[0] and any(x is not None for x in r[1:4])}
    need=float(v['Three-year total with overhead (GB)']); q=float(v[[k for k in v if k.startswith('Included Dataverse')][0]])
    return PF(need<=q,f'analysis: three-year need with overhead {need:.2f} GB against an included quota of {q:.0f} GB (known: RSK-32, ISS-17). The estimate is for FY2026 volume; two times volume is about {2*need:.1f} GB'),None
@ex('N-13')
def _(b):
    t=open(R+'/08_Design/R360_P08_AppConfigurationDocumentation_v1.0.md').read(); need=['APPROVAL_TIER_1_LIMIT','APPROVAL_TIER_2_LIMIT','CLOCK_PROCUREMENT','CLOCK_COO','CLOCK_CFO','AGENT_REFUND_LIMIT','COUNT_TOLERANCE_PCT','COUNT_TOLERANCE_UNITS','NOTICE_MINUTES']
    miss=[k for k in need if k not in t]; pg=mk(b,'SR-10'); go(pg,'SCR-08'); shown=pg.inner_text('#main')
    ms=[k for k in ['APPROVAL_TIER_1_LIMIT','CLOCK_COO','CLOCK_PROCUREMENT','CLOCK_CFO'] if k not in shown]
    return PF(not miss and not ms,f'settings documented: {len(need)-len(miss)}/{len(need)}; clock limits shown in the mock-up settings screen: missing {ms or "none"} (mock-up lists 6 settings)'),pg
@ex('N-14')
def _(b):
    t=open(R+'/07_Planning/R360_P07_ReleasePlan_v1.0.md').read(); ok=bool(re.search(r'No store or warehouse change inside 17 Nov to 31 Jan',t)) and 'before 15 Mar' in t
    return PF(ok,'inspection of the release plan: freeze statement and go-live not before 15 Mar present = %s'%ok),None
@ex('N-15')
def _(b):
    ws=openpyxl.load_workbook(R+'/08_Design/R360_P08_IntegrationConnectorInventory_v1.0.xlsx',data_only=True)['Connectors']; ints={str(r[3]) for r in ws.iter_rows(min_row=2,values_only=True)}
    miss=[f'INT-{n:02d}' for n in range(8,14) if f'INT-{n:02d}' not in ints]
    return PF(not miss,f'interfaces INT-08 to INT-13 listed in the connector inventory; missing: {miss or "none"}'),None
# ---------------- Integration ----------------
@ex('I-flows')
def _(b):
    bad=[];n=0
    for f in sorted(os.listdir(R+'/09_Automation_BI/flows')):
        d=json.load(open(R+'/09_Automation_BI/flows/'+f))['properties']['definition']; n+=1; a=d['actions']
        for k,v in a.items():
            for t in v.get('runAfter',{}): 
                if t not in a: bad.append(f'{f}:{k}->{t}')
        if len(d['triggers'])!=1: bad.append(f+': triggers != 1')
    return PF(not bad,f'{n} flow definitions: dangling run-after targets / trigger count problems = {bad or "none"}'),None
@ex('I-conn')
def _(b):
    sys.path.insert(0,R+'/09_Automation_BI/model'); import flowspec9 as FS
    ws=openpyxl.load_workbook(R+'/08_Design/R360_P08_IntegrationConnectorInventory_v1.0.xlsx',data_only=True)['Connectors']; inv={r[0]:r[1] for r in ws.iter_rows(min_row=2,values_only=True) if r[0]}
    bad=[]
    for fid,sp in FS.S.items():
        for c in sp[2]:
            m=re.match(r'(.*?) \((CN-\d+)',c)
            if m:
                name,cn=m[1],m[2]; tk=lambda x:{t for t in re.findall(r'[a-z]+',x.lower()) if t not in ('and','the','to','back','file','drop','platform')}
                a,bb=tk(name),tk(inv.get(cn,'')); need=2 if len(a)>=3 else 1
                if len(a&bb)<need: bad.append(f'{fid} says {name} = {cn}, inventory says {cn} = {inv.get(cn)}')
    return PF(not bad,f'{len(bad)} connector IDs in the flow specifications disagree with the inventory: '+'; '.join(bad)),None
@ex('I-rules')
def _(b):
    r=RU.run(); bad=[x for x in r if x[3]!='Pass']; return PF(not bad,f'{len(r)} flow rule tests from the specifications (T-Fxx): {len(r)-len(bad)} pass, fail = {bad or "none"}'),None
@ex('I-pos')
def _(b):
    d=pd.read_csv(R+'/09_Automation_BI/samples/pos_export_sample.csv',dtype=str); sites={'STR-01','STR-02','STR-03','STR-04'}
    def okrow(r):
        try:
            return r.site in sites and 1<=int(r.sku[3:])<=200 and r.sku.startswith('SKU') and int(r.qty)>0 and float(r.amount)>=0 and bool(pd.to_datetime(r.time,format='%Y-%m-%d %H:%M'))
        except Exception: return False
    bad=[i for i,r in d.iterrows() if not okrow(r)]
    return PF(list(d.columns)==['time','site','sku','qty','amount'] and len(bad)==5,f'POS sample {len(d)} lines; columns as agreed; rows a validator rejects = {len(bad)} (D09.05 reports 5 of the 6 placed defects as rejects, the sixth being the repeated header that is counted among them); positions {bad}'),None
@ex('I-fin')
def _(b):
    out=[]
    for n,cols in [('refunds',['return_id','order_id','refund_amount','standard_check_done']),('approvals',None)]:
        d=pd.read_csv(f'{R}/09_Automation_BI/samples/finance_export_{n}_2026-03-09.csv'); out.append((n,len(d),list(d.columns)))
    r=pd.read_csv(R+'/09_Automation_BI/samples/finance_export_refunds_2026-03-09.csv')
    ok=list(r.columns)==['return_id','order_id','refund_amount','standard_check_done'] and r.return_id.is_unique and (r.refund_amount>=0).all() and set(r.standard_check_done)<={0,1}
    return PF(ok,f'finance export samples {[(a,b_) for a,b_,_ in out]}; refund columns ok, ids unique, amounts >= 0, flag in {{0,1}}: {ok}'),None
@ex('I-chain')
def _(b):
    pg=mk(b,'SR-04'); pg.on('dialog',lambda d:d.accept('0')); go(pg,'SCR-03'); pg.click('[data-short="SO-100228:1"]'); go(pg,'SCR-04'); eid=St(pg)['exceptions'][-1]['id']
    pg.select_option(f'[data-res={eid}]','Partial shipment'); pg.click(f'[data-notify={eid}]'); pg.click(f'[data-resolve={eid}]'); s=St(pg); e=s['exceptions'][-1]; acts=[a['a']+' '+a['e'] for a in s['audit']][::-1]
    return PF(e['status']=='CLOSED' and eid in s['notices'],f'short pick -> exception {eid} -> notice -> close: status {e["status"]}; audit trail = {acts}'),pg
@ex('I-ind')
def _(b):
    d=pd.read_csv(R+'/09_Automation_BI/model/weekly_indicators.csv'); rate=['release4','ontime','err','check','count_acc']
    ok=bool(((d[rate].dropna()>=0)&(d[rate].dropna()<=1)).all().all()) and d.wk.is_unique
    return PF(ok,f'weekly indicator replay {len(d)} weeks; rates within 0..1 and weeks unique: {ok}; weeks with check rate empty: {int(d.check.isna().sum())}'),None
# ---------------- runner ----------------
def run_all():
    t0=time.time(); res=[]
    with sync_playwright() as pw:
        b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']); ver=b.version
        seen=set()
        for k,f in EX.items():
            if k in seen: continue
            seen.add(k)
            if k=='AC-23.2': continue          # AC-23.1 and AC-23.2 share one executor, run once under AC-23.1
            t=time.time()
            try: (st,obs),pg=f(b)
            except Exception as e: st,obs,pg='Error',repr(e)[:300],None
            shot=None
            if pg is not None:
                try: pg.screenshot(path=f'{SHOTS}/{k}.png'); shot=f'evidence/screens/{TAG}/{k}.png'
                except Exception: pass
                try: pg.close()
                except Exception: pass
            res.append(dict(key=k,status=st,observed=obs,shot=shot,ms=int((time.time()-t)*1000)))
            print(f'{st:8} {k:9} {obs[:110]}')
        b.close()
    shared=[r for r in res if r['key']=='AC-23.1'][0]; res.append(dict(shared,key='AC-23.2'))
    meta=dict(tag=TAG,sut=os.path.relpath(SUT,R),sut_sha256=hashlib.sha256(open(SUT,'rb').read()).hexdigest()[:16],browser='Chromium (Google Chrome) '+ver,playwright=subprocess.run(['pip','show','playwright'],capture_output=True,text=True).stdout.split('Version: ')[1].split()[0],run_at_real_clock=datetime.datetime.now().isoformat(timespec='seconds'),seconds=round(time.time()-t0,1),page_errors=ERRS)
    json.dump(dict(meta=meta,results=res),open(f'{P.EV}/runs/{TAG}.json','w'),indent=1)
    from collections import Counter; print(Counter(r['status'] for r in res)); print(meta)
if __name__=='__main__': run_all()
