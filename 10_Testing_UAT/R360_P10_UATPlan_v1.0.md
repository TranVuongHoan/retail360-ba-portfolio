# D10.14 — UAT Plan

`R360_P10_UATPlan_v1.0`
**Date:** 11 December 2026 · **Evidence type:** Design-only (plan) · **Owner:** Lead BA

> `[Applied knowledge: Ch 28 User acceptance testing · UAT planning · entry and exit criteria · acceptance decision]`

---

> How the formal user acceptance test of 1 to 12 March 2027 will be run. UAT is the second look at the pilot increment (I1): sprint reviews with head-office users and champions start in sprint 3, so UAT should not be the first time a user sees a screen (D07.14). Nothing in this plan has been carried out. The 24 scripts exist (D10.15); no user has seen them.

## 1. Objective and decision
Decide, for the Product Owner and the Steering Committee, whether the pilot increment lets each pilot role do its job as the acceptance criteria describe, so that G6 (12 March) can approve the pilot at WH-01, Marion and Modbury. UAT answers "can the people do their work with it?". It does not replace the technical tests in D10.04 to D10.06.

## 2. Scope
| In | Out |
|---|---|
| The 15 Must scripts and 9 Should or Could scripts of D10.15 for the pilot roles | Stage 2 items: chatbot, customer record, analytics |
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


---
> **Fictional case study.** Retail360 is an invented retailer. All figures are synthetic; meetings, walkthroughs, UAT sessions and sign-offs are simulated or role-played. AI use: see README, “How AI was used”.
