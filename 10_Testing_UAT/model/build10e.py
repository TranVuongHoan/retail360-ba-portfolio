import json, hashlib, os, glob
from collections import Counter, defaultdict
from p10data import *
import stats10 as T, merge10 as M, defects10 as DF, catalog10 as C
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
F,N,I,ALLC=T.F,T.N,T.I,T.ALLC; S=T
defs=S.S['defs']; s=S.S; m1=s['meta1']; m2=s['meta2']
s2fr,s2ru,s2pr=story_maps(); epic=story_epic()
sev=lambda k:[v for kk,v in defs if v[2].startswith(k)]
# ---------- manifest
rows=[]
for p in sorted(glob.glob(EV+'/**/*',recursive=True)):
    if os.path.isfile(p) and not p.endswith('MANIFEST.csv'):
        b=open(p,'rb').read(); rows.append((os.path.relpath(p,ROOT10),len(b),hashlib.sha256(b).hexdigest()))
open(EV+'/MANIFEST.csv','w').write('path,bytes,sha256\n'+'\n'.join(f'{a},{b},{c}' for a,b,c in rows)+'\n')
nshots=sum(1 for r in rows if r[0].startswith('evidence/screens/'))
# ---------- must-story status
must=[st for st,p in s2pr.items() if p=='Must']; cases_by_story=defaultdict(list)
for c in F: cases_by_story[c['story']].append(c)
mst=[st for st in must if cases_by_story.get(st)]
allpass=[st for st in mst if all(c['status']=='Pass' for c in cases_by_story[st])]
anyfail=[st for st in mst if any(c['status']=='Fail' for c in cases_by_story[st])]
allpass2=[st for st in mst if all(c['status2']=='Pass' for c in cases_by_story[st])]
nr_only=[st for st in mst if all(c['status'] in('Not run','Blocked') for c in cases_by_story[st])]
rtm=s['rtm']; req_cov=sum(1 for r in rtm if r[3]>0); req_ex=sum(1 for r in rtm if r[4]>0)
# ---------- D10.11 chart
epics=sorted(set(S.S['byepic']))
sevs=['2 High','3 Medium','4 Low']; col={'2 High':'#C0392B','3 Medium':'#E39B2B','4 Low':'#7F8C8D'}
fig,ax=plt.subplots(1,2,figsize=(11,4.2),dpi=100)
bottom=[0]*len(epics)
ed=defaultdict(Counter)
for k,v in defs:
    ed[S.dep(k,v)][v[2]]+=1
for sv in sevs:
    vals=[ed[e][sv] for e in epics]; ax[0].bar(epics,vals,bottom=bottom,color=col[sv],label=sv); bottom=[a+b for a,b in zip(bottom,vals)]
ax[0].set_title('Defects by epic and severity',fontsize=11); ax[0].set_ylabel('Defects'); ax[0].legend(fontsize=8,frameon=False); ax[0].spines[['top','right']].set_visible(False); ax[0].tick_params(axis='x',labelrotation=30,labelsize=8)
oc=Counter(); 
for k,v in defs: oc[{'Mock-up and flow design':'Mock-up','Requirement conflict':'Requirement','Requirement ambiguity':'Requirement'}.get(v[3],v[3])]+=1
lab=list(oc); ax[1].barh(lab,[oc[l] for l in lab],color='#2C5282'); ax[1].set_title('Where the fault was put in',fontsize=11); ax[1].spines[['top','right']].set_visible(False)
for i,l in enumerate(lab): ax[1].text(oc[l]+0.1,i,str(oc[l]),va='center',fontsize=9)
plt.tight_layout(); plt.savefig(ROOT10+'/R360_P10_DefectDensity_v1.0.svg'); plt.close()
# ---------- docs
def dline(v): return f'{v[0]} ({v[2][0]}): {v[1]}'
# D10.01 MTP
t=head('MasterTestPlan','Master Test Plan','D10.01','Ch 26 Test planning · test levels · risk-based testing · entry and exit criteria · defect management · Ch 27–28 test design and UAT','Design-only (plan) with Actual results for the dry runs in section 13')
t+=f"""> The plan for testing the OPT-02 build (apps, flows, Power BI view, roles) from sprint 1 to the pilot gate G6 (12 March 2027). It was written when only a mock-up, rule functions and sample data exist, so it also states exactly what has already been run and what has not (section 13). It uses the acceptance criteria of D06.09, the non-functional requirements of D06.12, the quality plan (D07.16) and the release plan (D07.14).

## 1. Scope
| In scope | Out of scope |
|---|---|
| Canvas app and model-driven app (D08.09, D08.10) with the 22 Dataverse tables | The chatbot (D09.13 to D09.16): design only, DEC-14 proposed |
| The 17 flows F-01 to F-17 (D08.01, D09.02) | Customer record and analytics (EP-09, EP-10, CR-02 deferred) |
| The weekly Power BI view and its row-level security (D09.07 to D09.12) | OPT-01 manual routines: checked by inspection at go-live (US-38 to US-45) |
| Security roles SR-01 to SR-13, audit, settings | Production monitoring after go-live (Phase 11) |
| The 12 interfaces and connectors (D08.12) | Penetration testing and a full privacy audit (ST-16 decides at G6) |

## 2. Test basis
| Source | Used for | Size |
|---|---|---|
| Acceptance criteria D06.09 | Functional cases | 81 criteria, 44 stories |
| Non-functional requirements D06.12 | NFR cases | NFR-01 to NFR-16 |
| Business rules D06.07 | Boundary and rule cases | RULE-01 to RULE-22 |
| Flow specifications D08.01, D09.02 | Integration cases | F-01 to F-17, 28 flow tests |
| Role matrix D08.07 | Security cases | 13 roles, 21 tables |

## 3. Test levels
| Level | Purpose | Cases | Where | When | Owner |
|---|---|---|---|---|---|
| L0 Static review | Find faults in documents before they are built | NCR register (D07.17) | Documents | Every phase, done to Phase 09 | Lead BA |
| L1 Rule tests | Check a rule on its own (tiers, tolerance, refund guard, clock) | {sum(1 for c in F if c['sut']=='Rule functions')} | Code or flow | Every build | Maker |
| L2 Functional | Each acceptance criterion, boundaries and negatives (D10.04) | {len(F)} | ENV-01, then ENV-02 | Each sprint review from sprint 3 | Tester, Lead BA |
| L3 Integration (SIT) | Flows, interfaces, chains (D10.06) | {len(I)} | ENV-02 | Sprints 6 and 7, before G5 (26 Feb) | Tester, IT Manager |
| L4 Non-functional | Security, usability, capacity, compatibility (D10.05) | {len(N)} | ENV-02; availability in ENV-03 | Before UAT; availability after go-live | Tester, Security (ST-16) |
| L5 Regression | Re-run of everything that passed (D10.07) | {s['checks']} automated | ENV-02 | Every deployment to ENV-02 | Tester |
| L6 UAT | Real users do their jobs (D10.14 to D10.17) | 24 scripts | ENV-02 | 1 to 12 March 2027 | Product Owner, champions |

## 4. Approach
- **Risk first.** Scenarios are scored in D10.03 (impact x likelihood). The highest scores are run first and re-run most often: release and short pick, exceptions and notice, approvals, refunds.
- **Techniques.** Given-when-then scenarios from the criteria; boundary values at every limit (AUD 8,000 and 25,000, 5% and 3 units, AUD 250, 24 hours); negative cases where a rule refuses; a role check for every role; a decision table for the approval tiers; a state check for the order life cycle (US-16).
- **Automate what is repeated.** Rule cases and browser checks are scripts (Playwright, section 11); the same case IDs carry over to the build. Anything that needs judgement (layout, wording, usability) is run by hand in exploratory sessions of 60 minutes with a charter.
- **What a result means.** Pass and Fail mean the case was run. Blocked means the thing to test is not in the system under test. Not run means no system exists to run it on. Not run is never counted as a pass.
- **Evidence.** Each run writes a file with the system tested, its fingerprint, the browser and the observed result; screenshots are kept for browser cases (D10.09).

## 5. Entry and exit criteria
| Stage | Entry | Exit |
|---|---|---|
| Sprint review (from sprint 3) | Stories done to the Definition of Ready and built in ENV-01 | Product Owner accepts; no Severity 1 open |
| SIT (before G5, 26 Feb target) | Flows deployed to ENV-02; test users per role; DS-06 data loaded; smoke set passes | All integration cases run; no Severity 1 or 2 open; defects triaged |
| UAT (1 to 12 Mar) | G5 passed or sprint-8 recovery plan approved; users booked and covered (TR-05, RSK-27); smoke set passes in ENV-02 | Acceptance criteria passed for every Must story; no Severity 1 or 2 open; sign-off by the Product Owner (D07.14) |
| G6 pilot go/no-go (12 Mar) | UAT exit; security sign-off (ST-16); training records (US-40); support roster; rollback ready | Steering approves the pilot |

## 6. Environments and data
| ID | Name | Use in testing | Data |
|---|---|---|---|
| ENV-01 | R360-DEV | Maker tests, rule tests | Synthetic only |
| ENV-02 | R360-TEST | SIT, regression, UAT (ready for reviews from sprint 3; UAT from 1 Mar) | Synthetic or anonymised, no customer data (RULE-18) |
| ENV-03 | R360-PROD | Availability and smoke after go-live only | Real |

Data sets DS-01 to DS-06 are in D10.02. No test data is loaded into production during the freeze (NFR-14).

## 7. Roles
| Role | Who | Test duty |
|---|---|---|
| Product Owner | Aisha Karim (ST-05) | Reviews scripts; accepts or rejects at UAT; signs D10.17 |
| Sponsor | Daniel Nguyen (ST-02) | Decides trade-offs for Severity 1 and 2 (for example ISS-23) |
| Project Manager | Tom Whitfield (ST-04) | Schedule, gate pack, daily report distribution |
| Lead BA | Case-study author (ST-06) | Test design, traceability, defect triage, UAT support |
| IT Manager | Vikram Desai (ST-12) | Environments, test users, POS export, access |
| Security | Marcus Oyelaran (ST-16) | Security cases; sign-off at G6 |
| Tester | **Not named** | Runs L2 to L5. Assumption: a partner tester for 0.5 FTE from sprint 3; otherwise the Lead BA does both (RSK-45) |
| Champions and head-office users | Named at pilot sites | Run UAT scripts for their role |

## 8. Schedule
| Window | Test activity |
|---|---|
| Dec 2026 | Test design to case level (this phase); runs on the mock-up |
| 16 Nov to 31 Jan | Build in ENV-01; no change to stores or warehouses (freeze) |
| From sprint 3 (Jan) | L2 at each sprint review; regression suite wired to each deployment |
| Sprints 6 to 7 (Feb) | SIT, non-functional cases, security cases |
| 26 Feb (target) | G5 |
| 1 to 12 Mar | UAT: 9 working days (Adelaide Cup Day, 8 Mar, is a holiday) |
| 12 Mar | G6 |
| 15 Mar | Pilot go-live (WH-01, Marion, Modbury) |

## 9. Defect management
- Severity from the quality plan: 1 Critical, 2 High, 3 Medium, 4 Low. Every defect goes into D10.08 with the test, the evidence and an owner.
- Lifecycle: New, Triaged, Fixed, Retest, Closed (or Deferred with a date and an owner). Nothing is Closed without a passing retest and its evidence.
- Triage: weekly in SIT, twice daily in UAT, by the Product Owner, Lead BA and IT Manager. A Severity 1 stops the release (D07.10 rollback rule).
- A defect that is really a decision (for example DEF-06, no approver for the COO tier) is also raised as an issue in the RAID log so that it has a decision owner.

## 10. Reporting
Daily test report during SIT and UAT (D10.10), a defect density view at each gate (D10.11), a test summary at G5 and G6 (D10.12), and the traceability matrix (D10.13) updated after every cycle. Measures: cases run, pass rate of those run, cases not run, open defects by severity, Must stories fully passing.

## 11. Tools
Playwright {m1['playwright']} with Chrome for browser cases, axe-core 4 for the accessibility scan, Python for rule and data cases, Excel workbooks as the case and defect registers (single author project; a tracker is a decision for the partner). Code is in `automation/`.

## 12. Risks to testing
| Risk | Effect | Response |
|---|---|---|
| RSK-45 Real test execution has not started and UAT has no slack | Defects found late; G6 slips | Run SIT in February; keep the smoke set ready; decide the tester now |
| RSK-27 UAT users not available in March | Scripts not run | Slots booked, relief cover (TR-05), head office first |
| RSK-32, ISS-17 Capacity and licence facts unverified | Test environment may be limited | Confirm with the licensing partner before sprint 3 |
| RSK-35 Stock lookup speed and delegation limits not proved | NFR-01 cannot be shown | Load case TC-N-01 in sprint 6 |
| ISS-15 Notification provider not chosen | Notice cases cannot run | Test with a mail test inbox until chosen |
| DEP-15 Test and UAT environments with test users | Nothing can run | IT Manager, ready by sprint 3 |

## 13. Status of this plan today
- Test design is complete to case level: **{s['total']} cases** ({len(F)} functional, {len(N)} non-functional, {len(I)} integration) and 24 UAT scripts.
- **{s['exec']} of {s['total']} cases were run** by {s['checks']} automated checks, on a mock-up, rule functions, sample files and the clean data: {s['execpass']} passed and {s['execfail']} failed. {s['blocked']} were blocked and {s['notrun']} could not be run.
- They found {len(defs)} defects (D10.08). These are results for the mock-up and the designs; none is a result for a built system.
- No tester is named, no ENV-02 exists, and no UAT user has seen a script.
"""
w('R360_P10_MasterTestPlan_v1.0.md',t)
# D10.07 md
t=head('RegressionTestSuite','Regression Test Suite (how to run and maintain it)','D10.07','Ch 26 Regression testing · test automation · smoke tests · selection of regression cases','Actual (runs on a mock-up)')
t+=f"""> The suite itself is the workbook `R360_P10_RegressionTestSuite_v1.0.xlsx` (the list of checks, results of two runs, run details) and the code in `automation/`. This note says what is in it, how to run it and when it must change.

## What it is
{s['checks']} automated checks behind {s['exec']} executed test cases. They run in about {round(sum(x['ms'] for x in json.load(open(EV+'/runs/run01.json'))['results'])/1000)} seconds. Ten are the **smoke set**: one for each main flow plus the audit and role checks, run first on every deployment. A failing smoke check stops the cycle.

## How to run
```
python3 automation/suite10.py <mock-up .html> <run tag>     # writes evidence/runs/<tag>.json and screenshots
python3 automation/regress10.py                              # re-runs the Phase 08 and 09 browser suites in scratch copies
```
Run 1 used `08_Design/R360_P08_CanvasAppPrototype_v1.0.html`; run 2 used `automation/sut/R360_P10_CanvasAppPrototype_v1.1_patched.html`, which has the seven prototype defects fixed.

## Results of the two runs
| | Pass | Fail | Blocked |
|---|---|---|---|
| Run 1 (original mock-up) | {s['run1']['Pass']} | {s['run1']['Fail']} | {s['run1']['Blocked']} |
| Run 2 (patched copy) | {s['run2']['Pass']} | {s['run2']['Fail']} | {s['run2']['Blocked']} |

The seven checks that failed because of a prototype fault pass in run 2 (DEF-01, 02, 03, 04, 05, 07, 08). Nothing that passed in run 1 failed in run 2, so the fixes caused no regression. The eleven checks that still fail are open design, data or documentation defects, not prototype faults.

## Earlier browser suites (re-run, same day)
{chr(10).join('- '+k+': '+str(v['checks'])+' checks, '+str(v['failed'])+' failed, '+str(v['page_errors'])+' page errors' for k,v in json.load(open(EV+'/runs/prior_suites.json'))['results'].items())}

## Rules for keeping it useful
1. Every defect that is fixed gets its failing case added to the suite before the fix is closed.
2. Case IDs never change; when the app exists the same IDs are rewritten against it.
3. A check that fails for a reason other than the product (a changed label) is repaired at once, not skipped.
4. The suite runs on each deployment to ENV-02 and before each UAT day; the smoke set takes under a minute.
5. Not-executable cases are kept in D10.04 with the reason, so the list of what is *not* protected stays visible.

## Limits
The suite checks a prototype. It cannot show that Power Apps delegation, Dataverse security or Power Automate behave as designed. Browser coverage is one engine.
"""
w('R360_P10_RegressionTestSuite_v1.0.md',t)
# D10.09 evidence
t=head('TestEvidence','Test Evidence','D10.09','Ch 26 Test evidence · traceability of results · evidence retention','Actual')
t+=f"""> Where the proof of each result is kept and how to check it. Evidence is the run files, the screenshots and the test code. A result with no evidence file is not reported as run.

## What is kept
| Item | Where | Count |
|---|---|---|
| Run 1 (original mock-up) | `evidence/runs/run01.json` | {len(json.load(open(EV+'/runs/run01.json'))['results'])} results |
| Run 2 (patched copy) | `evidence/runs/run02.json` | {len(json.load(open(EV+'/runs/run02.json'))['results'])} results |
| Earlier suites re-run | `evidence/runs/prior_suites.json` | 3 suites |
| Screenshots of the page after each browser case | `evidence/screens/run01/`, `run02/` | {nshots} |
| File list with size and SHA-256 | `evidence/MANIFEST.csv` | {len(rows)} files |
| Test code | `automation/suite10.py`, `regress10.py`, `sut/` | 3 files |

## What a run file holds
The system tested and its fingerprint, the browser and the tool version, the real-clock time of the run, and for each check: the result, the observed text and the screenshot path. Run 1 was made on `{m1['sut']}` (fingerprint {m1['sut_sha256']}), run 2 on the patched copy (fingerprint {m2['sut_sha256']}). Both ran in {m1['browser']}, Playwright {m1['playwright']}. Page errors: {len(m1['page_errors'])} and {len(m2['page_errors'])}.

## Example: one defect from finding to retest
| Step | Evidence |
|---|---|
| Test | TC-F-022, criterion AC-09.1: waiting orders appear oldest first |
| Run 1 observed | {M.runs()[0]['AC-09.1']['observed']} |
| Screenshot, run 1 | ![run 1](evidence/screens/run01/AC-09.1.png) |
| Run 2 observed | {M.runs()[1]['AC-09.1']['observed']} |
| Screenshot, run 2 | ![run 2](evidence/screens/run02/AC-09.1.png) |
| Defect | DEF-02 in D10.08, status "Fixed in patched copy; verified by retest run02" |

## How to check it
1. Compare the SHA-256 values in `MANIFEST.csv` with the files.
2. Re-run `suite10.py` with the same mock-up; results should match the run file (timestamps differ).
3. Open a screenshot and read the observed text in the run file: they should describe the same page.

## Retention and limits
Evidence is kept with the project until closure (Phase 12) and then with the archive. Screenshots show the mock-up, not a build, and do not show the page state before the action. They carry no personal data because none exists. Times in the run files are the real clock of the build session (11 December 2026); the case-study documents carry their own dates.
"""
w('R360_P10_TestEvidence_v1.0.md',t)
# D10.10 daily report
t=head('DailyTestReport','Daily Test Report','D10.10','Ch 26 Test monitoring and reporting · test progress · defect trends','Actual (dry run) plus template')
t+=f"""> The one daily report that can be written today: the dry run on the mock-up (test day 0, 11 December 2026). Daily reports in SIT and UAT use the template in section 3. There is no series of days to show a trend because no build has been tested.

## 1. Test day 0 — 11 December 2026 (dry run on the mock-up)
| Item | Value |
|---|---|
| System tested | Canvas app mock-up (D08.09), rule functions, sample files, clean data |
| Test cycle | Dry run: run 1 (original) and run 2 (patched copy) |
| Cases in scope | {s['total']} (146 designed); {s['exec']} run; {s['blocked']} blocked; {s['notrun']} not run |
| Run 1 | {s['run1']['Pass']} pass, {s['run1']['Fail']} fail, {s['run1']['Blocked']} blocked ({m1['seconds']} seconds) |
| Run 2 | {s['run2']['Pass']} pass, {s['run2']['Fail']} fail, {s['run2']['Blocked']} blocked ({m2['seconds']} seconds) |
| New defects | {len(defs)}: Severity 2 {len(sev('2'))}, Severity 3 {len(sev('3'))}, Severity 4 {len(sev('4'))} |
| Defects fixed and retested | {s['fixed']} (in the patched copy) |
| Open Severity 1 or 2 | {sum(1 for k,v in defs if v[2][0] in '12' and v[10].startswith('Open'))}: DEF-06 (no COO approver role), DEF-12 (table-level write on orders) |
| Blocked cases | 5, because the mock-up lacks a movement table, a location field, a status control, a stock adjustment and a count entry |
| Not run | {s['notrun']}, because no app, flow, feed or provider exists |

**Blockers and risks to the schedule.** No ENV-02 and no named tester (RSK-45). DEF-06 needs a Sponsor decision before the approval flow F-07 can be built (ISS-23). The notification provider is still not chosen (ISS-15).

**Plan for the next test day.** Walk the 24 UAT scripts with the Product Owner (script review); agree the resolution list (DEF-04) and the clock boundary (DEF-09); ask IT for the ENV-02 date.

## 2. What the day showed
- Eight of the {len(defs)} defects are faults in the mock-up. Seven defects were fixed in the patched copy and verified the same day (six mock-up faults and one list conflict); three mock-up faults (DEF-14, 15, 16) and seven design, data and documentation defects stay open as decisions or work for the build.
- The tests that found the most were not the screen tests but the checks across documents: role matrix against the mock-up, flow specification against the connector inventory, rule function against the criterion.

## 3. Template for SIT and UAT days
| Item | Fill in |
|---|---|
| Date and test day number | |
| Build and environment (version, ENV) | |
| Cases planned / run / pass / fail / blocked / not run | |
| Cumulative pass rate of cases run, and cases still not run | |
| New defects by severity; defects fixed and retested; open by severity | |
| Defects older than their target (Severity 1: 1 day; Severity 2: before the next gate) | |
| Blockers (environment, data, users) and who owns each | |
| Smoke set result at start of day | |
| Plan for the next day | |
| Decisions needed | |
"""
t=t.replace("Eight of the","Eight of the")
w('R360_P10_DailyTestReport_v1.0.md',t)
# D10.11 density
byorig=Counter(v[3] for k,v in defs)
tech=Counter()
for k,v in defs:
    c=next((c for c in ALLC if c.get('key')==k),None); tech[c.get('technique','Scenario') if c else '']+=1
t=head('DefectDensityReport','Defect Density Report','D10.11','Ch 26 Defect metrics · defect density · defect distribution and injection phase','Actual (small sample)')
t+=f"""> How the {len(defs)} defects are spread across epics, test levels, techniques and origins. With so few defects and a prototype under test, the numbers show where to look first, not how good the product is. There is no code size to divide by, so density is per executed case and per story.

![Defects by epic and severity, and where the fault was put in](R360_P10_DefectDensity_v1.0.svg)

## 1. By epic (functional cases only, plus cross-cutting)
| Epic | Cases designed | Cases run | Defects | Defects per 10 cases run |
|---|---|---|---|---|
"""
for e in sorted(set(k for k in s['cases_by_epic'] if k)):
    d=S.S['byepic'].get(e,0); ex=S.S['exec_by_epic'].get(e,0); t+=f"| {e} | {s['cases_by_epic'][e]} | {ex} | {d} | {('%.1f'%(10*d/ex)) if ex else 'n/a'} |\n"
t+=f"| Cross-cutting (non-functional and integration) | {len(N)+len(I)} | {sum(1 for c in N+I if c['status'] in('Pass','Fail'))} | {S.S['byepic'].get('Cross-cutting',0)} | {('%.1f'%(10*S.S['byepic'].get('Cross-cutting',0)/max(1,sum(1 for c in N+I if c['status'] in('Pass','Fail'))))) } |\n"
t+="\nEP-06 (indicators) and EP-08 (ways of working) have no run cases, so they show no defects only because they were not tested. EP-03 (exceptions) and EP-04 (approvals) have the most defects per case run; with 6 to 12 cases run in each epic, the rate points to where to look first and is not a measure.\n"
t+=f"""
## 2. By test level
| Level | Cases run | Defects found | Per 10 run |
|---|---|---|---|
| Functional | {sum(1 for c in F if c['status'] in('Pass','Fail'))} | {sum(1 for k,v in defs if next((c for c in F if c.get('key')==k),None))} | {10*sum(1 for k,v in defs if next((c for c in F if c.get('key')==k),None))/sum(1 for c in F if c['status'] in('Pass','Fail')):.1f} |
| Non-functional | {sum(1 for c in N if c['status'] in('Pass','Fail'))} | {sum(1 for k,v in defs if next((c for c in N if c.get('key')==k),None))} | {10*sum(1 for k,v in defs if next((c for c in N if c.get('key')==k),None))/sum(1 for c in N if c['status'] in('Pass','Fail')):.1f} |
| Integration | {sum(1 for c in I if c['status'] in('Pass','Fail'))} | {sum(1 for k,v in defs if next((c for c in I if c.get('key')==k),None))} | {10*sum(1 for k,v in defs if next((c for c in I if c.get('key')==k),None))/sum(1 for c in I if c['status'] in('Pass','Fail')):.1f} |

Non-functional and consistency checks found more per case than screen checks: they look across documents, which is where the Phase 08 design was least reviewed.

## 3. Where the fault was put in
| Origin | Defects | Phase it belongs to |
|---|---|---|
"""
ph={'Mock-up':'08','Mock-up and flow design':'08','Design':'08','Documentation':'08','Requirement conflict':'06 and 08','Requirement ambiguity':'06 and 07','Data and migration':'02 and 08'}
for o,n_ in byorig.most_common(): t+=f"| {o} | {n_} | {ph[o]} |\n"
t+=f"""
{sum(n_ for o,n_ in byorig.items() if ph[o]=='08')} of the {len(defs)} come from Phase 08 work (the mock-up, the design and its documents). That is expected: Phase 08 is the part that was tested. It does not mean Phase 06 requirements were sound; they were tested only through the criteria that the mock-up implements.

## 4. By severity and status
| Severity | Count | Open | Fixed and retested |
|---|---|---|---|
"""
for sv in ['1','2','3','4']:
    L=sev(sv); t+=f"| {sv} | {len(L)} | {sum(1 for v in L if v[10].startswith('Open'))} | {sum(1 for v in L if v[10].startswith('Fixed'))} |\n"
t+=f"""
## 5. Reading the numbers
- The overall rate is {len(defs)} defects in {s['exec']} cases run (about {10*len(defs)/s['exec']:.1f} per 10). It has no benchmark here: the cases were designed by the same author who built the mock-up, and Not run cases hide whatever defects they would have found.
- Defects by test technique: {', '.join(f'{k} {v}' for k,v in tech.most_common())}. Rule functions held at every boundary except the one where the criterion and the rule state the limit differently (DEF-09).
- Two defects (DEF-10, DEF-11) are about data, not software: 546 and 1,141 FY2026 orders would fail the new rules. They would only appear when history is loaded.
- Target for the build: no Severity 1 or 2 open at UAT start; fewer than 2 Severity 3 defects per 10 cases run in SIT (proposed, to be agreed with the Product Owner).
"""
w('R360_P10_DefectDensityReport_v1.0.md',t)
# D10.12 summary
t=head('TestSummaryReport','Test Summary Report','D10.12','Ch 26 Test summary reporting · exit criteria · residual risk · recommendation','Actual (dry run) with Design-only for what was not run')
t+=f"""> What was tested, what was found, what was not tested, and whether the exit criteria for UAT and G6 are met. The honest answer today is that they cannot be met: there is no build to test. This report covers test design and the dry runs on the mock-up.

## 1. Summary and recommendation
- **Recommendation.** Accept the test design (cases, data, scenarios, scripts, plan) as ready for the build. Do **not** use these results as evidence that the product works. Do not pass G6 on this report.
- {s['exec']} of {s['total']} designed cases were run, on a mock-up, rule functions, sample files and clean data; {s['execpass']} passed and {s['execfail']} failed. {s['notrun']} could not be run and {s['blocked']} were blocked.
- {len(defs)} defects were found: {len(sev('2'))} High, {len(sev('3'))} Medium, {len(sev('4'))} Low. {s['fixed']} are fixed in a patched copy of the mock-up and verified. {s['open']} are open, two of them High.
- Two defects need a decision before the build: no approver role for the COO tier (DEF-06, 414 of 1,250 FY2026 requests) and table-level write on orders for pickers and stores (DEF-12).

## 2. What was tested
| System under test | Cases run | Note |
|---|---|---|
| Canvas app mock-up (D08.09), run 1 and patched copy | {sum(1 for c in ALLC if c['status'] in('Pass','Fail') and c.get('sut','').startswith('Canvas'))} | A one-page simulation, not Power Apps |
| Rule functions (D09.03 tests) | {sum(1 for c in ALLC if c['status'] in('Pass','Fail') and c.get('sut')=='Rule functions')} | Python, not flow expressions |
| Design files (role matrix, schema, inventory, plans) | {sum(1 for c in ALLC if c['status'] in('Pass','Fail') and c.get('sut','') in ('Mock-up and role matrix','Role matrix','Dataverse schema','Capacity estimate','Design file and mock-up','Release plan','Connector inventory','Design files'))} | Consistency and inspection |
| Clean data and sample files | {sum(1 for c in ALLC if c['status'] in('Pass','Fail') and c.get('sut','') in ('FY2026 clean data','FY2026 data','Sample file','Sample files','Replay file','Six JSON files'))} | Synthetic |
| Five HTML mock-ups (phone widths, accessibility) | 2 | Chromium emulation only |

## 3. Results by level
| Level | Designed | Pass | Fail | Blocked | Not run |
|---|---|---|---|---|---|
| Functional | {len(F)} | {s['F']['Pass']} | {s['F']['Fail']} | {s['F']['Blocked']} | {s['F']['Not run']} |
| Non-functional | {len(N)} | {s['N']['Pass']} | {s['N']['Fail']} | 0 | {s['N']['Not run']} |
| Integration | {len(I)} | {s['I']['Pass']} | {s['I']['Fail']} | 0 | {s['I']['Not run']} |
| **Total** | {s['total']} | {s['execpass']} | {s['execfail']} | {s['blocked']} | {s['notrun']} |

After fixes in the patched copy (run 2) the functional results are {s['F2']['Pass']} pass, {s['F2']['Fail']} fail, {s['F2']['Blocked']} blocked, {s['F2']['Not run']} not run.

## 4. Coverage
| Measure | Value |
|---|---|
| Requirements traced (D10.13) | {len(rtm)} |
| With at least one case designed | {req_cov} |
| With at least one case run | {req_ex} |
| Must stories with acceptance criteria | {len(mst)} |
| Must stories where every case was run and passed (run 1) | {len(allpass)} |
| Must stories with some cases run, none failed, some not run (run 1) | {len([x for x in mst if x not in allpass and x not in anyfail and x not in nr_only])} |
| Must stories where every case passes (run 2, patched copy) | {len(allpass2)} |
| Must stories with a failing case (run 1) | {len(anyfail)} |
| Must stories with no case run at all | {len(nr_only)} |

## 5. Exit criteria
| Criterion (D07.14, D10.01) | Status | Evidence |
|---|---|---|
| Acceptance criteria passed for every Must story | **Not met** | {len(allpass)} of {len(mst)} Must stories have every case run and passed on the mock-up; {len(anyfail)} have a failing case; {len(nr_only)} have nothing run |
| No Severity 1 or 2 open | **Not met** | 2 High open (DEF-06, DEF-12) |
| Sign-off by the Product Owner | **Not given** | UAT not held (D10.17) |
| Security sign-off (ST-16) | **Not given** | Role matrix has 3 defects (DEF-06, 12, 13) |
| Training records for pilot users (US-40) | **Not tested** | Phase 11 |
| Rollback ready | **Not tested** | Release plan only |

## 6. Deviations from the plan
1. No test environment exists (ENV-02 is due in sprint 3), so all runs used a mock-up and files.
2. A patched copy of the mock-up was made to verify fixes. The delivered Phase 08 file was not changed.
3. The date of the documents (11 December 2026) is the real date of the runs; run files carry the real clock.
4. No tester is named; the Lead BA designed and ran everything. No independent review of the cases has been made.

## 7. What the defects tell us
- The mock-up was mostly right where it was written to the acceptance criteria and wrong where it went beyond them (sorting, notes, duplicate clicks).
- The larger problems are between documents: the role matrix has no COO role and gives wide write on orders; the flow specifications cite connector IDs that belong to other connectors; two criteria disagree with the design (AC-18.1) or the rule (AC-25.2).
- The history would not pass the new data rules without a migration decision (546 unknown categories; 1,141 missing delivery times).

## 8. Residual risk
Everything that was not run carries the risk that it fails. In order of exposure: notice within 15 minutes (TC-N-21), stock lookup speed at 50 users (TC-N-01), the hourly import (TC-I-02), release without half-reserving (TC-I-05) and role removal (TC-I-16). The first full run on a real build will find more defects than this dry run did. Plan for that in SIT (RSK-45).

## 9. Actions before the build starts testing
| Action | Owner | By |
|---|---|---|
| Decide the COO approver (ISS-23, DEF-06) | Sponsor, Product Owner | Before flow F-07 is built |
| Add field-level security on order status and re-test in ENV-02 (DEF-12) | IT Manager | Sprint 3 |
| Fix connector IDs in the flow specifications (DEF-17) | Lead BA | Next week |
| Decide the resolution list and the clock boundary (DEF-04, DEF-09, ISS-24) | Product Owner | Sprint 2 |
| Decide the treatment of legacy data that breaks RULE-16 and the delivery-time rule (ISS-25) | IT Manager, Lead BA | Before the import step |
| Name a tester; date for ENV-02 and test users (RSK-45, DEP-15) | Project Manager, IT Manager | This month |
"""
w('R360_P10_TestSummaryReport_v1.0.md',t)
print('docs part 1 ok',len(allpass),len(mst),len(nr_only),len(anyfail))
