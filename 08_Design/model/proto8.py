import json
from p8data import *
A=json.load(open('matrix.json'))
ROLE_NAMES={'SR-01':'Store associate','SR-02':'Store manager','SR-03':'Warehouse picker/packer','SR-04':'Warehouse supervisor','SR-05':'Customer Service agent','SR-06':'Customer Service manager','SR-07':'Procurement officer/manager','SR-08':'Finance approver','SR-09':'Product owner','SR-10':'IT administrator','SR-11':'Executive viewer','SR-12':'Security reviewer'}
def has(role,tab,idx):return A[role][tab][idx]!='-'
PERM={}
for r in ROLE_NAMES:
    PERM[r]=dict(
     stock=has(r,'stock_level',1),
     orders=has(r,'customer_order',1),
     pick_view=has(r,'order_line',1),
     exc_view=has(r,'exception_record',1),
     ret_view=has(r,'return_request',1),
     release=(r=='SR-04'),
     pick=has(r,'order_line',2),
     raise_ex=has(r,'exception_record',0),
     resolve_ex=has(r,'exception_record',2),
     approve=has(r,'approval',2),
     approvals_read=has(r,'approval',1),
     ret_write=has(r,'return_request',2),
     refund=has(r,'refund',0),
     indicators=has(r,'weekly_indicator',1),
     settings=has(r,'setting',1),
     audit=has(r,'audit_log',1))
PERM_JS=json.dumps(PERM)
ROLES_JS=json.dumps(ROLE_NAMES)
HTML=r'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Retail360 Floor — canvas app prototype (HTML mock-up)</title>
<style>
:root{--navy:#1F3864;--bg:#f4f6fa;--line:#cfd6e4;--ok:#1b7f3b;--warn:#b45309;--bad:#b91c1c}
*{box-sizing:border-box}body{margin:0;font:15px/1.4 system-ui,Segoe UI,Arial,sans-serif;background:var(--bg);color:#1b2433}
header{background:var(--navy);color:#fff;padding:8px 14px;display:flex;gap:12px;align-items:center;flex-wrap:wrap}
header h1{font-size:16px;margin:0;flex:1}header select{padding:5px;border-radius:4px}
.banner{background:#fff7e0;border-bottom:1px solid #e6cf8a;padding:6px 14px;font-size:12px}
nav{display:flex;gap:4px;padding:8px 10px;background:#fff;border-bottom:1px solid var(--line);flex-wrap:wrap}
nav button{border:1px solid var(--line);background:#fff;padding:8px 10px;border-radius:6px;cursor:pointer;font-size:13px}
nav button.on{background:var(--navy);color:#fff;border-color:var(--navy)}nav button:disabled{opacity:.35;cursor:not-allowed}
main{padding:12px;max-width:980px;margin:auto}.card{background:#fff;border:1px solid var(--line);border-radius:8px;padding:12px;margin-bottom:10px}
table{width:100%;border-collapse:collapse}th,td{text-align:left;padding:7px 6px;border-bottom:1px solid #e8ecf3;font-size:14px}th{background:#eef2f9}
button.act{background:var(--navy);color:#fff;border:0;border-radius:6px;padding:9px 14px;cursor:pointer;font-size:14px}button.act:disabled{background:#9aa5ba;cursor:not-allowed}
button.alt{background:#fff;color:var(--navy);border:1px solid var(--navy);border-radius:6px;padding:8px 12px;cursor:pointer}
.pill{display:inline-block;padding:2px 8px;border-radius:10px;font-size:12px;background:#e6ebf5}.ok{color:var(--ok)}.warn{color:var(--warn)}.bad{color:var(--bad)}
.msg{padding:8px 10px;border-radius:6px;margin:8px 0;font-size:13px}.msg.err{background:#fde8e8;border:1px solid #f3b4b4}.msg.good{background:#e6f6ec;border:1px solid #a8dcb9}
input,select.f{padding:7px;border:1px solid var(--line);border-radius:6px;font-size:14px}.row{display:flex;gap:8px;flex-wrap:wrap;align-items:center;margin:6px 0}
small{color:#5b6679}footer{padding:10px 14px;font-size:12px;color:#5b6679}
#counter{background:#0f2447;border-radius:4px;padding:3px 8px;font-size:12px}
</style></head><body>
<header><h1>Retail360 Floor <small style="color:#cfe">(canvas app prototype)</small></h1>
<label>Role <select id="role"></select></label><label>Site <select id="site"><option>WH-01</option><option>Marion</option><option>Modbury</option></select></label><span id="counter">Actions: <b id="n">0</b></span></header>
<div class="banner"><b>Simulated.</b> This is an HTML mock-up of a Power Apps canvas app (D08.09). It is not a .msapp and was not built in Power Apps Studio. Data is synthetic. Permissions come from the security role matrix (D08.07).</div>
<nav id="nav"></nav><main id="main"></main>
<footer>Fictional case study. Retail360 is an invented retailer. AI use: see README, “How AI was used”.</footer>
<script>
const PERM=__PERM__, ROLES=__ROLES__;
const SETTINGS={AGENT_REFUND_LIMIT:250,APPROVAL_TIER_1_LIMIT:8000,APPROVAL_TIER_2_LIMIT:25000,COUNT_TOLERANCE_PCT:5,COUNT_TOLERANCE_UNITS:3,NOTICE_MINUTES:15};
const S={products:{'SKU-1001':'USB-C charger 65 W','SKU-1004':'HDMI cable 2 m','SKU-1007':'Desk lamp, LED','SKU-1010':'Wireless mouse'},
 stock:[['WH-01','SKU-1001',40,6],['WH-01','SKU-1004',12,2],['WH-01','SKU-1007',0,0],['WH-01','SKU-1010',25,0],['Marion','SKU-1001',3,1],['Marion','SKU-1007',5,0],['Modbury','SKU-1001',0,0],['Modbury','SKU-1007',2,0],['Marion','SKU-1010',8,1]].map(r=>({site:r[0],sku:r[1],on:r[2],res:r[3]})),
 orders:[{id:'SO-100231',status:'PAID',age:19,site:'WH-01',lines:[{sku:'SKU-1001',q:2,picked:null},{sku:'SKU-1004',q:1,picked:null}]},
 {id:'SO-100232',status:'PAID',age:3,site:'WH-01',lines:[{sku:'SKU-1010',q:1,picked:null}]},
 {id:'SO-100233',status:'PAID',age:41,site:'WH-01',lines:[{sku:'SKU-1007',q:2,picked:null}]},
 {id:'SO-100228',status:'RELEASED',age:6,site:'WH-01',lines:[{sku:'SKU-1001',q:1,picked:null},{sku:'SKU-1010',q:1,picked:null}]}],
 exceptions:[{id:'EX-0001',order:'SO-100225',type:'STOCK_SHORT',resolution:'',notified:false,status:'OPEN'}],
 approvals:[{id:'PR-0412',value:6200,tier:'PROCUREMENT',left:5.5,status:'PENDING',expedited:false},{id:'PR-0413',value:14800,tier:'COO',left:20,status:'PENDING',expedited:true,reason:'CUSTOMER_PROMISE'},{id:'PR-0414',value:31000,tier:'CFO',left:44,status:'PENDING',expedited:false}],
 returns:[{id:'RT-000871',order:'SO-100190',amount:180,check:{item:false,window:false,proof:false,cond:false},done:false,refunded:false,sup:false},{id:'RT-000872',order:'SO-100181',amount:640,check:{item:false,window:false,proof:false,cond:false},done:false,refunded:false,sup:false}],
 audit:[],notices:[]};
let role='SR-04',site='WH-01',screen='SCR-01',msg=null,actions=0;
const $=s=>document.querySelector(s);
function audit(a,e,k,d){S.audit.unshift({t:new Date().toISOString().slice(11,19),u:role,a:a,e:e,k:k,d:d})}
function act(){actions++;$('#n').textContent=actions}
function say(t,kind){msg={t:t,k:kind||'good'}}
function avail(site,sku){const r=S.stock.find(x=>x.site===site&&x.sku===sku);return r?r.on-r.res:0}
const SCREENS=[['SCR-01','Stock','stock'],['SCR-02','Orders waiting','orders'],['SCR-03','Pick list','pick_view'],['SCR-04','Exceptions','exc_view'],['SCR-05','Approvals','approvals_read'],['SCR-06','Return check','ret_view'],['SCR-07','Indicators','indicators'],['SCR-08','Settings and audit','settings']];
function allowed(k){return PERM[role][k]}
function render(){
 $('#nav').innerHTML=SCREENS.map(s=>`<button data-s="${s[0]}" class="${screen===s[0]?'on':''}" ${allowed(s[2])?'':'disabled'}>${s[0]} ${s[1]}</button>`).join('');
 document.querySelectorAll('nav button').forEach(b=>b.onclick=()=>{screen=b.dataset.s;msg=null;act();render()});
 const f={ 'SCR-01':scr1,'SCR-02':scr2,'SCR-03':scr3,'SCR-04':scr4,'SCR-05':scr5,'SCR-06':scr6,'SCR-07':scr7,'SCR-08':scr8}[screen];
 $('#main').innerHTML=(msg?`<div class="msg ${msg.k==='err'?'err':'good'}" id="msg" role="alert">${msg.t}</div>`:'')+f();
 bind()}
function scr1(){const q=(window._q||'').toLowerCase();
 const rows=S.stock.filter(r=>!q||r.sku.toLowerCase().includes(q)||S.products[r.sku].toLowerCase().includes(q));
 return `<div class="card"><h3>SCR-01 Stock lookup <small>US-01 · FR-06</small></h3><div class="row"><input id="q" placeholder="SKU or product" value="${window._q||''}"><button class="act" id="go">Search</button></div>
 <table id="stocktbl"><tr><th>Site</th><th>SKU</th><th>Product</th><th>On hand</th><th>Reserved</th><th>Available</th></tr>${rows.map(r=>`<tr><td>${r.site}${r.site===site?' <span class="pill">my site</span>':''}</td><td>${r.sku}</td><td>${S.products[r.sku]}</td><td>${r.on}</td><td>${r.res}</td><td><b class="${r.on-r.res<=0?'bad':'ok'}">${r.on-r.res}</b></td></tr>`).join('')}</table><small>Available = on hand minus reserved (RULE-01). All sites are visible; changes are limited to your site.</small></div>`}
function scr2(){const o=S.orders.filter(x=>x.status==='PAID'&&x.site===site);
 return `<div class="card"><h3>SCR-02 Paid orders waiting for release <small>US-09, US-10 · RULE-01, 02</small></h3><table><tr><th>Order</th><th>Waiting (h)</th><th>Lines</th><th></th></tr>${o.map(x=>`<tr><td>${x.id}</td><td class="${x.age>12?'bad':(x.age>4?'warn':'ok')}">${x.age}</td><td>${x.lines.map(l=>l.sku+' x'+l.q).join(', ')}</td><td><button class="act" data-rel="${x.id}" ${allowed('release')?'':'disabled title="Release is for the warehouse supervisor (SR-04)"'}>Release</button></td></tr>`).join('')||'<tr><td colspan=4>No paid orders waiting at this site.</td></tr>'}</table></div>`}
function scr3(){const o=S.orders.filter(x=>x.status==='RELEASED'&&x.site===site);
 return `<div class="card"><h3>SCR-03 Pick list <small>US-11, US-12, US-17 · RULE-03</small></h3>${o.map(x=>`<h4>${x.id}</h4><table>${x.lines.map((l,i)=>`<tr><td>${l.sku} ${S.products[l.sku]}</td><td>Qty ${l.q}</td><td>${l.picked===null?`<button class="act" data-pick="${x.id}:${i}" ${allowed('pick')?'':'disabled'}>Picked</button> <button class="alt" data-short="${x.id}:${i}" ${allowed('pick')?'':'disabled'}>Short</button>`:(l.picked===l.q?'<span class="ok">Picked</span>':'<span class="bad">Short: found '+l.picked+'</span>')}</td></tr>`).join('')}</table>`).join('')||'<p>No released orders at this site.</p>'}</div>`}
function scr4(){return `<div class="card"><h3>SCR-04 Exceptions <small>US-18, US-19, US-20 · RULE-03, 04</small></h3><table><tr><th>Exception</th><th>Order</th><th>Type</th><th>Resolution</th><th>Customer told</th><th></th></tr>${S.exceptions.map(e=>`<tr><td>${e.id}</td><td>${e.order}</td><td>${e.type}</td><td>${e.status==='CLOSED'?e.resolution:`<select class="f" data-res="${e.id}" ${allowed('resolve_ex')?'':'disabled'}><option value="">Choose</option><option>Partial shipment</option><option>Substitute item</option><option>Wait for stock</option><option>Cancel line and refund</option></select>`}</td><td>${e.notified?'<span class="ok">Yes</span>':'<span class="bad">No</span>'}</td><td>${e.status==='CLOSED'?'Closed':`<button class="alt" data-notify="${e.id}" ${allowed('resolve_ex')?'':'disabled'}>Tell customer</button> <button class="act" data-resolve="${e.id}" ${e.notified&&e.resolution?'':'disabled'} title="Closing needs a notice and a resolution">Close</button>`}</td></tr>`).join('')}</table><small>Close stays off until the customer has been told once (RULE-04).</small></div>`}
function scr5(){const vis=S.approvals.filter(a=>role==='SR-07'?a.tier==='PROCUREMENT':(role==='SR-08'?a.tier!=='PROCUREMENT':false));
 return `<div class="card"><h3>SCR-05 Approvals <small>US-23, US-24, US-25 · RULE-05, 06</small></h3>${vis.length?`<table><tr><th>Request</th><th>Value (AUD)</th><th>Tier</th><th>Time left (h)</th><th>Note</th><th></th></tr>${vis.map(a=>`<tr><td>${a.id}${a.expedited?' <span class="pill">expedited: '+a.reason+'</span>':''}</td><td>${a.value.toLocaleString()}</td><td>${a.tier}</td><td class="${a.left<8?'warn':''}">${a.left}</td><td>${a.status==='PENDING'?`<input data-note="${a.id}" placeholder="Note">`:a.status}</td><td>${a.status==='PENDING'?`<button class="act" data-app="${a.id}:A" ${allowed('approve')?'':'disabled'}>Approve</button> <button class="alt" data-app="${a.id}:R" ${allowed('approve')?'':'disabled'}>Reject</button>`:''}</td></tr>`).join('')}</table>`:'<p>No requests in your tier. Switch role to Procurement (SR-07) or Finance approver (SR-08) to approve.</p>'}<small>Tier is chosen from the value; limits are settings (NFR-13).</small></div>`}
function scr6(){return `<div class="card"><h3>SCR-06 Return check and refund <small>US-27, US-28, US-29, US-31 · RULE-08, 09, 10</small></h3>${S.returns.map(r=>`<h4>${r.id} <small>order ${r.order} · refund AUD ${r.amount}</small></h4><div class="row">${[['item','Item is returned and matches'],['window','Within the return window'],['proof','Proof of purchase seen'],['cond','Condition recorded']].map(c=>`<label><input type="checkbox" data-chk="${r.id}:${c[0]}" ${r.check[c[0]]?'checked':''} ${r.done||!allowed('ret_write')?'disabled':''}> ${c[1]}</label>`).join('')}</div>
 <div class="row"><button class="alt" data-done="${r.id}" ${r.done||!allowed('ret_write')?'disabled':''}>Complete check</button> <button class="act" data-refund="${r.id}" ${r.done&&!r.refunded&&allowed('refund')?'':'disabled'} title="Refund needs a completed check">${r.amount>SETTINGS.AGENT_REFUND_LIMIT?'Send to supervisor':'Refund'}</button> ${r.refunded?'<span class="ok">Refunded</span>':(r.sup?'<span class="warn">With supervisor</span>':'')}</div>`).join('<hr>')}</div>`}
function scr7(){return `<div class="card"><h3>SCR-07 Weekly indicators <small>US-33, US-46 · read only</small></h3><p class="warn"><b>Sample values for layout only.</b> They are not results; the baselines come from Phase 02 and the table is filled by flow F-14.</p><table><tr><th>Indicator</th><th>Baseline</th><th>Pilot threshold</th></tr><tr><td>Count accuracy</td><td>80.3%</td><td>85% or more</td></tr><tr><td>Return check rate</td><td>68.8%</td><td>90% or more</td></tr><tr><td>Orders released within 4 h</td><td>14.8%</td><td>Rising</td></tr><tr><td>Mean approval time</td><td>58.8 h</td><td>36 h (proposed)</td></tr><tr><td>Weekly active users</td><td>—</td><td>70% by week 12</td></tr></table></div>`}
function scr8(){return `<div class="card"><h3>SCR-08 Settings and audit <small>NFR-07, NFR-13 · read only here</small></h3><table>${Object.entries(SETTINGS).map(([k,v])=>`<tr><td>${k}</td><td>${v}</td></tr>`).join('')}</table></div><div class="card"><h3>Audit entries (this session)</h3>${PERM[role].audit?`<table id="audit"><tr><th>Time</th><th>User</th><th>Action</th><th>Table</th><th>Key</th><th>Detail</th></tr>${S.audit.map(a=>`<tr><td>${a.t}</td><td>${a.u}</td><td>${a.a}</td><td>${a.e}</td><td>${a.k}</td><td>${a.d}</td></tr>`).join('')||'<tr><td colspan=6>Nothing yet.</td></tr>'}</table>`:'<p>Your role cannot read the audit log.</p>'}</div>`}
function bind(){
 const g=(s,fn)=>document.querySelectorAll(s).forEach(fn);
 const q=$('#q');if(q){$('#go').onclick=()=>{window._q=q.value;act();render()}}
 g('[data-rel]',b=>b.onclick=()=>{act();const o=S.orders.find(x=>x.id===b.dataset.rel);const bad=o.lines.find(l=>avail(o.site,l.sku)<l.q);
  if(bad){say('Cannot release '+o.id+': only '+avail(o.site,bad.sku)+' of '+bad.sku+' available, '+bad.q+' needed (RULE-01).','err')}
  else{o.lines.forEach(l=>{S.stock.find(x=>x.site===o.site&&x.sku===l.sku).res+=l.q});o.status='RELEASED';audit('UPDATE','customer_order',o.id,'PAID to RELEASED; stock reserved');say(o.id+' released and stock reserved.')}render()});
 g('[data-pick]',b=>b.onclick=()=>{act();const[id,i]=b.dataset.pick.split(':');const l=S.orders.find(x=>x.id===id).lines[+i];l.picked=l.q;audit('UPDATE','order_line',id+'#'+i,'picked');render()});
 g('[data-short]',b=>b.onclick=()=>{act();const[id,i]=b.dataset.short.split(':');const l=S.orders.find(x=>x.id===id).lines[+i];const v=prompt('Quantity found (0 to '+(l.q-1)+')','0');if(v===null)return;l.picked=Math.max(0,Math.min(l.q-1,parseInt(v)||0));
  const n='EX-'+String(S.exceptions.length+1).padStart(4,'0');S.exceptions.push({id:n,order:id,type:'STOCK_SHORT',resolution:'',notified:false,status:'OPEN'});audit('CREATE','exception_record',n,'short pick on '+l.sku);say('Short pick recorded. Exception '+n+' raised before any substitute is chosen (RULE-03).');render()});
 g('[data-res]',s=>s.onchange=()=>{act();S.exceptions.find(e=>e.id===s.dataset.res).resolution=s.value;render()});
 g('[data-notify]',b=>b.onclick=()=>{act();const e=S.exceptions.find(x=>x.id===b.dataset.notify);e.notified=true;S.notices.push(e.id);audit('CREATE','notification',e.id,'customer told once');say('Customer notice queued (target '+SETTINGS.NOTICE_MINUTES+' minutes).');render()});
 g('[data-resolve]',b=>b.onclick=()=>{act();const e=S.exceptions.find(x=>x.id===b.dataset.resolve);if(!e.notified){say('Cannot close: customer has not been told (RULE-04).','err')}else{e.status='CLOSED';audit('UPDATE','exception_record',e.id,'closed: '+e.resolution);say(e.id+' closed.')}render()});
 g('[data-app]',b=>b.onclick=()=>{act();const[id,d]=b.dataset.app.split(':');const a=S.approvals.find(x=>x.id===id);a.status=d==='A'?'APPROVED':'REJECTED';audit('APPROVE','approval',id,a.status);say(id+' '+a.status.toLowerCase()+'.');render()});
 g('[data-chk]',c=>c.onchange=()=>{act();const[id,k]=c.dataset.chk.split(':');S.returns.find(r=>r.id===id).check[k]=c.checked});
 g('[data-done]',b=>b.onclick=()=>{act();const r=S.returns.find(x=>x.id===b.dataset.done);if(Object.values(r.check).some(v=>!v)){say('The standard check is not complete: tick all four items first (RULE-08).','err')}else{r.done=true;audit('UPDATE','return_request',r.id,'standard check done');say(r.id+': check complete. Refund is now possible.')}render()});
 g('[data-refund]',b=>b.onclick=()=>{act();const r=S.returns.find(x=>x.id===b.dataset.refund);if(r.amount>SETTINGS.AGENT_REFUND_LIMIT&&role==='SR-05'){r.sup=true;audit('CREATE','refund',r.id,'sent to supervisor, AUD '+r.amount);say(r.id+' is above the agent limit (AUD '+SETTINGS.AGENT_REFUND_LIMIT+') and goes to a supervisor (RULE-10).')}else{r.refunded=true;audit('CREATE','refund',r.id,'AUD '+r.amount);say(r.id+' refunded: AUD '+r.amount+'.')}render()});
}
$('#role').innerHTML=Object.entries(ROLES).map(([k,v])=>`<option value="${k}" ${k===role?'selected':''}>${k} ${v}</option>`).join('');
$('#role').onchange=e=>{role=e.target.value;msg=null;const first=SCREENS.find(s=>allowed(s[2]));screen=first?first[0]:'SCR-07';render()};
$('#site').onchange=e=>{site=e.target.value;msg=null;render()};
render();
</script></body></html>'''
HTML=HTML.replace('__PERM__',PERM_JS).replace('__ROLES__',ROLES_JS)
open(f'{ROOT8}/R360_P08_CanvasAppPrototype_v1.0.html','w').write(HTML)
print(len(HTML))
