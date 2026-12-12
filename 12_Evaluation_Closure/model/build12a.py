import json, numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from p12data import *
S=json.load(open(M12+'/sim_out.json')); K=S['kpis']; M=S['money']
plt.rcParams.update({'font.size':9,'axes.spines.top':False,'axes.spines.right':False})
# fig 1: share of the gap closed (p10-p90), against 100% = target
fig,ax=plt.subplots(figsize=(7.2,3.6))
names=[f"{k['id']} {k['name']}" for k in K]
for i,k in enumerate(K):
    gap=k['target']-k['base']
    sh=lambda v:(v-k['base'])/gap*100
    lo,md,hi=sorted([sh(k['p10']),sh(k['p50']),sh(k['p90'])])
    ax.barh(i,hi-lo,left=lo,color='#9bb7d4',height=0.5)
    ax.plot([md,md],[i-0.3,i+0.3],color='#1f4e79',lw=2)
ax.axvline(100,color='#a33',ls='--',lw=1); ax.text(100,-0.9,'target',color='#a33',ha='center')
ax.set_yticks(range(len(K))); ax.set_yticklabels(names); ax.invert_yaxis()
ax.set_xlim(0,105); ax.set_xlabel('Share of the gap from baseline to target that is closed (%), simulated')
ax.set_title('SIMULATED: bar = 10th to 90th percentile, line = median',fontsize=9)
plt.tight_layout(); plt.savefig(FIG+'/R360_P12_KPIGapClosed_v1.0.png',dpi=140); plt.close()
# fig 2: cumulative net cash
fig,ax=plt.subplots(figsize=(6.4,3.4))
x=[0,1,2,3]
ax.fill_between(x,M['cum_p10'],M['cum_p90'],color='#c9dbee',label='10th to 90th percentile')
ax.plot(x,M['cum_p50'],color='#1f4e79',lw=2,label='Median'); ax.axhline(0,color='#555',lw=0.8)
ax.set_xticks(x); ax.set_xticklabels(['Year 0\n(spend)','Year 1','Year 2','Year 3'])
ax.set_ylabel('Cumulative net cash, AUD (undiscounted)'); ax.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v,_:f'{v/1000:.0f}k'))
ax.set_title('SIMULATED staged route: cumulative net cash',fontsize=9); ax.legend(frameon=False,loc='upper left')
plt.tight_layout(); plt.savefig(FIG+'/R360_P12_CumulativeCash_v1.0.png',dpi=140); plt.close()
# fig 3: P(NPV>0) vs recovery share
fig,ax=plt.subplots(figsize=(6.4,3.2))
sx=[s[0]*100 for s in S['sens']]; sy=[s[1]*100 for s in S['sens']]
ax.plot(sx,sy,marker='o',color='#1f4e79'); ax.axvline(M['breakeven_share']*100,color='#a33',ls='--',lw=1)
ax.text(M['breakeven_share']*100+0.7,8,f"break-even {M['breakeven_share']*100:.1f}%",color='#a33')
ax.set_xlabel('Share of leakage recovered (fixed), %'); ax.set_ylabel('Chance 3-year NPV > 0 (%)'); ax.set_title('SIMULATED: how much recovery the staged route needs',fontsize=9)
plt.tight_layout(); plt.savefig(FIG+'/R360_P12_BreakEven_v1.0.png',dpi=140); plt.close()
# ---------- D12.01 ----------
OWN={'L1':('ST-08 Craig Mulholland','KPI-01, KPI-02'),'L2':('ST-08 Craig Mulholland','KPI-05'),'L3':('ST-08 Craig Mulholland','KPI-03, KPI-05'),'L4':('ST-09 Procurement Manager','KPI-06'),'L5':('ST-03 CFO delegate','KPI-09'),'L6':('ST-10 Sophie Kowalski','KPI-11'),'L7':('ST-10 Sophie Kowalski','KPI-08'),'L8':('ST-09 Procurement Manager','KPI-01, KPI-02')}
rng=np.random.default_rng(20261211); N=S['N']
g=rng.triangular(0.10,0.25,0.40,N); asm=np.where(rng.random(N)<0.70,1.0,0.6)
rows=[]
for l in S['lines']:
    f=g*asm if l['id'] in('L1','L8') else g
    p=np.percentile(l['cashable']*f,[10,50,90])
    rows.append([l['id'],l['line'],f"{l['ph02']:,.0f}",l['grade'],f"{l['cashable']:,.0f}",f"{p[0]:,.0f} / {p[1]:,.0f} / {p[2]:,.0f}",OWN[l['id']][0]+' (proposed)',OWN[l['id']][1]])
t=head('BenefitsRealisationReport','Benefits Realisation Report','D12.01','Ch 3, 15 Benefits realisation · Benefit owners · Simulated outcomes · ROI after the fact','Simulated','Lead BA')
t+=f"""> **Read this first.** Retail360 has not been built or switched on, so **no benefit has been realised and none is measured here**. Every "after" figure in this report is a simulated result: a draw from the assumptions in the business case (`D05.07`, `D05.10`), repeated {N:,} times. It is not a business outcome, a forecast or a promise. What this report really delivers is (1) the chain that links each benefit to an owner and a measure, (2) a view of what the funded route could plausibly deliver, and (3) a measurement plan for when the real numbers exist.

## 1. What was funded and what it was meant to recover

The Steering decision (role-played, `D05.13`, DEC-08) was the staged route: OPT-01 (policy and standards, AUD 20,000) now, then OPT-02 (light automation, AUD 120,000) after an evidence check; AUD 200,000 committed of the AUD 450,000 envelope. The case rests on a pool of cash leakage of AUD {S['pool_total']:,.0f} a year (cashable basis, `D05.07`), taken from AUD 636,398 measured in Phase 02, graded for evidence strength. DEC-09 requires a named owner and a monthly measure for each line.

## 2. The benefit chain: line, owner, measure

Years 2 onward, once all sites are live. Values are AUD a year. The last-but-one column is the simulated range 10th / 50th / 90th percentile of what the line could recover under OPT-02 (share of leakage recovered 10% / 25% / 40%, the same triangle as the business case; the two stock-related lines are also scaled by the chance that the hourly stock export works, ASM-03).

""" + tbl(['Line','Leakage','Phase 02 value','Evidence grade','Cashable pool','Simulated recovery a year','Benefit owner','KPIs that show it'],rows)+f"""
Notes. Percentiles do not add up across lines, so the total of the medians is not the median of the total. The owners are proposals: `D05.13` asks for named owners but does not name them. Lines graded L (L3, L5, L8) are 38% of the Phase 02 pool and rest on assumptions, not measurement.

## 3. Simulated money result (staged route, 3 years, 10% discount rate)

| Measure | Value |
|---|---|
| Check: base case in this model | NPV AUD {M['base_check']:,.0f}, equal to `D05.13` (AUD 54,467) |
| Simulated mean 3-year NPV | AUD {M['npv_mean']:,.0f} |
| 10th, 50th, 90th percentile | AUD {M['npv_p10']:,.0f} / {M['npv_p50']:,.0f} / {M['npv_p90']:,.0f} |
| Chance the 3-year NPV is above zero | {M['p_pos']*100:.0f}% |
| Simulated Year 2 benefit (10th / 50th / 90th) | AUD {M['year2_benefit_p10']:,.0f} / {M['year2_benefit_p50']:,.0f} / {M['year2_benefit_p90']:,.0f} |
| Share of leakage that must be recovered for NPV = 0 | {M['breakeven_share']*100:.1f}% at the base pool; {M['breakeven_share_sim_pool']*100:.1f}% at the simulated pool mean |

![Cumulative net cash, simulated](figures/R360_P12_CumulativeCash_v1.0.png)

![Break-even recovery share, simulated](figures/R360_P12_BreakEven_v1.0.png)

**Reading.** The case is positive more often than not, but not safely: about one run in three loses money over three years. The pivot is recovery share. At the likely value (25%) the route returns AUD {M['cum_p50'][3]:,.0f} (median, undiscounted, cumulative after 3 years); at 17% it almost never pays back. This matches the Phase 05 drivers: recovery share (adoption) is what moves the result, not the pool size.

## 4. Benefits that are not money

These are in the business case as real objectives but have no dollar value here, because none was claimed in earlier phases.

| Benefit | Where it comes from | Measure | Status |
|---|---|---|---|
| Audit trail on stock, price and refund changes | BR-08, NFR-07 | KPI-12, 100% target | No baseline; cannot be simulated |
| One accountable owner per process step | BR-06, DEC-07 | Owner and deputy named per step | Named role-played; check after go-live |
| Weekly indicators from one source | BR-07 | KPI-09 reporting time | No baseline in the data (Phase 02) |
| Store process consistency | BR-10 | KPI-13 | No checklist yet, no baseline |
| Adoption | BR-10, US-40 | KPI-10 | New measure; see `D12.03` |

## 5. When the real numbers can exist

| Step | Earliest date | What is measured | Owner |
|---|---|---|---|
| Pilot read (stock, release, returns at 3 sites) | Fri 9 Apr 2027 (end of pilot weeks) | KPI-01, 03, 05, 11 at pilot sites vs their own FY2026 baseline | Product Owner |
| End of hypercare | Fri 28 May 2027 | All sites live; adoption KPI-10; first monthly KPI pack | Product Owner, Lead BA |
| First benefit review (G7) | Fri 4 Jun 2027 | Only leading indicators: too early for money | Sponsor |
| Post-implementation review 2 | Mon 9 Aug 2027 (12 weeks after Wave 3, proposed) | Full KPI set; first leakage lines re-measured | Benefit owners |
| Annual review | Mid 2028 | Cash recovered per line against `D05.07` | CFO delegate |

## 6. Limits

- The recovery triangle (10%, 25%, 40%) and the 70% chance for ASM-03 are the business case's assumptions, set by role-played judgement (`D05.10` Delphi). They were not tested by any pilot.
- The leakage pool is a Phase 02 hypothesis from synthetic data, not a ledger figure.
- No cost of training, support or maintenance beyond the AUD 15,000 a year in `D05.07` is modelled; licences are unpriced (ISS-17), so the true run cost may be higher (RSK-50).
- Customer-side and inventory-release benefits (cash released from stock) were excluded on purpose in Phase 05.
"""
w('R360_P12_BenefitsRealisationReport_v1.0.md',t)
