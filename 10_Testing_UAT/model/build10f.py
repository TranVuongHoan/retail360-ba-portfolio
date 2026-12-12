import json
from p10data import *
import stats10 as T, merge10 as M, defects10 as DF
F,N,I,ALLC=T.F,T.N,T.I,T.ALLC; s=T.S; defs=s['defs']
uat=json.load(open(ROOT10+'/model/uat_out.json'))
dry=sum(1 for u in uat if u[2].startswith('Dry run')); dryfail=sum(1 for u in uat if u[2].startswith('Dry run: fails')); notp=sum(1 for u in uat if u[2].startswith('Not possible'))
must_u=sum(1 for u in uat if u[1]=='Must')
# ---- D10.14 UAT plan
t=head('UATPlan','UAT Plan','D10.14','Ch 28 User acceptance testing · UAT planning · entry and exit criteria · acceptance decision','Design-only (plan)')
t+=f"""> How the formal user acceptance test of 1 to 12 March 2027 will be run. UAT is the second look at the pilot increment (I1): sprint reviews with head-office users and champions start in sprint 3, so UAT should not be the first time a user sees a screen (D07.14). Nothing in this plan has been carried out. The 24 scripts exist (D10.15); no user has seen them.

## 1. Objective and decision
Decide, for the Product Owner and the Steering Committee, whether the pilot increment lets each pilot role do its job as the acceptance criteria describe, so that G6 (12 March) can approve the pilot at WH-01, Marion and Modbury. UAT answers "can the people do their work with it?". It does not replace the technical tests in D10.04 to D10.06.

## 2. Scope
| In | Out |
|---|---|
| The {must_u} Must scripts and {len(uat)-must_u} Should or Could scripts of D10.15 for the pilot roles | Stage 2 items: chatbot, customer record, analytics |
| Canvas app, model-driven app, weekly view, notices, roles, audit | Waves 1 and 2 sites (they get their own readiness checks) |
| Data load of the pilot sites in ENV-02 | Performance at 50 users (SIT, TC-N-01) |

## 3. Who takes part
| Group | People | Scripts |
|---|---|---|
| Decision owner | Product Owner, Aisha Karim (ST-05) | Reviews all; accepts or rejects |
| Warehouse | Warehouse supervisor and picker from WH-01; Craig Mulholland (ST-08) | UAT-04 to UAT-08, UAT-19, UAT-23 |
| Stores | Store associate and manager from Marion and Modbury (champions) | UAT-01 to UAT-03, UAT-12, UAT-19, UAT-20, UAT-22, UAT-24 |
| Customer Service | An agent and the manager (Sophie Kowalski, ST-10) | UAT-09, UAT-13, UAT-14, UAT-21 |
| Procurement and finance | Procurement manager; the approver of the COO tier (to be named, DEF-06); Finance approver | UAT-10, UAT-11 |
| Product and security | Product Owner; IT Manager Vikram Desai (ST-12); Security Marcus Oyelaran (ST-16) | UAT-15 to UAT-18 |
| Facilitator and recorder | Lead BA (ST-06) | Runs the sessions, records results and defects |

Each participant needs about 6 hours over the window including a 1-hour briefing. Relief cover is booked for them before the window starts (TR-05, RSK-27). Adelaide Cup Day (8 March) is a holiday: UAT has 9 working days.

## 4. Schedule
| Day | Date | Activity |
|---|---|---|
| 1 | Mon 1 Mar | Environment check, smoke set (D10.07), data check, briefing |
| 2 to 4 | Tue 2 to Thu 4 Mar | Round 1: Must scripts by role group |
| 5 | Fri 5 Mar | Defect triage with the Product Owner; fixes start |
| 6 | Tue 9 Mar | Round 2: Should and Could scripts; retests of fixed defects |
| 7 | Wed 10 Mar | Retests; open items review; regression suite on the fixed build |
| 8 | Thu 11 Mar | Exit review with the Product Owner; D10.16 and D10.17 drafted |
| 9 | Fri 12 Mar | Gate pack; G6 go/no-go |

The plan has no spare day. If SIT finds many defects, UAT starts late and G6 moves (RSK-45). Sprint 8 also builds transfers and contact links at half capacity (D07.14).

## 5. Entry criteria
| Criterion | Status at 11 Dec 2026 |
|---|---|
| G5 passed, or a sprint-8 recovery plan approved | Not yet (target 26 Feb) |
| Build of I1 (34 stories) deployed to ENV-02 | No build exists |
| Smoke set passes in ENV-02 | Suite ready; not run in ENV-02 |
| No Severity 1 or 2 open from SIT | SIT not started; 2 High open from the dry run |
| One test user per role; DS-06 data loaded | DS-06 defined (D10.02); not built |
| Scripts reviewed by the Product Owner | Not yet |
| Participants booked and covered (TR-05, RSK-27) | Not yet; slots planned for October were not confirmed in the register |
| COO approver role decided (DEF-06) | Open |

## 6. Exit and acceptance rules
- Every Must script passes. (D07.14, fixed.)
- No Severity 1 or 2 open. (D07.14, fixed.)
- Severity 3 defects are fixed, or accepted by the Product Owner with a named workaround and a fix date.
- Severity 4 defects go to the backlog.
- Should and Could scripts: at least 90% pass or are accepted with reasons (**proposed**, to be agreed by the Product Owner).
- Sign-off by the Product Owner on D10.17; security sign-off by ST-16 is a separate G6 condition.
Outcomes: **Accept**, **Accept with conditions** (each condition has an owner and a date), or **Reject** (the pilot does not start).

## 7. How a session runs
1. The facilitator opens ENV-02 with the participant's test user and the script.
2. The participant does the steps in their own words; the facilitator does not help unless asked, and notes where they hesitate.
3. For each step: result Pass, Fail or Blocked; a Fail needs a note. A Fail is a defect when the script and the acceptance criterion agree; if they differ it is a script or requirement question.
4. The facilitator records the defect at once (title, steps, severity proposal) in D10.08.
5. The participant states, for the whole script: "I could do my job this way" (yes / yes with changes / no).

## 8. Defects in UAT
Severity as in D07.16. Triage twice a day (Product Owner, Lead BA, IT Manager). A fix goes to ENV-02 only as a managed package after the smoke set and the regression suite pass. The participant who found the defect retests it where possible.

## 9. Data and environment
ENV-02 holds the three pilot sites with synthetic or anonymised data and no customer data (RULE-18). Test users are non-human identities per role (D10.02 DS-05). The environment is reset to the start state before the window; changes made by participants are kept for the day only.

## 10. Risks and responses
| Risk | Response |
|---|---|
| RSK-27 Users not available in March | Slots booked in advance; head office users first; cover paid |
| RSK-26 Product Owner has 40% of time | Fixed review slots on days 5 and 8; delegate for scripts of their own area |
| RSK-45 No slack; late defects | SIT in February; do not start UAT with Severity 1 or 2 open |
| RSK-30 Easter inside the pilot | Not a UAT risk; pilot is measured with and without that week |
| DEF-06 No COO approver | Decide before sprint 5; UAT-11 cannot run until then |
| ISS-15 No notice provider | Test inbox used until chosen; UAT-07 notice step marked "test inbox" |

## 11. Reports
Daily test report (D10.10) during the window; UAT execution report on day 8 (D10.16); sign-off record (D10.17).
"""
w('R360_P10_UATPlan_v1.0.md',t)
# ---- D10.16 UAT execution report
t=head('UATExecutionReport','UAT Execution Report','D10.16','Ch 28 UAT execution · acceptance results · defects found in UAT · lessons learned','Simulated (proxy dry run only; UAT not held)')
t+=f"""> **UAT has not been held.** It is planned for 1 to 12 March 2027 and there is no build and no environment. This report records the only thing that can be done now: a proxy dry run of the 24 scripts against the mock-up and the rule functions, to find out which scripts could be run and where a script or a requirement is wrong. It is not user acceptance and no user took part.

## 1. What was done
Each script in D10.15 is linked to automated cases. Where those cases could be run, they were run on the mock-up (run 1) and on the patched copy (run 2). Where the feature is not in the mock-up, the script is marked "not possible". No user result, no feedback and no sign-off is claimed.

## 2. Results of the dry run
| Script | Priority | Dry run |
|---|---|---|
"""
for u in uat: t+=f"| {u[0]} | {u[1]} | {u[2]} |\n"
t+=f"""
**Summary.** {dry} of {len(uat)} scripts could be dry-run; {dry-dryfail} pass on the patched copy and {dryfail} still fails (UAT-11, no COO approver). {notp} scripts cannot be dry-run because the feature is not in the mock-up (transfers, order lookup, request entry, returns entry, indicators, export, access removal, checklist, training, champion, dispatch and collection).

## 3. What the dry run taught about the scripts
| Finding | Effect on the script or the plan |
|---|---|
| UAT-11 cannot be run as written: there is no role that approves the COO tier (DEF-06) | The script stays; the role must exist before UAT |
| UAT-05 expects pick lines grouped by location; the mock-up has no location | Keep the step; confirm the field in the app design |
| UAT-07 expects a notice within 15 minutes; this needs a clock and a provider | Script notes "test inbox"; the 15 minutes are measured by the tester |
| UAT-04 and UAT-07 passed only after fixes in the patched copy (sorting, duplicate notice, resolution list) | These are likely to matter to real users; keep them in the Must set |
| UAT-14 needed a limit boundary (AUD 250) to be written into the script | Added to the pass criteria |
| Eleven scripts have no executable counterpart today | They rely on people and a real build; they are the part of UAT that cannot be simulated |

## 4. Defects raised
None in UAT. The {len(defs)} defects of the dry runs are in D10.08; those that affect scripts are DEF-02, 03, 04, 05, 06, 07, 08 and DEF-09.

## 5. Actions before the real UAT
1. Review the scripts with the Product Owner and one person from each role (script review, about 2 hours).
2. Name the COO-tier approver and add the role (DEF-06).
3. Agree the resolution list and the clock boundary (DEF-04, DEF-09).
4. Book participants and cover (TR-05, RSK-27).
5. Get ENV-02 and the test users (DEP-15).

## 6. What the real report will contain
| Item | Result |
|---|---|
| UAT window and environment (build version) | |
| Participants and attendance by role | |
| Scripts run / passed / failed / blocked | |
| "I could do my job this way" answers (yes, yes with changes, no) | |
| Defects raised by severity; fixed and retested; still open | |
| Acceptance decision proposed to the Product Owner | |
| Lessons for the pilot | |
"""
w('R360_P10_UATExecutionReport_v1.0.md',t)
# ---- D10.17 sign-off
openh=[v for k,v in defs if v[10].startswith('Open')]
t=head('UATSignOffRecord','UAT Sign-off Record','D10.17','Ch 28 UAT sign-off · acceptance decision · conditional acceptance · deferred defects','Design-only (form; not signed)')
t+=f"""> **This record is not signed and cannot be.** UAT has not been held (D10.16). The form is ready, with the criteria and the evidence they need. Earlier phases role-played stakeholder sign-offs; for UAT that would add no information, because the evidence that a sign-off rests on does not exist yet. Nobody fills in the decision or the signature on behalf of the people named.

## 1. Release being accepted
| Item | Value |
|---|---|
| Release | R1 Pilot, increment I1 (34 stories) |
| Sites | WH-01, Marion, Modbury |
| Environment and build | ENV-02 R360-TEST, build ______ |
| UAT window | 1 to 12 March 2027 |
| Evidence | D10.15 results, D10.16 report, D10.08 register at the date of sign-off |

## 2. Acceptance criteria and where the evidence stands
| Criterion (D07.14) | Evidence needed | Status today (11 Dec 2026) | At sign-off |
|---|---|---|---|
| Every Must script passes | D10.15 results column | 0 run by users; {sum(1 for u in uat if u[2].startswith('Dry run: pass'))} dry runs passed on the mock-up | |
| No Severity 1 or 2 open | D10.08 | 2 High open (DEF-06, DEF-12) | |
| Severity 3 fixed or accepted with workaround | D10.08 | {sum(1 for v in openh if v[2][0]=='3')} Medium open | |
| Security sign-off (ST-16) | Security review of roles and data | Role matrix defects open | |
| Training records for pilot users | US-40 records | Not started | |
| Rollback ready | Rollback record | Release plan only | |

## 3. Decision
Tick one: ☐ Accept   ☐ Accept with conditions   ☐ Reject

## 4. Conditions (if accepted with conditions)
| No | Condition | Owner | Due date | Checked by |
|---|---|---|---|---|
| | | | | |

## 5. Defects accepted into the pilot (not fixed)
| Defect | Severity | Workaround | Fix date | Accepted by |
|---|---|---|---|---|
| | | | | |

Open defects at the date of this version (for reference, not accepted): {', '.join(v[0] for v in openh)}.

## 6. Signatures
| Role | Name | Decision | Signature | Date |
|---|---|---|---|---|
| Product Owner (ST-05) | Aisha Karim | | | |
| Sponsor, acknowledges (ST-02) | Daniel Nguyen | | | |
| IT Manager, technical readiness (ST-12) | Vikram Desai | | | |
| Security and compliance (ST-16) | Marcus Oyelaran | | | |
| Pilot site champions | to be named | | | |
| Prepared by | Lead BA (ST-06) | | | |

## 7. Rules for this record
1. The Product Owner decides; others confirm readiness in their area.
2. A signature is given only after the evidence in section 2 has been read.
3. Accept with conditions needs every condition to have an owner and a date before G6.
4. A Severity 1 or 2 defect cannot be accepted into the pilot; it must be fixed or the pilot waits.
5. The signed record is attached to the G6 gate pack.
"""
w('R360_P10_UATSignOffRecord_v1.0.md',t)
