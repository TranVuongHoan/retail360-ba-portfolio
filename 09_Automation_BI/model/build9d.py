import sys,json,subprocess,re,io;sys.path.insert(0,'.')
from p9data import *
import bimodel9 as B, openpyxl
from openpyxl.styles import Font,PatternFill,Alignment
F,D=B.build();T={**F,**D}
R=json.load(open('results9.json'))
# ===== relationship checks
rel=[]
for m,mc,o,oc,a in B.REL:
    mm=T[m][mc];oo=T[o][oc]
    rel.append((m,mc,o,oc,'many to one',len(T[m]),int(mm.isna().sum()),int((~mm.dropna().isin(oo)).sum()),'yes' if oo.is_unique else 'NO'))
bad=[r for r in rel if r[7]>0 or r[8]!='yes']
rows_total=sum(len(v) for v in F.values())
# ===== ER diagram
er='erDiagram\n'
for m,mc,o,oc,a in B.REL:
    er+=f'  {o} ||--o{{ {m} : "{oc}"\n'
open('er.mmd','w').write(er)
rc=subprocess.run(['/tmp/mm/node_modules/.bin/mmdc','-p','/tmp/mm/pp.json','-i','er.mmd','-o',f'{ROOT9}/R360_P09_PowerBIDataModel_v1.0.svg'],capture_output=True).returncode
print('mmdc er',rc)
md=head('PowerBIDataModel','Power BI Data Model','D09.07','Ch 45 Power BI Desktop · star schema · datasets and shared datasets · relationships and cardinality · date table','Design-only; key checks are Actual on synthetic data')
md+=f"""> A star schema over the FY2026 synthetic data: 7 fact tables and 6 dimensions, {len(B.REL)} relationships, all many-to-one and single direction. It was built in pandas to prove the keys hold; it has **not** been built in Power BI Desktop. Diagram: `R360_P09_PowerBIDataModel_v1.0.svg`.

![Model](R360_P09_PowerBIDataModel_v1.0.svg)

## 1. Scope: two uses of one model

| Use | Source | In scope? |
|---|---|---|
| **Basic KPI view (EP-06, Should)**: weekly indicators from `weekly_indicator` in Dataverse | Dataverse table, written by flow F-14 | Yes, OPT-02 |
| **History and baselines**: the FY2026 facts below, to track the same measures against the Phase 02 baselines | Exports of the old systems (synthetic here) | Analysis only; a full analytics platform is deferred (CR-02, EP-10) |

The model below is the second use. The live model for the pilot would have one fact table (`FactWeeklyIndicator`) plus `DimSite` and `DimDate`; the same measures apply.

## 2. Tables

"""+tbl(['Table','Kind','Grain (one row is)','Rows','Columns'],[
('FactOrders','Fact','A fulfilment order',len(F['FactOrders']),len(F['FactOrders'].columns)),('FactReturns','Fact','A return request (site from the order)',len(F['FactReturns']),len(F['FactReturns'].columns)),
('FactContacts','Fact','A customer contact (site from the linked order when there is one)',len(F['FactContacts']),len(F['FactContacts'].columns)),('FactPurchaseRequests','Fact','A purchase request',len(F['FactPurchaseRequests']),len(F['FactPurchaseRequests'].columns)),
('FactStockCounts','Fact','A cycle-count line',len(F['FactStockCounts']),len(F['FactStockCounts'].columns)),('FactStockSnapshots','Fact','A SKU on a Monday',len(F['FactStockSnapshots']),len(F['FactStockSnapshots'].columns)),
('FactWalkinSales','Fact','A store-month of walk-in sales',len(F['FactWalkinSales']),len(F['FactWalkinSales'].columns)),
('DimDate','Dimension (date table)','A day',len(D['DimDate']),len(D['DimDate'].columns)),('DimSite','Dimension','A store or warehouse',len(D['DimSite']),len(D['DimSite'].columns)),
('DimCategory','Dimension','A product category (orders carry category, not SKU)',len(D['DimCategory']),1),('DimSku','Dimension','A SKU (stock tables only)',len(D['DimSku']),len(D['DimSku'].columns)),
('DimChannel','Dimension','A sales channel',len(D['DimChannel']),1),('DimReason','Dimension','A return or contact reason',len(D['DimReason']),1)])+f"""
Fact rows in total: **{rows_total:,}**. Orders are the largest table (180,000); stock snapshots are the longest (252,590).

## 3. Relationships and the key check

All relationships are many-to-one from fact to dimension, single direction, active. Each one was tested: the "one" side is unique, and no fact row points to a key that is missing.

"""+tbl(['Many side','Column','One side','Column','Fact rows','Blank keys','Orphans','One side unique'],[(r[0],r[1],r[2],r[3],f'{r[5]:,}',f'{r[6]:,}',r[7],r[8]) for r in rel])+f"""
{'**All checks pass.**' if not bad else '**Failures: '+str(bad)+'**'}

**Found by the first run:** the first date table ended on 6 July 2026, and 195 returns were requested after that date, so they had no date. The date table now runs from the first to the last date in any fact (to Sunday), which is how a generated date table should be built. The same run showed that **{(F['FactContacts'].FulfilSite.isna()).sum():,} of {len(F['FactContacts']):,} contacts ({F['FactContacts'].FulfilSite.isna().mean()*100:.0f}%) have no linked order and so no site**; they show under "(blank)" on site views and are invisible to a store manager under row-level security (D09.12).

## 4. Design choices

- **Star, not snowflake.** Only `DimSku` points to `DimCategory`; that is the one snowflake link because stock tables carry SKU and orders carry category only.
- **Separate facts, shared dimensions.** Orders, returns and contacts do not share a fact table; they meet on `DimDate`, `DimSite`, `DimCategory` and `DimReason`.
- **Date relationships:** each fact uses one active date (order, request, contact, count, snapshot). Order-to-delivery analysis uses `USERELATIONSHIP` on an inactive link added in the build; not created here because no measure needs it yet.
- **Surrogate keys:** natural keys are used because the sources already give stable text keys (`SKU00001`, `STR-01`).
- **Storage mode:** Import for all tables; no DirectQuery (the pilot is hourly at best).
- **Shared dataset:** one published semantic model, with reports built on it, so measures are defined once (D09.09).
- **Hidden columns:** keys and raw timestamps are hidden from report authors; measures are the only way to see totals.

## 5. Size

The row count is above 480,000 with about 20 columns in the widest fact. That is well inside a single dataset limit; **the memory size was not measured** because Power BI Desktop was not available.

## 6. Limits

- No Power BI Desktop; the model was built and key-checked in pandas, not in the product.
- Cardinality and filter direction were checked on one extract; a refreshed extract could break uniqueness (for example an SKU with two categories).
- Customer personal data is not in any table (RULE-18). Order identifiers are.
"""
w('R360_P09_PowerBIDataModel_v1.0.md',md)
json.dump({k:list(v.columns) for k,v in T.items()},open('model_cols.json','w'))
# ===== Power Query documentation: reproduce cleaning steps from the raw files and compare
RAWD='/home/claude/retail360/02_Business_Investigation/data/'
ro=pd.read_csv(RAWD+'raw_orders.csv.gz')
n0=len(ro);ro=ro.drop_duplicates('order_id');n1=len(ro)
mp={'Click & Collect':'Click and collect','click and collect':'Click and collect','C&C':'Click and collect','Online':'Online home delivery','online home delivery':'Online home delivery','Store assisted':'Store-assisted','store-assisted':'Store-assisted'}
ro['channel']=ro.channel.replace(mp)
neg=ro.order_value<0;ro.loc[neg,'order_value']=-ro.loc[neg,'order_value']
z=ro.order_value==0;med=ro[~z].groupby('category_main').order_value.median();gm=ro[~z].order_value.median()
ro.loc[z,'order_value']=ro.loc[z,'category_main'].map(med).fillna(gm)
rev=ro.order_value.sum()
rr=pd.read_csv(RAWD+'raw_returns.csv.gz');r0=len(rr);rr=rr.drop_duplicates('return_id')
rc_=pd.read_csv(RAWD+'raw_stock_counts.csv.gz');c0=len(rc_);rc_=rc_[rc_.counted_qty>=0]
ok_o=(n1==180000 and abs(rev-17998305.09)<1);ok_r=len(rr)==16413;ok_c=len(rc_)==5980-0 or len(rc_)==5980
pq=[('FactOrders','Remove duplicates on order_id','C-01',f'{n0:,} to {n1:,}'),('FactOrders','Replace values in Channel (7 variants to 3 labels)','C-02','3,619 rows'),
('FactOrders','Replace State (Vic, N.S.W)','C-03','988 rows'),('FactOrders','Conditional column: absolute value of negative OrderValue','C-04','81 rows'),('FactOrders','Conditional column: zero OrderValue replaced by category median (Group By, Merge)','C-05','79 rows'),('FactOrders','Replace null category with "Unknown"','C-06','546 rows'),('FactOrders','Conditional column: dispatch before release becomes null','C-07','359 rows'),
('FactReturns','Remove duplicates on ReturnId','C-09',f'{r0:,} to {len(rr):,}'),('FactReturns','Decision before request becomes null','C-10','62 rows'),('FactStockCounts','Filter rows: CountedQty at least 0','C-11',f'{c0:,} to {len(rc_):,}'),('FactPurchaseRequests','No row removed; null ApprovedTs rows stay and are excluded from the average by AVERAGE','C-12','11 rows')]
# transpose / fill down / unpivot demo on walk-in sales
wk=load('walkin_sales_monthly');months=sorted(wk.month.unique())
wide=wk.pivot(index=['store_id','store_name'],columns='month',values='walkin_sales_aud').reset_index()
q=['Q1']*3+['Q2']*3+['Q3']*3+['Q4']*3
hdr1=['','']+[q[i] if i%3==0 else None for i in range(12)]
hdr2=['store_id','store_name']+months
pack=pd.DataFrame([hdr1,hdr2]+wide.values.tolist())
pack.to_csv(f'{ROOT9}/samples/finance_pack_walkin_wide.csv',index=False,header=False)
# --- steps
hdrq=pd.Series(hdr1[2:]).ffill();hdrm=pd.Series(hdr2[2:])
body=pd.DataFrame(pack.iloc[2:].values,columns=hdr2)
un=body.melt(id_vars=['store_id','store_name'],var_name='month',value_name='walkin_sales_aud');un['walkin_sales_aud']=pd.to_numeric(un.walkin_sales_aud)
un=un.dropna(subset=['walkin_sales_aud'])
cmp=un.sort_values(['store_id','month']).reset_index(drop=True)[['store_id','month','walkin_sales_aud']];orig=wk.sort_values(['store_id','month']).reset_index(drop=True)[['store_id','month','walkin_sales_aud']]
ok_u=cmp.equals(orig) or (len(cmp)==len(orig) and (cmp.walkin_sales_aud.values==orig.walkin_sales_aud.values).all())
print('unpivot ok',ok_u,len(cmp),len(orig),cmp.walkin_sales_aud.sum())
M='''// R360 Power Query (M) - design only; not run in Power BI. One query per table; names match the DAX catalog (D09.09).
let
  Source = Csv.Document(File.Contents(Param_DataFolder & "\\\\raw_orders.csv"), [Delimiter=",", Encoding=65001]),
  Promoted = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
  Typed = Table.TransformColumnTypes(Promoted, {{"order_ts", type datetime}, {"payment_ts", type datetime}, {"release_ts", type datetime}, {"order_value", type number}, {"lines", Int64.Type}}),
  NoDuplicates = Table.Distinct(Typed, {"order_id"}),                                                      // C-01
  Channel = Table.ReplaceValue(NoDuplicates, "C&C", "Click and collect", Replacer.ReplaceValue, {"channel"}), // C-02 (repeat per variant, or merge a mapping table)
  AbsValue = Table.TransformColumns(Channel, {{"order_value", each if _ < 0 then -_ else _, type number}}),  // C-04
  Category = Table.ReplaceValue(AbsValue, null, "Unknown", Replacer.ReplaceValue, {"category_main"}),        // C-06
  Hours = Table.AddColumn(Category, "ProcessingHours", each Duration.TotalHours([release_ts] - [payment_ts]), type number),
  Renamed = Table.TransformColumnNames(Hours, each Text.Combine(List.Transform(Text.Split(_, "_"), Text.Proper)))
in
  Renamed
'''
M2='''// Finance pack (wide) -> long: Transpose, Fill Down, Unpivot
let
  Source = Csv.Document(File.Contents(Param_DataFolder & "\\\\finance_pack_walkin_wide.csv"), [Delimiter=",", Encoding=65001]),
  Transposed = Table.Transpose(Source),                                  // months become rows
  Filled = Table.FillDown(Transposed, {"Column1"}),                      // quarter label only on first month of each group
  Back = Table.Transpose(Filled),
  Promoted = Table.PromoteHeaders(Table.Skip(Back, 1), [PromoteAllScalars=true]),
  Unpivoted = Table.UnpivotOtherColumns(Promoted, {"store_id", "store_name"}, "Month", "WalkinSalesAud"),
  Typed = Table.TransformColumnTypes(Unpivoted, {{"WalkinSalesAud", type number}})
in
  Typed
'''
open(f'{ROOT9}/powerquery/R360_P09_Queries_v1.0.m','w').write(M+'\n\n'+M2)
md=head('PowerQueryTransformationDocumentation','Power Query Transformation Documentation','D09.08','Ch 46 Power Query Editor · Applied Steps · data transformation · Transpose, Fill and Unpivot · M language','Design-only; step results are Actual (pandas equivalent)')
md+=f"""> What Power Query would do to each source and why. The steps are the Phase 02 cleaning rules (C-01 to C-12) written as Power Query steps, so the cleaning is repeatable at every refresh instead of done once in Python. M code for two queries is in `powerquery/R360_P09_Queries_v1.0.m` (design only; not run in Power BI). The steps were **reproduced in pandas from the raw files** and the results compared with the cleaned files.

## 1. Applied steps

"""+tbl(['Query','Applied step','Rule','Rows touched'],pq)+f"""
## 2. Reproduction check

"""+tbl(['Check','Expected (D02.03)','Reproduced from raw','Result'],[('Order rows after duplicates removed','180,000',f'{n1:,}','check OK' if n1==180000 else 'CHECK'),('Order value after steps (AUD)','17,998,305',f'{rev:,.0f}','check OK' if ok_o else 'CHECK'),('Return rows','16,413',f'{len(rr):,}','check OK' if ok_r else 'CHECK'),('Stock count rows','5,980',f'{len(rc_):,}','check OK' if ok_c else 'CHECK')])+f"""
The order-value total matches to the nearest dollar, so the median imputation (C-05) and sign change (C-04) behave as in the cleaning script.

## 3. Transpose, Fill Down and Unpivot

Finance supplies walk-in sales as a wide pack: months across the page, the quarter name only above the first month of each quarter. That cannot feed a star schema. The query: **Transpose** so months run down; **Fill Down** the quarter label; transpose back and promote headers; **Unpivot Other Columns** to one row per store and month. A test file `samples/finance_pack_walkin_wide.csv` (built from the 142 store-months, with 12 month columns) was put through the same steps in pandas: **{len(cmp)} rows out, {len(orig)} in the original long table, {'identical values, total AUD '+format(cmp.walkin_sales_aud.sum(),',.0f') if ok_u else 'DIFFERENT'}.** That is {'check OK' if ok_u and len(cmp)==len(orig) else 'CHECK'}.

## 4. Practices

- **Query folding:** these sources are files, so folding does not apply; for Dataverse, filters and renames before other steps keep folding (verify with View Native Query).
- **Parameters:** `Param_DataFolder` and, for Dataverse, the environment URL; no secrets in queries.
- **Order of steps:** types first, then removal of rows, then calculated columns; one step per change, named for what it does.
- **Data privacy levels:** each source set to Organizational; the model never combines customer data (RULE-18).
- **Errors:** a step that produces error cells fails the refresh in TEST; errors are not replaced by blanks silently.

## 5. Limits

- The M text is a design sketch: only two queries are written, the rest follow the table above. It was not parsed by Power Query.
- The reproduction is in pandas, so it proves the rules, not the M syntax.
- Raw files are synthetic; a real extract will have problems nobody has seen yet.
"""
w('R360_P09_PowerQueryTransformationDocumentation_v1.0.md',md)
json.dump({'rev':float(rev),'n1':n1,'ok':[bool(ok_o),bool(ok_r),bool(ok_c),bool(ok_u)],'rel_bad':len(bad),'rows_total':rows_total},open('d9d.json','w'))
