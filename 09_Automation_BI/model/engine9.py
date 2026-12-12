"""Replays the Phase 08 flow rules (RULE-05,06,08,09,10,12; F-05..F-14) on the FY2026 synthetic data.
Result: what each rule would have caught or routed. It does not predict behaviour change."""
import sys;sys.path.insert(0,'.')
from p9data import *
o=load('orders',['order_ts','payment_ts','release_ts','delivered_ts']);r=load('returns',['request_ts']);s=load('service_contacts',['contact_ts'])
p=load('purchase_requests',['request_ts']);c=load('stock_counts',['count_date']);sn=load('stock_snapshots_weekly',['snapshot_date'])
R={}
# --- F-07 / F-08 approval routing and clock
def tier(v): return 'Procurement Manager' if v<8000 else ('COO' if v<=25000 else 'CFO')
LIM={'Procurement Manager':8,'COO':24,'CFO':48}
p['tier']=p.value_aud.map(tier)
R['approval']={'n':len(p),'tier_mismatch':int((p.tier!=p.approver).sum()),
 'by_tier':{t:int((p.tier==t).sum()) for t in LIM},
 'mean_hours':round(p.approval_hours.mean(),1)}
for t,l in LIM.items():
    x=p[p.tier==t]
    R['approval'][t]={'n':len(x),'mean_h':round(x.approval_hours.mean(),1),'remind':int((x.approval_hours>l/2).sum()),'delegate':int((x.approval_hours>l).sum())}
R['approval']['remind_total']=int(sum(R['approval'][t]['remind'] for t in LIM));R['approval']['delegate_total']=int(sum(R['approval'][t]['delegate'] for t in LIM))
R['approval']['expedited']=int(p.expedited_freight.sum())
# --- F-10 refund guard
m=r.merge(o[['order_id','order_value']],on='order_id',how='left')
R['refund']={'n':len(r),'no_check':int((r.standard_check_done==0).sum()),'over_250':int((r.refund_amount>250).sum()),
 'over_order_value':int((m.refund_amount>m.order_value+0.005).sum()),'unmatched_order':int(m.order_value.isna().sum()),
 'no_valid_return':int(r.refund_without_valid_return.sum()),'leaked_aud':round(r.leaked_amount.sum(),2),'refund_aud':round(r.refund_amount.sum(),2),
 'blocked_aud':round(r[r.standard_check_done==0].refund_amount.sum(),2),'mean_decision_h':round(r.decision_hours.mean(),1)}
R['refund']['check_rate']=round(r.standard_check_done.mean(),4)
# --- F-13 count variance
d=(c.counted_qty-c.system_qty).abs(); tol=np.maximum(0.05*c.system_qty,3)
c['flag']=d>tol
R['count']={'n':len(c),'exact':int((d==0).sum()),'exact_rate':round((d==0).mean(),4),'flag':int(c.flag.sum()),'flag_rate':round(c.flag.mean(),4),
 'by_class':{k:round(v,4) for k,v in c.groupby('abc_class').flag.mean().items()},'by_loc':{k:round(v,4) for k,v in c.groupby('location_type').flag.mean().items()}}
# --- F-05 / F-06 exceptions and notices
exc=o[(o.stock_issue==1)|(o.cancelled_after_payment==1)].copy()
exc['day']=exc.order_ts.dt.date
R['exception']={'orders':len(exc),'stock_issue':int(o.stock_issue.sum()),'cancelled_after_pay':int(o.cancelled_after_payment.sum()),
 'per_day_mean':round(exc.groupby('day').size().mean(),1),'per_day_max':int(exc.groupby('day').size().max()),
 'contacts_stock_unavail':int((s.reason=='Stock unavailable after payment').sum())}
# --- F-14 weekly indicators
o['wk']=o.order_ts.dt.to_period('W').dt.start_time
w1=o.groupby('wk').agg(orders=('order_id','count'),release4=('processing_hours',lambda x:(x<=4).mean()),proc_mean=('processing_hours','mean'),ontime=('late',lambda x:1-x.dropna().mean()),err=('error_flag','mean'))
r['wk']=r.request_ts.dt.to_period('W').dt.start_time;w2=r.groupby('wk').agg(returns=('return_id','count'),check=('standard_check_done','mean'),ret_h=('decision_hours','mean'))
p['wk']=p.request_ts.dt.to_period('W').dt.start_time;w3=p.groupby('wk').agg(appr_h=('approval_hours','mean'))
s['wk']=s.contact_ts.dt.to_period('W').dt.start_time;w4=s.groupby('wk').agg(contacts=('contact_id','count'),first_resp=('first_response_hours','mean'))
w5=s[s.reason=='Where is my order'].groupby('wk').size().rename('wismo')
c['wk']=c.count_date.dt.to_period('W').dt.start_time;w6=c.groupby('wk').apply(lambda x:(x.counted_qty==x.system_qty).mean()).rename('count_acc')
W=pd.concat([w1,w2,w3,w4,w5,w6],axis=1).sort_index()
W.to_csv(f'{ROOT9}/model/weekly_indicators.csv')
R['weekly']={'weeks':len(W),'release4_mean':round(o.processing_hours.le(4).mean(),4),'proc_mean':round(o.processing_hours.mean(),2),
 'ontime':round(1-o.late.dropna().mean(),4),'err':round(o.error_flag.mean(),4),'count_acc':round((c.counted_qty==c.system_qty).mean(),4),
 'stockout':round(sn.zero_sellable_qty.mean(),4),'csat':round((s.csat_score.dropna()>=4).mean(),4),'csat_n':int(s.csat_score.notna().sum()),'first_resp':round(s.first_response_hours.mean(),2),
 'wismo':int((s.reason=='Where is my order').sum()),'contacts':len(s),'return_cycle_h':round(r.decision_hours.mean(),1)}
json.dump(R,open(f'{ROOT9}/model/results9.json','w'),indent=1,default=str)
print(json.dumps(R,indent=1,default=str))
