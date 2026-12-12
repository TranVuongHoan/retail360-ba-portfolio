import sys,json,os,subprocess;sys.path.insert(0,'.')
from p9data import *
import flowspec9 as FS, rules9, flows8
R=json.load(open('results9.json'))
NM={f[0]:f[1] for f in flows8.FLOWS}
KIND={'Condition':'If','Foreach':'Foreach','Approval':'ApiConnectionWebhook','Compose':'Compose','Response':'Response','Terminate':'Terminate'}
def trig(t,detail):
    if t=='Scheduled': return {'recurrence':{'type':'Recurrence','recurrence':{'frequency':'Hour' if 'hour' in detail else ('Week' if 'Monday' in detail else 'Minute'),'interval':1 if 'hour' in detail or 'Monday' in detail else 30},'description':detail}}
    if t=='Automated': return {'when_a_row_changes':{'type':'OpenApiConnectionNotification','description':detail}}
    return {'manual':{'type':'Request','kind':'PowerApp','description':detail}}
def build(fid):
    t,det,conn,steps,fail,tests=FS.S[fid]
    acts={};prev=None
    for n,k,d in steps:
        a={'type':KIND.get(k,'OpenApiConnection'),'description':d,'runAfter':{prev:['Succeeded']} if prev else {}}
        acts[n]=a;prev=n
    acts['Handle_failure']={'type':'Compose','description':fail,'runAfter':{n:['Failed','TimedOut'] for n,_,_ in steps}}
    return {'name':f'R360-{fid}-{NM[fid].replace(" ","")}','properties':{'displayName':f'R360-{fid} {NM[fid]}','state':'Stopped','definition':{'$schema':'https://schema.management.azure.com/providers/Microsoft.Logic/schemas/2016-06-01/workflowdefinition.json#','triggers':trig(t,det),'actions':acts},'note':'DESIGN ONLY. Skeleton generated from D09.02; not imported into any tenant; action inputs are descriptions, not working expressions.'}}
SIX=['F-05','F-07','F-08','F-10','F-13','F-14']
chk=[]
for f in SIX:
    j=build(f);p=f'{ROOT9}/flows/R360-{f}.json';json.dump(j,open(p,'w'),indent=1)
    d=json.load(open(p))['properties']['definition'];a=d['actions']
    ok_ref=all(t in a for x in a.values() for t in x['runAfter'])
    # acyclic: topological
    seen=set();ordr=[];ok=True
    def vis(n,st):
        global ok
        if n in st: ok=False;return
        if n in seen:return
        for m in a[n]['runAfter']:vis(m,st|{n})
        seen.add(n)
    for n in a:vis(n,set())
    roots=[n for n,x in a.items() if not x['runAfter']]
    chk.append((f,NM[f],len(a),'yes' if ok_ref else 'NO','yes' if ok else 'NO',len(roots),'check OK' if ok_ref and ok and len(roots)==1 else 'CHECK'))
tests=rules9.run()
assert all(t[3]=='Pass' for t in tests)
A=R['approval'];RF=R['refund'];C=R['count'];E=R['exception']
md=head('AutomatedCloudFlows','Automated Cloud Flows','D09.03','Ch 43 Automated, Scheduled and Instant cloud flows · Triggers & Actions · Compose · flow templates','Design-only; replays on synthetic data are Actual')
md+=f"""> Six of the 17 flows are drafted as workflow definitions (JSON, in `09_Automation_BI/flows/`), and 14 of their test cases were run as code. The definitions are skeletons that have **not** been imported into Power Automate; no tenant was available. The replays show what the rules would have caught in FY2026 data; they do not show that the flows work in a tenant.

## 1. Flow definitions

"""+tbl(['Flow','Name','Actions','Run-after targets exist','No cycle','Start points','Check'],chk)+"""
Each definition has one trigger, a chain of actions with `runAfter`, and a `Handle_failure` branch that runs when any step fails or times out. They start in the Stopped state. Types: F-05 and F-07 and F-13 Automated, F-08 and F-14 Scheduled, F-10 Instant (called from the canvas app). A template library (flow templates) is not used because the flows depend on custom tables; the definitions can serve as team templates later.

## 2. Test cases run as code

Rule functions in `model/rules9.py` mirror the specification (D09.02). Each case is a row from the specification.

"""+tbl(['Test','Result','Expected','Status'],tests)+f"""
All {len(tests)} pass. This tests the rule, not the connector, trigger or permissions.

## 3. Replay of the rules on FY2026 synthetic data

| Rule (flow) | What it checks | Result on the data |
|---|---|---|
| RULE-05 tier (F-07) | Value to approver | {A['tier_mismatch']} of {A['n']:,} requests were routed to a different tier than the tier rule gives; the data already follows the tiers |
| RULE-06 clock (F-08) | Elapsed hours against limits (8, 24, 48) | {A['remind_total']:,} would get a reminder and {A['delegate_total']:,} would pass to the delegate; elapsed hours overstate working-hours breaches (ISS-08) |
| RULE-07 (F-07) | Expedited freight | {A['expedited']} of {A['n']:,} requests were expedited; the data has no reason code, so the rule cannot be replayed |
| RULE-08 (F-10) | Refund without the standard check | {RF['no_check']:,} of {RF['n']:,} refunds (AUD {RF['blocked_aud']:,.0f} of AUD {RF['refund_aud']:,.0f}) |
| RULE-09 (F-10) | Refund above order value | {RF['over_order_value']} cases |
| RULE-10 (F-10) | Refund above AUD 250 (proposed) | {RF['over_250']} refunds would go to a supervisor |
| RULE-12 (F-13) | Count tolerance | {C['flag']} of {C['n']:,} count lines flagged ({C['flag_rate']*100:.1f}%); stores {C['by_loc']['Store']*100:.1f}%, warehouses {C['by_loc']['Warehouse']*100:.1f}% |
| RULE-04 (F-05, F-06) | Orders with a stock issue needing a notice | {E['orders']:,} a year; mean {E['per_day_mean']} a day, busiest day {E['per_day_max']} |

**What the replay does not show.** It does not show that staff would have behaved differently, or that the AUD {RF['blocked_aud']:,.0f} in refunds without a check was wrongly paid (the leakage estimate in D02 counts AUD {RF['leaked_aud']:,.0f} as leaked). Blocking all unchecked refunds would also delay legitimate ones; the check takes time (return cycle already averages {RF['mean_decision_h']} hours, KPI-11).

## 4. Limits

- Skeletons, not importable flows. Real expressions, connection references and environment variables come when a tenant exists.
- Replay counts use elapsed hours and the proposed values for limits (ISS-08, ISS-09).
- Error branches are described, not exercised.
- The freeze (17 Nov 2026 to 31 Jan 2027) applies to live changes; building in DEV during the freeze is allowed.
"""
w('R360_P09_AutomatedCloudFlows_v1.0.md',md)
# ---------- D09.04 approval workflow
mmd='''flowchart TD
 S([Request submitted in the app]) --> V{Expedited freight?}
 V -- yes, no reason --> RET[Return to requester]
 V -- ok --> T{Value}
 T -- under 8,000 --> PM[Procurement Manager<br/>limit 8 h]
 T -- 8,000 to 25,000 --> COO[COO<br/>limit 24 h]
 T -- over 25,000 --> CFO[CFO<br/>limit 48 h]
 PM --> W[Waiting]
 COO --> W
 CFO --> W
 W -- half the limit --> REM[Reminder to approver]
 REM --> W
 W -- past limit --> DEL[Reassign to named delegate]
 DEL --> W
 W -- decision --> D{Approve?}
 D -- yes --> A([Approved: requester emailed, audit row])
 D -- no --> X([Rejected with reason: requester emailed, audit row])
'''
open('appr.mmd','w').write(mmd)
rc=subprocess.run(['/tmp/mm/node_modules/.bin/mmdc','-p','/tmp/mm/pp.json','-i','appr.mmd','-o',f'{ROOT9}/R360_P09_ApprovalWorkflow_v1.0.svg'],capture_output=True,text=True).returncode
print('mmdc',rc)
rows=[(t,A[t]['n'],A[t]['mean_h'],A[t]['remind'],A[t]['delegate'],f"{A[t]['delegate']/A[t]['n']*100:.0f}%") for t in ['Procurement Manager','COO','CFO']]
md=head('ApprovalWorkflow','Approval Workflow','D09.04','Approval flow · Approval Center · SharePoint list alternative · delegation · audit','Design-only; replay is Actual on synthetic data')
md+=f"""> The purchase approval flow (F-07, F-08, F-09) in one design: three tiers by value, a clock with a reminder at half the limit, and a delegate at expiry. Tier limits and clock limits are rows in the `setting` table, so Finance can change them without a release (NFR-13). Diagram: `R360_P09_ApprovalWorkflow_v1.0.svg`.

![Approval workflow](R360_P09_ApprovalWorkflow_v1.0.svg)

## 1. Rules

| Rule | Design |
|---|---|
| RULE-05 | Under AUD 8,000 Procurement Manager; AUD 8,000 to 25,000 COO; over AUD 25,000 CFO |
| RULE-06 | Limits 8, 24 and 48 working hours (proposed); reminder at half; delegate at expiry |
| RULE-07 | Expedited freight needs a reason code; otherwise returned to the requester |
| RULE-15 | Every submit, reminder, reassignment and decision writes an audit row |
| SR-07, SR-08 | Approvers write only their own approval rows (D08.07); nobody approves a request they raised |

## 2. How people meet it

- **Requester:** the Approvals screen (SCR-05) shows status and next approver; one email per status change (F-09), no amounts in the subject.
- **Approver:** an approval request in email and in the Approvals app (the Approval Center), with approve and reject, and a required reason on reject.
- **Delegate:** named per approver in `setting`; used on expiry and when the approver is marked away.

## 3. Replay on the FY2026 requests

"""+tbl(['Tier','Requests','Mean elapsed hours','Over half the limit','Past the limit','Past limit share'],rows)+f"""
Measured in elapsed hours, **{A['delegate_total']:,} of {A['n']:,} requests ({A['delegate_total']/A['n']*100:.0f}%)** took longer than the proposed limit, and the mean is {A['mean_hours']} hours against the KPI-06 target of 8. Two readings are possible: the limits are too tight for how the business works, or they describe the cultural change Retail360 wants. **That is a decision for Steering, not the BA**; elapsed hours also overstate it because nights and weekends count (ISS-08). Until it is decided, the reminder and delegate rules would fire on most requests, which would make them noise.

**Recommendation (to confirm):** pilot with the limits as proposed but start the delegate step only after the clock has been calibrated on four weeks of pilot data; keep reminders on from day one.

## 4. SharePoint list alternative

If the Dataverse licence or capacity is not confirmed (ISS-17, RSK-32), the request list can sit in a SharePoint list with the same columns and the standard Approvals connector. What changes: no relationships or business rules, so the tier and reason-code checks move into the flow; row-level control is coarser (list permissions); no `audit_log` table, so the audit row goes to a second list. What stays: tiers, clock, reminder, delegate. This is a fallback, not the design.

## 5. Limits

- Replay is of elapsed hours and proposed limits; no approver behaviour was observed.
- Delegates are not yet named (RULE-14 owners and deputies are proposed).
- The flow was not run in a tenant.
"""
w('R360_P09_ApprovalWorkflow_v1.0.md',md)
