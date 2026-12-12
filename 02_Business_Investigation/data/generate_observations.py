"""SIMULATED field data: activity sampling observations and the operations survey. Invented; seeded. Reproducible."""
import numpy as np, pandas as pd, json, scipy.stats as st
rng = np.random.default_rng(20260727)
def wilson(k, N, z=1.96):
    ph = k/N; den = 1+z*z/N; ctr = (ph+z*z/(2*N))/den; hw = z*np.sqrt(ph*(1-ph)/N+z*z/(4*N*N))/den; return [round(100*(ctr-hw),1), round(100*(ctr+hw),1)]
# ------------- ACTIVITY SAMPLING (SIMULATED) -------------
WH = {'Picking and packing':.40,'Dispatch labelling and loading':.09,'Receiving and putaway':.10,'Moving between locations (necessary)':.08,
      'Searching for stock or locations':.075,'Re-keying or reconciling orders in Excel':.075,'Chasing stock or release by phone/email':.04,'Waiting (release, transfer, approval)':.055,'Break / idle':.075}
CS = {'Answering customers':.30,'Looking up order status across systems':.14,'Re-keying or copying between systems':.10,'Chasing warehouse or store for an answer':.12,
      'Processing returns and refunds':.12,'Reporting and admin':.07,'Waiting (for reply or approval)':.05,'Break / idle':.10}
cat_va = {'Picking and packing':'Value-adding','Dispatch labelling and loading':'Value-adding','Receiving and putaway':'Value-adding','Moving between locations (necessary)':'Necessary non-value-adding',
          'Searching for stock or locations':'Avoidable','Re-keying or reconciling orders in Excel':'Avoidable','Chasing stock or release by phone/email':'Avoidable','Waiting (release, transfer, approval)':'Avoidable','Break / idle':'Break',
          'Answering customers':'Value-adding','Looking up order status across systems':'Avoidable','Re-keying or copying between systems':'Avoidable','Chasing warehouse or store for an answer':'Avoidable',
          'Processing returns and refunds':'Value-adding','Reporting and admin':'Necessary non-value-adding','Waiting (for reply or approval)':'Avoidable'}
rows = []
def mk(unit, sites, probs, n, days):
    acts = list(probs); p = np.array(list(probs.values())); p /= p.sum()
    for i in range(n):
        site = sites[rng.integers(len(sites))]
        pp = p.copy()
        if site == 'WH-02' and unit == 'Warehouse':   # smaller team, more chasing and waiting
            pp = pp * np.array([1,1,1,1,1.2,1.1,1.6,1.5,1]); pp /= pp.sum()
        rows.append(dict(obs_id=f'{unit[:2].upper()}-{i+1:04d}', unit=unit, site=site, day=int(rng.integers(1, 11)), slot=int(rng.integers(0, 8)), activity=rng.choice(acts, p=pp)))
mk('Warehouse', ['WH-01','WH-02'], WH, 420, 10); mk('Customer Service', ['Head office'], CS, 360, 10)
A = pd.DataFrame(rows); A['class'] = A.activity.map(cat_va); A.to_csv('activity_sampling_observations.csv', index=False)
S = {}
for u, g in A.groupby('unit'):
    t = g.activity.value_counts(); S[u] = dict(n=len(g), by_activity={k: dict(k=int(v), pct=round(100*v/len(g),1), ci=wilson(int(v), len(g))) for k, v in t.items()},
        by_class={k: dict(k=int(v), pct=round(100*v/len(g),1), ci=wilson(int(v), len(g))) for k, v in g['class'].value_counts().items()})
wh = A[A.unit == 'Warehouse']; ct = pd.crosstab(wh.site, wh.activity.isin(['Chasing stock or release by phone/email','Waiting (release, transfer, approval)']))
S['wh_site_test'] = dict(wh01=round(100*ct.loc['WH-01', True]/ct.loc['WH-01'].sum(),1), wh02=round(100*ct.loc['WH-02', True]/ct.loc['WH-02'].sum(),1), p=float(st.chi2_contingency(ct)[1]))
# re-keying hours -> L3 re-test (assumed FTE and hours)
FTE_WH, FTE_CS, HRS = 22, 12, 1700
rk_wh = S['Warehouse']['by_activity']['Re-keying or reconciling orders in Excel']['pct']/100; rk_cs = S['Customer Service']['by_activity']['Re-keying or copying between systems']['pct']/100
lk_cs = S['Customer Service']['by_activity']['Looking up order status across systems']['pct']/100
hours = (rk_wh*FTE_WH + rk_cs*FTE_CS + 0.5*lk_cs*FTE_CS)*HRS   # half of lookup time assumed avoidable with one record
S['rekey'] = dict(rk_wh=rk_wh, rk_cs=rk_cs, lk_cs=lk_cs, fte_wh=FTE_WH, fte_cs=FTE_CS, hours_per_fte=HRS, hours=round(hours), min_per_order=round(hours*60/180000,2))
json.dump(S, open('results_activity.json','w'), indent=1)
print(json.dumps({k:{a:b for a,b in v.items() if a!='by_activity'} if isinstance(v,dict) and 'by_activity' in v else v for k,v in S.items()}, indent=0)[:1800]); print(S['rekey'])
for u in ['Warehouse','Customer Service']:
    print(u, {k:(v['pct'],v['ci']) for k,v in S[u]['by_activity'].items()})
# ------------- SURVEY (SIMULATED) -------------
items = [('S1','I can trust the stock quantity shown on my screen',[2.4,2.5,2.2]),('S2','Customers are told an item is available and then it is not',[4.0,3.8,3.9]),
 ('S3','I re-enter the same information in more than one place',[3.6,4.2,4.1]),('S4','Getting an approval or decision takes longer than it should',[3.8,3.9,3.5]),
 ('S5','I know who owns the problem when an order goes wrong',[2.6,3.0,2.9]),('S6','I get the information I need to do my job when I need it',[2.5,2.8,2.7]),
 ('S7','Returns are handled the same way whoever is on shift',[2.1,2.8,2.6]),('S8','My team follows the same process as other teams',[2.0,3.0,2.8]),
 ('S9','Training for past system changes was adequate',[2.2,2.6,2.4]),('S10','I have time to learn a new way of working during my shift',[2.0,2.3,1.7]),
 ('S11','I would welcome one screen showing stock across all stores and warehouses',[4.2,4.4,4.3]),('S12','I worry a new system would be used to monitor my performance',[3.7,3.2,3.6])]
pops = {'Stores':(102,66),'Warehouses':(26,24),'Customer Service':(14,13)}
recs = []
for ui, (u, (pop, n)) in enumerate(pops.items()):
    for r in range(n):
        lat = rng.normal(0, .55)   # respondent leniency
        for code, txt, means in items:
            v = int(np.clip(np.round(means[ui] + lat*(1 if code not in ('S1','S5','S6','S7','S8','S9','S10') else 1) + rng.normal(0, .8)), 1, 5)); recs.append((f'R{ui}{r:03d}', u, code, v))
Sv = pd.DataFrame(recs, columns=['respondent','unit','item','score']); Sv.to_csv('survey_responses.csv', index=False)
W = Sv.pivot(index='respondent', columns='item', values='score'); W['unit'] = Sv.drop_duplicates('respondent').set_index('respondent').unit
out = {'population': {u: dict(pop=p, n=n, rate=round(100*n/p,1)) for u, (p, n) in pops.items()}, 'items': {}}
tot_pop = sum(p for p, _ in pops.values()); tot_n = sum(n for _, n in pops.values()); out['total'] = dict(pop=tot_pop, n=tot_n, rate=round(100*tot_n/tot_pop,1))
for code, txt, _ in items:
    x = W[code]; agree = (x >= 4)
    kw = st.kruskal(*[W[W.unit == u][code] for u in pops])
    out['items'][code] = dict(text=txt, mean=round(x.mean(),2), agree=round(100*agree.mean(),1), ci=wilson(int(agree.sum()), len(x)), by_unit={u: round(W[W.unit == u][code].mean(),2) for u in pops}, kw_p=float(kw.pvalue))
pos = ['S1','S5','S6','S7','S8','S9','S10']; k = len(pos); var_i = W[pos].var(ddof=1).sum(); var_t = W[pos].sum(axis=1).var(ddof=1)
out['alpha_operations_subscale'] = round(k/(k-1)*(1-var_i/var_t), 2)
json.dump(out, open('results_survey.json', 'w'), indent=1)
print(out['total'], out['alpha_operations_subscale']); [print(c, v['mean'], v['agree'], v['by_unit'], round(v['kw_p'],4)) for c, v in out['items'].items()]
