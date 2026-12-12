import json, pandas as pd, openpyxl
from openpyxl.styles import Font,Alignment
from p11data import *
from map11 import M
import sys; sys.path.insert(0,'/home/claude/retail360/10_Testing_UAT/model')
from xl10 import sheet, about, hdr, L
r=json.load(open(M11+'/rehearsal1.json'))
FOOTX='Fictional case study. All data is synthetic; rehearsals and sign-offs are simulated or not yet held. AI use: see README, “How AI was used”.'
wb=openpyxl.Workbook()
about(wb,'About',['D11.04 — Data Mapping & Reconciliation Workbook','R360_P11_DataMappingReconciliationWorkbook_v1.0 · '+DATE11+' · Evidence type: Actual (rehearsal 1 on synthetic files); cutover sheet is a blank template · Owner: Lead BA',
'Purpose: say, field by field, where each value in Dataverse comes from; show the result of migration rehearsal 1; give the reconciliation sheet to be filled at cutover.',
'Sheets: Mapping (target column, source, rule, status) · Mapping summary (live counts) · Rehearsal 1 (control totals with live checks) · Opening balance by site (movements against stock level) · Fix lists · Cutover reconciliation (blank).',
'Rehearsal 1 stands in for the real load. The opening balance uses the latest count line per site and SKU in the FY2026 count file; the real opening count (US-02) will be a full physical count. Open orders are those not dispatched or ready, and not cancelled, at the end of the data (30 June 2026); the real cut will be at cutover.',
'What it shows: 6 required target columns have no source in the files (see Mapping, status Gap). They must be filled from the POS and web feed (INT-08) before a real load. No result here is a result for a built system.',
FOOTX])
rows=[list(x) for x in M]
ws=sheet(wb,'Mapping',['Target table','Target column','Required','Source file','Source field','Status','Rule or transformation'],rows,[22,28,9,34,34,10,70])
n=len(rows)+1
from openpyxl.formatting.rule import CellIsRule
from openpyxl.styles import PatternFill
for t,c in [('Gap','FFC7CE'),('Derived','FFEB9C'),('Mapped','C6EFCE'),('Default','D9D9D9')]:
    ws.conditional_formatting.add(f'F2:F{n}',CellIsRule(operator='equal',formula=[f'"{t}"'],fill=PatternFill('solid',bgColor=c,fgColor=c)))
s=wb.create_sheet('Mapping summary')
s.append(['Target table','Columns','Mapped','Derived','Default','Gap','Required with a Gap']);hdr(s)
tabs=[]
for x in M:
    if x[0] not in tabs: tabs.append(x[0])
for i,t in enumerate(tabs,2):
    s.append([t,f'=COUNTIF(Mapping!$A$2:$A${n},A{i})']+[f'=COUNTIFS(Mapping!$A$2:$A${n},$A{i},Mapping!$F$2:$F${n},"{k}")' for k in ['Mapped','Derived','Default','Gap']]+[f'=COUNTIFS(Mapping!$A$2:$A${n},$A{i},Mapping!$F$2:$F${n},"Gap",Mapping!$C$2:$C${n},"Y")'])
k=len(tabs)+2
s.append(['Total']+[f'=SUM({c}2:{c}{k-1})' for c in 'BCDEFG'])
s.append([]);s.append(['Check: every column has one status',f'=IF(C{k}+D{k}+E{k}+F{k}=B{k},"check OK","MISMATCH")'])
s.append(['Check: rows equal the Mapping sheet',f'=IF(B{k}=COUNTA(Mapping!A2:A{n}),"check OK","MISMATCH")'])
for c,wd in zip('ABCDEFG',[26,10,10,10,10,8,18]): s.column_dimensions[c].width=wd
# rehearsal 1
o=r['open'];od=r['orders']
rh=wb.create_sheet('Rehearsal 1')
rh.append(['Step','Entity','Source rows','Rejected','Loaded','Check: source = rejected + loaded','Note']);hdr(rh)
data=[('1','Locations',15,0,15,'12 stores, 2 warehouses, online; every site in the orders and counts files is in the list'),
('2','Products (SKUs)',r['prod']['source'],0,r['prod']['loaded'],'One category and one class per SKU; every counted SKU is in the master (3,526 of 5,000)'),
('3a','Opening count lines, after keeping the latest per site and SKU',o['candidate'],o['rejected'],o['loaded'],f"{o['source_rows']:,} count lines in the file; {o['superseded']} older lines superseded"),
('3b','Stock movement rows (ADJUSTMENT, OPENING)',o['loaded'],0,o['loaded'],'One movement per stock level row'),
('4','Open orders (not dispatched or ready, not cancelled)',od['open'],0,od['open'],f"{od['total']:,} orders in the file; {od['history']:,} are history and stay out (DEC-15 proposed)"),
('4b','Closed orders that an open return refers to (loaded so the link holds)',r['ret']['open_order_exists']-r['ret']['open_order_in_open_set'],0,r['ret']['open_order_exists']-r['ret']['open_order_in_open_set'],f"None of the {r['ret']['open']} open returns refers to an open order; all refer to history orders, so those orders must be loaded too (DEC-15)"),
('5a','Open purchase requests (no approval time)',r['pr']['open'],0,r['pr']['open'],f"of {r['pr']['total']:,}"),
('5b','Open returns (no decision time)',r['ret']['open'],0,r['ret']['open'],f"of {r['ret']['total']:,}")]
for i,d in enumerate(data,2):
    rh.append([d[0],d[1],d[2],d[3],d[4],f'=IF(C{i}=D{i}+E{i},"check OK","MISMATCH")',d[5]])
rh.append([]);m=len(data)+3
rh.append(['','Order value of the open orders (AUD)',od['value_open']]);rh.append(['','Order lines in the open orders (count only; the lines themselves are a gap)',od['lines_open']])
rh.append(['','Open orders that fail VR-05 (category Unknown)',od['open_unknown_cat']]);rh.append(['','Whole history that fails VR-05 (not loaded)',od['hist_unknown_cat']])
rh.append(['','Personal-data columns found in the orders file',len(r['personal_cols_orders'])])
for c,wd in zip('ABCDEFG',[6,56,12,10,10,28,90]): rh.column_dimensions[c].width=wd
# reject path test
rh.append([]);rh.append(['','Reject-path test: 5 faults placed in a copy of 201 rows',r['inject']['rows_in'],r['inject']['rejected'],r['inject']['kept'],f'=IF(C{rh.max_row+1}=D{rh.max_row+1}+E{rh.max_row+1},"check OK","MISMATCH")','; '.join(r['inject']['reasons'])])
# opening balance by site
ob=wb.create_sheet('Opening balance by site')
ob.append(['Site','Stock level rows','Stock level quantity','Movement quantity (sum of ADJUSTMENT rows)','Difference','Check','Counted quantity less system quantity (reference)']);hdr(ob)
for i,x in enumerate(o['site'],2):
    ob.append([x['location_id'],x['rows'],x['qty'],x['qty'],f'=C{i}-D{i}',f'=IF(E{i}=0,"check OK","MISMATCH")',f"=C{i}-{x['system_qty']}"])
q=len(o['site'])+2
ob.append(['Total']+[f'=SUM({c}2:{c}{q-1})' for c in 'BCD']+[f'=C{q}-D{q}',f'=IF(E{q}=0,"check OK","MISMATCH")',f'=SUM(G2:G{q-1})'])
ob.append([]);ob.append(['Check: loaded rows equal Rehearsal 1 step 3a',f"=IF(B{q}='Rehearsal 1'!E4,\"check OK\",\"MISMATCH\")"])
ob.append(['The last column is only a reference: counted less system quantity shows how far the old system record is from the count at these sites (RULE-12 tolerance applies at count time, not at load).'])
for c,wd in zip('ABCDEFG',[10,16,18,26,12,12,30]): ob.column_dimensions[c].width=wd
# fix lists
od_=pd.read_csv('/home/claude/retail360/02_Business_Investigation/data/clean_orders.csv.gz')
for c in ['dispatch_ts','ready_for_collect_ts','order_ts']: od_[c]=pd.to_datetime(od_[c])
cut=pd.Timestamp('2026-06-30 23:59:59')
nd=(od_.dispatch_ts.isna()|(od_.dispatch_ts>cut))&(od_.ready_for_collect_ts.isna()|(od_.ready_for_collect_ts>cut))
op=od_[(od_.order_ts<=cut)&(od_.cancelled_after_payment==0)&nd]
unk=op[op.category_main=='Unknown']
assert len(unk)==od['open_unknown_cat']
fx=[(x.order_id,x.channel,x.fulfil_site,round(float(x.order_value),2),'Category Unknown fails VR-05','Set the category from the order lines before load','Customer Service') for x in unk.itertuples()]
fl=sheet(wb,'Fix lists',['Order','Channel','Fulfilment site','Order value (AUD)','Problem','Action','Owner'],fx,[14,22,16,16,34,44,20],freeze='A2',filt=False)
# cutover reconciliation
cr=wb.create_sheet('Cutover reconciliation')
cr.append(['Entity','Source count (legacy)','Rejected','Expected loaded','Actual loaded in ENV-03','Difference','Status','Source value total','Target value total','Value difference','Checked by','Time']);hdr(cr)
for i,e in enumerate(['Locations','Products','Opening stock rows, WH-01','Opening stock rows, Marion (STR-02)','Opening stock rows, Modbury (STR-03)','Stock movements (OPENING)','Open orders','Open purchase requests','Open returns'],2):
    cr.append([e,None,None,f'=B{i}-C{i}',None,f'=IF(E{i}="","",E{i}-D{i})',f'=IF(E{i}="","Not run",IF(F{i}=0,"Pass","Fail"))',None,None,f'=IF(I{i}="","",I{i}-H{i})',None,None])
for c,wd in zip('ABCDEFGHIJKL',[40,14,10,14,16,12,10,16,16,14,14,14]): cr.column_dimensions[c].width=wd
cr.append([]);cr.append(['Blank until the cutover rehearsal and the real cutover. Do not fill it from rehearsal 1. A difference other than zero stops the cutover (D11.05).'])
wb.save(ROOT11+'/R360_P11_DataMappingReconciliationWorkbook_v1.0.xlsx')
json.dump(dict(cols=len(M),gaps=sum(1 for x in M if x[5]=='Gap'),req_gaps=sum(1 for x in M if x[5]=='Gap' and x[2]=='Y'),tabs=len(tabs)),open(M11+'/map_out.json','w'))
print('ok',len(M))
