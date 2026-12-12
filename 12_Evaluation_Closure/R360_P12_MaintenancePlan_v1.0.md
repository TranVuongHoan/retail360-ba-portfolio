# D12.04 — Maintenance Plan

`R360_P12_MaintenancePlan_v1.0`
**Date:** 11 December 2026 · **Evidence type:** Actual · **Owner:** IT Manager + Lead BA

> `[Applied knowledge: Ch 24, 26 ISO/IEC 14764 maintenance types · Corrective, perfective, adaptive, preventive · Release and change control · Maintainability]`

---

> How Retail360 is kept working and improved once it is live, and how every change is classified, approved and tested. This is a **plan for a system that does not exist yet**; nothing is running and nobody has been named for the roles in section 4. The classification of today's open items (section 3) is real: it uses the defect register.

## 1. The four types of maintenance (ISO/IEC 14764)

| Type | Meaning | Retail360 example | Default route |
|---|---|---|---|
| **Corrective** | Fix a fault found after delivery | A refund can be sent to the supervisor twice (DEF-08 type) | By severity, `D11.07` |
| **Preventive** | Find and fix a latent fault before it shows | Quarterly access review (NFR-05); yearly restore test (NFR-04) | Scheduled routine |
| **Adaptive** | Keep the system working when the environment changes | Microsoft release wave changes a feature; the POS export interface changes (ASM-03) | Scheduled release; test first |
| **Perfective** | Improve what the system does or how well | A deferred story (chatbot, single customer record); accessibility; tuning a limit | Backlog, `D12.06` |

The standard also treats an **emergency** change as a kind of corrective maintenance done outside the normal cycle. Retail360 keeps that route (section 5) and records it afterwards.

## 2. How a change is classified and approved

| Question | If yes |
|---|---|
| Does the system now do something that the requirement or rule says it should not? | Corrective |
| Is the fault not yet seen in production but known from a test, a review or a pattern? | Preventive |
| Is the change forced by something outside Retail360 (platform release, interface, law, licence)? | Adaptive |
| Does it add or improve something that works as specified? | Perfective: needs a change request (`D06.15`) and the Product Owner |

Approval: corrective by the IT Manager (Severity 1 and 2 also the Product Owner); preventive routines are pre-approved; adaptive by the IT Manager and Product Owner; perfective by the Product Owner, and by Steering above AUD 8,000 (the approval tiers already in `D06.05`). Every change updates the traceability matrix (`D12.08`) and, where the user sees it, the manual (`D11.09`).

## 3. What is already in the queue (Actual)

Open defects at 11 December 2026 (`D10.08`), classified by what the work is:

| Defect | Title | Type | Why |
|---|---|---|---|
| DEF-06 | No approver for the COO tier | Corrective | Missing function, found by test |
| DEF-09 | Clock boundary: criterion and rule differ | Corrective | Rule and criterion disagree |
| DEF-10 | 546 orders with category Unknown | Corrective | Data fault against RULE-16 |
| DEF-11 | 1,141 orders without delivery time | Corrective | Data fault |
| DEF-12 | Wide write on order status | Corrective | Security fault; also Preventive in later reviews |
| DEF-13 | Too many roles can create purchase requests | Corrective | Access fault |
| DEF-14 | Three screens overflow a phone | Corrective | Fails NFR-09 (Must) |
| DEF-15 | Contrast and unlabelled controls | Perfective | NFR-10 is Could: an improvement |
| DEF-16 | Settings screen omits clock limits | Corrective | Missing field |
| DEF-17 | Connector IDs wrong in specifications | Corrective | Documentation fault |

Corrective 9, perfective 1. The full improvement backlog (`D12.06`) holds 39 items: corrective 13, preventive 8, adaptive 4, perfective 14; 15 of them must be settled before the pilot on 15 March 2027, and 9 wait for a decision by someone other than the Lead BA.

## 4. Roles after closure

| Role | Who (proposed) | Does |
|---|---|---|
| Service owner | ST-12 IT Manager | Owns the service, release and the SLA (`D12.05`) |
| Product Owner | ST-05 Aisha Karim | Sets priority; approves perfective change and rule changes |
| Maintenance analyst | **Not named** (CI-038) | Triage, change requests, traceability, manuals, backlog refinement |
| Administrator | IT administrator (L2) | Settings, roles, monitoring; routine preventive tasks |
| Solution partner | ST-13 and team (L3) | Fixes and builds under contract (DEP-17) |
| Benefit owners | As in `D12.01` | Read the KPI pack; raise change requests when a measure stalls |

The Lead BA role is project-based and ends at closure. Without a named maintenance analyst the traceability matrix and the manuals go stale, and every change falls on five IT staff. This is the largest gap in the plan (RSK-51).

## 5. Release and environment control

- **Path:** Dev, Test, Production through managed solutions (`D08.03`). No change is made directly in Production.
- **Cadence (proposed):** one scheduled release a month for corrective and perfective changes after hypercare; adaptive changes tested in Test in the month the platform release plan is published; Severity 1 and 2 fixes released when ready.
- **Before every release:** regression suite re-run in the tenant (CI-033, from `D10.07`), the change checked against the traceability matrix, the release note written in plain words for the champions.
- **Emergency change:** IT Manager and Product Owner approve; recorded within one working day with the reason; reviewed at the next service review.
- **Freeze:** NFR-14 names one freeze (17 Nov 2026 to 31 Jan 2027). The business is a retailer, so peak trading recurs every year; a standing rule is needed (CI-032, DEC-16 proposed): no production change in the agreed peak weeks except an approved emergency change.

## 6. Preventive routines

| Routine | How often | Who | Source |
|---|---|---|---|
| Check of failed flow runs and the hourly stock import | Daily | L2 | `D11.07` |
| Data-quality report: rule failures to data stewards | Weekly | Data steward (to be named) | NFR-11 |
| Return check compliance and notice-sent counts | Weekly | Customer Service Manager | RULE-04, RULE-10 |
| Capacity and licence review | Weekly in hypercare, then monthly | IT Manager | ISS-17 |
| Leaver check against the role matrix | Monthly | IT Manager, People and Culture | ISS-16 |
| Access review by role owners | Quarterly | IT Manager, Security | NFR-05 |
| Regression run in the tenant | Before each release | Maintenance analyst | `D10.07` |
| Restore test from backup | Yearly | IT Manager | NFR-04 |
| Platform release-plan review | Twice a year | IT Manager, partner | Adaptive |
| Manual and traceability matrix review | Quarterly | Maintenance analyst | `D12.08` |

## 7. How maintenance is measured

| Measure | Definition | Why |
|---|---|---|
| Time to respond and to restore by severity | As in the SLA | Shows whether support works |
| Changes by ISO 14764 type | Count and share per month | A high corrective share signals quality problems; a high perfective share signals adoption |
| Defect escape | Defects found in production against defects found in test | Tests whether UAT and regression are good enough (17 defects found before build in Phase 10 is the starting point) |
| Backlog age | Median age of open items by type | Shows neglect |
| Planned against unplanned work | Share of IT hours | Maintenance load on a five-person team |

## 8. Cost and capacity

The business case allows AUD 15,000 a year for running costs of the light-automation option (`D05.07`). That figure has to pay for licences, support from the partner and maintenance. Licences are unpriced (ISS-17, ISS-21) and the partner contract names no support hours (DEP-03, DEP-17), so **there is no proven maintenance budget** (RSK-50, CI-039). No hours or dollars are stated here because none exist in the project record.

## 9. Risks and open items

| Item | Type | Owner |
|---|---|---|
| RSK-50 Maintenance and run costs exceed the AUD 15,000 a year in the business case | Risk | ST-03 CFO delegate, ST-12 |
| RSK-51 No named maintenance analyst after closure; knowledge sits with one BA and the partner | Risk | ST-02 |
| DEC-16 (proposed) Yearly peak-trading change freeze | Decision | ST-02, ST-12 |
| ISS-28 Maintenance budget and capacity are not set | Issue | ST-03 |


---
> **Fictional case study.** Retail360 is an invented retailer. All figures are synthetic. Every result after go-live is a simulated result from stated assumptions, not a business outcome; meetings, reviews and sign-offs are simulated, role-played or not yet held. AI use: see README, “How AI was used”.
