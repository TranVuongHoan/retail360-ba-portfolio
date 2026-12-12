import json,sys
from playwright.sync_api import sync_playwright
URL='file:///home/claude/retail360/08_Design/R360_P08_CanvasAppPrototype_v1.0.html'
res={};errs=[]
def fresh(p,role,site='WH-01'):
    pg=p.new_page();pg.on('pageerror',lambda e:errs.append(str(e)));pg.on('console',lambda m:errs.append(m.text) if m.type=='error' else None)
    pg.goto(URL);pg.select_option('#role',role);pg.select_option('#site',site);pg.evaluate("actions=0;document.querySelector('#n').textContent=0");return pg
def n(pg):return int(pg.inner_text('#n'))
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);
    # T1 stock lookup SR-01
    pg=fresh(b,'SR-01','Marion');pg.fill('#q','SKU-1001');pg.click('#go');txt=pg.inner_text('#stocktbl')
    res['T1 stock lookup (SR-01)']=dict(actions=n(pg),check='all sites listed' if ('WH-01' in txt and 'Modbury' in txt) else 'FAIL')
    # T2 release
    pg=fresh(b,'SR-04');pg.click('[data-s=SCR-02]');pg.click('[data-rel=SO-100231]');m=pg.inner_text('#msg')
    ok=('released' in m);
    res['T2 release order (SR-04)']=dict(actions=n(pg),check='released, stock reserved' if ok else 'FAIL: '+m)
    pg=fresh(b,'SR-04');pg.click('[data-s=SCR-02]');pg.click('[data-rel=SO-100233]')
    m2=pg.inner_text('#msg');res['T2b release with no stock (SR-04)']=dict(actions=n(pg),check='refused (RULE-01)' if 'Cannot release' in m2 else 'FAIL: '+m2)
    # T3 pick confirm
    pg=fresh(b,'SR-03');pg.click('[data-s=SCR-03]');pg.click('[data-pick="SO-100228:0"]');t=pg.inner_text('#main')
    res['T3 confirm a pick line (SR-03)']=dict(actions=n(pg),check='line picked' if 'Picked' in t else 'FAIL')
    pg=fresh(b,'SR-03');pg.on('dialog',lambda d:d.accept('0'));pg.click('[data-s=SCR-03]');pg.click('[data-short="SO-100228:1"]');t=pg.inner_text('#msg')
    res['T4 record a shortfall (SR-03)']=dict(actions=n(pg),check='exception raised' if 'Exception' in t else 'FAIL: '+t)
    # T5 exception close guard
    pg=fresh(b,'SR-04');pg.click('[data-s=SCR-04]')
    dis=pg.is_disabled('[data-resolve=EX-0001]')
    pg.select_option('[data-res=EX-0001]','Partial shipment');dis2=pg.is_disabled('[data-resolve=EX-0001]')
    pg.click('[data-notify=EX-0001]');en=not pg.is_disabled('[data-resolve=EX-0001]');pg.click('[data-resolve=EX-0001]')
    res['T5 resolve exception (SR-04)']=dict(actions=n(pg),check='close disabled until notice: %s / %s, then enabled: %s'%(dis,dis2,en))
    # T6 approval
    pg=fresh(b,'SR-07');pg.click('[data-s=SCR-05]');pg.fill('[data-note=PR-0412]','ok');pg.click('[data-app="PR-0412:A"]')
    res['T6 approve request (SR-07)']=dict(actions=n(pg)+1,check='approved (note typed counts 1)' if 'approved' in pg.inner_text('#msg') else 'FAIL')
    # T7 return check and refund
    pg=fresh(b,'SR-05');pg.click('[data-s=SCR-06]');d0=pg.is_disabled('[data-refund=RT-000871]')
    pg.click('[data-done=RT-000871]');m=pg.inner_text('#msg')
    pg2=fresh(b,'SR-05');pg2.click('[data-s=SCR-06]')
    for k in ['item','window','proof','cond']:pg2.check(f'[data-chk="RT-000871:{k}"]')
    pg2.click('[data-done=RT-000871]');pg2.click('[data-refund=RT-000871]');
    res['T7 return check and refund (SR-05)']=dict(actions=n(pg2),check='refund disabled before check: %s; incomplete check refused: %s; refunded: %s'%(d0,'not complete' in m,'refunded' in pg2.inner_text('#msg')))
    pg=pg2
    for k in ['item','window','proof','cond']:pg.check(f'[data-chk="RT-000872:{k}"]')
    pg.click('[data-done=RT-000872]');pg.click('[data-refund=RT-000872]')
    res['T7b refund above agent limit (SR-05)']=dict(actions=None,check='sent to supervisor' if 'supervisor' in pg.inner_text('#msg') else 'FAIL')
    # T8 permissions
    pg=fresh(b,'SR-01');pg.click('[data-s=SCR-02]');rel=pg.is_disabled('[data-rel=SO-100231]')
    res['T8 store associate cannot release (SR-01)']=dict(actions=None,check='Release disabled: %s'%rel)
    pg=fresh(b,'SR-11');en=[x.is_enabled() for x in pg.query_selector_all('nav button')]
    res['T9 executive viewer sees one screen (SR-11)']=dict(actions=None,check='enabled screens: %d'%sum(en))
    pg=fresh(b,'SR-05');pg.click('[data-s=SCR-08]');t=pg.inner_text('#main')
    res['T10 agent cannot read audit (SR-05)']=dict(actions=None,check='audit hidden' if 'cannot read the audit' in t else 'FAIL')
    b.close()
res['page errors']=errs
json.dump(res,open('proto_test.json','w'),indent=1)
for k,v in res.items():print(k,v)
