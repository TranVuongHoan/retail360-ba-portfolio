"""Power BI model for Retail360 built in pandas so keys and measures can be checked. Column names follow Power Query output (PascalCase)."""
import sys;sys.path.insert(0,'.')
from p9data import *
import re
def pas(c): return ''.join(x.capitalize() if i else x.capitalize() for i,x in enumerate(c.split('_')))
def build():
    o=load('orders',['order_ts','payment_ts','release_ts','delivered_ts','dispatch_ts']);r=load('returns',['request_ts']);s=load('service_contacts',['contact_ts'])
    p=load('purchase_requests',['request_ts']);c=load('stock_counts',['count_date']);sn=load('stock_snapshots_weekly',['snapshot_date']);wk=load('walkin_sales_monthly')
    # site state from store-attributed orders (delivery state equals store state for collect and store-assisted)
    st=o[o.channel!='Online home delivery'].groupby('fulfil_site').state.agg(lambda x:x.mode().iat[0]) if False else o[o.store_id.notna()].groupby('store_id').state.agg(lambda x:x.mode().iat[0])
    names=wk.drop_duplicates('store_id').set_index('store_id').store_name
    sites=[]
    for sid in sorted(o.fulfil_site.unique()):
        if sid.startswith('STR'): sites.append((sid,names.get(sid,sid),'Store',st.get(sid,'Unknown')))
        else: sites.append((sid,'Warehouse '+sid[-2:],'Warehouse','Not applicable'))
    # facts
    FO=o.copy();FO['OrderDate']=FO.order_ts.dt.normalize()
    FR=r.merge(o[['order_id','fulfil_site']],on='order_id');FR['RequestDate']=FR.request_ts.dt.normalize()
    FC=s.copy();FC['ContactDate']=FC.contact_ts.dt.normalize();FC=FC.merge(o[['order_id','fulfil_site']].rename(columns={'order_id':'linked_order_id'}),on='linked_order_id',how='left')
    FP=p.copy();FP['RequestDate']=FP.request_ts.dt.normalize()
    FK=c.copy();FK['count_date']=FK.count_date.dt.normalize()
    FS=sn.copy();FS['snapshot_date']=pd.to_datetime(FS.snapshot_date)
    FW=wk.copy();FW['MonthStart']=pd.to_datetime(FW.month+'-01')
    DimSite=pd.DataFrame(sites,columns=['SiteId','SiteName','SiteType','SiteState'])
    mx=max(FR.RequestDate.max(),FO.OrderDate.max(),FC.ContactDate.max(),FP.RequestDate.max(),FK.count_date.max(),FS.snapshot_date.max());dd=pd.date_range('2025-06-30',mx+pd.Timedelta(days=(6-mx.weekday())));DimDate=pd.DataFrame({'Date':dd});DimDate['Year']=dd.year;DimDate['MonthNo']=dd.month;DimDate['Month']=dd.strftime('%b %Y');DimDate['WeekStart']=dd-pd.to_timedelta(dd.weekday,unit='D');DimDate['IsPeak']=((dd>=pd.Timestamp('2025-11-17'))&(dd<=pd.Timestamp('2026-01-31'))).astype(int)
    DimDate['FinYear']='FY2026'
    cats=pd.DataFrame({'Category':sorted(set(o.category_main)|set(sn.category))})
    DimSku=sn.drop_duplicates('sku')[['sku','category','abc_class']].rename(columns={'sku':'Sku','category':'Category','abc_class':'AbcClass'})
    DimChannel=pd.DataFrame({'Channel':sorted(o.channel.unique())})
    DimReason=pd.DataFrame({'Reason':sorted(set(r.reason)|set(s.reason))})
    F={'FactOrders':FO,'FactReturns':FR,'FactContacts':FC,'FactPurchaseRequests':FP,'FactStockCounts':FK,'FactStockSnapshots':FS,'FactWalkinSales':FW}
    for k,v in F.items(): F[k]=v.rename(columns={col:(pas(col) if col[0].islower() else col) for col in v.columns})
    D={'DimDate':DimDate,'DimSite':DimSite,'DimCategory':cats,'DimSku':DimSku,'DimChannel':DimChannel,'DimReason':DimReason}
    return F,D
# relationships: (many table, many col, one table, one col, active)
REL=[('FactOrders','OrderDate','DimDate','Date',1),('FactOrders','FulfilSite','DimSite','SiteId',1),('FactOrders','CategoryMain','DimCategory','Category',1),('FactOrders','Channel','DimChannel','Channel',1),
('FactReturns','RequestDate','DimDate','Date',1),('FactReturns','FulfilSite','DimSite','SiteId',1),('FactReturns','Reason','DimReason','Reason',1),('FactReturns','CategoryMain','DimCategory','Category',1),
('FactContacts','ContactDate','DimDate','Date',1),('FactContacts','FulfilSite','DimSite','SiteId',1),('FactContacts','Reason','DimReason','Reason',1),
('FactPurchaseRequests','RequestDate','DimDate','Date',1),
('FactStockCounts','CountDate','DimDate','Date',1),('FactStockCounts','LocationId','DimSite','SiteId',1),('FactStockCounts','Sku','DimSku','Sku',1),
('FactStockSnapshots','SnapshotDate','DimDate','Date',1),('FactStockSnapshots','Sku','DimSku','Sku',1),
('FactWalkinSales','StoreId','DimSite','SiteId',1),('FactWalkinSales','MonthStart','DimDate','Date',1),
('DimSku','Category','DimCategory','Category',1)]
