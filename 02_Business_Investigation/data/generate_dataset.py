"""Retail360 synthetic dataset generator (FY2026: 1 Jul 2025 - 30 Jun 2026). ALL DATA ARE INVENTED.
Seeded and reproducible. Totals are calibrated to the Phase 01 ledger (180,000 fulfilment orders, AUD 18.0m order revenue).
Relationships between variables are deliberately embedded (see data dictionary) - analysis of this data demonstrates METHOD, it is not evidence about any real business.
Usage: python3 generate_dataset.py <output_dir>   -> writes raw (dirty) csv.gz files"""
import sys, numpy as np, pandas as pd
rng = np.random.default_rng(20260720)
out = sys.argv[1] if len(sys.argv) > 1 else '.'
N = 180_000
START, END = np.datetime64('2025-07-01'), np.datetime64('2026-06-30')

STORES = {'STR-01':('Adelaide CBD','SA'),'STR-02':('Marion','SA'),'STR-03':('Modbury','SA'),'STR-04':('Mile End','SA'),
          'STR-05':('Elizabeth','SA'),'STR-06':('Noarlunga','SA'),'STR-07':('Melbourne CBD','VIC'),'STR-08':('Dandenong','VIC'),
          'STR-09':('Box Hill','VIC'),'STR-10':('Footscray','VIC'),'STR-11':('Parramatta','NSW'),'STR-12':('Penrith','NSW')}
PENRITH_OPEN = np.datetime64('2025-09-15')

# ---------- calendar ----------
days = np.arange(START, END + np.timedelta64(1,'D'), dtype='datetime64[D]')
month_w = {7:.075,8:.075,9:.075,10:.08,11:.105,12:.125,1:.085,2:.07,3:.075,4:.075,5:.075,6:.085}
dow_w = np.array([.15,.13,.13,.14,.15,.17,.13])  # Mon..Sun
mon = (days.astype('datetime64[M]').astype(int) % 12) + 1
dw = np.array([month_w[m] for m in mon]) * dow_w[(days.astype(int) + 3) % 7]  # 1970-01-01 was Thursday
dw /= dw.sum()
day_idx = rng.choice(len(days), size=N, p=dw)
hour_w = np.array([.2,.1,.05,.05,.05,.1,.3,.8,1.4,2,2.4,2.6,2.8,2.6,2.4,2.4,2.6,3,3.6,4.2,4.4,3.6,2,.8]); hour_w /= hour_w.sum()
hrs = rng.choice(24, size=N, p=hour_w) + rng.random(N)
order_ts = days[day_idx].astype('datetime64[s]') + (hrs * 3600).astype('timedelta64[s]')
order_ts = np.sort(order_ts)
day_idx = ((order_ts.astype('datetime64[D]') - START).astype(int))

df = pd.DataFrame({'order_id': [f'SO-{i:06d}' for i in range(1, N + 1)], 'order_ts': order_ts})
dts = pd.to_datetime(df.order_ts)

# ---------- channel, geography, site ----------
df['channel'] = rng.choice(['Online home delivery','Click and collect','Store-assisted'], size=N, p=[.52,.23,.25])
store_ids = list(STORES)
sw = np.array([1.2,1.1,1.0,.9,.8,.8,1.2,.9,.9,.8,1.0,.8]); sw /= sw.sum()
df['store_id'] = rng.choice(store_ids, size=N, p=sw)
# Penrith not open before 15 Sep 2025 -> reassign to Parramatta
pen = (df.store_id == 'STR-12') & (order_ts < PENRITH_OPEN.astype('datetime64[s]'))
df.loc[pen, 'store_id'] = 'STR-11'
df['state'] = df.store_id.map(lambda s: STORES[s][1])
online = df.channel == 'Online home delivery'
df.loc[online, 'state'] = rng.choice(['SA','VIC','NSW','Other'], size=online.sum(), p=[.38,.32,.25,.05])
df.loc[online, 'store_id'] = ''
df['fulfil_site'] = np.where(df.state.isin(['VIC','NSW']), 'WH-02', 'WH-01')
cc_store = (df.channel == 'Click and collect') & (rng.random(N) < .55)   # picked in store from store stock
df.loc[cc_store, 'fulfil_site'] = df.loc[cc_store, 'store_id']

# ---------- basket ----------
df['category_main'] = rng.choice(['Electronics','Home and Lifestyle','Accessories'], size=N, p=[.40,.34,.26])
mult = df.category_main.map({'Electronics':1.5,'Home and Lifestyle':.9,'Accessories':.45}).values
df['lines'] = np.minimum(1 + rng.poisson(np.where(df.category_main == 'Electronics', .45, .85)), 6)
val = rng.lognormal(0, .55, N) * mult * (1 + .22 * (df.lines.values - 1))
df['order_value'] = np.round(val * 18_000_000 / val.sum(), 2)
df['promo_week'] = (((dts.dt.month == 11) & (dts.dt.day >= 20)) | ((dts.dt.month == 12) & (dts.dt.day <= 2)) | ((dts.dt.month == 12) & (dts.dt.day >= 26))).astype(int)
df['peak'] = (((dts.dt.month == 11) & (dts.dt.day >= 17)) | (dts.dt.month == 12) | (dts.dt.month == 1)).astype(int)

# ---------- payment & manual release (batches 09:00 and 14:00 on business days) ----------
pay = order_ts + (rng.exponential(2, N) * 60).astype('timedelta64[s]')
pay_d = pay.astype('datetime64[D]'); pay_h = (pay - pay_d).astype('timedelta64[s]').astype(float) / 3600
isbus = np.is_busday(pay_d)
d0 = np.where(isbus, pay_d, np.busday_offset(pay_d, 0, roll='forward'))
slot9 = isbus & (pay_h < 9); slot14 = isbus & (pay_h >= 9) & (pay_h < 14)
rel_d = np.where(slot9 | slot14, pay_d, np.busday_offset(pay_d, 1, roll='forward')).astype('datetime64[D]')
rel_h = np.where(slot14, 14, 9).astype(float)
verify = rng.random(N) < np.where(df.channel == 'Store-assisted', .45, .15)   # manual stock verification by phone/email
rel_h = rel_h + np.where(verify, rng.uniform(1.5, 9, N), 0) + rng.exponential(.4, N)
rel = rel_d.astype('datetime64[s]') + (rel_h * 3600).astype('timedelta64[s]')
df['payment_ts'] = pay; df['release_ts'] = rel; df['manual_verify'] = verify.astype(int)

# ---------- stock issue at pick, cancellation ----------
lp = -3.3 + .55 * (df.category_main == 'Electronics') + .35 * online + .7 * df.promo_week + .25 * df.peak + .12 * (df.lines - 1) + .35 * (df.fulfil_site == 'WH-02')
stock_issue = np.asarray(rng.random(N) < 1 / (1 + np.exp(-np.asarray(lp, dtype=float))))
df['stock_issue'] = stock_issue.astype(int)
df['cancelled_after_payment'] = (stock_issue & (rng.random(N) < .27)).astype(int)

# ---------- pick and pack -> dispatch ----------
site_slow = np.where(df.fulfil_site == 'WH-02', 1.45, np.where(df.fulfil_site == 'WH-01', 1.0, .7))
pick_h = rng.lognormal(np.log(4.5), .6, N) * site_slow * (1 + .12 * (df.lines.values - 1)) * (1 + .3 * df.peak.values)
pick_h += stock_issue * rng.uniform(6, 30, N)
disp = rel + (pick_h * 3600).astype('timedelta64[s]')
dd = disp.astype('datetime64[D]'); dh = (disp - dd).astype('timedelta64[s]').astype(float) / 3600
isb = np.is_busday(dd)
late_cut = ~isb | (dh >= 16.5)
early = isb & (dh < 9)
nxt = np.where(isb, np.busday_offset(dd, 1, roll='forward'), np.busday_offset(dd, 0, roll='forward'))
dd2 = np.where(late_cut, nxt, dd).astype('datetime64[D]')
u_h = rng.random(N)
dh2 = np.where(late_cut | early, 9 + u_h * 2, dh)
dispatch = dd2.astype('datetime64[s]') + (dh2 * 3600).astype('timedelta64[s]')
df['dispatch_ts'] = dispatch

# ---------- delivery / collection ----------
regional = rng.random(N) < .30
other = (df.state == 'Other').values
transit = np.where(other, rng.integers(4, 8, N), np.where(regional, rng.integers(2, 5, N), rng.integers(1, 3, N)))
interstate = ((df.state == 'SA') & (df.fulfil_site == 'WH-02')) | ((df.state.isin(['VIC','NSW'])) & (df.fulfil_site == 'WH-01'))
transit = transit + interstate.values * 2
carrier_delay = (rng.random(N) < (.115 + .07 * df.peak.values + .05 * (df.fulfil_site == 'WH-02').values)) * rng.integers(1, 4, N)
deliv_d = np.busday_offset(dispatch.astype('datetime64[D]'), transit + carrier_delay, roll='forward').astype('datetime64[D]')
delivered = deliv_d.astype('datetime64[s]') + (rng.uniform(9, 18, N) * 3600).astype('timedelta64[s]')
promise_bd = np.where(other, 7, 4)
promised = np.busday_offset(pay.astype('datetime64[D]'), promise_bd, roll='forward').astype('datetime64[D]')
is_cc = (df.channel == 'Click and collect').values
df['promised_date'] = promised
df['delivered_ts'] = np.where(is_cc, np.datetime64('NaT'), delivered)
ready = dispatch + (rng.uniform(1, 6, N) * 3600).astype('timedelta64[s]')
df['ready_for_collect_ts'] = np.where(is_cc, ready, np.datetime64('NaT'))
canc = df.cancelled_after_payment.values == 1
for c in ['delivered_ts','ready_for_collect_ts','dispatch_ts']:
    df.loc[canc, c] = pd.NaT

# ---------- order error ----------
le = -3.03 + .45 * (df.channel == 'Store-assisted') + .13 * (df.lines - 1) + .3 * df.peak + .3 * (df.fulfil_site == 'WH-02') + .35 * df.manual_verify + .25 * df.stock_issue
df['error_flag'] = ((rng.random(N) < 1 / (1 + np.exp(-np.asarray(le, dtype=float)))) & ~canc).astype(int)
df['carrier'] = rng.choice(['Carrier A','Carrier B','Carrier C'], size=N, p=[.5,.3,.2])
df['expedited_freight'] = 0

# ---------- returns ----------
rp = .075 + .035 * (df.category_main == 'Electronics') - .03 * (df.category_main == 'Accessories') + .06 * df.error_flag + .015 * online
ret = (rng.random(N) < rp) & ~canc
R = df.loc[ret, ['order_id','order_value','channel','store_id','state','category_main']].copy().reset_index(drop=True)
R.insert(0, 'return_id', [f'RT-{i:05d}' for i in range(1, len(R) + 1)])
base = pd.to_datetime(df.loc[ret, 'delivered_ts'].fillna(df.loc[ret, 'ready_for_collect_ts'])).reset_index(drop=True)
R['request_ts'] = base + pd.to_timedelta(rng.exponential(5, len(R)) * 86400 + 3600 * 4, unit='s')
R['handled_by'] = rng.choice(['Store','Customer Service','Warehouse'], size=len(R), p=[.42,.40,.18])
R['reason'] = np.where(df.loc[ret, 'error_flag'].values == 1, rng.choice(['Wrong or missing item','Damaged'], size=len(R), p=[.8,.2]),
                       rng.choice(['Changed mind','Faulty','Not as described','Late delivery'], size=len(R), p=[.45,.25,.15,.15]))
R['decision_hours'] = np.round(rng.lognormal(np.log(70), .7, len(R)) * np.where(R.handled_by == 'Store', .7, np.where(R.handled_by == 'Warehouse', 1.5, 1.0)), 1)
R['decision_ts'] = R.request_ts + pd.to_timedelta(R.decision_hours * 3600, unit='s')
R['standard_check_done'] = (rng.random(len(R)) < np.where(R.handled_by == 'Store', .55, np.where(R.handled_by == 'Customer Service', .82, .70))).astype(int)
R['refund_amount'] = np.round(R.order_value * rng.uniform(.4, 1.0, len(R)), 2)
R['refund_without_valid_return'] = ((rng.random(len(R)) < np.where(R.standard_check_done == 1, .012, .065))).astype(int)
R['leaked_amount'] = np.where(R.refund_without_valid_return == 1, R.refund_amount, 0.0)
R = R.drop(columns=['order_value'])

# ---------- customer service contacts ----------
late_hint = (pd.to_datetime(df.delivered_ts).dt.normalize() > pd.to_datetime(df.promised_date)).values
p_c = .035 + .20 * late_hint + .32 * df.error_flag.values + .45 * canc + .05 * df.stock_issue.values
has_c = rng.random(N) < p_c
C = pd.DataFrame({'linked_order_id': df.loc[has_c, 'order_id'].values})
base = pd.to_datetime(df.loc[has_c, 'order_ts']).reset_index(drop=True)
C['contact_ts'] = base + pd.to_timedelta(rng.uniform(1, 10, len(C)) * 86400, unit='s') * 1.0
# unlinked contacts (pre-sales, general)
U = 9000
Cu = pd.DataFrame({'linked_order_id': '', 'contact_ts': pd.to_datetime(days[rng.integers(0, len(days), U)]) + pd.to_timedelta(rng.uniform(8, 20, U) * 3600, unit='s')})
C = pd.concat([C, Cu], ignore_index=True)
C = C[C.contact_ts <= pd.Timestamp('2026-06-30 23:59')].reset_index(drop=True)
C['contact_id'] = [f'CT-{i:06d}' for i in range(1, len(C) + 1)]
m = df.set_index('order_id')
lo = C.linked_order_id.map(lambda x: x if x else None)
late_map = pd.Series(late_hint, index=df.order_id); err_map = df.set_index('order_id').error_flag; can_map = df.set_index('order_id').cancelled_after_payment
C['reason'] = 'General enquiry'
lk = C.linked_order_id != ''
rr = rng.random(lk.sum())
la = C.loc[lk, 'linked_order_id'].map(late_map).values; er = C.loc[lk, 'linked_order_id'].map(err_map).values; ca = C.loc[lk, 'linked_order_id'].map(can_map).values
C.loc[lk, 'reason'] = np.where(ca == 1, 'Stock unavailable after payment', np.where(er == 1, 'Wrong or missing item', np.where(la, 'Where is my order', np.where(rr < .55, 'Where is my order', np.where(rr < .8, 'Return or refund', 'General enquiry')))))
# contact timing consistent with the order's own timeline (uses a separate generator so the main random stream is unchanged)
rg2 = np.random.default_rng(77)
om = df.set_index('order_id')
dlv = pd.to_datetime(om.delivered_ts.fillna(om.ready_for_collect_ts)); dsp = pd.to_datetime(om.dispatch_ts); pyt = pd.to_datetime(om.payment_ts)
lkm = C.linked_order_id != ''
oid = C.loc[lkm, 'linked_order_id']
d_ = oid.map(dlv); s_ = oid.map(dsp); p_ = oid.map(pyt); rs = C.loc[lkm, 'reason']
after_deliv = d_.fillna(s_ + pd.Timedelta(days=3)) 
u = rg2.random(lkm.sum())
t = np.where(rs == 'Where is my order', (s_.fillna(p_) + pd.to_timedelta(.3, unit='D')).values + ((after_deliv - s_.fillna(p_)).dt.total_seconds().clip(lower=3600).values * u * .9).astype('timedelta64[s]'),
    np.where(rs == 'Stock unavailable after payment', (p_ + pd.to_timedelta(.5 + 2.5 * u, unit='D')).values,
    np.where(rs == 'Wrong or missing item', (after_deliv + pd.to_timedelta(.3 + 2.7 * u, unit='D')).values,
    np.where(rs == 'Return or refund', (after_deliv + pd.to_timedelta(1 + 9 * u, unit='D')).values, (p_ + pd.to_timedelta(.1 + 4.9 * u, unit='D')).values))))
C.loc[lkm, 'contact_ts'] = pd.to_datetime(t)
C = C[C.contact_ts <= pd.Timestamp('2026-06-30 23:59')].reset_index(drop=True)
C['channel'] = rng.choice(['Email','Phone','Web chat'], size=len(C), p=[.45,.35,.20])
C['first_response_hours'] = np.round(rng.lognormal(np.log(8.2), .85, len(C)) * np.where(C.channel == 'Phone', .2, np.where(C.channel == 'Web chat', .5, 1.35)) * (1 + .5 * ((C.contact_ts.dt.month.isin([11, 12, 1])))), 2)
C['resolved_hours'] = np.round(C.first_response_hours + rng.lognormal(np.log(30), .8, len(C)), 1)
C['csat_score'] = np.where(rng.random(len(C)) < .45, np.clip(np.round(rng.normal(np.where(C.first_response_hours > 12, 3.1, 3.9), 1.1)), 1, 5), np.nan)
C['overtime_week'] = ((C.contact_ts.dt.month.isin([11, 12, 1])) & (rng.random(len(C)) < .5)).astype(int)

# ---------- purchase requests ----------
P = 1250
pr_ts = pd.to_datetime(days[rng.integers(0, len(days), P)]) + pd.to_timedelta(rng.uniform(7, 17, P) * 3600, unit='s')
PR = pd.DataFrame({'request_id': [f'PR-{i:04d}' for i in range(1, P + 1)], 'request_ts': np.sort(pr_ts),
                   'requested_by': rng.choice(['Warehouse','Store','Procurement'], size=P, p=[.45,.25,.30]),
                   'value_aud': np.round(rng.lognormal(np.log(6500), .9, P), 0)})
PR['approver'] = np.where(PR.value_aud >= 25000, 'CFO', np.where(PR.value_aud >= 8000, 'COO', 'Procurement Manager'))
wait = rng.lognormal(np.log(30), .8, P) * np.where(PR.approver == 'CFO', 1.7, np.where(PR.approver == 'COO', 1.3, 1.0)) + np.where(pd.to_datetime(PR.request_ts).dt.dayofweek >= 4, rng.uniform(6, 40, P), 0)
PR['approval_hours'] = np.round(wait, 1)
PR['approved_ts'] = PR.request_ts + pd.to_timedelta(PR.approval_hours * 3600, unit='s')
pe = 1 / (1 + np.exp(-(-2.9 + .028 * PR.approval_hours + .00001 * PR.value_aud)))
PR['expedited_freight'] = (rng.random(P) < pe).astype(int)

# ---------- stock counts (cycle-count sample) ----------
K = 6000
loc = rng.choice(['Store','Warehouse'], size=K, p=[.55, .45])
SC = pd.DataFrame({'count_id': [f'SC-{i:05d}' for i in range(1, K + 1)], 'count_date': pd.to_datetime(days[rng.integers(0, len(days), K)]),
                   'location_type': loc, 'location_id': np.where(loc == 'Store', rng.choice(store_ids, K), rng.choice(['WH-01','WH-02'], K, p=[.5,.5])),
                   'sku': [f'SKU-{x:04d}' for x in rng.integers(1, 5001, K)], 'abc_class': rng.choice(['A','B','C'], K, p=[.2,.3,.5])})
SC['system_qty'] = rng.integers(0, 40, K) + 1
pm = np.where(SC.location_type == 'Store', .765, .83) - .03 * (SC.abc_class == 'A') + .02 * (SC.abc_class == 'C')
exact = rng.random(K) < pm
diff = rng.choice([-1, 1, -2, 2, -3, 3, -5], size=K, p=[.3,.15,.15,.1,.1,.1,.1])
SC['counted_qty'] = np.where(exact, SC.system_qty, np.maximum(0, SC.system_qty + diff))
# ---------- weekly stock snapshots (Monday) ----------
mondays = pd.date_range('2025-07-07', '2026-06-29', freq='7D')
rows = []
sku_ids = np.arange(1, 5001); cat = rng.choice(['Electronics','Home and Lifestyle','Accessories'], 5000, p=[.38,.34,.28])
abc = rng.choice(['A','B','C'], 5000, p=[.2,.3,.5]); active_from = np.where(rng.random(5000) < .08, rng.integers(0, 40, 5000), 0)
sk_base = np.where(cat == 'Electronics', .17, np.where(cat == 'Home and Lifestyle', .13, .12)) - .03 * (abc == 'C') + .04 * (abc == 'A')
for wi, mday in enumerate(mondays):
    act = active_from <= wi
    pk = 1.25 if mday.month in (11, 12, 1) else 1.0
    so = rng.random(5000) < sk_base * pk
    rows.append(pd.DataFrame({'snapshot_date': mday, 'sku': [f'SKU-{x:04d}' for x in sku_ids[act]], 'category': cat[act], 'abc_class': abc[act], 'zero_sellable_qty': so[act].astype(int)}))
SNAP = pd.concat(rows, ignore_index=True)

# ---------- walk-in sales by store and month ----------
ym = pd.period_range('2025-07', '2026-06', freq='M')
W = []
for s, (nm, stt) in STORES.items():
    for p in ym:
        if s == 'STR-12' and p < pd.Period('2025-09', 'M'): continue
        W.append((s, nm, str(p), month_w[p.month] * (1 + rng.normal(0, .05)) * sw[store_ids.index(s)]))
W = pd.DataFrame(W, columns=['store_id','store_name','month','walkin_sales_aud']); W['walkin_sales_aud'] = np.round(W.walkin_sales_aud * 6_000_000 / W.walkin_sales_aud.sum(), 0)

# expedited freight flag on orders is not tracked per order; leave 0 column out
df = df.drop(columns=['expedited_freight'])

# ---------- inject dirt (raw files only) ----------
def dirt(df):
    d = df.copy(); n = len(d)
    dup = d.sample(int(n * .004), random_state=1); d = pd.concat([d, dup], ignore_index=True)
    mp = {'Click and collect': ['Click & Collect','click and collect','C&C'], 'Online home delivery': ['Online','online home delivery'], 'Store-assisted': ['Store assisted','store-assisted']}
    for k, v in mp.items():
        ix = d.index[(d.channel == k) & (rng.random(len(d)) < .02)]
        d.loc[ix, 'channel'] = rng.choice(v, len(ix))
    ix = d.index[(d.state == 'VIC') & (rng.random(len(d)) < .01)]; d.loc[ix, 'state'] = 'Vic'
    ix = d.index[(d.state == 'NSW') & (rng.random(len(d)) < .01)]; d.loc[ix, 'state'] = 'N.S.W'
    ix = d.index[d.delivered_ts.notna() & (rng.random(len(d)) < .008)]; d.loc[ix, 'delivered_ts'] = pd.NaT
    ix = d.index[d.dispatch_ts.notna() & (rng.random(len(d)) < .002)]; d.loc[ix, 'dispatch_ts'] = pd.to_datetime(d.loc[ix, 'release_ts']) - pd.Timedelta(hours=3)
    ix = d.index[rng.random(len(d)) < .0005]; d.loc[ix, 'order_value'] = -d.loc[ix, 'order_value']
    ix = d.index[rng.random(len(d)) < .0004]; d.loc[ix, 'order_value'] = 0
    ix = d.index[rng.random(len(d)) < .003]; d.loc[ix, 'category_main'] = np.nan
    return d.sample(frac=1, random_state=2).reset_index(drop=True)
raw_orders = dirt(df)
raw_returns = pd.concat([R, R.sample(int(len(R) * .006), random_state=3)], ignore_index=True)
bad = raw_returns.index[rng.random(len(raw_returns)) < .004]; raw_returns.loc[bad, 'decision_ts'] = pd.to_datetime(raw_returns.loc[bad, 'request_ts']) - pd.Timedelta(hours=5)
raw_sc = SC.copy(); ix = raw_sc.index[rng.random(K) < .004]; raw_sc.loc[ix, 'counted_qty'] = -raw_sc.loc[ix, 'counted_qty'] - 1
raw_pr = PR.copy(); ix = raw_pr.index[rng.random(P) < .01]; raw_pr.loc[ix, 'approved_ts'] = pd.NaT; raw_pr.loc[ix, 'approval_hours'] = np.nan

files = {'orders': raw_orders, 'returns': raw_returns, 'service_contacts': C, 'purchase_requests': raw_pr, 'stock_counts': raw_sc, 'stock_snapshots_weekly': SNAP, 'walkin_sales_monthly': W}
for k, v in files.items():
    v.to_csv(f'{out}/raw_{k}.csv.gz', index=False, compression='gzip')
    print(k, len(v))
