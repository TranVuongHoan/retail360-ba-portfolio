import sys,json;sys.path.insert(0,'.')
from p9data import *
import bimodel9 as B
F,D=B.build();O=F['FactOrders'];Rt=F['FactReturns'];K=F['FactStockCounts'];Ct=F['FactContacts'];S=F['FactStockSnapshots'];P=F['FactPurchaseRequests']
O=O.copy();O['wk']=O.OrderTs.dt.to_period('W').dt.start_time
weeks=[str(x.date()) for x in sorted(O.wk.unique())]
def kp(o,r,k,c):
    return dict(orders=len(o),rev=float(o.OrderValue.sum()),proc=float(o.ProcessingHours.mean()) if len(o) else None,rel4=float((o.ProcessingHours<=4).mean()) if len(o) else None,
      ontime=float(1-o.Late.dropna().mean()) if o.Late.notna().any() else None,err=float(o.ErrorFlag.mean()) if len(o) else None,
      retrate=len(r)/len(o) if len(o) else None,check=float(r.StandardCheckDone.mean()) if len(r) else None,dec=float(r.DecisionHours.mean()) if len(r) else None,
      cacc=float((k.CountedQty==k.SystemQty).mean()) if len(k) else None,contacts=len(c),first=float(c.FirstResponseHours.mean()) if len(c) else None,
      csat=float((c.CsatScore.dropna()>=4).mean()) if c.CsatScore.notna().any() else None)
def wkly(o):
    g=o.groupby('wk').agg(n=('OrderId','count'),p=('ProcessingHours','mean'));g=g.reindex(sorted(O.wk.unique()))
    return [None if pd.isna(x) else int(x) for x in g.n],[None if pd.isna(x) else round(float(x),2) for x in g.p]
DATA={}
for sid in ['ALL']+list(D['DimSite'].SiteId):
    if sid=='ALL':o,r,k,c=O,Rt,K,Ct
    else:o,r,k,c=O[O.FulfilSite==sid],Rt[Rt.FulfilSite==sid],K[K.LocationId==sid],Ct[Ct.FulfilSite==sid]
    d=kp(o,r,k,c);d['wk_n'],d['wk_p']=wkly(o);DATA[sid]=d
# chain-wide only
CH=dict(appr=float(P.ApprovalHours.mean()),appr8=float((P.ApprovalHours<=8).mean()),stockout=float(S.ZeroSellableQty.mean()),exped=float(P.ExpeditedFreight.mean()))
# key influencers
L=O[O.Late.notna()].copy();L['Weekend']=L.PaymentTs.dt.dayofweek>=5
res=[]
for f,lab in [('StockIssue','Stock issue at pick'),('State','Delivery state'),('Peak','Peak period'),('PromoWeek','Promo week'),('FulfilSite','Fulfilment site'),('ManualVerify','Manual verification'),('Weekend','Paid at weekend'),('Channel','Channel'),('CategoryMain','Category')]:
    for v,g in L.groupby(f):
        if len(g)<1000:continue
        rr=g.Late.mean();rest=L[L[f]!=v].Late.mean();res.append((f'{lab}: {v if v not in (1,True) else "yes"}',len(g),rr,rest,rr/rest))
res=[x for x in res if x[4]>1];res.sort(key=lambda x:-x[4]);INF=[dict(l=a,n=b,r=c,rest=d,x=e) for a,b,c,d,e in res[:8]]
json.dump(dict(DATA=DATA,CH=CH,INF=INF,weeks=weeks),open('report_data.json','w'))
BASE={'rel4':(0.04,None),}
html='''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Retail360 Operations Report (mock-up)</title>
<style>body{font-family:Segoe UI,Arial,sans-serif;margin:0;background:#f3f2f1;color:#252423}header{background:#1f3864;color:#fff;padding:10px 18px;display:flex;justify-content:space-between;align-items:center}
.tag{background:#ffb900;color:#000;padding:2px 8px;border-radius:3px;font-size:12px}nav{background:#fff;padding:0 12px;border-bottom:1px solid #ddd}nav button{border:0;background:none;padding:10px 14px;cursor:pointer;font-size:14px}nav button.on{border-bottom:3px solid #1f3864;font-weight:600}
main{padding:14px 18px}.cards{display:grid;grid-template-columns:repeat(auto-fill,minmax(190px,1fr));gap:10px}.card{background:#fff;padding:10px 12px;border-radius:4px;box-shadow:0 1px 2px #0002}.card h4{margin:0;font-size:12px;color:#605e5c}.card .v{font-size:26px;font-weight:600}.card .s{font-size:11px;color:#605e5c}
.bad{color:#a4262c}.good{color:#107c10}.panel{background:#fff;margin-top:12px;padding:12px;border-radius:4px;box-shadow:0 1px 2px #0002}select{padding:4px}table{border-collapse:collapse;width:100%;font-size:13px}td,th{border-bottom:1px solid #eee;padding:5px;text-align:left}.foot{font-size:11px;color:#605e5c;margin-top:12px}.hid{display:none}</style></head><body>
<header><div><b>Retail360 Operations Report</b> &nbsp; FY2026 (1 Jul 2025 to 30 Jun 2026)</div><div><span class="tag">MOCK-UP: HTML, not a .pbix. Synthetic data.</span></div></header>
<nav id="nav"></nav><main><div>Site: <select id="site"></select> <span id="note" class="s"></span></div><div id="page"></div>
<div class="foot">Fictional case study. Figures are computed from the synthetic FY2026 dataset (D02.02) with the same logic as the DAX catalog (D09.09). The slicer, cards and charts imitate a Power BI report; they are not one.</div></main>
<script>
const REPORT=__DATA__;
const PAGES=['Overview','Orders','Returns and service','Approvals and stock','Key influencers'];
const SITES=Object.keys(REPORT.DATA);let page=0,site='ALL';
const pct=v=>v==null?'n/a':(v*100).toFixed(1)+'%',num=v=>v==null?'n/a':v.toLocaleString('en-AU',{maximumFractionDigits:1});
const T={proc:[24,4],rel4:[null,null],ontime:[.76,.95],err:[.08,.02],check:[null,1],dec:[null,72],cacc:[.82,.98],first:[12,2],csat:[.68,.9]};
function card(t,v,f,base,tgt,low){let s='';if(base!=null)s+='baseline asserted '+(f==pct?pct(base):num(base));if(tgt!=null)s+=' · target '+(f==pct?pct(tgt):num(tgt));
 let c='';if(v!=null&&tgt!=null)c=((low?v<=tgt:v>=tgt)?'good':'bad');return `<div class="card"><h4>${t}</h4><div class="v ${c}">${f(v)}</div><div class="s">${s}</div></div>`}
function line(vals,labels,color,h=120){const w=700,m=30,mx=Math.max(...vals.filter(x=>x!=null),1);const pts=vals.map((v,i)=>v==null?null:[m+i*(w-2*m)/(vals.length-1),h-10-(v/mx)*(h-25)]).filter(x=>x);return `<svg viewBox="0 0 ${w} ${h}" width="100%"><polyline fill="none" stroke="${color}" stroke-width="2" points="${pts.map(p=>p.join(',')).join(' ')}"/><text x="${m}" y="12" font-size="10">max ${num(mx)}</text></svg>`}
function bars(vals,color,h=120){const w=700,m=30,mx=Math.max(...vals.filter(x=>x!=null),1),bw=(w-2*m)/vals.length;return `<svg viewBox="0 0 ${w} ${h}" width="100%">${vals.map((v,i)=>v==null?'':`<rect x="${m+i*bw}" y="${h-10-(v/mx)*(h-25)}" width="${bw-1}" height="${(v/mx)*(h-25)}" fill="${color}"/>`).join('')}<text x="${m}" y="12" font-size="10">max ${num(mx)}</text></svg>`}
function render(){const d=REPORT.DATA[site],C=REPORT.CH;let h='';
 document.getElementById('note').textContent=site=='ALL'?'':'Approvals, purchase requests and stock-out rate are chain-wide and do not change with the site.';
 if(page==0){h+='<div class="cards">'+card('Orders',d.orders,num)+card('Order revenue (AUD)',d.rev,num)+card('Avg processing hours (KPI-03)',d.proc,num,24,4,true)+card('Released within 4 h',d.rel4,pct,null,null)+card('On-time delivery (KPI-04)',d.ontime,pct,.76,.95)+card('Order error rate (KPI-05)',d.err,pct,.08,.02,true)+card('Count accuracy (KPI-01)',d.cacc,pct,.82,.98)+card('Return check rate',d.check,pct,null,1)+'</div>'}
 if(page==1){h+='<div class="panel"><b>Orders per week</b>'+bars(d.wk_n,'#1f3864')+'</div><div class="panel"><b>Average processing hours per week (payment to release)</b>'+line(d.wk_p,REPORT.weeks,'#a4262c')+'</div>'}
 if(page==2){h+='<div class="cards">'+card('Return rate',d.retrate,pct)+card('Return check rate',d.check,pct,null,1)+card('Avg decision hours (KPI-11)',d.dec,num,null,72,true)+card('Contacts with a known site',d.contacts,num)+card('First response hours (KPI-08)',d.first,num,12,2,true)+card('CSAT 4-5 (KPI-07)',d.csat,pct,.68,.9)+'</div>'}
 if(page==3){const a=REPORT.DATA.ALL;h+='<div class="cards">'+card('Avg approval hours (KPI-06)',C.appr,num,48,8,true)+card('Approved within 8 h',C.appr8,pct)+card('Expedited freight share',C.exped,pct)+card('Stock-out rate (KPI-02)',C.stockout,pct,.15,.05,true)+card('Count accuracy, this site',d.cacc,pct,.82,.98)+'</div>'}
 if(page==4){h+='<div class="panel"><b>What goes with late delivery?</b> (delivered orders only, '+num(134168)+' orders, '+pct(.2483)+' late). A simple comparison of the late rate when a factor is present against when it is not; Power BI\\'s Key influencers visual uses a statistical model, so its ranking could differ.<table><tr><th>Factor</th><th>Orders</th><th>Late rate</th><th>Late rate otherwise</th><th>Times more likely</th></tr>'+REPORT.INF.map(x=>`<tr><td>${x.l}</td><td>${num(x.n)}</td><td>${pct(x.r)}</td><td>${pct(x.rest)}</td><td>${x.x.toFixed(2)}x</td></tr>`).join('')+'</table></div>'}
 document.getElementById('page').innerHTML=h}
document.getElementById('nav').innerHTML=PAGES.map((p,i)=>`<button data-i="${i}" class="${i==0?'on':''}">${p}</button>`).join('');
document.querySelectorAll('nav button').forEach(b=>b.onclick=()=>{page=+b.dataset.i;document.querySelectorAll('nav button').forEach(x=>x.classList.remove('on'));b.classList.add('on');render()});
const sel=document.getElementById('site');sel.innerHTML=SITES.map(s=>`<option value="${s}">${s=='ALL'?'All sites':s}</option>`).join('');sel.onchange=()=>{site=sel.value;render()};render();
</script></body></html>'''
open(f'{ROOT9}/R360_P09_PowerBIReport_v1.0.html','w').write(html.replace('__DATA__',json.dumps(dict(DATA=DATA,CH=CH,INF=INF,weeks=weeks))))
print('ok',len(html),DATA['ALL']['orders'],DATA['STR-01']['orders'],sum(DATA[s]['orders'] for s in DATA if s!='ALL'))
