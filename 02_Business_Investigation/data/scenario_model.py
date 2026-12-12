"""Scenario analysis inputs: counterfactual late rates from the Phase 02 logistic model (association, not causal proof) and leakage re-test."""
import pandas as pd, numpy as np, json, warnings; warnings.filterwarnings('ignore')
import statsmodels.formula.api as smf
o = pd.read_csv('clean_orders.csv.gz', parse_dates=['payment_ts','release_ts','dispatch_ts','delivered_ts','promised_date'])
m = o[o.late.notna()].copy(); m['wh02'] = (m.fulfil_site=='WH-02').astype(int); m['online'] = (m.channel=='Online home delivery').astype(int)
m['regionOther'] = (m.state=='Other').astype(int); m['pick_h'] = ((m.dispatch_ts-m.release_ts).dt.total_seconds()/3600).clip(upper=96); m = m.dropna(subset=['pick_h']).copy()
f = 'late ~ processing_hours + pick_h + wh02 + peak + lines + online + stock_issue + regionOther'
lg = smf.logit(f, data=m).fit(disp=0)
base = lg.predict(m).mean()
def cf(**kw):
    x = m.copy()
    for k, v in kw.items():
        x[k] = np.minimum(x[k], v[1]) if isinstance(v, tuple) else v
    return float(lg.predict(x).mean())
R = dict(observed=float(m.late.mean()), model_base=float(base),
  proc4=cf(processing_hours=('min', 4)), proc12=cf(processing_hours=('min', 12)), nostock=cf(stock_issue=0), wh01like=cf(wh02=0), pick8=cf(pick_h=('min', 8)),
  combined=cf(processing_hours=('min', 4), stock_issue=0, wh02=0, pick_h=('min', 8)))
# leakage re-test
import sys; sys.path.insert(0, '../../_tools')
from facts import leak, P
ri = json.load(open('results.json'))['leak_inputs']; ra = json.load(open('results_activity.json'))['rekey']
N = 180000
L = {}
L['L1'] = dict(orig=leak['L1']['calc'](), new=N*ri['cancel_rate']*(1.4/2.1)*(P['aov']*P['gm']+8+10/60*34), grade='M', basis='Cancel rate measured (2.17%); avoidable share (1.4 of 2.1) and unit costs assumed')
L['L2'] = dict(orig=leak['L2']['calc'](), new=N*ri['error_rate']*9.60, grade='M', basis='Error rate measured (7.80%); AUD 9.60 unit cost assumed')
L['L3'] = dict(orig=leak['L3']['calc'](), new=ra['hours']*0.6*38.0, grade='L', basis='Hours from SIMULATED activity sampling; 60% recoverable and FTE hours assumed')
L['L4'] = dict(orig=leak['L4']['calc'](), new=1250*(ri['exp_all']-ri['exp_fast'])*180, grade='M', basis='Expedite rates measured; only the excess over fast-approval requests (approval 24h or less) counted; AUD 180 assumed')
L['L5'] = dict(orig=leak['L5']['calc'](), new=leak['L5']['calc'](), grade='L', basis='Not yet tested: pack-building time is observed in D02.11 only qualitatively')
L['L6'] = dict(orig=leak['L6']['calc'](), new=ri['leaked_avoidable'], grade='M', basis='Leak rates measured by whether the standard check was done; avoidable = leakage above the with-check rate')
L['L7'] = dict(orig=leak['L7']['calc'](), new=leak['L7']['calc'](), grade='H', basis='Ledger and agency invoices; unchanged')
L['L8'] = dict(orig=leak['L8']['calc'](), new=leak['L8']['calc'](), grade='L', basis='Needs inventory value by SKU; H-01 only partly tested')
R['leak'] = {k: {a: (round(b, 0) if isinstance(b, float) else b) for a, b in v.items()} for k, v in L.items()}
R['leak_total_orig'] = round(sum(v['orig'] for v in L.values())); R['leak_total_new'] = round(sum(v['new'] for v in L.values()))
R['leak_share_L_new'] = round(100*sum(v['new'] for v in L.values() if v['grade']=='L')/sum(v['new'] for v in L.values()), 1)
R['leak_share_HM_new'] = round(100-R['leak_share_L_new'], 1)
json.dump(R, open('results_scenario.json', 'w'), indent=1)
print(json.dumps(R, indent=1))
