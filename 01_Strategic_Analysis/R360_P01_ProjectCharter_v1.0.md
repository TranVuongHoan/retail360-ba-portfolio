# D01.09 — PROJECT CHARTER

`R360_P01_ProjectCharter_v1.0`
**Date:** 16 July 2026 · **Evidence type:** Actual (authored); approvals are role-played · **Owner:** Lead BA, with ST-04 Project Manager
**Status:** v1.0 baselined for Gate G0 on 17 July 2026

> `[Applied knowledge: Ch 20 Five project management phases (Initiation) · Ch 21 Project charter · Ch 22 Governance and decision rights · Ch 3–5 Problem, objectives, success measures]`

---

## 1. Authority to proceed

This charter authorises the Retail360 Omnichannel Operations Programme to begin Stage 1 of delivery and to spend up to **AUD 60,000** on discovery and the business case. It does **not** authorise the full AUD 450,000: later stages are released only at the gates in §8.

---

## 2. Purpose and background

Retail360 grew revenue 20.6% in two years while net profit before tax fell 55.4% to AUD 420,000 (`D01.03`). Stock, orders and customer information sit in disconnected tools updated by hand (`D01.01` §5). The ten business problems are listed in `D01.06`. This project replaces the manual links with a shared, trusted record and standard workflows, delivered so that peak trading is not disrupted.

---

## 3. Objectives and success measures

| Objective | Success measure (KPI) | Baseline (asserted) → Target |
|---|---|---|
| BO-01 Trustworthy stock records | KPI-01 Inventory Accuracy; KPI-02 Stockout Rate | 82% → 98%; 15% → 5% |
| BO-02 Fast, right-first-time fulfilment | KPI-03 Order Processing; KPI-04 On-time Delivery; KPI-05 Order Error | 24 h → 4 h; 76% → 95%; 8% → 2% |
| BO-03 Early replenishment | KPI-06 Purchase Approval | 48 h → 8 h |
| BO-04 One consistent customer experience | KPI-07 Satisfaction; KPI-08 First Response; KPI-11 Return Cycle | 68% → 90%; 12 h → 2 h; proposed 72 h |
| BO-05 Trusted numbers with control | KPI-09 Reporting Time; KPI-12 Audit-trail Coverage | 3 days → 30 min; 100% |
| BO-06 One way of working that sticks | KPI-10 Adoption; KPI-13 Store Consistency | 90%; 100% of stores |

Targets are to be met **within 6 months of full rollout**, which falls after project closure; the project reports early readings at closure and hands the 6-month review to the Sponsor (`D12`). Baselines are re-measured in Phase 02 before they are used in the business case.

---

## 4. Scope summary

| In scope | Out of scope |
|---|---|
| Shared stock record across 12 stores, 2 warehouses and the website | Replacing the accounting or payroll systems |
| Order release and fulfilment workflow | Website redesign or new storefront |
| Purchase request and approval workflow | New point-of-sale hardware or store refits |
| Returns and refunds workflow on one standard | Carrier or supplier contract renegotiation |
| Single customer record and a service chatbot for common enquiries | Marketing campaigns |
| Management reporting dashboard | New warehouses or product range changes |
| Role-based access and audit trail | |

Full boundary, assumptions and change rule are in `D01.10`.

---

## 5. Deliverables (by stage)

| Stage | Phases | Main deliverables |
|---|---|---|
| 1 Discovery and case | 01 to 05 | Strategic analysis, evidence-based investigation, As-Is and To-Be processes, data and system models, business case |
| 2 Requirements, design, build | 06 to 09 | Baselined requirements, project plan and governance, solution design, automation and analytics build |
| 3 Test, deploy, close | 10 to 12 | UAT results, pilot and rollout, training, hypercare, lessons learned, closure |

---

## 6. Timeline and milestones

Delivery duration is **9 months: 6 July 2026 to 2 April 2027**. Sprint-level dates are set in Phase 07.

```mermaid
gantt
    dateFormat  YYYY-MM-DD
    title Retail360 delivery window (indicative)
    section Stage 1
    Initiation and strategic analysis :a1, 2026-07-06, 2026-07-17
    Investigation, process, data models :a2, 2026-07-20, 2026-08-14
    Business case and options :a3, 2026-08-17, 2026-08-28
    section Stage 2
    Requirements and project plan :b1, 2026-08-31, 2026-09-18
    Solution design :b2, 2026-09-21, 2026-10-09
    Build in non-production :b3, 2026-10-12, 2026-11-13
    section Freeze
    Peak trading freeze on store and warehouse change :crit, f1, 2026-11-17, 2027-01-31
    section Stage 3
    UAT with head office and champions :c1, 2026-11-16, 2027-01-29
    Pilot at WH-01, Marion, Modbury :c2, 2027-02-01, 2027-02-26
    Rollout to remaining sites :c3, 2027-03-01, 2027-03-26
    Hypercare and closure :c4, 2027-03-22, 2027-04-02
```

| Gate | Date | Decision |
|---|---|---|
| G0 Initiation | 17 Jul 2026 | Approve charter; release Stage 1 funds |
| G1 Investigation accepted | 14 Aug 2026 | As-Is evidence accepted; baselines re-measured |
| G2 Business case | 28 Aug 2026 | Approve option and budget; release Stage 2 funds |
| G3 Requirements baselined | 18 Sep 2026 | Baseline requirements and traceability |
| G4 Design approved | 9 Oct 2026 | Approve solution design and test approach |
| G5 Build ready | 13 Nov 2026 | Confirm build complete before the freeze |
| G6 Pilot go / no-go | 29 Jan 2027 | UAT exit; release Stage 3 funds |
| G7 Closure | 2 Apr 2027 | Accept handover; close the project |

---

## 7. Budget (indicative, AUD)

The envelope is AUD 450,000. It equals 34.4% of FY2026 cash and 93.8% of FY2026 operating profit (`D01.03` §6), so funds are **released in stages**. Figures are ±25% estimates until the business case (`D05.07`).

| Cost category | Amount | Share |
|---|---|---|
| Implementation partner services | 190,000 | 42.2% |
| Licences and environments | 70,000 | 15.6% |
| Backfill and training (paid hours) | 90,000 | 20.0% |
| Project team (PM, BA, QA) | 60,000 | 13.3% |
| Contingency | 40,000 | 8.9% |
| **Total** | **450,000** | **100%** |

| Release | Funds | Released at | Cumulative |
|---|---|---|---|
| Stage 1 | 60,000 | G0 | 60,000 |
| Stage 2 | 230,000 | G2 | 290,000 |
| Stage 3 | 120,000 | G6 | 410,000 |
| Contingency (held by Sponsor and CFO jointly) | 40,000 | By decision only | 450,000 |

Ongoing licence and support costs after go-live are **not** in this envelope and are part of the business case.

---

## 8. Governance and decision rights

| Body or role | Who | Role |
|---|---|---|
| Steering Committee | COO (chair, Sponsor), CEO, CFO, Product Owner | Gates, budget releases, scope and risk decisions; meets monthly and at each gate |
| Project Manager | Tom Whitfield (ST-04) | Schedule, resources, cost, RAID |
| Product Owner | Aisha Karim (ST-05) | Backlog priority and acceptance |
| Lead BA | Author | Requirements, traceability, evidence standard, UAT support |
| Security and Compliance | Marcus Oyelaran (ST-16) | Security and privacy sign-off at G4 and G6 |

| Decision | Within authority of |
|---|---|
| Spend within a stage budget line up to AUD 5,000; schedule change up to 5 working days | Project Manager |
| Contingency use up to AUD 20,000; schedule change up to 15 working days | Sponsor, with CFO informed |
| Contingency use above AUD 20,000; any change to scope, gate date or stage budget | Steering Committee |
| Any change touching customer data or access control | Security and Compliance review first |

---

## 9. Assumptions, constraints, risks, decisions

### Assumptions

| ID | Assumption | Tested by |
|---|---|---|
| ASM-01 | KPI baselines are broadly right (they are asserted) | Phase 02 dataset |
| ASM-02 | Store and warehouse staff can be released for training in paid hours | Roster plan, Phase 07 |
| ASM-03 | The legacy point-of-sale can export stock and sales data at least hourly | IT confirmation, Phase 04 |
| ASM-04 | The partner team of four is available from 12 Oct 2026 | Contract |
| ASM-05 | Five key suppliers accept an order format change with notice | Procurement, Phase 11 |
| ASM-06 | The Sponsor and Product Owner remain in role to closure | Steering Committee |
| ASM-07 | Self-reported digital confidence reflects actual capability | Floor observation, Phase 02 |

### Constraints

| ID | Constraint |
|---|---|
| CON-01 | Budget envelope AUD 450,000, released in stages |
| CON-02 | Delivery window 6 July 2026 to 2 April 2027 |
| CON-03 | No store-facing or warehouse operational change between 17 November 2026 and 31 January 2027 |
| CON-04 | Customer personal data handled in line with Australian privacy law; no data leaves approved environments |
| CON-05 | Accounting and payroll systems remain unchanged; only an export is allowed |

### Top risks

| ID | Risk | L | I | Score | Response |
|---|---|---|---|---|---|
| RSK-01 | Staff do not adopt: low change capacity (D7 2.30), 2022 memory | 4 | 5 | 20 | Co-design, paid-hours training, champions per store |
| RSK-02 | Stock data too dirty to migrate | 4 | 4 | 16 | Data quality profiling in Phase 04; cleanse before pilot |
| RSK-03 | Slip pushes pilot into the freeze | 3 | 5 | 15 | Gate G5 on 13 Nov; pilot date fixed after 1 Feb |
| RSK-04 | Cost overrun against thin cash (cash cover 20.3 days) | 3 | 5 | 15 | Staged funding; contingency by joint decision |
| RSK-05 | Scope creep from store requests | 4 | 3 | 12 | Change rule in `D01.10`; Product Owner prioritises |
| RSK-06 | Legacy POS offers no usable interface | 3 | 4 | 12 | IT spike in Phase 04; fall back to batch interface |
| RSK-07 | Customer data or access failure | 2 | 5 | 10 | Security requirements as testable NFRs; sign-off at G4 and G6 |
| RSK-08 | Partner delivers to unclear requirements | 3 | 3 | 9 | Definition of Ready; traceability |
| RSK-09 | Benefits not realised because baselines were wrong | 3 | 4 | 12 | Re-measure in Phase 02; no benefit from asserted figures |
| RSK-10 | Customer Service has no capacity to take part (D7 1.8) | 4 | 3 | 12 | Relief cover before workshops and UAT |
| RSK-11 | Key-person dependency on Warehouse Manager and IT Manager | 3 | 4 | 12 | Deputies named; knowledge captured in Phase 02 |

Score is likelihood × impact on 1 to 5 scales, judged by the BA; the full register is built in Phase 07.

### Decisions taken at initiation

| ID | Decision | Rationale |
|---|---|---|
| DEC-01 | Hybrid delivery: plan-driven gates, iterative build in sprints | Fixed budget and window, but requirements will be refined |
| DEC-02 | Funds released in three stages plus held contingency | Cash and CFO scepticism (`D01.03`) |
| DEC-03 | Hard freeze on store and warehouse change from 17 Nov to 31 Jan | Peak trading and the 2022 experience |
| DEC-04 | Pilot at WH-01, Marion and Modbury before wider rollout | Contains risk; WH-01 supplies both stores |
| DEC-05 | Phase 01 baselines stay "asserted" until verified in Phase 02 | Evidence standard |

---

## 10. Approval

| Role | Name | Decision | Date |
|---|---|---|---|
| Project Sponsor (COO) | Daniel Nguyen | Approved (role-played) | 17 Jul 2026 |
| CFO | Priya Raman | Approved Stage 1 funds only (role-played) | 17 Jul 2026 |
| CEO | Rebecca Holloway | Noted (role-played) | 17 Jul 2026 |

> **Fictional case study.** All approvals are role-played. Drafting was AI-assisted; scoping and review are mine.
