# D06.02 — Business Requirements Document

`R360_P06_BusinessRequirementsDocument_v1.0`
**Date:** 16 September 2026 · **Evidence type:** Simulated · **Owner:** Lead BA

> `[Applied knowledge: Ch 17 Documentation · Business requirements · Scope and constraints]`

> **Reading note.** Numbers are the baselines from Phase 02 (synthetic). Targets marked *proposed* are mine and have not been accepted by the owner. 

## 1. Purpose and background
Retail360 sells through 12 stores and a web channel. Phase 02 found 180,000 orders a year with 75.2% on time, 7.8% in error and a stock record that is right in only 80.3% of counted lines. Approvals take 58.8 hours on average and only 68.8% of returns get the standard check. The cashable leakage pool is AUD 518,377 a year. DEC-08 funds a staged route: policy and standards (OPT-01, AUD 20,000) and light automation (OPT-02, AUD 120,000) after an evidence check around 9 Nov 2026.

## 2. Business objectives served
BO-01 stock you can trust; BO-02 orders out on time; BO-03 faster approvals; BO-04 fewer failed deliveries and returns leaks; BO-05 management can see and trace; BO-06 one way of working across stores.

## 3. Scope
**In scope (this release, OPT-01 and OPT-02):** shared stock record and counts (M-01); order release and exceptions (M-02); purchase request and approval (M-03); returns standard check and refund control (M-04); basic weekly indicator view (part of M-06); roles, audit trail and entry rules (M-07); standard routines, training and adoption (M-08).

**Out of scope (recorded, deferred):** single customer record and chatbot (M-05); full dashboard and forecasting (rest of M-06); real-time carrier integration (INT-10). These sit in OPT-03, which is not committed.

## 4. Stakeholders
ST-01 CEO, ST-02 COO (sponsor), ST-03 CFO, ST-04 Project Manager, ST-05 Product Owner, ST-07 store managers, ST-08 Warehouse Manager, ST-09 Procurement Manager, ST-10 Customer Service Manager, ST-11 Marketing Manager, ST-12 IT Manager, ST-13 Solution Architect, ST-16 Security, ST-17 frontline staff, ST-18 customers, ST-19 suppliers. The stakeholder register (D01.08) is the authority.

## 5. Business requirements
| ID | Requirement | Objective | Problem | Measure (baseline to staged target) | Owner | Priority |
|---|---|---|---|---|---|---|
| BR-01 | Make the stock record trustworthy at every site | BO-01 | BP-01 | Count accuracy 80.3% -> 85% at pilot sites within 8 weeks, 90% interim; 98% remains a long-term aim (DEC-06) | ST-08 | Must |
| BR-02 | Release paid orders promptly, including orders paid at weekends | BO-02 | BP-02 | Orders released within 4 h: 14.8% -> 60% at pilot (proposed); weekend-paid wait 56.2 h -> under 12 h | ST-08 | Must |
| BR-03 | Tell the customer once, early, when an order cannot be filled as promised | BO-04 | BP-08 | Share of exceptions notified before the customer contacts us: new measure, target 90% (proposed); where-is-my-order contacts 34.4% of 28,612 (hypothesis: falls) | ST-10 | Must |
| BR-04 | Decide purchase requests inside a clock set by value | BO-03 | BP-03 | Approval mean 58.8 h -> 36 h interim (proposed); 2.7% within 8 h -> 30% at the Procurement tier | ST-09 | Must |
| BR-05 | Put every return through one standard check before any refund | BO-04 | BP-05 | Check done 68.8% -> 95%; leak 6.55% without check vs 1.39% with | ST-10 | Must |
| BR-06 | Give every process step one accountable owner and a deputy | BO-06 | BP-09 | Steps with no or two owners: 3 -> 0 (D02.15, D03.13) | ST-02 | Must |
| BR-07 | Give managers a weekly view of the agreed indicators from one data source | BO-05 | BP-06 | Basic KPI view weekly; full 30-minute pack (KPI-09) deferred | ST-03 | Should |
| BR-08 | Trace every change to stock, refunds and approvals to a user | BO-05 | BP-07 | Audit-trail coverage (KPI-12): not measured -> 100% of in-scope changes | ST-16 | Must |
| BR-09 | Keep data clean at entry using the agreed validation rules | BO-01 | BP-01 | Rule failures VR-05 546, VR-14 5,128, VR-16 331 -> falling weekly; target to be set after the first month | ST-12 | Must |
| BR-10 | Make the new way of working stick | BO-06 | BP-10 | Weekly active in-scope users: none -> 70% by week 12 of pilot (KPI-10); 90% remains the long-term aim | ST-05 | Must |
| BR-11 | Deliver inside the staged funding and the freeze | BO-05 | CON | Spend within AUD 140,000 in two releases; no live change 17 Nov 2026 to 31 Jan 2027 (DEC-03, DEC-08) | ST-04 | Must |
| BR-12 | Keep a single customer record and a service chatbot as a later option | BO-04 | BP-04 | Not in this release; revisit with measured recovery (D05.13) | ST-05 | Won't |

## 6. Assumptions, constraints and dependencies
| ID | Type | Statement |
|---|---|---|
| ASM-02 | Assumption | Staff can be released for paid training (TR-01) |
| ASM-03 | Assumption | IT can export store sales hourly; unproven (ISS-10) |
| CON (charter) | Constraint | Total spend within the charter envelope; staged release of AUD 90,000 follows the evidence check (RULE-20) |
| DEC-03 | Constraint | No live operational change 17 Nov 2026 to 31 Jan 2027 (RULE-19) |
| DEC-08 | Dependency | OPT-02 funds are released only if the evidence-check conditions hold |
| DEC-11 (new) | Decision | Requirements baseline v1.0 is the Phase 06 scope; later change goes through D06.13 (role-played) |

## 7. Success measures
| Measure | Baseline | Staged target | Source KPI |
|---|---|---|---|
| Count accuracy (pilot sites) | 80.3% | 85% by week 8; 90% interim | KPI-01 (98% long term) |
| Orders released within 4 h | 14.8% | 60% (proposed) | KPI-03 |
| Return check rate | 68.8% | 95% | KPI-11 related |
| Approval time (mean) | 58.8 h | 36 h interim (proposed) | KPI-06 |
| Where-is-my-order contacts | 34.4% of 28,612 | Falling (hypothesis, not a target) | KPI-08 related |
| Active use of new routines | none | 70% by week 12 of pilot | KPI-10 |

## 8. Release plan
OPT-01 (policy, standards, owners, training plan) runs from Oct 2026 and uses the AUD 20,000 released at G2. The AUD 120,000 for OPT-02 is released only after the evidence check (about 9 Nov 2026), so build sprints 1 to 9 (D06.10) start about 16 Nov 2026 at the earliest. The freeze (17 Nov to 31 Jan) stops live change, not build. Must items finish in about mid-March 2027; pilot go-live is about April 2027. Until the evidence check passes, the requirements are refined but nothing is built.

## 9. Risks (summary)
RSK-01 adoption, RSK-02 stock data too dirty to migrate, RSK-05 scope creep, RSK-10 Customer Service capacity, RSK-17 ownership concentration, RSK-18 to 20 from Phase 05, and new RSK-21 (scope exceeds capacity). See D05.10 and D06.17.

## 10. Glossary
Available stock = on hand minus reserved. Short pick = fewer units found than ordered. Exception = a record that an order cannot be filled as promised. Standard return check = condition, proof and order match. Evidence check = the ~9 Nov review in DEC-08.


---
> **Fictional case study.** Retail360 is an invented retailer. All figures are synthetic; interviews, workshops and sign-offs are simulated or role-played. AI use: see README, “How AI was used”.
