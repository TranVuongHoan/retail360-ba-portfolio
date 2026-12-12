# D07.02 — Project Management Plan

`R360_P07_ProjectManagementPlan_v1.0`
**Date:** 1 October 2026 · **Evidence type:** Simulated · **Owner:** Lead BA

> `[Applied knowledge: Ch 20 Project plan · Scope, schedule, cost, resources, communication, procurement · Baselines]`

## 1. Objectives and success criteria
Deliver the OPT-01 and OPT-02 scope (BRD, D06.02) to 14 sites, and measure the benefits against the baselines in D05.07: count accuracy, release within 4 h, return check rate, approval time and active use of the new routines. Success is judged by the evidence indicators, not by go-live alone.

## 2. Scope baseline
**In:** the 7 Must epics (EP-01 to EP-08 less EP-09, EP-10), 46 stories of which 44 are planned. **Out:** customer record, chatbot, integration, analytics (CR-02). Scope changes follow D06.01 section 8.

## 3. Work breakdown (summary)
| WBS | Work package | Deliverables | Owner |
|---|---|---|---|
| 1 | Initiation and analysis (P01 to P05) | 68 deliverables, complete | Lead BA |
| 2 | Requirements and planning (P06, P07) | 35 deliverables | Lead BA / PM |
| 3 | OPT-01 policy and standards | Checklist, owners, training, return check rule | ST-08, ST-10, ST-05 |
| 4 | Design and prototype (P08) | 12 deliverables | Lead BA / ST-13 |
| 5 | Build and automation (P09) | Sprints 1 to 10 increments | Delivery team |
| 6 | Quality assurance and UAT (P10) | 17 deliverables | QA / ST-05 |
| 7 | Deployment and rollout (P11) | Pilot and three waves | ST-07, ST-08 |
| 8 | Benefits and closure (P12) | 12 deliverables | Lead BA / PM |

## 4. Schedule baseline
| Milestone | Baseline | Charter date | Change |
|---|---|---|---|
| G3 Requirements baselined and plan approved | 2 Oct 2026 | 18 Sep 2026 | CR-01 |
| G4 Design approved and evidence check (OPT-02 release) | 9 Nov 2026 | 9 Oct 2026 | CR-06 |
| G5 Build ready (Must increment complete) | 26 Feb 2027 | 13 Nov 2026 | CR-06 |
| G6 Pilot go / no-go | 12 Mar 2027 | 29 Jan 2027 | CR-06 |
| G7 Closure | 4 Jun 2027 | 2 Apr 2027 | CR-06, CR-07 |
| Build sprint 1 | 16 Nov 2026 | 12 Oct 2026 | CR-05, DEC-08 |
| Pilot start | 15 Mar 2027 | 1 Feb 2027 | CR-06 |
| Last rollout wave ends | 28 May 2027 | 26 Mar 2027 | CR-06 |

The full schedule is in D07.04 and the roadmap in D07.03. The freeze (17 Nov to 31 Jan) stops live change only. Non-production build and sprint reviews continue.

## 5. Cost baseline (AUD)
| Item | Amount | Status |
|---|---|---|
| Charter envelope | 450,000 | CON-01 |
| Stage 1 (G0) | 60,000 | Spent |
| OPT-01 policy and standards | 20,000 | Released at G2 (DEC-08) |
| OPT-02 light automation | 120,000 | Conditional on the evidence check, 9 Nov |
| Committed if both go ahead | 200,000 | Stage 1 + 140,000 |
| Stage 2 held back | 90,000 | Not released |
| Stage 3 (charter) and contingency | 120,000 and 40,000 | Not released; contingency by joint decision |
| Window extension (CR-07) | not estimated | ISS-11; pro-rata of the charter team line is about 14,000 (assumption) |

All build costs are the Phase 05 estimates (±25%, assumed). No bottom-up estimate by the partner exists yet. Ongoing run cost (AUD 15,000 a year for OPT-02) is outside the envelope and is in the business case.

## 6. Resources
Team and capacity are in D07.13: partner team of four from 16 Nov, Lead BA 50% on build, PM 50%, Product Owner 40%, Solution Architect part-time. Process owners spend time on OPT-01 routines.

## 7. Communication plan
| Audience | What | How | When | Owner |
|---|---|---|---|---|
| Steering | Gate and monthly pack | Meeting and pack | Monthly and gates | PM |
| Project Control Group | Status, RAID, changes | Meeting | Weekly | PM |
| Store managers and staff | What changes, when, training | Store briefings, champion, one-page notes | Fortnightly in OPT-01; before each wave | ST-05 |
| Customer Service | Relief cover and notices | Team meeting | Before every workshop | ST-10 |
| Suppliers (five key) | Order format notice (ASM-05) | Letter and call | 60 days before change | ST-09 |
| Security | Design and release review | Review | G4, G6 | ST-16 |

## 8. Stakeholder engagement
The stakeholder register (D01.08) is the authority. Highest attention: ST-07 store managers (adoption), ST-10 (capacity), ST-08 (owner of four processes, now split), ST-12 (export and environments), ST-03 (cash). Engagement actions are in D07.15 (refinement and review invitations) and the communication plan.

## 9. Procurement
The implementation partner contract names four roles, a start date of 16 Nov 2026, a stage release tied to G4, and acceptance by the Definition of Done. Licences and environments are confirmed by IT before G4 (RSK-28).

## 10. Risk, quality and change
Risk: D07.06 to D07.09. Quality: D07.16 and D07.17. Change: D06.13 to D06.15 with CR-05 to CR-07 added. Issues and assumptions: D07.08.

## 11. Assumptions and constraints
Charter ASM-01 to ASM-07 and CON-01 to CON-05 stand, with CON-02 extended by CR-07 and ASM-04 moved to 16 Nov. New: project team break 24 Dec to 3 Jan; holidays as listed in D07.13; velocity of 20 points per full sprint (ISS-07).

## 12. Baseline control
Baselines (scope D06, schedule D07.04, cost section 5) change only through an approved change request. Version 1.0 is baselined at G3 (role-played).


---
> **Fictional case study.** Retail360 is an invented retailer. All figures are synthetic; meetings, estimates and sign-offs are simulated or role-played. AI use: see README, “How AI was used”.
