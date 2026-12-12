import json, html
from p12data import *
S=json.load(open(M12+'/sim_out.json')); K=S['kpis']; M=S['money']
nobase=[('KPI-09','Management Reporting Time','hours',None,0.5,False,'No baseline in the data (Phase 02); the finance close calendar is not in the files'),
('KPI-10','System Adoption Rate','%',None,90,True,'New measure; no system yet. Defined by role in D12.03'),
('KPI-12','Audit-trail Coverage','%',None,100,True,'No audit trail exists today, so no baseline'),
('KPI-13','Store Process Consistency','%',None,100,True,'No standard checklist exists today')]
def fmt(v,u): return f"{v:.1f}" if u=='%' else (f"{v:.1f}" if v>=1 else f"{v:.2f}")
rows=[]
for k in K:
    rows.append(dict(id=k['id'],name=k['name'],unit=k['unit'],higher=k['higher'],base=k['base'],lo=k['lo'],hi=k['hi'],n=k['n'],asserted=k['asserted'],target=k['target'],worst=(k['p10'] if k['higher'] else k['p90']),p50=k['p50'],best=(k['p90'] if k['higher'] else k['p10']),reach=k['reach'],note=''))
for i,n,u,b,t,h,note in nobase:
    rows.append(dict(id=i,name=n,unit=u,higher=h,base=None,target=t,worst=None,p50=None,best=None,reach=None,note=note,asserted=None,lo=None,hi=None,n=None))
js=json.dumps(rows)
H=f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Retail360 KPI Evaluation Dashboard (simulated)</title>
<style>
body{{font:14px/1.45 system-ui,Segoe UI,Arial,sans-serif;margin:0;color:#1d2733;background:#f6f8fa}}
header{{background:#1f4e79;color:#fff;padding:14px 22px}} header h1{{margin:0;font-size:20px}} header p{{margin:4px 0 0;opacity:.9}}
.banner{{background:#fff3cd;border-bottom:1px solid #e0c36a;padding:9px 22px;font-weight:600}}
main{{padding:16px 22px;max-width:1280px;margin:auto}}
.cards{{display:flex;gap:12px;flex-wrap:wrap;margin:10px 0 16px}} .card{{background:#fff;border:1px solid #d5dde5;border-radius:6px;padding:10px 14px;min-width:170px}}
.card b{{display:block;font-size:22px;color:#1f4e79}} .card span{{font-size:12px;color:#556}}
table{{border-collapse:collapse;width:100%;background:#fff;font-size:13px}} th,td{{border:1px solid #d5dde5;padding:6px 8px;text-align:left;vertical-align:top}} th{{background:#e9eff5}}
td.n{{text-align:right;font-variant-numeric:tabular-nums}} input{{width:84px;padding:3px;font:inherit}}
.chip{{display:inline-block;padding:2px 8px;border-radius:10px;font-size:12px;color:#fff;background:#778}} .c-met{{background:#1b7f3b}} .c-ahead{{background:#2b8a6e}} .c-on{{background:#1f6fb2}} .c-behind{{background:#c77700}} .c-none{{background:#b3261e}} .c-base{{background:#6b4f9e}}
.bar{{position:relative;height:12px;background:#e3e9ef;border-radius:6px;min-width:150px}} .bar i{{position:absolute;top:0;height:12px;background:#9bb7d4;border-radius:6px}} .bar u{{position:absolute;top:-2px;width:2px;height:16px;background:#1f4e79}}
.leg td{{font-size:12.5px}} h2{{font-size:16px;margin:22px 0 6px}} .small{{font-size:12px;color:#556}} img{{max-width:100%;border:1px solid #d5dde5;background:#fff}}
</style></head><body>
<header><h1>Retail360 KPI Evaluation Dashboard</h1><p>D12.02 · 11 December 2026 · baselines measured on FY2026 synthetic data (Phase 02); results after go-live are simulated</p></header>
<div class="banner">SIMULATED RESULTS. Nothing here was measured after go-live: there is no system yet. The "Simulated" columns are {S['N']:,} random draws from the business-case assumptions. Enter real measured values in the last column once they exist; the status updates.</div>
<main>
<div class="cards">
<div class="card"><b>13</b><span>KPIs in the framework</span></div>
<div class="card"><b>9</b><span>with a measured baseline</span></div>
<div class="card"><b>0 of 9</b><span>simulated to reach target at steady state</span></div>
<div class="card"><b>{M['p_pos']*100:.0f}%</b><span>simulated chance 3-year NPV &gt; 0</span></div>
<div class="card"><b>{M['breakeven_share']*100:.1f}%</b><span>share of leakage to recover for break-even</span></div>
</div>
<h2>KPIs: baseline, target, simulated range and (later) measured value</h2>
<table id="t"><thead><tr><th>KPI</th><th>Unit</th><th>Baseline (measured)</th><th>Target</th><th>Simulated at steady state (plausible worst / median / plausible best)</th><th>Range on the way to target</th><th>Chance simulated to reach target</th><th>Measured after go-live</th><th>Status</th></tr></thead><tbody></tbody></table>
<p class="small">Baseline = Phase 02 measured value with 95% interval and n (D02.18), not the figure management asserted. Targets are from D01.07; KPI-04 uses the staged target of 85% (DEC-06). The same adoption draw moves every KPI, so the KPIs improve together; that is an assumption, not evidence.</p>
<h2>Evaluation bands (used for the status)</h2>
<table class="leg"><tr><th>Status</th><th>Rule (direction-aware)</th></tr>
<tr><td><span class="chip c-met">Target met</span></td><td>Measured value at or beyond the target.</td></tr>
<tr><td><span class="chip c-ahead">Ahead of plan</span></td><td>At or better than the simulated plausible best (the 90th percentile of improvement).</td></tr>
<tr><td><span class="chip c-on">On plan</span></td><td>At or better than the simulated plausible worst (10th percentile of improvement): inside the range the funded route is expected to give.</td></tr>
<tr><td><span class="chip c-behind">Behind plan</span></td><td>Better than baseline but short of the simulated plausible worst.</td></tr>
<tr><td><span class="chip c-none">No improvement</span></td><td>At or worse than baseline (outside the baseline interval).</td></tr>
<tr><td><span class="chip c-base">Set baseline</span></td><td>KPIs with no baseline: the first measured value becomes the baseline.</td></tr></table>
<h2>Share of the gap closed (simulated)</h2><img src="figures/R360_P12_KPIGapClosed_v1.0.png" alt="Simulated share of gap closed per KPI">
<p class="small">Reading: with the funded route, the model closes about a quarter of the gap between baseline and target. Every target in the framework is therefore a long-term aim; the first-year judgement should use the bands above, not the target. This agrees with DEC-06, which already staged four targets.</p>
</main>
<script>
const R={js};
const tb=document.querySelector('#t tbody');
const f=(v,u)=>v==null?'—':(u=='%'?v.toFixed(1):(v>=1?v.toFixed(1):v.toFixed(2)));
function cls(r,m){{
 if(m==null||isNaN(m))return ['—',''];
 if(r.base==null)return ['Set baseline','c-base'];
 const d=r.higher?1:-1, ge=(a,b)=>d*(a-b)>=0;
 if(ge(m,r.target))return ['Target met','c-met'];
 if(ge(m,r.best))return ['Ahead of plan','c-ahead'];
 if(ge(m,r.worst))return ['On plan','c-on'];
 if(d*(m-r.base)>0)return ['Behind plan','c-behind'];
 return ['No improvement','c-none'];
}}
R.forEach((r,i)=>{{
 const tr=document.createElement('tr');
 let bar='—';
 if(r.base!=null){{const g=x=>Math.max(0,Math.min(100,(x-r.base)/(r.target-r.base)*100));const a=g(r.worst),b=g(r.best),c=g(r.p50);bar=`<div class="bar" title="baseline 0, target 100"><i style="left:${{Math.min(a,b)}}%;width:${{Math.abs(b-a)}}%"></i><u style="left:${{c}}%"></u></div>`}}
 tr.innerHTML=`<td><b>${{r.id}}</b> ${{r.name}}${{r.note?'<br><span class="small">'+r.note+'</span>':''}}</td><td>${{r.unit}}</td>
 <td class="n">${{r.base==null?'No baseline':f(r.base,r.unit)+' <span class="small">('+f(r.lo,r.unit)+' to '+f(r.hi,r.unit)+', n='+r.n.toLocaleString()+')</span>'}}</td>
 <td class="n">${{f(r.target,r.unit)}}</td>
 <td class="n">${{r.base==null?'Not simulated':f(r.worst,r.unit)+' / '+f(r.p50,r.unit)+' / '+f(r.best,r.unit)}}</td><td>${{bar}}</td>
 <td class="n">${{r.reach==null?'—':(r.reach*100).toFixed(0)+'%'}}</td>
 <td><input type="number" step="any" id="m${{i}}" aria-label="Measured ${{r.id}}"></td><td id="s${{i}}">—</td>`;
 tb.appendChild(tr);
 const inp=tr.querySelector('input');
 const upd=()=>{{const v=inp.value===''?null:parseFloat(inp.value);const [t,c]=cls(r,v);document.getElementById('s'+i).innerHTML=c?`<span class="chip ${{c}}">${{t}}</span>`:'—';}};
 inp.addEventListener('input',upd);
}});
</script></body></html>"""
open(ROOT12+'/R360_P12_KPIEvaluationDashboard_v1.0.html','w').write(H)
# md note
rows_md=[]
for k in K:
    rows_md.append([k['id'],k['name'],k['unit'],fmt(k['base'],k['unit'])+f" ({fmt(k['lo'],k['unit'])} to {fmt(k['hi'],k['unit'])})",fmt(k['target'],k['unit']),(lambda a,b:f"{fmt(a,k['unit'])} / {fmt(k['p50'],k['unit'])} / {fmt(b,k['unit'])}")((k['p10'] if k['higher'] else k['p90']),(k['p90'] if k['higher'] else k['p10'])),f"{k['reach']*100:.0f}%"])
t=head('KPIEvaluationDashboard','KPI Evaluation Dashboard (note)','D12.02','Ch 3 KPI · Baseline, target and actual · Evaluation bands · Dashboard design','Simulated','Lead BA')
t+=f"""> The dashboard itself is `R360_P12_KPIEvaluationDashboard_v1.0.html` (open in a browser; no server needed). This note explains it and holds the numbers in text form. **Every value after go-live is simulated.** The measured baselines are real for the synthetic FY2026 data.

## 1. What the dashboard shows

For each of the 13 KPIs in `D01.07`: the measured baseline with its 95% interval and n (D02.18), the target (KPI-04 uses the staged 85% from DEC-06), the simulated range at steady state, the chance the simulation reaches the target, and an input box for the **measured value after go-live**. When a number is typed, the dashboard sets a status using the evaluation bands below. It keeps nothing on a server and stores nothing.

## 2. Numbers

""" + tbl(['KPI','Name','Unit','Baseline measured (95% interval)','Target','Simulated steady state: plausible worst / median / plausible best','Chance of reaching target'],rows_md)+f"""
Four KPIs have no baseline and are not simulated: KPI-09 management reporting time (no data), KPI-10 system adoption (new measure), KPI-12 audit-trail coverage and KPI-13 store process consistency (neither exists today). The first measured value for each becomes its baseline.

## 3. Evaluation bands

| Status | Rule |
|---|---|
| Target met | At or beyond the target |
| Ahead of plan | At or better than the simulated plausible best (90th percentile of improvement) |
| On plan | At or better than the simulated plausible worst (10th percentile of improvement) |
| Behind plan | Better than baseline but short of the simulated plausible worst |
| No improvement | At or worse than baseline |
| Set baseline | KPI has no baseline: first value becomes the baseline |

## 4. What the simulation says, and does not say

- **No KPI is simulated to reach its target.** With a recovery share of 10% to 40% (median 25%), the model closes about a quarter of each gap. The targets (for example 98% inventory accuracy, 4 hours to process an order) are long-term aims, not first-year results. This supports the staged targets of DEC-06 and suggests re-setting the other targets after the first measurements, as `D05.13` already requires.
- **The KPIs move together.** One adoption draw drives all of them (with the stock-record KPIs also scaled by ASM-03). Real KPIs will not move in step.
- **The bands are the useful part.** They turn a long-term target into a first-year yardstick that does not depend on trusting the simulation's median: "On plan" only says the result is inside what the business case already assumed.
- Four of the eight asserted baselines differ from the measured ones by more than 10% (Phase 02): customer satisfaction 56.3% against 68%, order processing 29.6 h against 24 h and purchase approval 58.8 h against 48 h are worse than asserted, so the real gap is larger; first response 10.5 h against 12 h is better than asserted.

![Simulated share of gap closed](figures/R360_P12_KPIGapClosed_v1.0.png)

## 5. How it is used after go-live

1. The Product Owner enters the monthly KPI values from the Power BI report (`D09.10`) once a month.
2. Status changes of two months in a row to "Behind plan" or "No improvement" go to Steering as a risk.
3. At the review dates in `D12.01` section 5, the table is re-run with the measured values and the simulation is retired for any KPI that has two measured months.
"""
w('R360_P12_KPIEvaluationDashboard_v1.0.md',t)
