import openpyxl, json, re, random, os
import pandas as pd
from collections import Counter, defaultdict
from p10data import *
import merge10 as M, xl10 as X, catalog10 as C, defects10 as DF
from playwright.sync_api import sync_playwright
F=M.functional(); N=M.nfr(); I=M.integ()
key2id={c['key']:c['id'] for c in F}; key2id.update({c['key']:c['id'] for c in N if c['key']}); 
for c in I:
    if c['key'] and c['key'] not in key2id: key2id[c['key']]=c['id']
key2id['I-conn']='TC-I-19'
meta1=json.load(open(f'{EV}/runs/run01.json'))['meta']; meta2=json.load(open(f'{EV}/runs/run02.json'))['meta']
res1=C.load_results('run01'); res2=C.load_results('run02')
# ---------------- D10.08 Defect register
rows=[]
for k,v in sorted(DF.D.items(),key=lambda x:x[1][0]):
    did,title,sev,origin,area,req,why,exp,owner,action,status,link=v
    case=next((c for c in F+N+I if c.get('key')==k),None) or {}
    tc=key2id.get(k,'')
    rows.append([did,title,sev,status,origin,area,req,tc,'run 1 (11 Dec 2026, real clock)',why,exp,res1[k]['observed'],(case.get('given','')+' | '+case.get('when','')) if case.get('given') else case.get('title',''),res1[k]['shot'] or 'evidence/runs/run01.json',owner,action,res2.get(k,{}).get('status','Not run'),res2.get(k,{}).get('observed',''),link])
wb=openpyxl.Workbook(); X.about(wb,'About',['D10.08 Defect Register',
 f'{len(rows)} defects found by the Phase 10 runs. Source of each: a failing test in D10.04, D10.05 or D10.06; the observed text is copied from evidence/runs/run01.json.',
 'Severity follows the quality plan (D07.16 section 8): 1 Critical, 2 High, 3 Medium, 4 Low. Nothing is Severity 1 because no system holds real stock, refunds or audit data.',
 'Origin tells where the fault was put in: Mock-up (the prototype built in Phase 08), Design, Requirement conflict, Requirement ambiguity, Data and migration, Documentation. Only the mock-up defects were fixed (in a patched copy) and retested; the rest are open decisions or work for the build.',
 'This is a register of what the tests found, not of everything wrong. 44 of 104 functional cases could not be run, and the build does not exist.',X.ABOUT_FOOT])
X.sheet(wb,'Defects',['ID','Title','Severity','Status','Origin','Area','Requirement','Found by (test)','Found in','Why it matters','Expected','Actual (run 1)','Steps (given | when)','Evidence','Owner','Action','Retest result (run 2)','Retest observed','Linked risk, issue or NCR'],rows,[8,44,11,34,18,16,24,10,16,60,36,60,50,28,24,50,10,50,16],freeze='C2')
ws=wb.create_sheet('Summary'); n=len(rows)
ws.append(['Measure','Value']); X.hdr(ws)
for s in ['1 Critical','2 High','3 Medium','4 Low']: ws.append([f'Severity {s}',f'=COUNTIF(Defects!C2:C{n+1},"{s}")'])
ws.append(['Total',f'=COUNTA(Defects!A2:A{n+1})'])
ws.append(['Open (status begins "Open")',f'=COUNTIF(Defects!D2:D{n+1},"Open*")'])
ws.append(['Fixed in patched copy and verified by retest',f'=COUNTIF(Defects!D2:D{n+1},"Fixed*")'])
ws.append(['Open Severity 1 or 2',f'=COUNTIFS(Defects!C2:C{n+1},"2 High",Defects!D2:D{n+1},"Open*")+COUNTIFS(Defects!C2:C{n+1},"1 Critical",Defects!D2:D{n+1},"Open*")'])
ws.append([]); ws.append(['By origin','Count'])
for o in sorted({v[3] for v in DF.D.values()}): ws.append([o,f'=COUNTIF(Defects!E2:E{n+1},"{o}")'])
ws.column_dimensions['A'].width=46
X.sheet(wb,'Definitions',['Item','Meaning'],[['1 Critical','Stock, refund or audit data wrong or lost; no workaround. Stop the release; fix within 1 working day.'],['2 High','A Must story cannot be used; workaround exists but is costly. Fix before the next gate.'],['3 Medium','Function works but with a wrong message, layout or an open decision. Fix in the next sprint.'],['4 Low','Cosmetic or minor. Backlog.'],['Status: Open','Found, not fixed.'],['Status: Fixed in patched copy; verified by retest','Fixed in the prototype copy and the failing test now passes (run 2). The build must still include the fix.'],['Exit rule for UAT (D07.14)','No Severity 1 or 2 open; acceptance criteria passed for every Must story.']],[40,110],filt=False)
wb.save(f'{ROOT10}/R360_P10_DefectRegister_v1.0.xlsx'); print('defects',n)
# ---------------- D10.02 Test data
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']); pg=b.new_page(); pg.goto('file://'+R+'/08_Design/R360_P08_CanvasAppPrototype_v1.0.html'); S=pg.evaluate("JSON.parse(JSON.stringify(S))"); PERM=pg.evaluate("PERM"); ROLES=pg.evaluate("ROLES"); b.close()
D=R+'/02_Business_Investigation/data/'
orders=pd.read_csv(D+'clean_orders.csv.gz'); pr=pd.read_csv(D+'clean_purchase_requests.csv.gz'); rt=pd.read_csv(D+'clean_returns.csv.gz'); sc=pd.read_csv(D+'clean_stock_counts.csv.gz')
rnd=orders.sample(200,random_state=2026)[['order_id','order_ts','channel','state','fulfil_site','category_main','lines','order_value','stock_issue','processing_hours','late']].sort_values('order_id')
edges=pd.concat([orders.nlargest(8,'order_value').assign(why='largest value'),orders[orders.stock_issue==1].head(8).assign(why='stock issue'),orders[orders.value_fixed==1].head(6).assign(why='value corrected in cleaning'),orders[orders.category_main=='Unknown'].head(6).assign(why='category Unknown (RULE-16)'),orders[orders.delivery_ts_missing==1].head(6).assign(why='delivery time missing')])[['why','order_id','channel','fulfil_site','category_main','order_value','stock_issue','delivery_ts_missing','value_fixed']]
bnd=[]; v=pr.value_aud
for lo,hi,lab in [(7990,8010,'around AUD 8,000'),(24990,25010,'around AUD 25,000')]:
    bnd.append(pr[(v>=lo)&(v<=hi)].head(4).assign(why=lab))
prs=pd.concat([pr[v<8000].sample(8,random_state=1).assign(why='tier 1'),pr[(v>=8000)&(v<=25000)].sample(8,random_state=1).assign(why='tier 2 (COO)'),pr[v>25000].sample(8,random_state=1).assign(why='tier 3 (CFO)')]+bnd)[['why','request_id','value_aud','approval_hours','expedited_freight']]
rts=pd.concat([rt[rt.standard_check_done==0].sample(10,random_state=3).assign(why='no standard check'),rt[(rt.standard_check_done==1)&(rt.refund_amount>250)].sample(8,random_state=3).assign(why='check done, refund above AUD 250'),rt[(rt.standard_check_done==1)&(rt.refund_amount<=250)].sample(8,random_state=3).assign(why='check done, within limit'),rt[rt.refund_without_valid_return==1].head(6).assign(why='refund without valid return')])[['why','return_id','order_id','refund_amount','standard_check_done','refund_without_valid_return']]
sc['diff']=(sc.counted_qty-sc.system_qty).abs(); sc['tol']=sc.system_qty.mul(0.05).clip(lower=3); scs=pd.concat([sc[sc['diff']==0].sample(6,random_state=4).assign(why='exact'),sc[(sc['diff']>0)&(sc['diff']<=sc['tol'])].sample(8,random_state=4).assign(why='within tolerance'),sc[sc['diff']>sc['tol']].sample(10,random_state=4).assign(why='outside tolerance (flag)')])[['why','count_id','sku','system_qty','counted_qty']]
ds=[['DS-01','Mock-up seed state','Starting state of the Canvas app mock-up: 4 products, 9 stock rows, 4 orders, 1 exception, 3 purchase requests, 2 returns. Copied from the page at run time.','D08.09',f"Used by {sum(1 for c in F if c['sut']=='Canvas app mock-up' and c['status']!='Not run')} Canvas cases",'Sheets DS-01 *'],
['DS-02','Boundary values for the rules','Values on and either side of each limit (AUD 8,000 and 25,000, 5% and 3 units, AUD 250, 24 h clock).','D06.07 rules; D08.11 settings',f"Used by {sum(1 for c in F if c['sut']=='Rule functions')} rule cases",'Sheet DS-02'],
['DS-03','FY2026 clean data extracts','200 random orders (seed 2026), edge orders, purchase requests by tier and at the limits, returns by check state, counts by tolerance band. Synthetic; no personal data.','D02.03 clean data','Used by data cases and tenant tests','Sheets DS-03 *'],
['DS-04','Sample interface files','POS export sample (500 lines, six placed defects) and two finance export samples.','D09.05, D09.17','TC-I-01, TC-I-15','09_Automation_BI/samples/'],
['DS-05','Role test users','One non-human test user per security role SR-01 to SR-13 and their sites. No real staff names or emails.','D08.07','Security and UAT cases','Sheet DS-05'],
['DS-06','Tenant test data (to build)','The seed to load into the test and UAT environments: the DS-03 extracts, three pilot sites, the 12 settings, 13 test users. Built when the environments exist.','D08.06, D08.08','All tenant cases','Sheet Data rules']]
wb=openpyxl.Workbook(); X.about(wb,'About',['D10.02 Test Data Workbook','Every test case names the data set it uses (column "Test data set" in D10.04). Data is synthetic: the FY2026 dataset from Phase 02 and the small seed state of the mock-up.','Extracts use fixed random seeds, so they can be redrawn. Nothing here is real customer data and none of it holds names, emails, phones or addresses (RULE-18).','DS-06 is a plan: the test and UAT environments do not exist yet.',X.ABOUT_FOOT])
X.sheet(wb,'Data sets',['ID','Data set','Content','Source','Used by','Where'],ds,[8,30,90,22,34,24])
def df2(wb,name,df): X.sheet(wb,name,list(df.columns),df.astype(object).where(df.notna(),'').values.tolist(),[16]*len(df.columns))
df2(wb,'DS-01 products stock',pd.DataFrame([[k,v] for k,v in S['products'].items()],columns=['sku','product'])); 
ws=wb.create_sheet('DS-01 stock'); ws.append(['site','sku','on hand','reserved','available (formula)']); X.hdr(ws)
for i,r in enumerate(S['stock'],2): ws.append([r['site'],r['sku'],r['on'],r['res'],f'=C{i}-D{i}'])
df2(wb,'DS-01 orders',pd.DataFrame([[o['id'],o['status'],o['age'],o['site'],'; '.join(f"{l['sku']} x{l['q']}" for l in o['lines'])] for o in S['orders']],columns=['order','status','waiting hours','site','lines']))
df2(wb,'DS-01 other',pd.DataFrame([['exception',e['id'],e['order'],e['type']] for e in S['exceptions']]+[['purchase request',a['id'],a['value'],a['tier']] for a in S['approvals']]+[['return',r['id'],r['order'],r['amount']] for r in S['returns']],columns=['kind','id','ref','value or type']))
X.sheet(wb,'DS-02',['Rule','Input','Expected','Test'],[['Approval tier (RULE-05)','7,999.99','Procurement Manager','TC-F: X-23.1a'],['','8,000.00','COO','X-23.1b'],['','25,000.00','COO','X-23.2a'],['','25,000.01','CFO','X-23.2b'],['Count tolerance (RULE-12)','system 100, counted 95','no flag (5%)','X-05.3'],['','system 100, counted 94','flag','X-05.4'],['','system 10, counted 13','no flag (3 units)','X-05.5'],['','system 10, counted 14','flag','X-05.6'],['Refund limit (RULE-10)','AUD 250','paid by agent','X-31.1a/d'],['','AUD 251','supervisor','X-31.1b/e'],['Refund above order value (RULE-09)','120 on order 100','Blocked','AC-30.2'],['Approval clock (RULE-06)','COO at 12 h','reminder','AC-25.1'],['','COO at 24 h','escalate (criterion) / reminder (rule function)','AC-25.2 (DEF-09)'],['','COO at 24.01 h','escalate','X-25.2b'],['Stock movement (RULE-01)','on hand 5, sale 2','3','F-02'],['','on hand 1, sale 2','refused','X-04.1b']],[30,30,40,20])
df2(wb,'DS-03 orders 200',rnd); df2(wb,'DS-03 edge orders',edges); df2(wb,'DS-03 requests',prs); df2(wb,'DS-03 returns',rts); df2(wb,'DS-03 counts',scs)
X.sheet(wb,'DS-05',['Test user','Role','Role name','Site','Notes'],[[f'tester-{r.lower()}',r,ROLES[r],'WH-01' if r in('SR-03','SR-04') else ('Marion' if r in('SR-01','SR-02') else 'Head office'),'Non-human test identity; password from the tenant, never in this file'] for r in sorted(ROLES)],[18,8,34,14,60])
X.sheet(wb,'Data rules',['Rule','What it means for tests'],[['No personal data (RULE-18)','Test data carries no names, emails, phones or addresses. The notice flow is tested with a test inbox, not a customer.'],['Synthetic only','Production extracts are never copied into test or UAT.'],['Repeatable','Extracts use fixed seeds; the mock-up reloads to its seed state on every page load.'],['Reset','Before each cycle the test environment is reset to DS-06; after UAT it is deleted.'],['Boundary data','Always include values on and either side of each limit (DS-02).'],['Test users','One per role. Access is removed at the end of UAT.'],['Freeze','No test data is loaded into production during the freeze (17 Nov to 31 Jan).']],[34,110],filt=False)
wb.save(f'{ROOT10}/R360_P10_TestDataWorkbook_v1.0.xlsx'); print('testdata ok')
