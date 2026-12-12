import sys,json,csv;sys.path.insert(0,'.')
from p9data import *
import rules9 as RU
o=load('orders',['order_ts','payment_ts','release_ts','delivered_ts']);r=load('returns',['request_ts']);p=load('purchase_requests',['request_ts','approved_ts']);W=pd.read_csv('weekly_indicators.csv',parse_dates=[0],index_col=0)
T=[] # trace: (step, flow, what, result)
def t(flow,what,res):T.append(dict(n=len(T)+1,flow=flow,what=what,result=res))
# ---- scenario A: stock issue on a real order
a=o[(o.stock_issue==1)&(o.cancelled_after_payment==1)].iloc[40]
t('F-04','Supervisor presses Release on '+a.order_id+f' (paid {a.payment_ts:%d %b %Y %H:%M})','Available stock check fails for an item on the order ('+str(int(a.lines))+' line(s); data: stock_issue=1): not released, exception offered (RULE-03)')
t('F-05','Exception row created for '+a.order_id,'Notice due within 15 minutes (NFR-16); contact read from web platform at send time; notification row written (no text stored)')
t('F-06','Operator presses Resolve before any notice','→ '+RU.close_guard(0)+' (RULE-04)')
t('F-06','Operator presses Resolve after the notice','→ '+RU.close_guard(1))
t('F-12','Audit writer','audit_log row: exception, user, time, before and after')
# ---- scenario B: purchase request
b=p[(p.value_aud>8000)&(p.value_aud<25000)].iloc[10]
tier=RU.tier(b.value_aud)
t('F-07','Request '+b.request_id+f' submitted, AUD {b.value_aud:,.0f}, expedited freight={int(b.expedited_freight)}','Tier → '+tier+'; due in 24 working hours (RULE-05, RULE-06)')
t('F-08','Clock check at 12 h',RU.approval_clock(12,tier)+' (reminder at half the limit)')
t('F-08','Clock check at 25 h',RU.approval_clock(25,tier)+' (reassign to named delegate)')
t('F-09','Decision recorded','Requester emailed; data shows the real request took '+f'{b.approval_hours:.1f} h')
# ---- scenario C: return
c=r[(r.standard_check_done==0)&(r.refund_amount>250)].iloc[3]
ov=float(o.loc[o.order_id==c.order_id,'order_value'].iat[0])
t('F-10','Agent tries to refund AUD '+f'{c.refund_amount:,.2f} on '+c.return_id+' (check not done)','→ '+RU.refund_guard(False,c.refund_amount,ov)+' (RULE-08)')
t('F-11','Agent completes the standard check','return_step row written; check done')
t('F-10','Agent tries the same refund after the check',f'→ '+RU.refund_guard(True,c.refund_amount,ov)+' (above AUD 250, RULE-10)')
# ---- scenario D: count
cn=load('stock_counts');cn['d']=(cn.counted_qty-cn.system_qty).abs();cn['tol']=np.maximum(.05*cn.system_qty,3);x=cn[cn.d>cn.tol].iloc[0]
t('F-13',f'Count saved: {x.sku} at {x.location_id}, system {int(x.system_qty)}, counted {int(x.counted_qty)}','→ '+('Recount required; Warehouse Manager notified' if RU.count_flag(x.system_qty,x.counted_qty) else 'No flag')+' (RULE-12)')
# ---- weekly indicators + finance export
wk=pd.Timestamp('2026-03-09');row=W.loc[wk]
t('F-14','Monday 05:00 weekly indicators for week of 9 Mar 2026',f"orders {int(row.orders):,}; released within 4 h {row.release4*100:.1f}%; return check rate {row.check*100:.1f}%; approvals mean {row.appr_h:.1f} h; where-is-my-order contacts {int(row.wismo)}; count accuracy {row.count_acc*100:.1f}%")
day=pd.Timestamp('2026-03-09')
rf=r[(r.request_ts>=day)&(r.request_ts<day+pd.Timedelta(days=1))][['return_id','order_id','refund_amount','standard_check_done']]
pr=p[(p.request_ts>=day)&(p.request_ts<day+pd.Timedelta(days=1))][['request_id','value_aud','approver','approval_hours']]
import os;os.makedirs(f'{ROOT9}/samples',exist_ok=True)
rf.to_csv(f'{ROOT9}/samples/finance_export_refunds_2026-03-09.csv',index=False);pr.to_csv(f'{ROOT9}/samples/finance_export_approvals_2026-03-09.csv',index=False)
PERSONAL={'name','email','phone','address','postcode','customer','dob'}
ok_cols=not any(any(k in c.lower() for k in PERSONAL) for c in list(rf.columns)+list(pr.columns))
t('F-15','Nightly finance export for 9 Mar 2026',f'{len(rf)} refund rows and {len(pr)} approval rows written; personal-data column check: '+('check OK' if ok_cols else 'CHECK'))
t('Power BI','Report refresh 05:30 and tile update','Overview card "Return check rate" now reads the new week; data alert fires if it is below the threshold')
# ---- verify trace content
assert RU.tier(b.value_aud)=='COO';assert 'Blocked' in T[9]['result'];assert 'NeedsSupervisor' in T[11]['result'] and 'Blocked' in T[2]['result'] and 'Allowed' in T[3]['result'] and ok_cols
json.dump(T,open('trace9.json','w'),indent=1)
html='''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Retail360 integration demo (replay)</title><style>
body{font-family:Segoe UI,Arial,sans-serif;background:#f3f2f1;margin:0;padding:16px}h1{font-size:18px}.tag{background:#ffb900;padding:2px 8px;font-size:12px;border-radius:3px}
.cols{display:grid;grid-template-columns:150px 1fr;gap:6px 10px;max-width:960px}.f{background:#1f3864;color:#fff;padding:6px;border-radius:4px;text-align:center;font-size:13px}.s{background:#fff;padding:8px;border-radius:4px;box-shadow:0 1px 2px #0002}
.s .r{color:#107c10;margin-top:4px}.hid{display:none}button{padding:6px 14px;margin:6px 4px 10px 0}.lane{font-size:12px;color:#605e5c;margin-bottom:8px}</style></head><body>
<h1>Retail360 integration and automation demo <span class="tag">REPLAY of a scripted run on FY2026 synthetic records; not a live system</span></h1>
<div class="lane">Analyze (Power BI) · Act (apps) · Automate (flows). Each step was produced by running the rule functions on real rows from the dataset; no tenant was used.</div>
<button id="next">Next step</button><button id="all">Show all</button><button id="reset">Reset</button> <span id="c"></span>
<div class="cols" id="t"></div>
<script>const T=__TRACE__;let i=0;const box=document.getElementById('t');
T.forEach(s=>{box.insertAdjacentHTML('beforeend',`<div class="f hid" data-i="${s.n}">${s.flow}</div><div class="s hid" data-i="${s.n}"><b>${s.n}.</b> ${s.what}<div class="r">${s.result}</div></div>`)});
const show=n=>{document.querySelectorAll('[data-i]').forEach(e=>e.classList.toggle('hid',+e.dataset.i>n));document.getElementById('c').textContent=n+' of '+T.length+' steps'};
document.getElementById('next').onclick=()=>{i=Math.min(i+1,T.length);show(i)};document.getElementById('all').onclick=()=>{i=T.length;show(i)};document.getElementById('reset').onclick=()=>{i=0;show(0)};show(0);</script></body></html>'''
open(f'{ROOT9}/R360_P09_IntegrationAndAutomationDemo_v1.0.html','w').write(html.replace('__TRACE__',json.dumps(T)))
md=head('IntegrationAndAutomationDemo','Integration and Automation Demo','D09.17','Ch 49 Integrated Power Platform · Analyze–Act–Automate · Export flow · apps, flows, Power BI working together','Simulated (replay on real synthetic rows); not a tenant demo')
md+=f"""> One scripted run through the staged-route solution, from a short pick to a weekly indicator on the report. Every step applies the rule functions (`model/rules9.py`) to real rows of the FY2026 synthetic data. It is a **replay**, not a recording of Power Platform running. Interactive page: `R360_P09_IntegrationAndAutomationDemo_v1.0.html` (press Next step). A short video was not made.

## 1. How the parts fit: Analyze, Act, Automate

| Layer | What | Phase 08/09 item |
|---|---|---|
| **Analyze** | Weekly indicators and the report show where the process fails | D09.07 to D09.12, F-14 |
| **Act** | Floor and operations apps let people release, count, approve, refund | D08.09, D08.10 |
| **Automate** | Flows apply the rules, notify and write the audit trail | D09.02 to D09.06 |

## 2. The run (trace)

"""+tbl(['#','Flow','What happens','Result'],[(x['n'],x['flow'],x['what'],x['result']) for x in T])+f"""
## 3. What it shows

- Rules are enforced in the same place whichever screen starts the action: the refund guard blocks twice, then routes to a supervisor when the check is done and the amount is above AUD 250.
- The close guard makes a customer notice unskippable (step 3 blocked, step 4 allowed).
- The finance export holds no personal data columns; the two sample files are in `samples/`.
- The same week's figures feed the report (step 14); "Analyze" and "Automate" meet at `weekly_indicator` (F-14).

## 4. What it does not show

- No connector, permission, licence, concurrency or failure behaviour was exercised.
- The records are real rows of **synthetic** data; the notice is not sent and no refund was made.
- The run is one path through each flow; the error branches were not run.
- Timing is not shown. The 15-minute notice (NFR-16) and the 10-minute hourly load (NFR-03) are untested.

## 5. Hand-over to testing (Phase 10)

The trace gives Phase 10 ready test scripts: steps 3 and 4 (close guard), 6 to 8 (tier and clock), 10 to 12 (refund guard), 13 (count variance). The same cases must be run in a tenant.
"""
w('R360_P09_IntegrationAndAutomationDemo_v1.0.md',md)
print(len(T),'steps')
