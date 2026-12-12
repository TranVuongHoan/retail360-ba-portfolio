import sys,json;sys.path.insert(0,'.')
from p9data import *
import bimodel9 as B
F,D=B.build();S=D['DimSite'];print(S.to_string())
R=json.load(open('results9.json'));RD=json.load(open('report_data.json'));RT=json.load(open('report_test.json'))
SITE_FACTS={'FactOrders':'FulfilSite','FactReturns':'FulfilSite','FactContacts':'FulfilSite','FactStockCounts':'LocationId','FactWalkinSales':'StoreId'}
ROLES={ # role: (allowed sites or None for all, purchase filter)
 'Executive':(None,'all'),'Finance':(None,'all'),
 'Warehouse manager':(list(S[S.SiteType=='Warehouse'].SiteId),'Warehouse'),
}
for st in sorted(S[S.SiteType=='Store'].SiteState.unique()):ROLES[f'State manager {st}']=(list(S[(S.SiteType=='Store')&(S.SiteState==st)].SiteId),'none')
ROLES['Store manager STR-01']=(['STR-01'],'none');ROLES['Store manager STR-07']=(['STR-07'],'none')
def view(role):
    sites,pur=ROLES[role];out={}
    for t,c in SITE_FACTS.items():
        df=F[t];out[t]=len(df) if sites is None else int(df[c].isin(sites).sum())
    P=F['FactPurchaseRequests'];out['FactPurchaseRequests']={'all':len(P),'Warehouse':int((P.RequestedBy=='Warehouse').sum()),'none':0}[pur]
    out['FactStockSnapshots']=len(F['FactStockSnapshots'])  # chain-wide by decision
    return out
V={r:view(r) for r in ROLES}
T={t:len(F[t]) for t in F}
checks=[]
store_roles=[r for r in ROLES if r.startswith('State')]
checks.append(('State roles plus warehouse partition orders',sum(V[r]['FactOrders'] for r in store_roles)+V['Warehouse manager']['FactOrders']==T['FactOrders']))
checks.append(('State roles plus warehouse partition returns',sum(V[r]['FactReturns'] for r in store_roles)+V['Warehouse manager']['FactReturns']==T['FactReturns']))
checks.append(('Contacts: site roles see only linked-site contacts',sum(V[r]['FactContacts'] for r in store_roles)+V['Warehouse manager']['FactContacts']==T['FactContacts']-int(F['FactContacts'].FulfilSite.isna().sum())))
sm=F['FactOrders'][F['FactOrders'].FulfilSite=='STR-01']
checks.append(('Store manager STR-01 sees only STR-01 orders',V['Store manager STR-01']['FactOrders']==len(sm) and set(sm.FulfilSite)=={'STR-01'}))
checks.append(('Store and state roles see no purchase requests',all(V[r]['FactPurchaseRequests']==0 for r in ROLES if r.startswith(('Store','State')))))
checks.append(('Executive and Finance see every row',all(V[r][t]==T[t] for r in('Executive','Finance') for t in SITE_FACTS)))
checks.append(('Warehouse manager sees only warehouse purchase requests',V['Warehouse manager']['FactPurchaseRequests']==int((F['FactPurchaseRequests'].RequestedBy=='Warehouse').sum())))
# leak scenario: what would a store manager see if purchase requests were NOT given a filter (relationship has no site)
leak=len(F['FactPurchaseRequests']);leakv=float(F['FactPurchaseRequests'].ValueAud.sum())
print(checks)
json.dump({'V':V,'checks':[(a,bool(b)) for a,b in checks],'leak':[leak,leakv]},open('rls9.json','w'))
# ================ D09.10
rt=RT['res'];A=RD['DATA']['ALL'];INF=RD['INF']
md=head('PowerBIReport','Power BI Report','D09.10','Ch 45 Power BI Desktop · Line and clustered column chart · Key Influencers · slicers · report pages','Simulated (HTML mock-up) with Actual figures')
md+=f"""> **This is not a .pbix file.** Power BI Desktop was not available, so the report is an interactive HTML mock-up (`R360_P09_PowerBIReport_v1.0.html`) that shows what the pages would hold. Every figure comes from the FY2026 synthetic data using the same logic as the DAX catalog (D09.09). A real `.pbix` must be built from D09.07 to D09.09 when Power BI Desktop is available.

## 1. Pages

| Page | What it answers | Visuals | Measures |
|---|---|---|---|
| Overview | Where are we against the baseline and target? | 8 KPI cards with asserted baseline and target | M-01, M-02, M-04 to M-07, M-12, M-23 |
| Orders | How many orders and how fast are they released? | Column chart (orders per week), line chart (processing hours per week) | M-01, M-04 |
| Returns and service | Are returns checked and are customers served? | 6 cards | M-11 to M-13, M-16, M-18, M-19 |
| Approvals and stock | How long do approvals take; how often is stock out? | 5 cards; chain-wide except count accuracy | M-20 to M-24 |
| Key influencers | What goes with late delivery? | Ranked table (simple comparison) | M-06 |

A **site slicer** filters the site pages. In Power BI this would be a `DimSite` slicer; row-level security (D09.12) limits what each person can choose. Approvals and stock-out rate do not change with the site because the data has no site on those tables (D09.07).

## 2. Headline reading (all sites, FY2026)

- Orders **{A['orders']:,}**; average processing **{A['proc']:.1f} h** against a 4 h target; only **{A['rel4']*100:.1f}%** are released within 4 h.
- On-time delivery **{A['ontime']*100:.1f}%** (target 95%); order error rate **{A['err']*100:.1f}%** (target 2%).
- Return check rate **{A['check']*100:.1f}%** (target 100%); count accuracy **{A['cacc']*100:.1f}%** (target 98%); average approval **{RD['CH']['appr']:.1f} h** (target 8 h); stock-out rate **{RD['CH']['stockout']*100:.1f}%**.
- These are the Phase 02 baselines, not results of the new system. **No indicator shown here has been improved by anything built.**

## 3. Key influencers (simple version)

For delivered orders (134,168; 24.8% late), the factors with the highest late rate compared with the rest:

"""+tbl(['Factor','Orders','Late rate','Late rate otherwise','Times more likely'],[(x['l'],f"{x['n']:,}",f"{x['r']*100:.1f}%",f"{x['rest']*100:.1f}%",f"{x['x']:.2f}x") for x in INF])+"""
This is a one-factor-at-a-time comparison. Factors overlap (peak, promo weeks and stock issues occur together), so the ratios cannot be added, and none of this shows cause. The Power BI Key influencers visual uses a statistical model and may rank them differently.

## 4. Design rules applied

- One message per page, KPI cards first, baseline and target on each card; red only where the target is missed.
- Percentages to one decimal, hours to one decimal, currency in whole dollars.
- No customer data on any page; order identifiers are not shown.
- Colour is never the only signal: each card states the target in text.

## 5. Tests of the mock-up

Playwright in Google Chrome:

"""+tbl(['Check','Result'],[(a,'Pass' if b else 'FAIL') for a,b in rt])+"""
These show the mock-up behaves; they say nothing about Power BI.

## 6. Limits

- Not a .pbix; no refresh, no real slicer interactions, no mobile layout test, no accessibility check with a screen reader.
- Charts are plain lines and bars drawn in code; the 'line and clustered column' combination is two stacked charts, not one dual-axis visual.
- Year-on-year comparison is impossible: one financial year only.
"""
w('R360_P09_PowerBIReport_v1.0.md',md)
# ================ D09.11 service dashboard
html='''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Retail360 Dashboard (mock-up)</title><style>
body{font-family:Segoe UI,Arial,sans-serif;background:#f3f2f1;margin:0;padding:14px}h1{font-size:18px;margin:0 0 4px}.tag{background:#ffb900;padding:2px 8px;font-size:12px;border-radius:3px}
.grid{display:grid;grid-template-columns:repeat(4,1fr);gap:10px;margin:12px 0}.t{background:#fff;padding:12px;border-radius:4px;box-shadow:0 1px 2px #0002}.t h4{margin:0;font-size:12px;color:#605e5c}.t .v{font-size:28px;font-weight:600}.t small{color:#605e5c}
.phone{width:300px;border:6px solid #333;border-radius:22px;padding:10px;background:#f3f2f1;margin-top:10px}.phone .t{margin-bottom:8px}.bad{color:#a4262c}.qa{background:#fff;padding:10px;border-radius:4px}input{width:70%;padding:5px}
</style></head><body><h1>Retail360 Operations <span class="tag">MOCK-UP: tiles from FY2026 synthetic data, not a Power BI dashboard</span></h1><small>Workspace: Retail360 Operations (PROD) · App: Retail360 Weekly</small>
<div class="grid" id="g"></div>
<div class="qa"><b>Q&amp;A</b> (suggested questions; the box only matches these phrases) <br><input id="q" placeholder="Ask a question about your data"> <button id="ask">Ask</button><div id="a" style="margin-top:6px;color:#333"></div></div>
<h3>Phone layout</h3><div class="phone" id="p"></div>
<script>const D=__DATA__;const tiles=[['Orders',D.orders.toLocaleString(),'FY2026'],['Avg processing hours',D.proc.toFixed(1),'target 4'],['On-time delivery',(D.ontime*100).toFixed(1)+'%','target 95%'],['Order error rate',(D.err*100).toFixed(1)+'%','target 2%'],['Return check rate',(D.check*100).toFixed(1)+'%','target 100%'],['Count accuracy',(D.cacc*100).toFixed(1)+'%','target 98%'],['Avg approval hours',D.appr.toFixed(1),'target 8'],['Stock-out rate',(D.stock*100).toFixed(1)+'%','target 5%']];
const h=t=>`<div class="t"><h4>${t[0]}</h4><div class="v">${t[1]}</div><small>${t[2]}</small></div>`;g.innerHTML=tiles.map(h).join('');p.innerHTML=tiles.slice(0,4).map(h).join('');
const QA={'orders':tiles[0],'processing':tiles[1],'on-time':tiles[2],'error':tiles[3],'check':tiles[4],'count':tiles[5],'approval':tiles[6],'stock':tiles[7]};
ask.onclick=()=>{const q=document.getElementById('q').value.toLowerCase();const k=Object.keys(QA).find(k=>q.includes(k));a.textContent=k?QA[k][0]+': '+QA[k][1]+' ('+QA[k][2]+')':'No match. (A real Q&A would parse the question against the model.)'}</script></body></html>'''
dd=dict(orders=A['orders'],proc=A['proc'],ontime=A['ontime'],err=A['err'],check=A['check'],cacc=A['cacc'],appr=RD['CH']['appr'],stock=RD['CH']['stockout'])
open(f'{ROOT9}/R360_P09_PowerBIServiceDashboard_v1.0.html','w').write(html.replace('__DATA__',json.dumps(dd)))
md=head('PowerBIServiceDashboard','Power BI Service Dashboard','D09.11','Ch 45 Power BI Service · workspaces and capacities · publish report · dashboard tiles · Q&A · mobile layout · Power BI apps · comments and sharing','Design-only; tiles are Simulated')
md+="""> How the report would be published and shared. Nothing was published: there is no Power BI tenant. `R360_P09_PowerBIServiceDashboard_v1.0.html` mocks up the pinned tiles, a Q&A box and the phone layout from the same figures as the report.

## 1. Workspaces and publishing

| Item | Design |
|---|---|
| Workspaces | `Retail360 DEV` (authors), `Retail360 TEST`, `Retail360 PROD`; a deployment pipeline promotes DEV to TEST to PROD |
| Contents | One shared semantic model (D09.07), the report (D09.10), one dashboard |
| Workspace roles | Admin: Lead BA and IT; Member: BI developer; Contributor: none; Viewer: via the app only |
| Capacity | Not decided. Options are per-user licences or a capacity; the choice depends on the number of viewers and unverified licence terms (ISS-16). The pilot audience is small, so per-user is assumed; a viewer-only audience of about 150 staff points to a capacity at some point. **Not priced here.** |
| Refresh | Daily at 05:30 after F-14 (Monday 05:00) and the nightly export; a failed refresh emails the owner; no refresh during the freeze change window without change request (RULE-19) |
| Gateway | Not needed if the source is Dataverse (cloud); an on-premises data gateway is needed for file sources in a shared folder |

## 2. Dashboard tiles (pinned from the report)

| # | Tile | From | Alert |
|---|---|---|---|
| 1 | Orders | M-01 | none |
| 2 | Avg processing hours | M-04 | above 8 h (data alert to the Operations Manager) |
| 3 | On-time delivery | M-06 | below 70% |
| 4 | Order error rate | M-07 | above 9% |
| 5 | Return check rate | M-12 | below 60% |
| 6 | Count accuracy | M-23 | below 80% |
| 7 | Avg approval hours | M-20 | above 48 h |
| 8 | Stock-out rate | M-24 | above 15% |

Alert thresholds are placeholders set near the Phase 02 baselines so alerts fire when things get worse than today; they are not targets and are not agreed with the owners.

## 3. Mobile layout

The phone layout shows four tiles in one column (orders, processing hours, on-time, error rate) and puts the site slicer at the top. Managers use it on the shop floor; no export on mobile.

## 4. Q&A and sharing

- **Q&A:** featured questions such as "orders by site", "average processing hours by week", "return check rate by channel". Synonyms are added to the model (for example "dispatch" for "release") so staff vocabulary works. The mock-up matches a few keywords only.
- **App:** audience groups map to Entra groups (SR roles). Content is shared by app, not by sharing individual items.
- **Comments:** allowed on the dashboard for managers; comments are not a record of decisions (decisions go to the register).
- **Sharing:** no "share to anyone"; external sharing is off; export to CSV off for the Store viewer role (D09.12).

## 5. Limits

- Not published; capacity, licences, refresh times and data alerts are designs, not tested.
- Tile alert values are placeholders.
- The mock-up is not Power BI and does not show Q&A behaviour.
"""
w('R360_P09_PowerBIServiceDashboard_v1.0.md',md)
