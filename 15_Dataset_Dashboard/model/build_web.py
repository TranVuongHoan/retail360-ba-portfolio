import pandas as pd, numpy as np, json
R='/home/claude/retail360'; D=R+'/02_Business_Investigation/data/'; OUT=R+'/15_Dataset_Dashboard/'
o=pd.read_csv(D+'clean_orders.csv.gz'); r=pd.read_csv(D+'clean_returns.csv.gz'); s=pd.read_csv(D+'clean_service_contacts.csv.gz')
sim=json.load(open(R+'/12_Evaluation_Closure/model/sim_out.json'))
o['month']=o.order_ts.str[:7]; r['month']=r.request_ts.str[:7]
o['deliv']=o.late.notna().astype(int); o['late0']=o.late.fillna(0)
ag=o.groupby(['month','channel','state','category_main']).agg(n=('order_id','count'),rev=('order_value','sum'),late=('late0','sum'),deliv=('deliv','sum'),err=('error_flag','sum'),proc=('processing_hours','sum'),stk=('stock_issue','sum')).reset_index()
ag['rev']=ag.rev.round(2); ag['proc']=ag.proc.round(1)
ra=r.groupby(['reason','channel','state','category_main']).agg(n=('return_id','count'),leak=('leaked_amount','sum'),dh=('decision_hours','sum'),dn=('decision_hours','count'),chk=('standard_check_done','sum')).reset_index(); ra['leak']=ra.leak.round(2); ra['dh']=ra.dh.round(1)
s['pos']=(s.csat_score>=4).astype(int); s['has']=s.csat_score.notna().astype(int)
sa=s.groupby(['reason','channel']).agg(n=('contact_id','count'),fr=('first_response_hours','sum'),pos=('pos','sum'),has=('has','sum')).reset_index(); sa['fr']=sa.fr.round(1)
hdr=lambda d:{'cols':list(d.columns),'rows':d.values.tolist()}
kp=[{k:k_[k] for k in ('id','name','unit','base','target','lo','hi','p10','p50','p90','gapclosed','higher','reach')} for k_ in sim['kpis']]
data={'orders':hdr(ag),'returns':hdr(ra),'service':hdr(sa),'kpis':kp,'money':sim['money'],'lines':sim['lines'],'sens':sim['sens'],'pool':sim['pool_total'],'check':{'orders':int(len(o)),'revenue':float(o.order_value.sum()),'returns':int(len(r)),'checked':int(r.standard_check_done.sum()),'leak':float(r.leaked_amount.sum()),'service':int(len(s))}}
J=json.dumps(data,separators=(',',':'),default=float)
html=open('web_template.html').read().replace('/*DATA*/null',J)
open(OUT+'R360_Dashboard_Web_v1.1.html','w').write(html); print(len(html))
