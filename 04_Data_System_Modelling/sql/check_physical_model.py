"""Loads the Phase 02 clean synthetic tables into the Phase 04 physical schema (SQLite) and runs the
validation rules VR-xx as SQL. Prints a results table. Run: python3 check_physical_model.py <data_dir>"""
import sys,sqlite3,pandas as pd,json,os
D=sys.argv[1] if len(sys.argv)>1 else '../../02_Business_Investigation/data'
db=sqlite3.connect(':memory:');db.executescript(open('R360_P04_physical_schema.sql').read())
db.execute('PRAGMA foreign_keys=OFF')   # load first, then report orphan keys as a rule result
rd=lambda n:pd.read_csv(os.path.join(D,n+'.csv.gz'))
o=rd('clean_orders');r=rd('clean_returns');p=rd('clean_purchase_requests');c=rd('clean_service_contacts');s=rd('clean_stock_counts')
st=lambda x:x.where(x.notna(),None)
# locations
locs=set(o.fulfil_site.dropna())|set(o.store_id.dropna())|set(s.location_id.dropna())
for l in sorted(locs):
    t='WAREHOUSE' if l.startswith('WH') else 'STORE'
    db.execute("insert into location values (?,?,?,?,1)",(l,t,l,'SA' if l in('WH-01',) else 'VIC'))
db.execute("insert into location values ('ONLINE','ONLINE','Online',  'SA',1)")
for k in o.carrier.dropna().unique():db.execute("insert into carrier values (?,?,1)",(k,k))
status=lambda x:'CANCELLED' if x.cancelled_after_payment==1 else ('DELIVERED' if pd.notna(x.delivered_ts) else ('READY' if pd.notna(x.ready_for_collect_ts) else 'DISPATCHED') if pd.notna(x.dispatch_ts) else ('DISPATCHED' if pd.notna(x.dispatch_ts) else ('RELEASED' if pd.notna(x.release_ts) else 'PAID')))
o['st']=o.apply(status,axis=1)
rows=[(x.order_id,None,x.channel,x.store_id if pd.notna(x.store_id) else None,x.state,x.fulfil_site,x.order_ts,x.payment_ts,x.release_ts,x.dispatch_ts,x.promised_date,x.delivered_ts,x.st,x.order_value,x.category_main,int(x.promo_week),int(x.error_flag)) for x in o.itertuples()]
rows=[tuple(None if (isinstance(v,float) and pd.isna(v)) else v for v in t) for t in rows]
db.executemany("insert into customer_order values (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)",rows)
# users
names=set(p.requested_by.dropna())|set(p.approver.dropna())
db.execute("insert into role values ('ROL-X','Imported roles',0,null)")
uid={n:i+1 for i,n in enumerate(sorted(names))}
for n,i in uid.items():db.execute("insert into app_user values (?,?,'ROL-X',null,1)",(i,n))
# returns and refunds
for x in r.itertuples():
    db.execute("insert into return_request values (?,?,?,?,?,?,?,?,?,?)",(x.return_id,x.order_id,x.request_ts,x.channel,x.handled_by,x.reason,'CLOSED',int(x.standard_check_done),None if pd.isna(x.decision_ts) else x.decision_ts,None))
    db.execute("insert into refund(return_id,refund_amount,issued_at,without_valid_return) values (?,?,?,?)",(x.return_id,x.refund_amount,x.decision_ts if pd.notna(x.decision_ts) else x.request_ts,int(x.refund_without_valid_return)))
# purchase requests (one approval each)
tier=lambda a:{'Procurement Manager':'PROCUREMENT','COO':'COO','CFO':'CFO'}.get(a,'PROCUREMENT')
for x in p.itertuples():
    db.execute("insert into purchase_request values (?,?,?,?,?,?,?,?,?)",(x.request_id,None,uid[x.requested_by],x.request_ts,x.value_aud,'APPROVED' if pd.notna(x.approved_ts) else 'REQUESTED',0,int(x.expedited_freight),None))
    db.execute("insert into approval(request_id,approver_id,tier,due_ts,decided_ts,decision) values (?,?,?,?,?,?)",(x.request_id,uid[x.approver],tier(x.approver),x.request_ts,None if pd.isna(x.approved_ts) else x.approved_ts,'APPROVED' if pd.notna(x.approved_ts) else None))
# contacts
c['ts']=pd.to_datetime(c.contact_ts)
for x in c.itertuples():
    fr=(x.ts+pd.Timedelta(hours=float(x.first_response_hours))).strftime('%Y-%m-%d %H:%M:%S') if pd.notna(x.first_response_hours) else None
    rs=(x.ts+pd.Timedelta(hours=float(x.resolved_hours))).strftime('%Y-%m-%d %H:%M:%S') if pd.notna(x.resolved_hours) else None
    db.execute("insert into customer_contact values (?,?,?,?,?,?,?,?,?,?)",(x.contact_id,None,x.linked_order_id if pd.notna(x.linked_order_id) else None,x.channel,x.reason,x.contact_ts,fr,rs,None if pd.isna(x.csat_score) else int(x.csat_score),None))
# stock counts (products from counts)
for sk,ab in s[['sku','abc_class']].drop_duplicates('sku').itertuples(index=False):
    db.execute("insert into product values (?,?,?,?,null,1)",(sk,sk,'Unknown',ab))
sk_excl=int(s.counted_qty.isna().sum())
for x in s.dropna(subset=['counted_qty']).itertuples():
    db.execute("insert into stock_count values (?,?,?,?,?,?,null)",(x.count_id,x.count_date,x.location_id,x.sku,int(x.system_qty),int(x.counted_qty)))
db.commit()
V=[('VR-01','Order id unique','select count(*)-count(distinct order_id) from customer_order'),
('VR-02','Channel in the three standard labels','select count(*) from customer_order where channel not in (\'Online home delivery\',\'Store-assisted\',\'Click and collect\')'),
('VR-03','Delivery state standard (SA, VIC, NSW, Other)','select count(*) from customer_order where delivery_state not in (\'SA\',\'VIC\',\'NSW\',\'Other\')'),
('VR-04','Order value above zero','select count(*) from customer_order where order_value<=0'),
('VR-05','Category known (not Unknown)','select count(*) from customer_order where category_main=\'Unknown\''),
('VR-06','Dispatch not before release','select count(*) from customer_order where dispatch_ts<release_ts'),
('VR-07','Delivered status has a delivery timestamp','select count(*) from customer_order where order_status=\'DELIVERED\' and delivered_ts is null'),
('VR-08','Return decision not before request','select count(*) from return_request where decision_ts<request_ts'),
('VR-09','Return id unique','select count(*)-count(distinct return_id) from return_request'),
('VR-10','Refund not above order value','select count(*) from refund f join return_request r using(return_id) join customer_order o using(order_id) where f.refund_amount>o.order_value*1.0001'),
('VR-12','Counted quantity not negative','select count(*) from stock_count where counted_qty<0'),
('VR-14','Refund issued only after the standard check was done','select count(*) from refund f join return_request r using(return_id) where r.standard_check_done=0'),
('VR-15','Approval decision not before request and tier matches value','select count(*) from approval a join purchase_request p using(request_id) where a.decided_ts<p.request_ts or (p.value_aud<=8000 and a.tier<>\'PROCUREMENT\') or (p.value_aud>8000 and p.value_aud<=25000 and a.tier<>\'COO\') or (p.value_aud>25000 and a.tier<>\'CFO\')'),
('VR-15b','Approved request without decision timestamp','select count(*) from approval where decision=\'APPROVED\' and decided_ts is null'),
('VR-16','Expedited freight has a reason code','select count(*) from purchase_request where expedited_freight=1 and expedite_reason_code is null'),
('VR-19','Every order has at least one line','select count(*) from customer_order o where not exists (select 1 from order_line l where l.order_id=o.order_id)'),
('VR-21','Promised date not before order date','select count(*) from customer_order where date(promised_date)<date(order_ts)'),
('VR-22','First response not before contact','select count(*) from customer_contact where first_response_ts<contact_ts'),
('FK','Orphan keys (return, contact, stock count to missing parent)','select (select count(*) from return_request where order_id not in (select order_id from customer_order))+(select count(*) from customer_contact where order_id is not null and order_id not in (select order_id from customer_order))')]
out={}
for i,n,q in V:
    out[i]=(n,db.execute(q).fetchone()[0])
loaded={t:db.execute(f"select count(*) from {t}").fetchone()[0] for t in ['customer_order','return_request','refund','purchase_request','approval','customer_contact','stock_count','product','location']}
print(json.dumps({'stock_counts_excluded_null_counted_qty':sk_excl,'loaded':loaded,'rules':out},indent=1))
json.dump({'stock_counts_excluded_null_counted_qty':sk_excl,'loaded':loaded,'rules':out},open('check_results.json','w'),indent=1)
