import openpyxl, json
from collections import Counter
from p10data import *
import merge10 as M, xl10 as X, catalog10 as C, defects10 as DF
F=M.functional(); N=M.nfr(); I=M.integ(); ALL={c['key']:c for c in F+N+I if c.get('key')}
UAT=[ # id, role, persona task, steps (business words), stories, ACs, must, proxy keys, pass criteria
('UAT-01','SR-01 Store associate','Tell a customer what is in stock','1 Open Stock. 2 Type a product code or name. 3 Read on hand, reserved and available for my store and others. 4 Try a product my store does not carry.','US-01','AC-01.1, AC-01.2','Must',['AC-01.1','AC-01.2'],'Available is correct for every site; a product not stocked here says so and shows who has it'),
('UAT-02','SR-01 Store associate','Count a product and see the difference','1 Open the count for a product. 2 Enter what I counted. 3 See the difference and the flag. 4 Try a negative number.','US-03, US-05','AC-03.1, AC-03.2, AC-05.1, AC-05.2','Must',['AC-05.1','AC-05.2','X-05.3','X-05.4'],'Difference shown; flag raised only outside the tolerance; negative refused'),
('UAT-03','SR-02 Store manager','Send stock to another store and see it received','1 Record a transfer of 5 units to another site. 2 The other site marks it received. 3 Check both sites\' stock.','US-06','AC-06.1, AC-06.2','Should',[],'Both sites show the right quantities at each step'),
('UAT-04','SR-04 Warehouse supervisor','Release the morning\'s paid orders','1 Open Orders waiting. 2 Check the longest waiting is first. 3 Release an order with stock. 4 Try to release an order with no stock.','US-09, US-10','AC-09.1, AC-09.2, AC-10.1, AC-10.2','Must',['AC-09.1','AC-09.2','AC-10.1','AC-10.2','X-10.2b'],'Oldest first; released order leaves the list and stock is reserved; short order is refused and the short line is named'),
('UAT-05','SR-03 Picker','Pick a released order','1 Open my pick list. 2 Confirm a line. 3 Check I see only my site\'s orders.','US-11, US-12','AC-11.1, AC-11.2, AC-12.1','Must',['AC-11.2','X-12.1a'],'Line shows picked in 3 actions or fewer; no other site\'s orders; lines grouped by location'),
('UAT-06','SR-03 Picker','Report a short pick','1 On a line, choose Short. 2 Enter how many I found. 3 See the exception raised.','US-17','AC-12.2, AC-17.1','Must',['AC-12.2','AC-17.1'],'Exception is raised before any substitute is chosen and holds order, quantity, site and time'),
('UAT-07','SR-04 Warehouse supervisor','Choose a fix and tell the customer','1 Open the exception. 2 See the options. 3 Pick one. 4 Tell the customer once. 5 Check a second click does not send another notice.','US-18, US-19','AC-18.1, AC-19.1, AC-19.2','Must',['AC-18.1','AC-19.2','X-19.2b'],'All agreed options offered; one notice per exception; notice within 15 minutes'),
('UAT-08','SR-04 Warehouse supervisor','Close an exception','1 Try to close before the customer is told. 2 Tell the customer. 3 Close.','US-20','AC-20.1, AC-20.2','Must',['AC-20.1','AC-20.2'],'Close refused until a notice exists; then closes'),
('UAT-09','SR-05 Customer Service agent','Find an order and see what happened','1 Search an order number. 2 See status, dates and any exception and notice. 3 Search a number that does not exist.','US-15, US-21','AC-15.1, AC-15.2, AC-21.1','Should',[],'Status and notice visible; missing order says no order was found'),
('UAT-10','SR-07 Procurement manager','Approve a request in my tier','1 Open Approvals. 2 Open a request under AUD 8,000. 3 Approve with a note. 4 Reject another without a note.','US-23, US-24','AC-23.1, AC-24.1, AC-24.2','Must',['AC-23.1','AC-24.1','AC-24.2'],'Approval records who and when; rejecting asks for a note'),
('UAT-11','COO (approver, role to be created)','Approve a mid-tier request','1 Sign in as the person who approves AUD 8,000 to 25,000. 2 Find a request of AUD 14,800. 3 Approve it.','US-23, US-24','AC-23.2','Must',['X-23.3'],'A named approver can see and approve mid-tier requests; nobody else can'),
('UAT-12','Store associate (requester)','Submit a request and hear the result','1 Submit a request of AUD 5,000. 2 Try expedited freight without a reason. 3 Wait for the decision and the message.','US-22, US-26','AC-22.1, AC-22.2, AC-26.1','Should',[],'Reason required for expedited; requester is told of the result'),
('UAT-13','SR-05 Customer Service agent','Check a return and refund within my limit','1 Open a return. 2 Tick the four checks. 3 Complete the check. 4 Refund. 5 Try to refund before the check.','US-28, US-29','AC-28.1, AC-28.2, AC-29.1, AC-29.2','Must',['AC-28.1','AC-28.2','AC-29.1','AC-29.2'],'Refund impossible before a complete check; each step has a name and time'),
('UAT-14','SR-05 Customer Service agent','Refund above my limit','1 Complete the check on a AUD 640 return. 2 Press refund. 3 Check it goes to a supervisor. 4 Press again.','US-31','AC-31.1','Should',['AC-31.1','X-31.1a','X-31.1b','X-31.1c'],'Above AUD 250 goes to the supervisor once; at AUD 250 it is paid'),
('UAT-15','SR-09 Product owner','Read the weekly indicators','1 Open the weekly view. 2 Read count accuracy, release within 4 h, return check rate, approval time, contacts, weekly users. 3 Look at a week with no returns.','US-33, US-46','AC-33.1, AC-33.2, AC-46.1, AC-46.2','Must',[],'Numbers agree with the source; "no data" is shown instead of zero'),
('UAT-16','SR-09 Product owner','Export the weekly figures','1 Choose export. 2 Open the file. 3 Compare with the screen.','US-34','AC-34.1','Could',[],'Same figures in the CSV'),
('UAT-17','SR-10 IT administrator','Remove a leaver\'s access','1 Remove a person from their group. 2 Ask them to sign in.','US-35','AC-35.2','Must',[],'Access ends the same day'),
('UAT-18','SR-12 Security reviewer','Check the audit trail','1 Release an order. 2 Open the audit. 3 Look for who, when, before and after. 4 Try to edit an entry.','US-36','AC-36.1, AC-36.2','Must',['AC-36.2','N-07b'],'Audit entry has user, time and change; nothing can be edited'),
('UAT-19','SR-03 Picker / SR-01 Store associate','Be stopped from actions outside my role','1 Try to open Return check as a picker. 2 Try to release an order as a store associate.','US-35','AC-35.1','Must',['AC-35.1','X-35.1b'],'Both refused'),
('UAT-20','SR-02 Store manager','Run the opening checklist','1 Run the checklist at opening. 2 Leave one item not done. 3 Submit.','US-38','AC-38.1, AC-38.2','Should',[],'Every item marked with a name; the manager is told which item'),
('UAT-21','SR-06 Customer Service manager','Book training with cover','1 Schedule a training session. 2 Try without recording cover.','US-40, US-44','AC-40.1, AC-40.2, AC-44.1, AC-44.2','Should',[],'No session without cover; no access without training'),
('UAT-22','SR-02 Store manager (champion)','Confirm the pilot site is ready','1 Check a champion is named. 2 Request go-live without one.','US-43','AC-43.1, AC-43.2','Should',[],'Go-live held without a champion'),
('UAT-23','SR-04 Warehouse supervisor','Dispatch an order','1 Open a picked order. 2 Enter carrier and tracking number. 3 Check the status.','US-13','AC-13.1','Must',[],'Status DISPATCHED with carrier and tracking'),
('UAT-24','SR-01 Store associate','Hand over a click and collect order','1 Mark a picked order ready. 2 Mark it collected.','US-14','AC-14.1, AC-14.2','Should',[],'Status READY then DELIVERED with time'),
]
rows=[]; prox=Counter()
for (i,role,task,steps,sto,acs,pr,keys,crit) in UAT:
    ks=[ALL[k] for k in keys if k in ALL]; st=[k['status2'] for k in ks]
    if not ks: p='Not possible: the feature is not in the mock-up'
    elif 'Fail' in st: p='Dry run: fails ('+', '.join(k['id'] for k in ks if k['status2']=='Fail')+')'
    elif 'Blocked' in st and 'Pass' not in st: p='Not possible: blocked'
    else: p='Dry run: passes on the patched copy'
    if ks and any(k['status']=='Fail' for k in ks) and 'Fail' not in st: p+=' (failed in run 1, fixed in patched copy)'
    prox[p.split(':')[0]+':'+p.split(':')[1].split('(')[0].strip()[:30]]+=1
    rows.append([i,role,task,steps,sto,acs,pr,', '.join(k['id'] for k in ks),crit,p,'','','','',''])
wb=openpyxl.Workbook(); X.about(wb,'About',['D10.15 UAT Test Cases','24 scripts in business language for the formal UAT of 1 to 12 March 2027. Each is one role doing one job. The steps do not mention screens or tables.','Columns "Proxy dry run" show what the Phase 10 runs can say today: they ran the matching automated cases on the mock-up and report the result. This is not user acceptance and no user has seen these scripts.','Columns on the right (Result, Tester, Date, Severity if failed, Comments) are empty on purpose: they are filled during UAT by the people named in the UAT plan (D10.14).','Pass rule: a Must script passes only when every step gives the stated result. A Fail with Severity 1 or 2 blocks sign-off (D07.14).',X.ABOUT_FOOT])
X.sheet(wb,'UAT scripts',['UAT ID','Role','Job to be done','Steps (business words)','Stories','Acceptance criteria','Priority','Linked automated cases','Pass criteria','Proxy dry run (not UAT)','UAT result','Tester','Date','Severity if failed','Comments'],rows,[9,26,34,70,12,24,9,24,50,36,11,14,11,10,30],freeze='C2')
ws=wb.create_sheet('Summary'); n=len(rows); ws.append(['Measure','Value']); X.hdr(ws)
ws.append(['Scripts',f"=COUNTA('UAT scripts'!A2:A{n+1})"]); ws.append(['Must scripts',f"=COUNTIF('UAT scripts'!G2:G{n+1},\"Must\")"])
ws.append(['Scripts with a dry run on the mock-up',f"=COUNTIF('UAT scripts'!J2:J{n+1},\"Dry run*\")"]); ws.append(['Scripts that cannot be dry-run today',f"=COUNTIF('UAT scripts'!J2:J{n+1},\"Not possible*\")"])
ws.append(['Scripts passed at UAT',f"=COUNTIF('UAT scripts'!K2:K{n+1},\"Pass\")"]); ws.append(['Scripts failed at UAT',f"=COUNTIF('UAT scripts'!K2:K{n+1},\"Fail\")"]); ws.column_dimensions['A'].width=44
wb.save(f'{ROOT10}/R360_P10_UATTestCases_v1.0.xlsx')
json.dump([[r[0],r[6],r[9]] for r in rows],open(ROOT10+'/model/uat_out.json','w'))
print(len(rows),Counter(r[9][:20] for r in rows))
# ------------- D10.07 regression suite workbook
r1=json.load(open(f'{EV}/runs/run01.json')); r2=json.load(open(f'{EV}/runs/run02.json')); t1={x['key']:x for x in r1['results']}; t2={x['key']:x for x in r2['results']}
def ids(k): 
    out=[c['id'] for c in F+N+I if c.get('key')==k]; return ', '.join(out)
rows=[]
for k,x in t1.items():
    if k=='AC-23.2': continue
    why='Smoke' if k in SMOKE else ('Retest of a defect' if k in DF.D else 'Regression')
    tag='Smoke + regression' if k in SMOKE else 'Regression'
    sut='Canvas mock-up' if x.get('shot') else 'Rule functions, files or data'
    rows.append([k,ids(k),tag,why,sut,x['status'],t2[k]['status'],x['ms'],t2[k]['ms']])
wb=openpyxl.Workbook(); X.about(wb,'About',['D10.07 Regression Test Suite',f'{len(rows)} automated checks that can be re-run in about {round(sum(t1[k]["ms"] for k in t1)/1000)} seconds. Code: 10_Testing_UAT/automation/suite10.py. Command: python3 suite10.py <path to mock-up html> <run tag>.','Selection: every executed check is in the regression suite; ten of them (Must stories, one per main flow, plus the audit and role checks) are the smoke set to run first.','Run 1 is the original mock-up; run 2 is the patched copy. A check that passed in run 1 and in run 2 is stable. A check that failed in run 1 and passed in run 2 is a verified fix.','The suite tests a mock-up, not a build. When the app exists, the same cases are rewritten against it (Playwright can drive a canvas app in a browser; the rule cases become flow tests); keep the case IDs.',X.ABOUT_FOOT])
X.sheet(wb,'Suite',['Check','Test case IDs','Tag','Why in the suite','System','Run 1','Run 2 (patched)','ms (run 1)','ms (run 2)'],rows,[11,26,18,18,26,9,12,9,9],status_cols=(6,7))
fixed=[[k,v[0],t1[k]['status'],t2[k]['status']] for k,v in sorted(DF.D.items(),key=lambda x:x[1][0])]
X.sheet(wb,'Retests',['Check','Defect','Run 1','Run 2'],fixed,[12,10,10,10],status_cols=(3,4))
X.sheet(wb,'Runs',['Item','Run 1','Run 2'],[['System under test',r1['meta']['sut'],r2['meta']['sut']],['SUT fingerprint (sha256, first 16)',r1['meta']['sut_sha256'],r2['meta']['sut_sha256']],['Browser',r1['meta']['browser'],r2['meta']['browser']],['Playwright',r1['meta']['playwright'],r2['meta']['playwright']],['Run at (real clock of the build session)',r1['meta']['run_at_real_clock'],r2['meta']['run_at_real_clock']],['Seconds',r1['meta']['seconds'],r2['meta']['seconds']],['Page errors',len(r1['meta']['page_errors']),len(r2['meta']['page_errors'])]],[44,60,60],filt=False)
pr=json.load(open(f'{EV}/runs/prior_suites.json'))
X.sheet(wb,'Earlier suites',['Suite','Checks','Failed','Page errors','Note'],[[k,v['checks'],v['failed'],v['page_errors'],v.get('note','')] for k,v in pr['results'].items()],[56,9,8,11,60],filt=False)
wb.save(f'{ROOT10}/R360_P10_RegressionTestSuite_v1.0.xlsx'); print('suite',len(rows))
