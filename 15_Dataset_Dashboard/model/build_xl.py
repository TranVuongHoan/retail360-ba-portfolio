import pandas as pd, numpy as np, json, xlsxwriter, openpyxl
R='/home/claude/retail360'; D=R+'/02_Business_Investigation/data/'; OUT=R+'/15_Dataset_Dashboard/'
o=pd.read_csv(D+'clean_orders.csv.gz'); r=pd.read_csv(D+'clean_returns.csv.gz'); s=pd.read_csv(D+'clean_service_contacts.csv.gz')
p=pd.read_csv(D+'clean_purchase_requests.csv.gz'); c=pd.read_csv(D+'clean_stock_counts.csv.gz'); z=pd.read_csv(D+'clean_stock_snapshots_weekly.csv.gz')
w=pd.read_csv(D+'clean_walkin_sales_monthly.csv.gz')
sim=json.load(open(R+'/12_Evaluation_Closure/model/sim_out.json'))
# --- slim tables
o['order_date']=pd.to_datetime(o.order_ts).dt.normalize(); o['month']=o.order_date.dt.strftime('%Y-%m')
O=pd.DataFrame({'order_id':o.order_id,'order_date':o.order_date,'month':o.month,'channel':o.channel,'state':o.state,'fulfil_site':o.fulfil_site,'category':o.category_main,'lines':o.lines,'order_value':o.order_value.round(2),'processing_hours':o.processing_hours.round(2),'late':o.late,'error_flag':o.error_flag,'stock_issue':o.stock_issue,'peak':o.peak})
r['request_date']=pd.to_datetime(r.request_ts).dt.normalize(); r['month']=r.request_date.dt.strftime('%Y-%m')
Rt=pd.DataFrame({'return_id':r.return_id,'request_date':r.request_date,'month':r.month,'channel':r.channel,'state':r.state,'category':r.category_main,'handled_by':r.handled_by,'reason':r.reason,'decision_hours':r.decision_hours.round(2),'standard_check_done':r.standard_check_done,'refund_amount':r.refund_amount.round(2),'refund_without_valid_return':r.refund_without_valid_return,'leaked_amount':r.leaked_amount.round(2)})
s['contact_date']=pd.to_datetime(s.contact_ts).dt.normalize(); s['month']=s.contact_date.dt.strftime('%Y-%m')
S=pd.DataFrame({'contact_id':s.contact_id,'contact_date':s.contact_date,'month':s.month,'reason':s.reason,'channel':s.channel,'first_response_hours':s.first_response_hours.round(2),'resolved_hours':s.resolved_hours.round(2),'csat_score':s.csat_score,'csat_positive':np.where(s.csat_score.isna(),np.nan,(s.csat_score>=4).astype(float))})
p['request_date']=pd.to_datetime(p.request_ts).dt.normalize()
P=pd.DataFrame({'request_id':p.request_id,'request_date':p.request_date,'month':p.request_date.dt.strftime('%Y-%m'),'requested_by':p.requested_by,'value_aud':p.value_aud,'approver':p.approver,'approval_hours':p.approval_hours.round(2),'expedited_freight':p.expedited_freight})
c['count_date']=pd.to_datetime(c.count_date).dt.normalize()
C=pd.DataFrame({'count_id':c.count_id,'count_date':c.count_date,'location_type':c.location_type,'location_id':c.location_id,'sku':c.sku,'abc_class':c.abc_class,'system_qty':c.system_qty,'counted_qty':c.counted_qty,'exact_match':(c.system_qty==c.counted_qty).astype(int)})
z['snapshot_date']=pd.to_datetime(z.snapshot_date)
Z=z.groupby(['snapshot_date','category','abc_class']).agg(skus=('sku','count'),zero_sellable=('zero_sellable_qty','sum')).reset_index()
Z['snapshot_date']=Z.snapshot_date.dt.normalize()
for n,d in [('orders',O),('returns',Rt),('service_contacts',S),('purchase_requests',P),('stock_counts',C),('stock_zero_weekly',Z),('walkin_sales_monthly',w)]:
    d.to_csv(OUT+f'datasets/{n}.csv',index=False)
# project tables
kp=openpyxl.load_workbook(R+'/02_Business_Investigation/R360_P02_KPI-Baseline-Update_v1.0.xlsx',data_only=True)['Baselines']
KPI=[]
sk={k['id']:k for k in sim['kpis']}
for row in kp.iter_rows(min_row=2,values_only=True):
    if row[0] and str(row[0]).startswith('KPI-') and row[5] is not None and row[0] in sk:
        k=sk[row[0]]; KPI.append([row[0],k['name'],k['unit'],'Higher' if k['higher'] else 'Lower',row[4],k['base'],k['target'],round(k['p10'],2),round(k['p50'],2),round(k['p90'],2),round(k['gapclosed'],3),k['reach']])
LK=[[l['id'],l['line'],l['ph02'],l['grade'],l['factor'],l['cashable'],round(l['y2_base'],0)] for l in sim['lines']]
CUM=[['Start (build)',sim['money']['cum_p10'][0],sim['money']['cum_p50'][0],sim['money']['cum_p90'][0]]]+[[f'Year {i}',sim['money']['cum_p10'][i],sim['money']['cum_p50'][i],sim['money']['cum_p90'][i]] for i in range(1,4)]
SENS=sim['sens']
# --- workbook
wb=xlsxwriter.Workbook(OUT+'R360_Analytics_Workbook_v1.0.xlsx',{'default_date_format':'yyyy-mm-dd'})
F=lambda **k:wb.add_format(k)
hd=F(bold=True,font_color='#FFFFFF',bg_color='#1F4E79',border=1,text_wrap=True,valign='top'); ti=F(bold=True,font_size=18,font_color='#1F4E79'); b=F(bold=True)
inp=F(bg_color='#FFF2CC',border=1,bold=True); pct=F(num_format='0.0%',border=1); n0=F(num_format='#,##0',border=1); n1=F(num_format='#,##0.0',border=1); aud=F(num_format='$#,##0',border=1); bd=F(border=1); note=F(italic=True,font_color='#595959',text_wrap=True,valign='top'); card=F(bold=True,font_size=14,align='center',border=1,bg_color='#DDEBF7',num_format='#,##0')
cardp=F(bold=True,font_size=14,align='center',border=1,bg_color='#DDEBF7',num_format='0.0%'); card1=F(bold=True,font_size=14,align='center',border=1,bg_color='#DDEBF7',num_format='#,##0.0'); cardm=F(bold=True,font_size=14,align='center',border=1,bg_color='#DDEBF7',num_format='$#,##0')
rd=wb.add_worksheet('README'); db=wb.add_worksheet('Dashboard')
pvs=[wb.add_worksheet(n) for n in ('Pivot_Orders','Pivot_Returns','Pivot_Service','Pivot_Requests')]
sheets={}
def data(name,df,fmts={}):
    ws=wb.add_worksheet(name); sheets[name]=ws
    ws.add_table(0,0,len(df),len(df.columns)-1,{'name':name.replace('Data_','T_'),'columns':[{'header':h} for h in df.columns],'style':'Table Style Light 9'})
    for j,col in enumerate(df.columns):
        v=df[col]
        if pd.api.types.is_datetime64_any_dtype(v):
            ws.write_column(1,j,[x.to_pydatetime() for x in v],F(num_format='yyyy-mm-dd')); ws.set_column(j,j,11)
        else:
            vals=v.astype(object).where(v.notna(),None).tolist()
            for i,x in enumerate(vals):
                if x is None: continue
                ws.write(i+1,j,x)
            ws.set_column(j,j,max(10,min(26,len(col)+2)))
    ws.freeze_panes(1,0)
    return ws
data('Data_Orders',O); data('Data_Returns',Rt); data('Data_Service',S); data('Data_Requests',P); data('Data_StockCounts',C); data('Data_StockZeroWeekly',Z)
pk=wb.add_worksheet('Project_KPI'); pk.write_row(0,0,['KPI','Name','Unit','Better when','Asserted baseline (Ph 01)','Measured baseline (Ph 02)','Target','Simulated yr-1 p10','Simulated yr-1 p50','Simulated yr-1 p90','Share of gap closed (sim)','Share of draws reaching target (sim)'],hd)
for i,row in enumerate(KPI,1): pk.write_row(i,0,row)
pk.set_column(0,0,8);pk.set_column(1,1,32);pk.set_column(2,11,14); pk.set_row(0,45)
pk.write(len(KPI)+2,0,'Measured baselines come from Phase 02 on the synthetic data. Simulated columns are from D12.01 (20,000 draws) and are not business outcomes.',note)
pl=wb.add_worksheet('Project_Leakage'); pl.write_row(0,0,['Line','Leakage line','Phase 02 value (AUD)','Evidence grade','Evidence factor','Cashable (AUD)','Year-2 benefit, base (AUD)'],hd)
for i,row in enumerate(LK,1): pl.write_row(i,0,row)
pl.write(len(LK)+1,1,'Total',b); pl.write_formula(len(LK)+1,2,f'=SUM(C2:C{len(LK)+1})',aud); pl.write_formula(len(LK)+1,5,f'=SUM(F2:F{len(LK)+1})',aud)
pl.set_column(0,0,6);pl.set_column(1,1,42);pl.set_column(2,6,16)
pm=wb.add_worksheet('Project_Money'); pm.write_row(0,0,['Point','Cumulative cash p10 (AUD)','p50','p90'],hd)
for i,row in enumerate(CUM,1): pm.write_row(i,0,row)
pm.write_row(7,0,['Share of leakage recovered','Share of draws with NPV above zero','Mean NPV at that share (AUD)'],hd)
for i,row in enumerate(SENS,8): pm.write_row(i,0,[row[0],row[1],row[2]])
pm.write(17,0,'Mean NPV (AUD)',b); pm.write(17,1,sim['money']['npv_mean']); pm.write(18,0,'P(NPV>0)',b); pm.write(18,1,sim['money']['p_pos']); pm.write(19,0,'Break-even recovery share',b); pm.write(19,1,sim['money']['breakeven_share'])
pm.write(21,0,'Simulated results from D12.01. Not business outcomes.',note); pm.set_column(0,0,34);pm.set_column(1,3,22)
# lists
ls=wb.add_worksheet('Lists'); 
lists={'channel':['All']+sorted(O.channel.unique()),'state':['All']+sorted(O.state.unique()),'category':['All']+sorted(O.category.unique())}
for j,(k,v) in enumerate(lists.items()):
    ls.write(0,j,k,hd)
    for i,x in enumerate(v,1): ls.write(i,j,x)
# ---- Dashboard
N=len(O)+1; M=len(Rt)+1
rng=lambda col,sh='Data_Orders',n=N:f"{sh}!${col}$2:${col}${n}"
db.hide_gridlines(2); db.set_column(0,0,2); db.set_column(1,1,30); db.set_column(2,8,15); db.set_column(9,9,3); db.set_column(10,16,13)
db.write(1,1,'Retail360 — Analytics Dashboard (FY2026 synthetic data)',ti)
db.write(2,1,'Change the yellow filters. Order and return figures follow them; service, stock and approval figures are for all data. All data is invented.',note)
db.write(3,1,'Channel',b); db.write(3,2,'All',inp); db.write(4,1,'State',b); db.write(4,2,'All',inp); db.write(5,1,'Category',b); db.write(5,2,'All',inp)
for rr,k in ((3,'channel'),(4,'state'),(5,'category')):
    db.data_validation(rr,2,rr,2,{'validate':'list','source':f"=Lists!${chr(65+list(lists).index(k))}$2:${chr(65+list(lists).index(k))}${len(lists[k])+1}"})
db.write(3,4,'criteria →',note); db.write_formula(3,5,'=IF(C4="All","*",C4)'); db.write_formula(4,5,'=IF(C5="All","*",C5)'); db.write_formula(5,5,'=IF(C6="All","*",C6)')
cr=lambda sh,cols:','.join(f"{rng(cc,sh,N if sh=='Data_Orders' else M)},$F${i}" for cc,i in cols)
oc=cr('Data_Orders',[('D',4),('E',5),('G',6)]); rc=cr('Data_Returns',[('D',4),('E',5),('F',6)])
def cardrow(row,items):
    for j,(lab,f,fm) in enumerate(items):
        db.write(row,1+j*2 if False else 1+j,lab,F(bold=True,font_size=9,align='center',text_wrap=True,font_color='#595959'))
        db.write_formula(row+1,1+j,f,fm)
db.set_row(7,28)
cardrow(7,[('Orders',f'=COUNTIFS({oc})',card),('Revenue (AUD)',f'=SUMIFS({rng("I")},{oc})',cardm),('Avg order value',f'=IFERROR(C9/B9,0)',F(bold=True,font_size=14,align='center',border=1,bg_color='#DDEBF7',num_format='$#,##0.00')),('On-time delivery',f'=1-AVERAGEIFS({rng("K")},{oc})',cardp),('Order error rate',f'=AVERAGEIFS({rng("L")},{oc})',cardp),('Avg processing hours',f'=AVERAGEIFS({rng("J")},{oc})',card1),('Return rate (returns / orders)',f'=COUNTIFS({rc})/B9',cardp)])
# KPI table
db.write_row(11,1,['KPI (filters applied where noted)','Measured baseline (whole year)','Current view','Target','Gap to target (view)','Simulated yr-1 p50','Filtered?'],hd); db.set_row(11,32)
kt=[('KPI-04 On-time delivery',0.752,'=E9',0.95,'Orders',f"=Project_KPI!I{[x[0] for x in KPI].index('KPI-04')+2}/100",pct),
('KPI-05 Order error rate',0.078,'=F9',0.02,'Orders',f"=Project_KPI!I{[x[0] for x in KPI].index('KPI-05')+2}/100",pct),
('KPI-03 Processing time (h)',29.6,'=G9',4,'Orders',f"=Project_KPI!I{[x[0] for x in KPI].index('KPI-03')+2}",n1),
('KPI-11 Return decision time (h)',87.6,f'=AVERAGEIFS({rng("I","Data_Returns",M)},{rc})',72,'Returns',f"=Project_KPI!I{[x[0] for x in KPI].index('KPI-11')+2}",n1),
('KPI-06 Purchase approval time (h)',58.8,f'=AVERAGE({rng("G","Data_Requests",len(P)+1)})',8,'No',f"=Project_KPI!I{[x[0] for x in KPI].index('KPI-06')+2}",n1),
('KPI-08 First response time (h)',10.5,f'=AVERAGE({rng("F","Data_Service",len(S)+1)})',2,'No',f"=Project_KPI!I{[x[0] for x in KPI].index('KPI-08')+2}",n1),
('KPI-07 Customer satisfaction (4-5 stars)',0.563,f'=AVERAGE({rng("I","Data_Service",len(S)+1)})',0.9,'No',f"=Project_KPI!I{[x[0] for x in KPI].index('KPI-07')+2}/100",pct),
('KPI-01 Inventory accuracy',0.803,f'=AVERAGE({rng("I","Data_StockCounts",len(C)+1)})',0.98,'No',f"=Project_KPI!I{[x[0] for x in KPI].index('KPI-01')+2}/100",pct),
('KPI-02 Stock-out rate',0.144,f'=SUM({rng("E","Data_StockZeroWeekly",len(Z)+1)})/SUM({rng("D","Data_StockZeroWeekly",len(Z)+1)})',0.05,'No',f"=Project_KPI!I{[x[0] for x in KPI].index('KPI-02')+2}/100",pct)]
for i,(nm,base,cur,tg,fl,sm,fm) in enumerate(kt):
    rw=12+i; db.write(rw,1,nm,bd); db.write(rw,2,base,fm)
    if nm.startswith('KPI-04'): cur=f'=1-AVERAGEIFS({rng("K")},{oc})'
    if nm.startswith('KPI-05'): cur=f'=AVERAGEIFS({rng("L")},{oc})'
    if nm.startswith('KPI-03'): cur=f'=AVERAGEIFS({rng("J")},{oc})'
    db.write_formula(rw,3,cur,fm); db.write(rw,4,tg,fm); db.write_formula(rw,5,f'=D{rw+1}-E{rw+1}',fm); db.write_formula(rw,6,sm,fm); db.write(rw,7,fl,bd)
db.write(21,1,'Measured baselines are from Phase 02. "Simulated yr-1 p50" is the middle simulated reading from D12.01 (no KPI reaches target in year one); it is not a measured outcome.',note)
# monthly table
months=sorted(O.month.unique())
db.write_row(23,1,['Month','Orders','Revenue (AUD)','Late rate','Error rate','Avg processing h'],hd)
for i,m in enumerate(months):
    rw=24+i; db.write(rw,1,m,bd)
    db.write_formula(rw,2,f'=COUNTIFS({rng("C")},$B{rw+1},{oc})',n0)
    db.write_formula(rw,3,f'=SUMIFS({rng("I")},{rng("C")},$B{rw+1},{oc})',aud)
    db.write_formula(rw,4,f'=IFERROR(AVERAGEIFS({rng("K")},{rng("C")},$B{rw+1},{oc}),0)',pct)
    db.write_formula(rw,5,f'=IFERROR(AVERAGEIFS({rng("L")},{rng("C")},$B{rw+1},{oc}),0)',pct)
    db.write_formula(rw,6,f'=IFERROR(AVERAGEIFS({rng("J")},{rng("C")},$B{rw+1},{oc}),0)',n1)
# channel + category tables (use state & other filters, not own dimension)
db.write_row(38,1,['Channel','Orders','Revenue (AUD)','Late rate (delivered orders only)'],hd)
for i,ch in enumerate(sorted(O.channel.unique())):
    rw=39+i; db.write(rw,1,ch,bd)
    cc=f'{rng("D")},$B{rw+1},{rng("E")},$F$5,{rng("G")},$F$6'
    db.write_formula(rw,2,f'=COUNTIFS({cc})',n0); db.write_formula(rw,3,f'=SUMIFS({rng("I")},{cc})',aud); db.write_formula(rw,4,f'=IFERROR(AVERAGEIFS({rng("K")},{cc}),"n/a")',pct)
db.write_row(44,1,['Category','Orders','Revenue (AUD)','Error rate'],hd)
for i,ca in enumerate(sorted(O.category.unique())):
    rw=45+i; db.write(rw,1,ca,bd)
    cc=f'{rng("G")},$B{rw+1},{rng("D")},$F$4,{rng("E")},$F$5'
    db.write_formula(rw,2,f'=COUNTIFS({cc})',n0); db.write_formula(rw,3,f'=SUMIFS({rng("I")},{cc})',aud); db.write_formula(rw,4,f'=IFERROR(AVERAGEIFS({rng("L")},{cc}),0)',pct)
db.write_row(51,1,['Return reason','Returns','Refunded without valid return (AUD)'],hd)
for i,re_ in enumerate(sorted(Rt.reason.unique())):
    rw=52+i; db.write(rw,1,re_,bd)
    db.write_formula(rw,2,f'=COUNTIFS({rng("H","Data_Returns",M)},$B{rw+1},{rc})',n0)
    db.write_formula(rw,3,f'=SUMIFS({rng("M","Data_Returns",M)},{rng("H","Data_Returns",M)},$B{rw+1},{rc})',aud)
# charts
def ch(kind,title,cats,vals,pos,name,sub=None,color='#2E75B6',size=(560,300)):
    c=wb.add_chart({'type':kind,**({'subtype':sub} if sub else {})}); c.add_series({'name':name,'categories':cats,'values':vals,'fill':{'color':color},'line':{'color':color}})
    c.set_title({'name':title,'name_font':{'size':11}}); c.set_legend({'none':True}); c.set_size({'width':size[0],'height':size[1]}); db.insert_chart(pos,c); return c
c1=ch('column','Orders per month (follows filters)',"=Dashboard!$B$25:$B$36","=Dashboard!$C$25:$C$36",'K4','Orders')
l=wb.add_chart({'type':'line'}); l.add_series({'name':'Late rate','categories':"=Dashboard!$B$25:$B$36",'values':"=Dashboard!$E$25:$E$36",'line':{'color':'#C00000','width':2.25}}); l.add_series({'name':'Error rate','categories':"=Dashboard!$B$25:$B$36",'values':"=Dashboard!$F$25:$F$36",'line':{'color':'#ED7D31','width':2.25}})
l.set_title({'name':'Late and error rate by month (peak Nov to Jan)','name_font':{'size':11}}); l.set_y_axis({'num_format':'0%'}); l.set_size({'width':560,'height':300}); l.set_legend({'position':'bottom'}); db.insert_chart('K20',l)
ch('bar','Revenue by channel',"=Dashboard!$B$40:$B$42","=Dashboard!$D$40:$D$42",'K36','Revenue',color='#548235')
ch('column','Revenue by category',"=Dashboard!$B$46:$B$49","=Dashboard!$D$46:$D$49",'K52','Revenue',color='#7F6000')
ch('bar','Refunded without a valid return, by reason (AUD)',"=Dashboard!$B$53:$B$58","=Dashboard!$D$53:$D$58",'B61','Leaked',color='#C00000')
cc=wb.add_chart({'type':'line'})
for col,nm,colr in (('B','p10','#C00000'),('C','p50','#1F4E79'),('D','p90','#548235')): cc.add_series({'name':f'Cumulative cash {nm}','categories':"=Project_Money!$A$2:$A$5",'values':f"=Project_Money!${col}$2:${col}$5",'line':{'color':colr,'width':2.25}})
cc.set_title({'name':'Simulated cumulative cash, staged route (AUD) — simulated, not an outcome','name_font':{'size':11}}); cc.set_size({'width':560,'height':300}); cc.set_legend({'position':'bottom'}); db.insert_chart('K68',cc)
lc=wb.add_chart({'type':'bar'}); lc.add_series({'name':'Cashable (AUD)','categories':"=Project_Leakage!$B$2:$B$9",'values':"=Project_Leakage!$F$2:$F$9",'fill':{'color':'#7030A0'}}); lc.set_title({'name':'Cashable leakage by line (AUD)','name_font':{'size':11}}); lc.set_legend({'none':True}); lc.set_size({'width':560,'height':300}); db.insert_chart('B78',lc)
# README
rd.set_column(0,0,3); rd.set_column(1,1,28); rd.set_column(2,2,110)
rd.write(1,1,'Retail360 Analytics Workbook (v1.0)',ti)
rows=[('What this is','Datasets and an Excel dashboard that match the figures in the Retail360 case study (FY2026: 180,000 orders, AUD 18.0 million, KPI baselines from Phase 02). All data is synthetic.'),
('Fictional','Fictional case study. Every row is invented; every result after go-live is simulated, not a business outcome.'),
('Dashboard','Three yellow filter cells (channel, state, category). KPI cards, KPI table, monthly, channel, category and return-reason tables and charts are live formulas over the Data_ sheets.'),
('Pivot sheets','Pivot_Orders, Pivot_Returns, Pivot_Service, Pivot_Requests hold real Excel pivot tables on the Data_ sheets. If values look empty, use Data > Refresh All.'),
('Data sheets','Data_Orders (180,000), Data_Returns (16,413), Data_Service (28,612), Data_Requests (1,250), Data_StockCounts (5,980), Data_StockZeroWeekly (weekly zero-sellable counts by category and ABC class; 252,590 SKU-weeks summarised).'),
('Project sheets','Project_KPI (baselines and simulated year-1 range), Project_Leakage (8 leakage lines), Project_Money (simulated cumulative cash and sensitivity).'),
('Source','Cleaned files from Phase 02 (02_Business_Investigation/data); simulation from Phase 12 (D12.01). CSV copies of the data are in the datasets folder.'),
('Check','Dashboard KPI baselines should read: on-time 75.2%, error rate 7.8%, processing 29.6 h, return decision 87.6 h, approval 58.8 h, first response 10.5 h, satisfaction 56.3%, inventory accuracy 80.3%, stock-out 14.4% (All filters).')]
for i,(a,t) in enumerate(rows,3): rd.write(i,1,a,b); rd.write(i,2,t,F(text_wrap=True,valign='top'))
for ws in pvs: ws.set_column(0,12,16)
wb.close(); print('built')
