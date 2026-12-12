# D10.01 — Master Test Plan

`R360_P10_MasterTestPlan_v1.0`
**Date:** 11 December 2026 · **Evidence type:** Design-only (plan) with Actual results for the dry runs in section 13 · **Owner:** Lead BA

> `[Applied knowledge: Ch 26 Test planning · test levels · risk-based testing · entry and exit criteria · defect management · Ch 27–28 test design and UAT]`

---

> The plan for testing the OPT-02 build (apps, flows, Power BI view, roles) from sprint 1 to the pilot gate G6 (12 March 2027). It was written when only a mock-up, rule functions and sample data exist, so it also states exactly what has already been run and what has not (section 13). It uses the acceptance criteria of D06.09, the non-functional requirements of D06.12, the quality plan (D07.16) and the release plan (D07.14).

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
| L1 Rule tests | Check a rule on its own (tiers, tolerance, refund guard, clock) | 21 | Code or flow | Every build | Maker |
| L2 Functional | Each acceptance criterion, boundaries and negatives (D10.04) | 104 | ENV-01, then ENV-02 | Each sprint review from sprint 3 | Tester, Lead BA |
| L3 Integration (SIT) | Flows, interfaces, chains (D10.06) | 21 | ENV-02 | Sprints 6 and 7, before G5 (26 Feb) | Tester, IT Manager |
| L4 Non-functional | Security, usability, capacity, compatibility (D10.05) | 21 | ENV-02; availability in ENV-03 | Before UAT; availability after go-live | Tester, Security (ST-16) |
| L5 Regression | Re-run of everything that passed (D10.07) | 80 automated | ENV-02 | Every deployment to ENV-02 | Tester |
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
Playwright 1.63.0 with Chrome for browser cases, axe-core 4 for the accessibility scan, Python for rule and data cases, Excel workbooks as the case and defect registers (single author project; a tracker is a decision for the partner). Code is in `automation/`.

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
- Test design is complete to case level: **146 cases** (104 functional, 21 non-functional, 21 integration) and 24 UAT scripts.
- **81 of 146 cases were run** by 80 automated checks, on a mock-up, rule functions, sample files and the clean data: 63 passed and 18 failed. 5 were blocked and 60 could not be run.
- They found 17 defects (D10.08). These are results for the mock-up and the designs; none is a result for a built system.
- No tester is named, no ENV-02 exists, and no UAT user has seen a script.


---
> **Fictional case study.** Retail360 is an invented retailer. All figures are synthetic; meetings, walkthroughs, UAT sessions and sign-offs are simulated or role-played. AI use: see README, “How AI was used”.
