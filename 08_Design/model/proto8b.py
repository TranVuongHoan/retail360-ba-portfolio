import json
from p8data import *
HTML=r'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Retail360 Operations — model-driven app prototype (HTML mock-up)</title>
<style>
*{box-sizing:border-box}body{margin:0;font:14px/1.4 system-ui,Segoe UI,Arial,sans-serif;color:#1b2433;background:#f4f6fa}
.top{background:#1F3864;color:#fff;padding:8px 14px;display:flex;gap:14px;align-items:center}.top b{font-size:16px;flex:1}
.ban{background:#fff7e0;border-bottom:1px solid #e6cf8a;padding:6px 14px;font-size:12px}
.wrap{display:flex;min-height:560px}.side{width:210px;background:#fff;border-right:1px solid #cfd6e4;padding:8px}
.side h4{margin:10px 6px 4px;font-size:11px;text-transform:uppercase;color:#5b6679}.side a{display:block;padding:7px 9px;border-radius:5px;cursor:pointer;color:#1F3864}.side a.on{background:#e3e9f7;font-weight:600}
.main{flex:1;padding:14px}.bar{display:flex;gap:8px;margin-bottom:8px;align-items:center;flex-wrap:wrap}
select,input{padding:6px;border:1px solid #cfd6e4;border-radius:5px}
table{width:100%;background:#fff;border-collapse:collapse;border:1px solid #cfd6e4}th,td{text-align:left;padding:7px 8px;border-bottom:1px solid #e8ecf3}th{background:#eef2f9;cursor:pointer}tr.row:hover{background:#f0f4fc;cursor:pointer}
.card{background:#fff;border:1px solid #cfd6e4;border-radius:8px;padding:12px;margin-bottom:10px}.tabs{display:flex;gap:2px;margin:8px 0}.tabs button{border:1px solid #cfd6e4;background:#fff;padding:6px 12px;cursor:pointer}.tabs button.on{background:#1F3864;color:#fff}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:10px}.lbl{font-size:11px;color:#5b6679}.v{font-weight:600}
.bars div{display:flex;align-items:center;gap:8px;margin:4px 0}.bars span.b{display:inline-block;height:16px;background:#1F3864}
.rule{background:#fde8e8;border:1px solid #f3b4b4;padding:8px;border-radius:6px;margin:8px 0;font-size:13px}.ok{background:#e6f6ec;border:1px solid #a8dcb9}
.pill{background:#e6ebf5;border-radius:10px;padding:1px 8px;font-size:12px}button.act{background:#1F3864;color:#fff;border:0;padding:7px 12px;border-radius:5px;cursor:pointer}
footer{padding:8px 14px;font-size:12px;color:#5b6679}
</style></head><body>
<div class="top"><b>Retail360 Operations</b><span>Signed in as: <select id="role"><option value="SR-04">SR-04 Warehouse supervisor</option><option value="SR-05">SR-05 Customer Service agent</option><option value="SR-10">SR-10 IT administrator</option></select></span></div>
<div class="ban"><b>Simulated.</b> HTML mock-up of a Power Apps model-driven app (D08.10). It was not built in the app designer. Sitemap, views and forms follow D08.11; data is synthetic.</div>
<div class="wrap"><div class="side" id="side"></div><div class="main" id="main"></div></div>
<footer>Fictional case study. Retail360 is an invented retailer. AI use: see README, “How AI was used”.</footer>
<script>
const SITEMAP=[['Stock',[['stock','Stock levels'],['moves','Movements'],['counts','Counts']]],['Orders',[['orders','Orders'],['ship','Shipments']]],['Exceptions',[['exc','Open exceptions']]],['Returns',[['ret','Returns'],['ref','Refunds']]],['Purchasing',[['pr','Requests'],['appr','Approvals']]],['Insight',[['dash','Weekly dashboard']]],['Admin',[['set','Settings'],['aud','Audit log']]]];
const ACCESS={'SR-04':['stock','moves','counts','orders','ship','exc','dash'],'SR-05':['orders','exc','ret','ref'],'SR-10':['stock','moves','counts','orders','exc','aud','set','dash']};
const D={orders:[['SO-100231','PAID','WH-01','19','AUD 412.00'],['SO-100233','PAID','WH-01','41','AUD 96.00'],['SO-100228','RELEASED','WH-01','6','AUD 129.00'],['SO-100225','PICKED','Marion','2','AUD 58.00']],
 exc:[['EX-0001','SO-100225','STOCK_SHORT','Not told','OPEN'],['EX-0002','SO-100219','LATE','Told','OPEN'],['EX-0003','SO-100214','DAMAGED','Told','OPEN'],['EX-0004','SO-100203','STOCK_SHORT','Told','CLOSED']],
 stock:[['WH-01','SKU-1001','40','6','34'],['Marion','SKU-1001','3','1','2'],['Modbury','SKU-1001','0','0','0']],
 ret:[['RT-000871','SO-100190','REQUESTED','No','AUD 180.00'],['RT-000872','SO-100181','CHECKED','Yes','AUD 640.00']],
 set:[['AGENT_REFUND_LIMIT','250','PROPOSED'],['COUNT_TOLERANCE_PCT','5','PROPOSED'],['CLOCK_COO','24','PROPOSED']],
 aud:[['09:14','SR-04','UPDATE','customer_order','SO-100231']]};
const H={orders:['Order','Status','Fulfilled by','Waiting (h)','Value'],exc:['Exception','Order','Type','Customer told','Status'],stock:['Site','SKU','On hand','Reserved','Available'],ret:['Return','Order','Status','Check done','Refund'],set:['Setting','Value','Status'],aud:['Time','User','Action','Table','Key']};
const T={orders:'Active orders',exc:'Open exceptions',stock:'Stock levels',ret:'Returns',set:'Settings',aud:'Audit log (append only)',moves:'Stock movements',counts:'Stock counts',ship:'Shipments',ref:'Refunds',pr:'Purchase requests',appr:'Approvals'};
let role='SR-04',cur='orders',sel=null,tab='General',sortc=0,flt='';
const $=s=>document.querySelector(s);
function side(){$('#side').innerHTML=SITEMAP.map(g=>`<h4>${g[0]}</h4>`+g[1].map(i=>`<a data-k="${i[0]}" class="${cur===i[0]?'on':''}" style="${ACCESS[role].includes(i[0])?'':'opacity:.35;pointer-events:none'}">${i[1]}</a>`).join('')).join('');document.querySelectorAll('.side a').forEach(a=>a.onclick=()=>{cur=a.dataset.k;sel=null;render()})}
function view(){if(cur==='dash')return dash();if(!D[cur])return `<h3>${T[cur]}</h3><div class="card">View defined in the sitemap (D08.11); not drawn in this mock-up.</div>`;
 let rows=D[cur].filter(r=>!flt||r.join(' ').toLowerCase().includes(flt.toLowerCase())).sort((a,b)=>String(a[sortc]).localeCompare(String(b[sortc]),undefined,{numeric:true}));
 return `<h3>${T[cur]}</h3><div class="bar"><input id="flt" placeholder="Search this view" value="${flt}"><span class="pill">${rows.length} records</span>${cur==='exc'?'<span class="pill">System view: Open exceptions</span>':''}</div><table><tr>${H[cur].map((h,i)=>`<th data-c="${i}">${h}${sortc===i?' ▲':''}</th>`).join('')}</tr>${rows.map((r,i)=>`<tr class="row" data-i="${D[cur].indexOf(r)}">${r.map(c=>`<td>${c}</td>`).join('')}</tr>`).join('')}</table>`}
function form(){const r=D[cur][sel];
 let body='';
 if(cur==='orders'){body=tab==='General'?`<div class="grid"><div><div class="lbl">Order</div><div class="v">${r[0]}</div></div><div><div class="lbl">Status</div><div class="v">${r[1]}</div></div><div><div class="lbl">Fulfilled by</div><div class="v">${r[2]}</div></div><div><div class="lbl">Value</div><div class="v">${r[4]}</div></div></div>${r[1]==='PAID'&&+r[3]>12?'<div class="rule">Waiting '+r[3]+' h: over the 12 h weekend target (RULE-02).</div>':''}`:(tab==='Lines'?'<table><tr><th>SKU</th><th>Qty</th><th>Picked</th></tr><tr><td>SKU-1001</td><td>2</td><td>—</td></tr></table>':'<p>No exceptions on this order.</p>')}
 else if(cur==='exc'){body=tab==='General'?`<div class="grid"><div><div class="lbl">Exception</div><div class="v">${r[0]}</div></div><div><div class="lbl">Order</div><div class="v">${r[1]}</div></div><div><div class="lbl">Type</div><div class="v">${r[2]}</div></div><div><div class="lbl">Customer told</div><div class="v">${r[3]}</div></div></div>${r[3]==='Not told'?'<div class="rule">Business rule BR-DV-04: this exception cannot be closed until the customer has been told once (RULE-04). The Resolved field is locked.</div>':'<div class="rule ok">Customer told. The exception can be closed.</div>'}`:'<p>Timeline: raised 09:02 by picker; notice queued 09:03.</p>'}
 else body='<div class="grid">'+H[cur].map((h,i)=>`<div><div class="lbl">${h}</div><div class="v">${r[i]}</div></div>`).join('')+'</div>';
 return `<div class="bar"><button class="act" id="back">← Back to ${T[cur]}</button></div><div class="card"><h3>${r[0]}</h3><div class="tabs">${['General','Lines','Timeline'].filter(t=>cur==='orders'||cur==='exc'||t==='General').map(t=>`<button class="${tab===t?'on':''}" data-t="${t}">${t==='Lines'&&cur==='exc'?'Timeline':t}</button>`).join('')}</div>${body}</div>`}
function dash(){const c={STOCK_SHORT:2,LATE:1,DAMAGED:1};return `<h3>Weekly dashboard</h3><div class="grid"><div class="card"><h4>Open exceptions by type <small>(chart on the Exception table)</small></h4><div class="bars">${Object.entries(c).map(([k,v])=>`<div><span style="width:110px">${k}</span><span class="b" style="width:${v*60}px"></span> ${v}</div>`).join('')}</div></div><div class="card"><h4>Orders waiting for release by hours <small>(chart)</small></h4><div class="bars">${[['0 to 4',1],['4 to 12',0],['12 or more',2]].map(([k,v])=>`<div><span style="width:110px">${k}</span><span class="b" style="width:${v*60}px"></span> ${v}</div>`).join('')}</div></div></div><div class="card"><b>Weekly indicators</b> come from the r360_weekly_indicator table, written by flow F-14. No results are shown because none exist yet.</div>`}
function render(){side();$('#main').innerHTML=sel!==null?form():view();
 document.querySelectorAll('tr.row').forEach(r=>r.onclick=()=>{sel=+r.dataset.i;tab='General';render()});
 document.querySelectorAll('th[data-c]').forEach(h=>h.onclick=()=>{sortc=+h.dataset.c;render()});
 const f=$('#flt');if(f)f.oninput=e=>{flt=e.target.value;render();$('#flt').focus();const l=$('#flt').value.length;$('#flt').setSelectionRange(l,l)};
 const b=$('#back');if(b)b.onclick=()=>{sel=null;render()};
 document.querySelectorAll('.tabs button').forEach(t=>t.onclick=()=>{tab=t.dataset.t;render()})}
$('#role').onchange=e=>{role=e.target.value;cur=ACCESS[role][0];sel=null;render()};
render();
</script></body></html>'''
open(f'{ROOT8}/R360_P08_ModelDrivenAppPrototype_v1.0.html','w').write(HTML);print(len(HTML))
