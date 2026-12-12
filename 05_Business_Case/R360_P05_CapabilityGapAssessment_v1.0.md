# D05.05 — CAPABILITY GAP ASSESSMENT

`R360_P05_CapabilityGapAssessment_v1.0`
**Date:** 7 September 2026 · **Evidence type:** Actual (scoring applied to case evidence); maturity levels and importance are the author's judgement · **Owner:** Lead BA

> `[Applied knowledge: Ch 15–16 Capability assessment · Maturity scale · Gap and priority scoring]`

---

## 1. Scales

| Maturity | Meaning |
|---|---|
| 1 | Ad hoc: depends on individuals, not recorded |
| 2 | Repeatable: done the same way most of the time, by hand, not measured |
| 3 | Defined: standard process, owner, basic measure |
| 4 | Managed: measured against targets, supported by a system, exceptions handled |
| 5 | Optimised: continuous improvement, predictive |

**Importance** (1 to 5): how strongly the capability drives the objectives BO-01 to BO-06 (5 = directly drives two or more objectives). **Priority score** = gap × importance.

## 2. Assessment (sorted by priority)

| ID | Capability | Now | Target | Gap | Importance | Priority | Objective | Evidence |
|---|---|---|---|---|---|---|---|---|
| CAP-06 | Inventory management | 2 | 4 | 2 | 5 | 10 | BO-01 | Count accuracy 80.3%; system overstates 12.6% of lines |
| CAP-07 | Order management and release | 2 | 4 | 2 | 5 | 10 | BO-02 | Mean processing 29.6 h; only 14.8% within 4 h |
| CAP-05 | Purchase approval | 2 | 4 | 2 | 4 | 8 | BO-03 | Approval mean 58.8 h; 2.7% within 8 h |
| CAP-09 | Returns and refunds | 2 | 4 | 2 | 4 | 8 | BO-04 | Three handling units; leak 6.55% without check; cycle 87.6 h |
| CAP-14 | Data governance and quality | 1 | 3 | 2 | 4 | 8 | BO-01, BO-05 | No data owners; VR-05 546, VR-14 5,128, VR-16 331 |
| CAP-11 | Customer data and single view | 1 | 3 | 2 | 3 | 6 | BO-04 | No customer record in dataset; data scattered (BP-04) |
| CAP-13 | Performance reporting and analytics | 2 | 4 | 2 | 3 | 6 | BO-05 | Packs built by hand; four baselines changed on measurement |
| CAP-02 | Governance, risk and benefits management | 2 | 3 | 1 | 4 | 4 | BO-05 | No benefit owner; no audit trail (RSK-19) |
| CAP-08 | Fulfilment and delivery | 3 | 4 | 1 | 4 | 4 | BO-02 | On time 75.2%; error 7.8% |
| CAP-10 | Customer service and contact handling | 3 | 4 | 1 | 4 | 4 | BO-04 | 28,612 contacts; 34.4% where-is-my-order; satisfaction 56.3% |
| CAP-15 | Integration and platform | 2 | 3 | 1 | 4 | 4 | BO-01 | Disconnected tools; ASM-03 unproven |
| CAP-17 | Workforce capability and change | 2 | 3 | 1 | 4 | 4 | BO-06 | Capacity for change 2.30; Customer Service 1.80 |
| CAP-16 | Security and access control | 2 | 3 | 1 | 3 | 3 | BO-05 | No role-based access (BP-07) |
| CAP-12 | Store operations | 2 | 3 | 1 | 3 | 3 | BO-06 | Stores differ (BP-09); standard checklist not yet defined |
| CAP-01 | Strategy and portfolio management | 3 | 3 | 0 | 3 | 0 | - | No gap evidence |
| CAP-03 | Range and merchandising | 3 | 3 | 0 | 2 | 0 | - | Out of scope; 5,000 SKUs, 546 orders with unknown category |
| CAP-04 | Procurement and supplier management | 3 | 3 | 0 | 3 | 0 | BO-03 | Supplier side not in scope |

**Total priority score: 82.** Top five capabilities carry 44 points (54%).

## 3. What the scores say

1. **Inventory management, order management, purchase approval, returns, and data governance are the priority set.** They match the leakage lines L1, L2, L4, L6 and the data findings.
2. **Targets are chosen to be reachable, not aspirational:** a target of 4 ("managed") is not 5. Inventory accuracy at maturity 4 means counts are measured and exceptions handled, not that 98% is guaranteed (D03.12 flags 98% as unproven).
3. **Capability gaps are closed by more than systems.** Moving inventory management from 2 to 3 needs an owner, a standard count routine and a measure, all available in OPT-01. Moving 3 to 4 needs system support (OPT-02 or above). This is the basis of the staged approach in D05.06.

## 4. Closing path by option

| Capability | 2 to 3 (defined) | 3 to 4 (managed) |
|---|---|---|
| Inventory management | OPT-01: owner, count routine, measure | OPT-02: shared record, variance flags |
| Order management | OPT-01: continuous release rule | OPT-02: workflow with exceptions |
| Purchase approval | OPT-01: tier clock and delegate | OPT-02: approval flow with reminders |
| Returns | OPT-01: one standard check, one owner | OPT-02: workflow that blocks without check |
| Data governance | OPT-01: owners and steward duties (D04.10) | OPT-02/03: rules in system (D04.11) |

## 5. Limits

Maturity levels are judgement anchored to Phase 02 measures; two people could rate a capability differently by one level. Scores rank attention; they are not financial values (see D05.07).

> **Fictional case study.**
