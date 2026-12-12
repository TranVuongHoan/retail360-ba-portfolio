# D03.11 — PROCESS IMPROVEMENT REPORT

`R360_P03_ProcessImprovementReport_v1.0`
**Date:** 26 August 2026 · **Evidence type:** Actual (analysis); effects are hypotheses · **Owner:** Lead BA

> `[Applied knowledge: Ch 12 Business process improvement · Eliminate, simplify, automate · Quick wins · Root-cause linkage]`

---

## 1. Method

Each problem found in the As-Is models (`D03.04`) is treated in this order: **eliminate** the step, **simplify** it, **standardise** it, then **automate** it. Automating a broken step makes it fail faster. Every improvement is tied to a root cause (RC) and a leakage line (L) so that its value can be tested in Phase 05.

## 2. Improvement register

Effort: L low, M medium, H high. Type: P policy or role change (no system), S standard process, A automation. Evidence grade is the Phase 02 grade of the underlying finding.

| ID | Improvement | Process | Root cause | Type | Effort | Evidence | Leakage line |
|---|---|---|---|---|---|---|---|
| IMP-01 | Name one accountable owner for each process | All | RC-03 | P | L | M | Enabler |
| IMP-02 | Release orders on weekends and at more times per day, by rota | PRC-01 | RC-02 | P | L | H | L1, L2 |
| IMP-03 | Standard returns steps co-written with stores; check cannot be skipped | PRC-04 | RC-05 | S | L | H | L6 |
| IMP-04 | Exception log with reason, visible to Customer Service | PRC-01, 05 | RC-03 | S | L | M | L2 |
| IMP-05 | Approval delegate and escalation clock | PRC-03 | RC-04 | P | L | M | L4 |
| IMP-06 | Reason code on every expedited freight | PRC-03 | RC-04 | S | L | M | L4 |
| IMP-07 | Manual shortfall notice to customers at release | PRC-01 | RC-01 | S | L | L | L1 |
| IMP-08 | Scan returns back into stock | PRC-04, 06 | RC-01 | S | L | L (H-09) | L2 |
| IMP-09 | Event-based release into a pick queue | PRC-01 | RC-02 | A | M | H | L1, L2, L3 |
| IMP-10 | Stock reservation and hourly synchronisation | PRC-06, 07 | RC-01 | A | H | H | L1, L2, L8 |
| IMP-11 | Transfer tasks with status | PRC-07 | RC-01, RC-03 | A | M | M | L2 |
| IMP-12 | Approval workflow with value tiers and fast lane | PRC-03 | RC-04 | A | M | M | L4 |
| IMP-13 | One order view and status page | PRC-05 | RC-01, RC-03 | A | M | H | L3 |
| IMP-14 | Returns workflow with embedded check | PRC-04 | RC-05 | A | M | H | L6 |
| IMP-15 | Fix WH-02 resourcing against volume | PRC-01 | RC-06 | P | M | M | L5 |

## 3. Quick wins (no system, before the freeze)

IMP-01 to IMP-08 need no new system. Five of them (IMP-01, 02, 03, 05, 06) can be piloted at WH-01, Marion and Modbury after Gate G2 and finished before the freeze on 17 November (DEC-03). They also give a **measurement of what policy alone achieves**, which tests the claim that automation is needed for the rest.

| Quick win | What it tests |
|---|---|
| IMP-02 weekend and extra release | How much of H2's 56.2 h gap is a staffing decision |
| IMP-03 returns standard | Whether a standard removes the 6.55% leak without a system |
| IMP-05 approval delegate | Whether waiting is the approver (A-03) |

## 4. Dependencies and sequence

```mermaid
flowchart LR
    IMP01["IMP-01 Owners"] --> IMP02["IMP-02 Release rota"]
    IMP01 --> IMP03["IMP-03 Returns standard"]
    IMP02 --> IMP09["IMP-09 Event release"]
    IMP03 --> IMP14["IMP-14 Returns workflow"]
    IMP05["IMP-05 Delegate"] --> IMP12["IMP-12 Approval workflow"]
    IMP08["IMP-08 Scan returns"] --> IMP10["IMP-10 Stock sync"]
    IMP10 --> IMP11["IMP-11 Transfer tasks"]
    IMP10 --> IMP13["IMP-13 One order view"]
    IMP09 --> IMP13
```

## 5. What each improvement is expected to change

Expected effects are taken from the Phase 02 counterfactuals and scenario analysis. They are associations, not forecasts.

| Group | Improvements | Expected effect | Basis |
|---|---|---|---|
| Release | IMP-02, 09 | Late 24.8% → about 21.0% if all orders are released within 4 h | `D02.04` |
| Stock | IMP-08, 10, 11 | Late about 24.2% (small); larger effect on cancellations and errors | `D02.04`, L1, L2 |
| Approvals | IMP-05, 06, 12 | Approval 58.8 h → target 8 h (not proven achievable) | KPI-06 |
| Returns | IMP-03, 14 | Cycle 87.6 h → 72 h; leak reduced | KPI-11, L6 |
| Contacts | IMP-04, 13 | Less avoidable time (41.4% of agent time) | `D02.05` |
| All four lateness drivers together | | Late about 15.5%, on-time about 84.5% | Counterfactual |

## 6. What is not improved

Carrier performance and the out-of-region promise (odds ratio 2.58 on lateness) are not addressed by any process change here; they need a carrier review and a promise rule (open item for Phase 05).

## 7. Risks to the improvements

| Risk | Link |
|---|---|
| Quick wins are read as the whole answer and the system is dropped | Decision tree `D03.10` |
| Staff read IMP-04 and IMP-13 as monitoring | Survey S12 56.3%; design response needed |
| Release rota depends on staff availability, adding pressure on a small WH-02 team | RC-06 |

> **Fictional case study.**
