"""Steps 4-5: descriptive statistics, EDA, hypothesis tests, regression, KPI re-measurement. Writes results.json and ../figures/*.png"""
import pandas as pd, numpy as np, json, sys, warnings; warnings.filterwarnings('ignore')
import scipy.stats as st, statsmodels.api as sm, statsmodels.formula.api as smf
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from sklearn.metrics import roc_auc_score
d = '.'; fig = '../figures'
o = pd.read_csv(f'{d}/clean_orders.csv.gz', parse_dates=['order_ts','payment_ts','release_ts','dispatch_ts','delivered_ts','ready_for_collect_ts','promised_date'])
r = pd.read_csv(f'{d}/clean_returns.csv.gz', parse_dates=['request_ts','decision_ts'])
c = pd.read_csv(f'{d}/clean_service_contacts.csv.gz', parse_dates=['contact_ts'])
p = pd.read_csv(f'{d}/clean_purchase_requests.csv.gz', parse_dates=['request_ts','approved_ts'])
s = pd.read_csv(f'{d}/clean_stock_counts.csv.gz')
n = pd.read_csv(f'{d}/clean_stock_snapshots_weekly.csv.gz', parse_dates=['snapshot_date'])
R = {}
def wilson(k, N, z=1.96):
    ph = k/N; den = 1+z*z/N; ctr = (ph+z*z/(2*N))/den; hw = z*np.sqrt(ph*(1-ph)/N+z*z/(4*N*N))/den; return [round(100*(ctr-hw),2), round(100*(ctr+hw),2)]
def boot(x, B=2000, seed=1):
    rg = np.random.default_rng(seed); x = np.asarray(x); m = [rg.choice(x, len(x)).mean() for _ in range(B)]; return [round(np.percentile(m,2.5),2), round(np.percentile(m,97.5),2)]
# ---- descriptive ----
o['month'] = o.order_ts.dt.to_period('M').astype(str)
mon = o.groupby('month').agg(orders=('order_id','count'), revenue=('order_value','sum'), late=('late','mean'), err=('error_flag','mean'), proc=('processing_hours','mean'))
R['monthly'] = mon.round(4).reset_index().to_dict('records')
R['channel_mix'] = (o.channel.value_counts(normalize=True)*100).round(1).to_dict()
R['orders'] = int(len(o)); R['revenue'] = float(o.order_value.sum()); R['aov'] = float(o.order_value.mean()); R['aov_median'] = float(o.order_value.median())
R['proc_desc'] = {k: round(float(v),2) for k,v in o.processing_hours.describe(percentiles=[.5,.9]).items()}
R['proc_by_site'] = o.groupby(o.fulfil_site.where(o.fulfil_site.isin(['WH-01','WH-02']),'Store pick')).processing_hours.agg(['count','mean','median']).round(2).reset_index().to_dict('records')
# ---- KPI re-measurement ----
K = {}
sa = s.system_qty == s.counted_qty
K['KPI-01'] = dict(value=round(100*sa.mean(),1), ci=wilson(sa.sum(), len(sa)), n=int(len(sa)), store=round(100*sa[s.location_type=='Store'].mean(),1), wh=round(100*sa[s.location_type=='Warehouse'].mean(),1), over=round(100*(s.system_qty>s.counted_qty).mean(),1), under=round(100*(s.system_qty<s.counted_qty).mean(),1))
so = n.zero_sellable_qty
K['KPI-02'] = dict(value=round(100*so.mean(),1), ci=wilson(so.sum(), len(so)), n=int(len(so)), peak=round(100*so[n.snapshot_date.dt.month.isin([11,12,1])].mean(),1), offpeak=round(100*so[~n.snapshot_date.dt.month.isin([11,12,1])].mean(),1), by_cat=(100*so.groupby(n.category).mean()).round(1).to_dict())
K['KPI-03'] = dict(value=round(o.processing_hours.mean(),1), ci=boot(o.processing_hours.sample(20000, random_state=1)), median=round(o.processing_hours.median(),1), share_le4=round(100*(o.processing_hours<=4).mean(),1), n=int(len(o)))
dl = o[o.late.notna()]; ot = 1-dl.late
K['KPI-04'] = dict(value=round(100*ot.mean(),1), ci=wilson(int(ot.sum()), len(dl)), n=int(len(dl)), wh01=round(100*(1-dl[dl.fulfil_site=='WH-01'].late.mean()),1), wh02=round(100*(1-dl[dl.fulfil_site=='WH-02'].late.mean()),1), peak=round(100*(1-dl[dl.peak==1].late.mean()),1), offpeak=round(100*(1-dl[dl.peak==0].late.mean()),1))
K['KPI-05'] = dict(value=round(100*o.error_flag.mean(),1), ci=wilson(int(o.error_flag.sum()), len(o)), n=int(len(o)), by_channel=(100*o.groupby('channel').error_flag.mean()).round(1).to_dict())
pa = p[p.approval_hours.notna()]
K['KPI-06'] = dict(value=round(pa.approval_hours.mean(),1), ci=boot(pa.approval_hours), median=round(pa.approval_hours.median(),1), n=int(len(pa)), by_approver=pa.groupby('approver').approval_hours.mean().round(1).to_dict(), le8=round(100*(pa.approval_hours<=8).mean(),1))
cs = c.csat_score.dropna(); sat = (cs>=4)
K['KPI-07'] = dict(value=round(100*sat.mean(),1), ci=wilson(int(sat.sum()), len(sat)), n=int(len(sat)), response_rate=round(100*len(cs)/len(c),1))
K['KPI-08'] = dict(value=round(c.first_response_hours.mean(),1), ci=boot(c.first_response_hours), median=round(c.first_response_hours.median(),1), n=int(len(c)), by_channel=c.groupby('channel').first_response_hours.mean().round(1).to_dict())
rd = r.decision_hours.dropna()
K['KPI-11'] = dict(value=round(rd.mean(),1), ci=boot(rd), median=round(rd.median(),1), n=int(len(rd)), by_handler=r.groupby('handled_by').decision_hours.mean().round(1).to_dict(), check_rate=round(100*r.standard_check_done.mean(),1))
R['kpi'] = K
# ---- other descriptives ----
R['cancel_rate'] = round(100*o.cancelled_after_payment.mean(),2); R['stock_issue_rate'] = round(100*o.stock_issue.mean(),2)
R['returns'] = dict(n=int(len(r)), rate=round(100*len(r)/len(o),2), leak_rate=round(100*r.refund_without_valid_return.mean(),2), leaked_aud=round(float(r.leaked_amount.sum()),0), refunds_aud=round(float(r.refund_amount.sum()),0))
R['contacts'] = dict(n=int(len(c)), per_day=round(len(c)/365,1), reasons=(100*c.reason.value_counts(normalize=True)).round(1).to_dict())
R['purchase'] = dict(n=int(len(p)), expedited=round(100*p.expedited_freight.mean(),1))
# ---- hypothesis tests ----
H = {}
def chi(a, b, name):
    t = pd.crosstab(a, b); chi2, pv, dof, _ = st.chi2_contingency(t); v = np.sqrt(chi2/t.values.sum()/(min(t.shape)-1)); return dict(test=name, chi2=round(chi2,1), df=int(dof), p=float(pv), cramers_v=round(float(v),3), n=int(t.values.sum()))
H['H1'] = dict(q='Late-delivery rate differs between WH-01 and WH-02', **chi(dl[dl.fulfil_site.isin(['WH-01','WH-02'])].fulfil_site, dl[dl.fulfil_site.isin(['WH-01','WH-02'])].late, 'chi-square'), late_wh01=round(100*dl[dl.fulfil_site=='WH-01'].late.mean(),1), late_wh02=round(100*dl[dl.fulfil_site=='WH-02'].late.mean(),1))
wk = o.payment_ts.dt.dayofweek >= 5
a, b = o.processing_hours[wk], o.processing_hours[~wk]
tt = st.ttest_ind(a, b, equal_var=False); mw = st.mannwhitneyu(a, b)
H['H2'] = dict(q='Orders paid at weekends wait longer for release than weekday orders', test='Welch t and Mann-Whitney', mean_weekend=round(a.mean(),1), mean_weekday=round(b.mean(),1), t=round(tt.statistic,1), p=float(tt.pvalue), p_mw=float(mw.pvalue), n_weekend=int(wk.sum()), n_weekday=int((~wk).sum()), d=round((a.mean()-b.mean())/np.sqrt((a.var()+b.var())/2),2))
H['H3'] = dict(q='Order error rate is higher in the peak period', **chi(o.peak, o.error_flag, 'chi-square'), err_peak=round(100*o[o.peak==1].error_flag.mean(),2), err_off=round(100*o[o.peak==0].error_flag.mean(),2))
H['H4'] = dict(q='Count accuracy differs between stores and warehouses', **chi(s.location_type, sa, 'chi-square'), store=K['KPI-01']['store'], wh=K['KPI-01']['wh'])
h5 = st.mannwhitneyu(pa[pa.expedited_freight==1].approval_hours, pa[pa.expedited_freight==0].approval_hours)
H['H5'] = dict(q='Slow approval is associated with expedited freight', test='Mann-Whitney', median_exp=round(pa[pa.expedited_freight==1].approval_hours.median(),1), median_not=round(pa[pa.expedited_freight==0].approval_hours.median(),1), p=float(h5.pvalue), r_pb=round(float(st.pointbiserialr(pa.expedited_freight, pa.approval_hours)[0]),3), n=int(len(pa)))
H['H6'] = dict(q='Returns without the standard check leak more refunds', **chi(r.standard_check_done, r.refund_without_valid_return, 'chi-square'), leak_check=round(100*r[r.standard_check_done==1].refund_without_valid_return.mean(),2), leak_nocheck=round(100*r[r.standard_check_done==0].refund_without_valid_return.mean(),2))
kw = st.kruskal(*[g.decision_hours.dropna() for _, g in r.groupby('handled_by')])
H['H7'] = dict(q='Return decision time differs by who handles it', test='Kruskal-Wallis', H=round(float(kw.statistic),1), p=float(kw.pvalue), by_handler=K['KPI-11']['by_handler'])
o['bad_order'] = ((o.late==1)|(o.error_flag==1)|(o.cancelled_after_payment==1)).astype(int)
cl = c[c.linked_order_id.fillna('')!='']; cset = set(cl.linked_order_id)
o['contacted'] = o.order_id.isin(cset).astype(int)
H['H8'] = dict(q='Orders that are late, wrong or cancelled generate more customer contacts', **chi(o.bad_order, o.contacted, 'chi-square'), contact_rate_bad=round(100*o[o.bad_order==1].contacted.mean(),1), contact_rate_ok=round(100*o[o.bad_order==0].contacted.mean(),1))
c['related'] = c.reason.isin(['Where is my order','Wrong or missing item','Stock unavailable after payment'])
H['H8']['share_contacts_avoidable_reasons'] = round(100*c.related.mean(),1)
R['hypotheses'] = H
# ---- regression: logistic late ----
m = dl.copy(); m['log_proc'] = np.log1p(m.processing_hours); m['wh02'] = (m.fulfil_site=='WH-02').astype(int)
m['interstate'] = (((m.state=='SA')&(m.fulfil_site=='WH-02'))|(m.state.isin(['VIC','NSW'])&(m.fulfil_site=='WH-01'))).astype(int)
m['online'] = (m.channel=='Online home delivery').astype(int); m['regionOther'] = (m.state=='Other').astype(int)
m['weekend_pay'] = (m.payment_ts.dt.dayofweek>=5).astype(int); m['pick_h'] = ((m.dispatch_ts-m.release_ts).dt.total_seconds()/3600).clip(upper=96)
m2 = m.dropna(subset=['pick_h'])
f = 'late ~ processing_hours + pick_h + wh02 + peak + lines + online + stock_issue + regionOther + weekend_pay'
lg = smf.logit(f, data=m2).fit(disp=0)
ci = lg.conf_int(); OR = pd.DataFrame({'OR': np.exp(lg.params), 'lo': np.exp(ci[0]), 'hi': np.exp(ci[1]), 'p': lg.pvalues}).round(4)
auc = roc_auc_score(m2.late, lg.predict(m2))
from statsmodels.stats.outliers_influence import variance_inflation_factor as vif
X = sm.add_constant(m2[['processing_hours','pick_h','wh02','peak','lines','online','stock_issue','regionOther','weekend_pay']]); V = {k: round(vif(X.values, i),2) for i,k in enumerate(X.columns) if k!='const'}
R['regression'] = dict(formula=f, n=int(len(m2)), pseudo_r2=round(float(lg.prsquared),3), auc=round(float(auc),3), table=OR.reset_index().rename(columns={'index':'term'}).to_dict('records'), vif=V)
# marginal: late rate by processing-hours band
m2['band'] = pd.cut(m2.processing_hours, [-1,4,12,24,48,1000], labels=['<=4h','4-12h','12-24h','24-48h','>48h'])
R['late_by_band'] = (100*m2.groupby('band').late.mean()).round(1).to_dict(); R['n_by_band'] = m2.groupby('band').size().to_dict()
# ---- leakage retest inputs ----
exp_ok = pa[pa.approval_hours<=24].expedited_freight.mean(); exp_all = pa.expedited_freight.mean()
R['leak_inputs'] = dict(cancel_rate=o.cancelled_after_payment.mean(), error_rate=o.error_flag.mean(), exp_all=exp_all, exp_fast=exp_ok, share_le24=float((pa.approval_hours<=24).mean()), return_rate=len(r)/len(o),
    leak_nocheck=r[r.standard_check_done==0].refund_without_valid_return.mean(), leak_check=r[r.standard_check_done==1].refund_without_valid_return.mean(), leaked_total=float(r.leaked_amount.sum()),
    leaked_avoidable=float((r[r.standard_check_done==0].refund_amount*(r[r.standard_check_done==0].refund_without_valid_return - r[r.standard_check_done==1].refund_without_valid_return.mean())).sum()),
    avg_refund=float(r.refund_amount.mean()), nocheck_share=float((r.standard_check_done==0).mean()))
# ---- figures ----
plt.rcParams.update({'font.size':9,'axes.spines.top':False,'axes.spines.right':False})
f1, ax = plt.subplots(figsize=(7,3.2)); ax.bar(mon.index, mon.orders, color='#9db8d6'); ax.set_ylabel('Fulfilment orders'); ax2 = ax.twinx(); ax2.plot(mon.index, 100*(1-mon.late), color='#c0392b', marker='o'); ax2.set_ylabel('On-time delivery %'); ax2.set_ylim(60,90); ax.tick_params(axis='x', rotation=60); ax.set_title('Monthly orders and on-time delivery, FY2026 (synthetic)'); f1.tight_layout(); f1.savefig(f'{fig}/fig1_monthly.png', dpi=150); plt.close()
f2, ax = plt.subplots(figsize=(6,3.2)); o.processing_hours.clip(upper=100).hist(bins=50, ax=ax, color='#9db8d6'); ax.axvline(o.processing_hours.mean(), color='#c0392b', ls='--', label=f'Mean {o.processing_hours.mean():.1f} h'); ax.axvline(o.processing_hours.median(), color='#2c7a4b', ls='--', label=f'Median {o.processing_hours.median():.1f} h'); ax.axvline(4, color='k', ls=':', label='Target 4 h'); ax.legend(); ax.set_xlabel('Hours from payment to release (clipped at 100)'); ax.set_title('Order processing time (KPI-03)'); f2.tight_layout(); f2.savefig(f'{fig}/fig2_processing.png', dpi=150); plt.close()
f3, ax = plt.subplots(figsize=(6,3.2)); bb = pd.Series(R['late_by_band']); ax.bar(bb.index.astype(str), bb.values, color='#c0392b'); ax.set_ylabel('Late deliveries %'); ax.set_xlabel('Payment-to-release time band'); ax.set_title('Late rate rises with release delay'); [ax.text(i, v+.5, f'{v:.0f}%', ha='center') for i,v in enumerate(bb.values)]; f3.tight_layout(); f3.savefig(f'{fig}/fig3_late_by_band.png', dpi=150); plt.close()
t = OR.drop('Intercept'); f4, ax = plt.subplots(figsize=(6.5,3.6)); y = np.arange(len(t)); ax.errorbar(t.OR, y, xerr=[t.OR-t.lo, t.hi-t.OR], fmt='o', color='#1f4e79'); ax.axvline(1, color='k', lw=.8); ax.set_yticks(y); ax.set_yticklabels(t.index); ax.set_xscale('log'); ax.set_xlabel('Odds ratio (log scale, 95% CI)'); ax.set_title('Logistic model: late delivery'); f4.tight_layout(); f4.savefig(f'{fig}/fig4_odds_ratios.png', dpi=150); plt.close()
wk_so = n.groupby('snapshot_date').zero_sellable_qty.mean()*100; f5, ax = plt.subplots(figsize=(7,3)); ax.plot(wk_so.index, wk_so.values, color='#1f4e79'); ax.axhline(5, color='#2c7a4b', ls='--', label='Target 5%'); ax.axhline(15, color='#c0392b', ls=':', label='Asserted 15%'); ax.legend(); ax.set_ylabel('Stockout rate %'); ax.set_title('Weekly stockout rate (KPI-02)'); f5.tight_layout(); f5.savefig(f'{fig}/fig5_stockout.png', dpi=150); plt.close()
rs = pd.Series(R['contacts']['reasons']).sort_values(); f6, ax = plt.subplots(figsize=(6,2.8)); ax.barh(rs.index, rs.values, color='#9db8d6'); ax.set_xlabel('% of service contacts'); ax.set_title('Why customers contact Customer Service'); f6.tight_layout(); f6.savefig(f'{fig}/fig6_contact_reasons.png', dpi=150); plt.close()
json.dump(R, open(f'{d}/results.json','w'), indent=1, default=lambda x: float(x) if isinstance(x,(np.floating,)) else int(x) if isinstance(x,np.integer) else str(x))
print(json.dumps(K, indent=0, default=str)[:3500]); 
for k,v in H.items(): print(k, {a:b for a,b in v.items() if a!='q'})
print(OR); print('auc',auc,'pr2',lg.prsquared); print(R['late_by_band'], R['leak_inputs'])
