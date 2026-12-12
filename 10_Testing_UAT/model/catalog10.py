"""Test case catalog: metadata for every case. Execution results come from automation/suite10.py (evidence/runs/*.json)."""
import re, json, os
import p10data as P
RULEK={'AC-05.1','AC-05.2','X-05.3','X-05.4','X-05.5','X-05.6','X-23.1a','X-23.1b','X-23.2a','X-23.2b','AC-25.1','AC-25.2','X-25.2b','AC-30.2','X-31.1d','X-31.1e','X-29.1b','AC-04.1','X-04.1b','X-04.1c','AC-03.2'}
DATAK={'AC-37.1','AC-37.2'}
EXTRA={ # key: (title, technique, parent AC)
'X-10.1b':('Release when available equals the quantity needed (1 of 1)','Boundary value','AC-10.1'),
'X-10.2b':('Release when available is 0 and 1 is needed','Boundary value','AC-10.2'),
'X-12.1a':('Confirming a pick line takes no more than 3 actions and shows Picked','Scenario','AC-12.1'),
'X-19.2b':('Telling the customer twice for one exception sends one notice','Negative','AC-19.2'),
'X-23.1a':('Tier for AUD 7,999.99 is Procurement Manager','Boundary value','AC-23.1'),
'X-23.1b':('Tier for AUD 8,000 is COO','Boundary value','AC-23.1'),
'X-23.2a':('Tier for AUD 25,000 is COO','Boundary value','AC-23.2'),
'X-23.2b':('Tier for AUD 25,000.01 is CFO','Boundary value','AC-23.2'),
'X-23.3':('Every approval tier has a role that can approve it','Role and rule consistency','AC-23.2'),
'X-25.2b':('COO request open 24.01 hours escalates','Boundary value','AC-25.2'),
'X-05.3':('Count of 95 against 100 (exactly 5%) is not flagged','Boundary value','AC-05.2'),
'X-05.4':('Count of 94 against 100 (6 units, 6%) is flagged','Boundary value','AC-05.2'),
'X-05.5':('Count of 13 against 10 (exactly 3 units) is not flagged','Boundary value','AC-05.2'),
'X-05.6':('Count of 14 against 10 (4 units) is flagged','Boundary value','AC-05.2'),
'X-04.1b':('Movement that would make on hand negative is refused','Negative','AC-04.1'),
'X-04.1c':('Movement that makes on hand exactly zero is applied','Boundary value','AC-04.1'),
'X-29.1b':('Refund with the check not done is blocked at rule level','Negative','AC-29.1'),
'X-31.1a':('Refund of AUD 250 (the limit) is paid without a supervisor','Boundary value','AC-31.1'),
'X-31.1b':('Refund of AUD 251 goes to a supervisor','Boundary value','AC-31.1'),
'X-31.1c':('Sending a refund to the supervisor twice records one request','Negative','AC-31.1'),
'X-31.1d':('Rule: refund of AUD 250 is allowed','Boundary value','AC-31.1'),
'X-31.1e':('Rule: refund of AUD 251 needs a supervisor','Boundary value','AC-31.1'),
'X-35.1b':('Store associate cannot release an order','Negative','AC-35.1'),
}
NR=[ # (from, to, reason)
('AC-02.1','AC-02.2','Count-file load is not in the mock-up and flow F-02 is not built'),
('AC-03.1','AC-03.1','Count entry is not in the mock-up'),
('AC-04.2','AC-04.2','Needs the real stock table; the mock-up has no on-hand edit control to try'),
('AC-06.1','AC-06.2','Stock transfers are not in the mock-up'),
('AC-07.1','AC-07.2','Needs the POS export and the hourly scheduler (flow F-01)'),
('AC-08.1','AC-08.1','Count plan needs flow F-17 and stock data in a tenant'),
('AC-13.1','AC-15.2','Dispatch, collect and order lookup screens are not in the mock-up'),
('AC-16.1','AC-16.1','No status-change control exists in the mock-up to attempt an invalid move'),
('AC-17.2','AC-17.2','Needs the carrier scan feed (INT-10)'),
('AC-19.1','AC-19.1','Needs the notification provider (ISS-15) and a clock'),
('AC-19.3','AC-19.3','Call task is not in the mock-up; needs flow F-05'),
('AC-21.1','AC-21.1','Contact link is not in the mock-up'),
('AC-22.1','AC-22.2','No purchase request entry screen in the mock-up'),
('AC-26.1','AC-26.1','Needs flow F-09 and mail'),
('AC-27.1','AC-27.2','No return entry screen in the mock-up'),
('AC-30.1','AC-30.1','Refund proposal calculation is not in the mock-up'),
('AC-32.1','AC-32.1','Per-step times are stored by flow F-11, which is not built'),
('AC-33.1','AC-34.1','The indicator screen shows sample values only; the real view needs flow F-14 and Power BI'),
('AC-46.1','AC-46.2','The indicator screen shows sample values only; the real view needs flow F-14 and Power BI'),
('AC-35.2','AC-35.2','Needs the identity provider and flow F-16'),
('AC-38.1','AC-45.2','Pilot readiness check (training, champion, cover, owners, archive): done by inspection at go-live, not by software'),
]
def nr_reason(ac):
    key=lambda a:tuple(int(x) for x in re.findall(r'\d+',a))
    for a,b,r in NR:
        if key(a)<=key(ac)<=key(b): return r
    return 'No executor written yet'
def sut_of(k):
    return 'Rule functions' if k in RULEK else ('FY2026 clean data' if k in DATAK else 'Canvas app mock-up')
def functional():
    s2fr,s2ru,s2pr=P.story_maps(); out=[]; acs=P.parse_ac(); seq=0
    byparent={}
    for k,(t,tech,par) in EXTRA.items(): byparent.setdefault(par,[]).append(k)
    for a in acs:
        seq+=1; keyname=a['ac']; neg=bool(re.search(r'refus|reject|not allow|blocked|held|cannot|no longer|waits|not shown|not scheduled|not published|not flagged',a['then'],re.I))
        out.append(dict(id=f'TC-F-{seq:03d}',key=keyname,ac=a['ac'],story=a['story'],frs=s2fr.get(a['story'],[]),rules=sorted(s2ru.get(a['story'],[])),prio={'Must':'High','Should':'Medium','Could':'Low'}.get(s2pr.get(a['story']),'Low'),
            technique='Negative' if neg else 'Scenario (given, when, then)',title=a['then'][0].upper()+a['then'][1:],given=a['given'],when=a['when'],then=a['then'],extra=False))
        for k in byparent.get(a['ac'],[]):
            seq+=1; t,tech,_=EXTRA[k]
            out.append(dict(id=f'TC-F-{seq:03d}',key=k,ac=a['ac'],story=a['story'],frs=s2fr.get(a['story'],[]),rules=sorted(s2ru.get(a['story'],[])),prio='High' if s2pr.get(a['story'])=='Must' else 'Medium',technique=tech,title=t,given='see title',when='see title',then=t,extra=True))
    return out
NFR=[ # id, nfr, title, technique, key, sut, reason
('TC-N-01','NFR-01','95% of stock lookups return within 3 seconds with 50 users','Load test',None,'Real app','Needs the built app and a load tool; the mock-up is a one-user page with no server'),
('TC-N-02','NFR-02','Availability 99.0% per month in trading hours','Monitoring',None,'Production','Measured in production after go-live'),
('TC-N-03','NFR-03','Hourly refresh completes within 10 minutes, with a twice-daily fallback','Timing test',None,'Flow F-01','Needs the POS export and flow F-01 in a tenant'),
('TC-N-04','NFR-04','Restore point at most 24 hours old, service back within 4 hours','Recovery drill',None,'Tenant','Needs a tenant backup and a restore drill'),
('TC-N-05','NFR-05','Mock-up permissions equal the security role matrix','Consistency check','N-05a','Mock-up and role matrix',None),
('TC-N-06','NFR-05','Only roles that serve US-22 can create purchase requests','Least-privilege check','N-05b','Role matrix',None),
('TC-N-07','NFR-05','Access is reviewed quarterly','Inspection',None,'Process','Process control; first review is after go-live'),
('TC-N-08','NFR-06','No customer contact fields in the shared schema (RULE-18)','Inspection','N-06','Dataverse schema',None),
('TC-N-09','NFR-07','No role can create, change or delete audit rows','Role matrix check','N-07a','Role matrix',None),
('TC-N-10','NFR-07','Audit entries hold IDs and no names or contact details','Scenario','N-07b','Canvas app mock-up',None),
('TC-N-11','NFR-08','A picker confirms a line in 3 actions or fewer','Usability measure','N-08a','Canvas app mock-up',None),
('TC-N-12','NFR-08','A store associate finds stock in 3 actions or fewer','Usability measure','N-08b','Canvas app mock-up',None),
('TC-N-13','NFR-08','A new user completes the core task after 2 hours of paid training','Observation',None,'Pilot users','Needs real users in UAT or the pilot'),
('TC-N-14','NFR-09','Mock-ups fit phone and tablet widths without sideways scrolling','Device emulation','N-09','Five HTML mock-ups',None),
('TC-N-15','NFR-10','Mock-ups pass automated WCAG 2.1 A and AA checks','Automated accessibility scan','N-10','Five HTML mock-ups',None),
('TC-N-16','NFR-11','Rule failures in FY2026 data are fixed or visible','Data check','N-11','FY2026 data',None),
('TC-N-17','NFR-12','Three-year storage need fits the included quota at FY2026 volume','Capacity analysis','N-12','Capacity estimate',None),
('TC-N-18','NFR-13','Rules and limits are settings, documented and visible to an administrator','Demonstration','N-13','Design file and mock-up',None),
('TC-N-19','NFR-14','Plan keeps production changes out of the freeze','Inspection','N-14','Release plan',None),
('TC-N-20','NFR-15','Interfaces INT-08 to INT-13 are documented','Inspection','N-15','Connector inventory',None),
('TC-N-21','NFR-16','A customer notice is sent within 15 minutes of an exception','Timing test',None,'Flow F-05','Needs the notification provider (ISS-15) and flow F-05'),
]
INTEG=[ # id, flows/interfaces, title, key, sut, reason
('TC-I-01','F-01 · INT-08','POS export sample has the agreed columns and sane values','I-pos','Sample file',None),
('TC-I-02','F-01 · INT-08','Hourly import creates one SALE movement per line and rejects unknown SKUs',None,'Flow F-01','Needs flow F-01 in a tenant'),
('TC-I-03','F-02','Movement that would drive stock below zero is refused','I-rules','Rule functions',None),
('TC-I-04','F-03 · INT-08','Web order feed is read by high-water mark and customer fields are dropped',None,'Flow F-03','Needs the web feed and flow F-03'),
('TC-I-05','F-04','Release reserves stock for every line and never half-reserves',None,'Flow F-04','Needs flow F-04; the mock-up reserves but has no undo path to test'),
('TC-I-06','F-05 · INT-12','Exception triggers one customer notice, or a call task when there is no contact',None,'Flow F-05','Needs the notification provider and flow F-05'),
('TC-I-07','F-06','Close is blocked until a notice exists','I-chain','Canvas app mock-up',None),
('TC-I-08','F-07 · F-08','Request is routed by value and escalated by the clock','I-rules','Rule functions',None),
('TC-I-09','F-09','Requester gets one status email',None,'Flow F-09','Needs flow F-09 and mail'),
('TC-I-10','F-10','Refund is blocked without a complete check; above the limit goes to a supervisor','I-rules','Rule functions',None),
('TC-I-11','F-11','Each return step is stored with user and time',None,'Flow F-11','Needs flow F-11'),
('TC-I-12','F-12','Each stock, refund and approval change appends one audit row','I-chain','Canvas app mock-up',None),
('TC-I-13','F-13','Count outside the tolerance sets Recount required','I-rules','Rule functions',None),
('TC-I-14','F-14 · Power BI','Weekly indicator replay stays within 0 to 1 and weeks are unique','I-ind','Replay file',None),
('TC-I-15','F-15 · INT-11','Finance export samples have the agreed columns and clean values','I-fin','Sample files',None),
('TC-I-16','F-16 · INT-13','Leaving a group removes the role the same day',None,'Flow F-16','Needs Entra ID and flow F-16'),
('TC-I-17','F-17','No count plan lines in a peak week',None,'Flow F-17','Needs flow F-17'),
('TC-I-18','All flows','Draft flow definitions are well formed (run-after targets exist, one trigger)','I-flows','Six JSON files',None),
('TC-I-19','All flows · Inventory','Connector IDs in the flow specifications match the connector inventory','I-conn','Design files',None),
('TC-I-20','Chain F-04 → F-05 → F-06 → F-12','Short pick to closed exception end to end','I-chain','Canvas app mock-up',None),
('TC-I-21','Power BI model','Model measures reproduce the Phase 02 baselines in a Power BI tenant',None,'Power BI','Needs Power BI Desktop; the pandas reproduction was done in Phase 09'),
]
def load_results(tag='run01'):
    p=f'{P.EV}/runs/{tag}.json'
    return {r['key']:r for r in json.load(open(p))['results']} if os.path.exists(p) else {}
