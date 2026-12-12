import sys,json,re;sys.path.insert(0,'.')
from p9data import *
import bimodel9 as B, openpyxl
from openpyxl.styles import Font,PatternFill,Alignment
F,D=B.build();T={**F,**D};COLS={k:set(v.columns) for k,v in T.items()}
O,Rt,Ct,P,K,S,W=F['FactOrders'],F['FactReturns'],F['FactContacts'],F['FactPurchaseRequests'],F['FactStockCounts'],F['FactStockSnapshots'],F['FactWalkinSales']
dl=O.Late.dropna()
wismo=(Ct.Reason=='Where is my order')
cs=Ct.CsatScore.dropna()
M=[ # id, name, kpi, dax, format, python value, folder
('M-01','Orders','','COUNTROWS(FactOrders)','#,0',len(O)),
('M-02','Order Revenue','','SUM(FactOrders[OrderValue])','$#,0',O.OrderValue.sum()),
('M-03','Average Order Value','','DIVIDE([Order Revenue],[Orders])','$#,0.00',O.OrderValue.sum()/len(O)),
('M-04','Avg Processing Hours','KPI-03','AVERAGE(FactOrders[ProcessingHours])','0.0',O.ProcessingHours.mean()),
('M-05','Release Within 4h %','KPI-03','DIVIDE(CALCULATE(COUNTROWS(FactOrders),FactOrders[ProcessingHours]<=4),COUNTROWS(FactOrders))','0.0%',(O.ProcessingHours<=4).sum()/len(O)),
('M-06','On-time Delivery %','KPI-04','DIVIDE(CALCULATE(COUNTROWS(FactOrders),FactOrders[Late]=0),CALCULATE(COUNTROWS(FactOrders),NOT(ISBLANK(FactOrders[Late]))))','0.0%',1-dl.mean()),
('M-07','Order Error Rate','KPI-05','DIVIDE(SUM(FactOrders[ErrorFlag]),[Orders])','0.0%',O.ErrorFlag.mean()),
('M-08','Stock Issue Rate','','DIVIDE(SUM(FactOrders[StockIssue]),[Orders])','0.0%',O.StockIssue.mean()),
('M-09','Cancelled After Payment %','','DIVIDE(SUM(FactOrders[CancelledAfterPayment]),[Orders])','0.0%',O.CancelledAfterPayment.mean()),
('M-10','Returns','','COUNTROWS(FactReturns)','#,0',len(Rt)),
('M-11','Return Rate','','DIVIDE([Returns],[Orders])','0.0%',len(Rt)/len(O)),
('M-12','Return Check Rate','','DIVIDE(SUM(FactReturns[StandardCheckDone]),[Returns])','0.0%',Rt.StandardCheckDone.mean()),
('M-13','Avg Return Decision Hours','KPI-11','AVERAGE(FactReturns[DecisionHours])','0.0',Rt.DecisionHours.mean()),
('M-14','Refund Value','','SUM(FactReturns[RefundAmount])','$#,0',Rt.RefundAmount.sum()),
('M-15','Refund Leaked','','SUM(FactReturns[LeakedAmount])','$#,0',Rt.LeakedAmount.sum()),
('M-16','Contacts','','COUNTROWS(FactContacts)','#,0',len(Ct)),
('M-17','Where Is My Order Contacts','','CALCULATE([Contacts],FactContacts[Reason]="Where is my order")','#,0',int(wismo.sum())),
('M-18','Avg First Response Hours','KPI-08','AVERAGE(FactContacts[FirstResponseHours])','0.0',Ct.FirstResponseHours.mean()),
('M-19','CSAT 4-5 %','KPI-07','DIVIDE(CALCULATE(COUNTROWS(FactContacts),FactContacts[CsatScore]>=4),CALCULATE(COUNTROWS(FactContacts),NOT(ISBLANK(FactContacts[CsatScore]))))','0.0%',(cs>=4).mean()),
('M-20','Avg Approval Hours','KPI-06','AVERAGE(FactPurchaseRequests[ApprovalHours])','0.0',P.ApprovalHours.mean()),
('M-21','Approved Within 8h %','KPI-06','DIVIDE(CALCULATE(COUNTROWS(FactPurchaseRequests),FactPurchaseRequests[ApprovalHours]<=8),COUNTROWS(FactPurchaseRequests))','0.0%',(P.ApprovalHours<=8).sum()/len(P)),
('M-22','Expedited Freight Share','','DIVIDE(SUM(FactPurchaseRequests[ExpeditedFreight]),COUNTROWS(FactPurchaseRequests))','0.0%',P.ExpeditedFreight.mean()),
('M-23','Count Accuracy','KPI-01','DIVIDE(CALCULATE(COUNTROWS(FactStockCounts),FactStockCounts[CountedQty]=FactStockCounts[SystemQty]),COUNTROWS(FactStockCounts))','0.0%',(K.CountedQty==K.SystemQty).mean()),
('M-24','Stockout Rate','KPI-02','DIVIDE(SUM(FactStockSnapshots[ZeroSellableQty]),COUNTROWS(FactStockSnapshots))','0.0%',S.ZeroSellableQty.mean()),
('M-25','Walk-in Sales','','SUM(FactWalkinSales[WalkinSalesAud])','$#,0',W.WalkinSalesAud.sum()),
('M-26','Orders Prior Week','','CALCULATE([Orders],DATEADD(DimDate[Date],-7,DAY))','#,0',None),
('M-27','Orders Week on Week %','','VAR cur=[Orders] VAR pw=[Orders Prior Week] RETURN DIVIDE(cur-pw,pw)','0.0%',None),
('M-28','Orders FYTD','','TOTALYTD([Orders],DimDate[Date],"30/6")','#,0',None),
('M-29','Gap to Target KPI-03 (hours)','KPI-03','[Avg Processing Hours]-4','0.0',O.ProcessingHours.mean()-4),
('M-30','Weekly Indicator Value (pilot model)','EP-06','SUM(FactWeeklyIndicator[Value])','0.0',None),
]
# time-intelligence checks on a chosen date: week of Mon 2026-03-09 vs prior week
wk=pd.Timestamp('2026-03-09')
cur=O[(O.OrderDate>=wk)&(O.OrderDate<wk+pd.Timedelta(days=7))];prv=O[(O.OrderDate>=wk-pd.Timedelta(days=7))&(O.OrderDate<wk)]
tcur,tprv=len(cur),len(prv)
fytd=len(O[(O.OrderDate>='2025-07-01')&(O.OrderDate<='2026-03-15')])
# syntax checks: parentheses, table[column] exist, measures referenced exist
names={m[1] for m in M}
issues=[]
extra={'FactWeeklyIndicator':{'Value','WeekStart','Site','Indicator'}}
for m in M:
    d=m[3]
    if d.count('(')!=d.count(')'):issues.append((m[0],'parentheses'))
    for tb,col in re.findall(r'(\w+)\[(\w+)\]',d):
        if tb in COLS:
            if col not in COLS[tb]:issues.append((m[0],f'{tb}[{col}] missing'))
        elif tb not in extra: issues.append((m[0],f'table {tb} missing'))
        elif col not in extra[tb]: issues.append((m[0],f'{tb}[{col}] missing'))
    for ref in re.findall(r'(?<![\w\]])\[([^\]]+)\]',d):
        if ref not in names:issues.append((m[0],f'measure [{ref}] missing'))
print('dax issues',issues)
BASE={'KPI-01':(82,80.3),'KPI-02':(15,14.4),'KPI-03':(24,29.6),'KPI-04':(76,75.2),'KPI-05':(8,7.8),'KPI-06':(48,58.8),'KPI-07':(68,56.3),'KPI-08':(12,10.5),'KPI-11':(None,87.6)}
P02={'M-04':29.6,'M-06':.752,'M-07':.078,'M-13':87.6,'M-18':10.5,'M-19':.563,'M-20':58.8,'M-23':.803,'M-24':.144}
rec=[]
for m in M:
    if m[0] in P02 and m[5] is not None:
        v=m[5];e=P02[m[0]];tol=0.06 if e>5 else 0.0015
        rec.append((m[0],m[1],m[2],e,v,'check OK' if abs(v-e)<=tol*(1 if e<5 else 1)+ (0.05 if e>5 else 0) else 'CHECK'))
print(rec)
json.dump({'issues':issues,'rec':[list(map(str,r)) for r in rec],'wk':[tcur,tprv,fytd]},open('dax9.json','w'))
# ---- workbook
wb=openpyxl.Workbook();ws=wb.active;ws.title='Measures'
ws.append(['ID','Measure','KPI','DAX','Format','Value from pandas equivalent','Status'])
for m in M:
    v=m[5]
    if m[0]=='M-26':v=tprv;st='Written; pandas value is the week of 9 Mar 2026 (prior week)'
    elif m[0]=='M-27':v=(tcur-tprv)/tprv;st='Written; pandas value is the week of 9 Mar 2026'
    elif m[0]=='M-28':v=fytd;st='Written; pandas value is FYTD to 15 Mar 2026'
    elif m[0]=='M-30':v=None;st='Pilot model only; no data'
    else:st='Written, not executed; pandas equivalent computed'
    ws.append([m[0],m[1],m[2],m[3],m[4],v,st])
for c in ws[1]:c.font=Font(bold=True,color='FFFFFF');c.fill=PatternFill('solid',fgColor='1F3864')
for col,wd in zip('ABCDEFG',[7,34,9,90,10,18,50]):ws.column_dimensions[col].width=wd
for r in ws.iter_rows(min_row=2):r[3].alignment=Alignment(wrap_text=True,vertical='top')
ws.freeze_panes='C2'
w2=wb.create_sheet('Reconciliation');w2.append(['ID','Measure','KPI','Phase 02 measured','Pandas value here','Result'])
for r in rec:w2.append([r[0],r[1],r[2],float(r[3]),float(r[4]),r[5]])
w2.append([]);w2.append(['Measures reconciled',f'=COUNTA(A2:A{1+len(rec)})']);w2.append(['All within rounding',f'=IF(COUNTIF(F2:F{1+len(rec)},"check OK")=B{3+len(rec)},"check OK","CHECK")'])
w3=wb.create_sheet('Summary')
for r in [['DAX measure catalog'],['Measures',f'=COUNTA(Measures!A2:A{1+len(M)})'],['Reference problems found by the scripted check',len(issues)],['Written but not executed in Power BI','All; no Power BI Desktop was available'],['Note','Values come from pandas equivalents of each formula, not from DAX.']]:w3.append(r)
w3.column_dimensions['A'].width=46;w3.column_dimensions['B'].width=60
wb.save(f'{ROOT9}/R360_P09_DAXMeasureCatalog_v1.0.xlsx')
import os
os.system(f'cd {ROOT9} && soffice --headless --calc --convert-to xlsx --outdir /tmp/rc R360_P09_DAXMeasureCatalog_v1.0.xlsx >/dev/null 2>&1 && cp /tmp/rc/R360_P09_DAXMeasureCatalog_v1.0.xlsx .')
v=openpyxl.load_workbook(f'{ROOT9}/R360_P09_DAXMeasureCatalog_v1.0.xlsx',data_only=True)
print([c.value for c in v['Reconciliation']['B'][-3:]],[c.value for c in v['Summary']['B'][:3]])
def f(m,val):
    if val is None:return '-'
    fm=m[4]
    return f'{val*100:.1f}%' if '%' in fm else (f'AUD {val:,.0f}' if '$' in fm else f'{val:,.1f}' if '0.0' in fm else f'{val:,.0f}')
md=head('DAXMeasureCatalog','DAX Measure Catalog','D09.09','Ch 46 DAX measures · aggregation · CALCULATE and filter context · time intelligence · KPI measures','Design-only; values are Actual pandas equivalents on synthetic data')
md+=f"""> {len(M)} measures, each defined once in the shared dataset (D09.07). The DAX was **written but not run**; Power BI Desktop was not available. To test it anyway, each formula was reproduced in pandas, the table and column names were checked against the model, and nine KPI values were reconciled with the Phase 02 baselines. Workbook: `R360_P09_DAXMeasureCatalog_v1.0.xlsx`.

## 1. Catalog

"""+tbl(['ID','Measure','KPI','DAX','Value (pandas)'],[(m[0],m[1],m[2],'`'+m[3]+'`',f(m,m[5]) if m[0] not in('M-26','M-27','M-28') else {'M-26':f'{tprv:,} (week of 9 Mar 2026)','M-27':f'{(tcur-tprv)/tprv*100:.1f}% (week of 9 Mar 2026)','M-28':f'{fytd:,} (to 15 Mar 2026)'}[m[0]]) for m in M])+f"""
## 2. Patterns used

- **DIVIDE** for every ratio, so a blank denominator gives blank, not an error.
- **CALCULATE** to change filter context (M-05, M-06, M-17, M-19, M-21, M-23).
- **Counting only measured rows:** on-time and CSAT divide by rows that have a value (M-06, M-19). Dividing on-time orders by all {len(O):,} orders would give {(dl==0).sum()/len(O)*100:.0f}% instead of {(1-dl.mean())*100:.1f}%.
- **Time intelligence** on the date table: `DATEADD` and `TOTALYTD` (M-26 to M-28). Only one financial year is loaded, so a prior-year measure would be blank; none is defined.
- **Measures, not calculated columns**, so nothing adds to the dataset size.

## 3. Scripted checks

- Brackets balanced, every `Table[Column]` exists in the model, every `[Measure]` reference exists: **{len(issues)} problems** (M-30 refers to the pilot table `FactWeeklyIndicator`, which the check allows because it is not in this model).
- Reconciliation with Phase 02 (D02.15 baselines):

"""+tbl(['ID','Measure','KPI','Phase 02','Here','Result'],[(r[0],r[1],r[2],r[3],f'{float(r[4]):.4g}',r[5]) for r in rec])+f"""
All nine agree to rounding because they come from the same data; this checks the formula logic, not the data.

## 4. Where the baselines and the targets disagree

KPI-03 (processing time), KPI-06 (approval time) and KPI-07 (CSAT) measure worse than the Phase 01 assertion (29.6 against 24 hours, 58.8 against 48, 56.3% against 68%). The report shows both the asserted and the measured baseline and the gap to target (M-29) so the story is not lost.

## 5. Limits

- DAX was not executed. Syntax errors and context mistakes (for example a measure that behaves differently in a visual than the pandas total) are likely to show on first use.
- Values here are totals for the whole year; behaviour with slicers is untested.
- `M-30` is for the pilot model and has no data.
"""
w('R360_P09_DAXMeasureCatalog_v1.0.md',md)
