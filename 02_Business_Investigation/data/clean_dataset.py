"""Step 3 of the analysis process: cleaning. Reads raw_*.csv.gz, writes clean_*.csv.gz and cleaning_log.json. Every rule logs rows affected."""
import pandas as pd, numpy as np, json, sys
d = sys.argv[1] if len(sys.argv) > 1 else '.'
log = []
def L(rule, table, issue, n, action, before=None, after=None): log.append(dict(rule=rule, table=table, issue=issue, rows=int(n), action=action, before=before, after=after))
ts = ['order_ts','payment_ts','release_ts','dispatch_ts','delivered_ts','ready_for_collect_ts','promised_date']
o = pd.read_csv(f'{d}/raw_orders.csv.gz', parse_dates=ts)
n0 = len(o); rev0 = o.order_value.sum()
# C-01 duplicates
dup = o.duplicated('order_id').sum(); o = o.drop_duplicates('order_id'); L('C-01','orders','Duplicate order_id rows',dup,'Dropped second and later occurrence',n0,len(o))
# C-02 channel labels
m = {'Click & Collect':'Click and collect','click and collect':'Click and collect','C&C':'Click and collect','Online':'Online home delivery','online home delivery':'Online home delivery','Store assisted':'Store-assisted','store-assisted':'Store-assisted'}
bad = o.channel.isin(m); L('C-02','orders','Non-standard channel labels',bad.sum(),'Mapped to three standard labels'); o['channel'] = o.channel.replace(m)
# C-03 state
bad = o.state.isin(['Vic','N.S.W']); L('C-03','orders','Non-standard state codes',bad.sum(),'Mapped to VIC / NSW'); o['state'] = o.state.replace({'Vic':'VIC','N.S.W':'NSW'})
# C-04 negative value
neg = o.order_value < 0; L('C-04','orders','Negative order value',neg.sum(),'Sign reversed (assumed keying error); flagged value_fixed'); o['value_fixed'] = 0; o.loc[neg,'value_fixed'] = 1; o.loc[neg,'order_value'] = -o.loc[neg,'order_value']
# C-05 zero value
z = o.order_value == 0; med = o[~z].groupby('category_main').order_value.median(); gm = o[~z].order_value.median()
L('C-05','orders','Zero order value',z.sum(),'Imputed with category median; flagged value_fixed (excluded from value-based averages)')
o.loc[z,'order_value'] = o.loc[z,'category_main'].map(med).fillna(gm); o.loc[z,'value_fixed'] = 1
# C-06 missing category
mc = o.category_main.isna(); L('C-06','orders','Missing category_main',mc.sum(),'Set to "Unknown"; kept'); o['category_main'] = o.category_main.fillna('Unknown')
# C-07 dispatch before release
ba = o.dispatch_ts.notna() & (o.dispatch_ts < o.release_ts); L('C-07','orders','Dispatch timestamp earlier than release',ba.sum(),'Dispatch set to missing; excluded from pick-time metrics only'); o.loc[ba,'dispatch_ts'] = pd.NaT
# C-08 missing delivery timestamp on delivered orders
exp_deliv = (o.channel != 'Click and collect') & (o.cancelled_after_payment == 0)
md = exp_deliv & o.delivered_ts.isna(); L('C-08','orders','Delivered order with no delivery timestamp',md.sum(),'Not imputed; excluded from on-time delivery (KPI-04) only'); o['delivery_ts_missing'] = md.astype(int)
o['processing_hours'] = (o.release_ts - o.payment_ts).dt.total_seconds()/3600
o['late'] = np.where(o.delivered_ts.notna(), (o.delivered_ts.dt.normalize() > o.promised_date).astype(float), np.nan)
o.to_csv(f'{d}/clean_orders.csv.gz', index=False, compression='gzip')
# returns
r = pd.read_csv(f'{d}/raw_returns.csv.gz', parse_dates=['request_ts','decision_ts']); r0 = len(r)
dup = r.duplicated('return_id').sum(); r = r.drop_duplicates('return_id'); L('C-09','returns','Duplicate return_id rows',dup,'Dropped repeats',r0,len(r))
bad = r.decision_ts < r.request_ts; L('C-10','returns','Decision earlier than request',bad.sum(),'Decision time set to missing; excluded from decision-time metrics'); r.loc[bad,['decision_ts','decision_hours']] = [pd.NaT, np.nan]
r.to_csv(f'{d}/clean_returns.csv.gz', index=False, compression='gzip')
# stock counts
s = pd.read_csv(f'{d}/raw_stock_counts.csv.gz'); bad = s.counted_qty < 0; L('C-11','stock_counts','Negative counted quantity (impossible)',bad.sum(),'Line excluded from accuracy (KPI-01)',len(s),int((~bad).sum())); s = s[~bad]
s.to_csv(f'{d}/clean_stock_counts.csv.gz', index=False, compression='gzip')
# purchase requests
p = pd.read_csv(f'{d}/raw_purchase_requests.csv.gz'); bad = p.approved_ts.isna(); L('C-12','purchase_requests','Missing approval timestamp',bad.sum(),'Excluded from approval-time metrics (KPI-06); counted as open',len(p),int((~bad).sum()))
p.to_csv(f'{d}/clean_purchase_requests.csv.gz', index=False, compression='gzip')
# untouched tables
for t in ['service_contacts','stock_snapshots_weekly','walkin_sales_monthly']:
    pd.read_csv(f'{d}/raw_{t}.csv.gz').to_csv(f'{d}/clean_{t}.csv.gz', index=False, compression='gzip')
chk = dict(raw_order_rows=int(n0), clean_order_rows=int(len(o)), raw_order_value=float(rev0), clean_order_value=float(o.order_value.sum()),
           raw_returns=int(r0), clean_returns=int(len(r)), raw_counts=int(len(s)+ (log[-2]['rows'] if False else 0)))
json.dump(dict(log=log, checks=chk), open(f'{d}/cleaning_log.json','w'), indent=1, default=str)
for x in log: print(x['rule'], x['rows'], x['issue'])
print(chk)
