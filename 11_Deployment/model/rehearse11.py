"""Migration rehearsal 1: run the Import plan (D08.06) on the FY2026 synthetic files. Results feed D11.03/D11.04."""
import pandas as pd, json, re
D='/home/claude/retail360/02_Business_Investigation/data/'
out={}
# 1 locations
stores=[f'STR-{i:02d}' for i in range(1,13)]
loc=stores+['WH-01','WH-02','ONLINE']
seen=set(pd.read_csv(D+'clean_stock_counts.csv.gz').location_id)|set(pd.read_csv(D+'clean_orders.csv.gz').fulfil_site.dropna())
out['loc']=dict(source=15,loaded=15,rejected=0,unknown_in_data=sorted(seen-set(loc)))
# 2 products
snap=pd.read_csv(D+'clean_stock_snapshots_weekly.csv.gz')
prod=snap.groupby('sku').agg(category=('category','first'),abc=('abc_class','first'),ncls=('abc_class','nunique'),ncat=('category','nunique')).reset_index()
cnt=pd.read_csv(D+'clean_stock_counts.csv.gz')
unm=sorted(set(cnt.sku)-set(prod.sku))
out['prod']=dict(source=int(prod.shape[0]),loaded=int(prod.shape[0]),rejected=0,sku_in_counts=int(cnt.sku.nunique()),counts_unmatched=len(unm),multi_class=int((prod.ncls>1).sum()),multi_cat=int((prod.ncat>1).sum()),
  cat_unknown=int((prod.category.astype(str).str.lower()=='unknown').sum()),categories=sorted(prod.category.dropna().unique().tolist()))
# 3 opening balance (rehearsal: latest count per site and SKU stands in for the physical opening count)
cnt['count_date']=pd.to_datetime(cnt.count_date)
cnt=cnt.sort_values(['location_id','sku','count_date','count_id'])
latest=cnt.drop_duplicates(['location_id','sku'],keep='last')
sup=len(cnt)-len(latest)
bad=latest[(latest.counted_qty.isna())|(latest.counted_qty<0)]
ok=latest.drop(bad.index)
ok=ok[ok.sku.isin(prod.sku)]
site=ok.groupby('location_id').agg(rows=('sku','count'),qty=('counted_qty','sum')).reset_index()
sysq=ok.groupby('location_id').system_qty.sum()
site['system_qty']=site.location_id.map(sysq)
out['open']=dict(source_rows=int(len(cnt)),superseded=int(sup),candidate=int(len(latest)),rejected=int(len(bad)),loaded=int(len(ok)),qty=int(ok.counted_qty.sum()),
   zero_qty=int((ok.counted_qty==0).sum()),differs=int((ok.counted_qty!=ok.system_qty).sum()),
   site=site.to_dict('records'))

# 3b reject-path test: place 6 known faults into a copy of the opening-balance file
def load_ob(df,prodset,locset):
    rej=[]
    keep=[]
    seen=set()
    for pos,(i,r) in enumerate(df.iterrows()):
        why=None
        if pd.isna(r.counted_qty): why='blank quantity (VR-11)'
        elif r.counted_qty<0: why='negative quantity (VR-11)'
        elif r.sku not in prodset: why='SKU not in product master'
        elif r.location_id not in locset: why='unknown site'
        elif (r.location_id,r.sku) in seen: why='duplicate site and SKU'
        if why: rej.append((r.count_id,why))
        else: keep.append(pos); seen.add((r.location_id,r.sku))
    return keep,rej
t=ok.head(200).copy()
f=t.iloc[:6].copy()
f.loc[f.index[0],'counted_qty']=None
f.loc[f.index[1],'counted_qty']=-3
f.loc[f.index[2],'sku']='SKU-99999'
f.loc[f.index[3],'location_id']='STR-99'
f.loc[f.index[4],'count_id']='SC-DUP1'; f.loc[f.index[5],'count_id']='SC-DUP2'
dup=t.iloc[[10]].copy(); dup['count_id']='SC-DUP3'
t2=pd.concat([t.iloc[6:],f,dup])
kept,rej=load_ob(t2,set(prod.sku),set(loc))
out['inject']=dict(placed=5,rows_in=int(len(t2)),kept=len(kept),rejected=len(rej),reasons=[r[1] for r in rej])

# 4 orders: open orders at the end of the data (30 Jun 2026) as a stand-in for the cutover cut
o=pd.read_csv(D+'clean_orders.csv.gz')
for c in ['dispatch_ts','delivered_ts','ready_for_collect_ts','release_ts','order_ts']: o[c]=pd.to_datetime(o[c])
cut=pd.Timestamp('2026-06-30 23:59:59')
# open = paid but not yet released/dispatched/ready by the cut
notdone=(o.dispatch_ts.isna()|(o.dispatch_ts>cut))&(o.ready_for_collect_ts.isna()|(o.ready_for_collect_ts>cut))
openm=(o.order_ts<=cut)&(o.cancelled_after_payment==0)&notdone
op=o[openm]
out['orders']=dict(total=int(len(o)),open=int(len(op)),history=int(len(o)-len(op)),open_unknown_cat=int((op.category_main=='Unknown').sum()),open_no_delivery_time=int(op.delivery_ts_missing.sum()),
   hist_unknown_cat=int((o.category_main=='Unknown').sum()),hist_no_delivery=int(o.delivery_ts_missing.sum()),cats=sorted(o.category_main.unique().tolist()),lines_open=int(op.lines.sum()),value_open=round(float(op.order_value.sum()),2),
   cancelled_after_payment_open=int(op.cancelled_after_payment.sum()))
# 5 open purchase requests and returns
p=pd.read_csv(D+'clean_purchase_requests.csv.gz'); p['approved_ts']=pd.to_datetime(p.approved_ts)
r=pd.read_csv(D+'clean_returns.csv.gz'); r['decision_ts']=pd.to_datetime(r.decision_ts)
out['pr']=dict(total=int(len(p)),open=int(p.approved_ts.isna().sum()))
out['ret']=dict(total=int(len(r)),open=int(r.decision_ts.isna().sum()))
# personal data check
pers=[c for c in o.columns if re.search(r'name|email|phone|address|customer',c,re.I)]
out['personal_cols_orders']=pers
json.dump(out,open('/home/claude/retail360/11_Deployment/model/rehearsal1.json','w'),indent=1,default=str)
print(json.dumps({k:v for k,v in out.items() if k!='open'},indent=1,default=str)); print({k:v for k,v in out['open'].items() if k!='site'}); print(out['open']['site'][:3])
