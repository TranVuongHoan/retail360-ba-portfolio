# D03.02 — CONSENSUS BUSINESS ACTIVITY MODEL

`R360_P03_ConsensusBAM_v1.0`
**Date:** 18 August 2026 · **Evidence type:** Actual (authored synthesis of D03.01 and D02.18) · **Owner:** Lead BA

> `[Applied knowledge: Ch 10 Business Activity Model · Ch 11 Planning, Enabling, Doing, Monitoring, Control · Consensus modelling]`

---

## 1. How the consensus was built

1. Combine the four stakeholder views (`D03.01`).
2. Remove duplicates and rename to describe **what**, not **who** or **with what**.
3. Add activities that Phase 02 shows are missing (marked ★).
4. Check every activity has a purpose linked to a business problem (BP-xx) or objective (BO-xx).
5. Agree the model with the process owners proposed in `D03.13`.

## 2. The consensus model

```mermaid
flowchart TB
    subgraph PL["Planning"]
        P1["Plan demand and capacity"]
        P2["Plan replenishment"]
        P3["Set targets and approval limits"]
    end
    subgraph EN["Enabling"]
        E1["Maintain an accurate stock record ★"]
        E2["Maintain product and customer data"]
        E3["Maintain people skills and access"]
        E4["Maintain systems and integrations"]
        E5["Maintain returns and approval rules ★"]
    end
    subgraph DO["Doing"]
        D1["Take and confirm the order"]
        D2["Release, pick, pack and dispatch"]
        D3["Move stock between sites"]
        D4["Buy and receive stock"]
        D5["Deliver and hand over"]
        D6["Handle returns and refunds"]
        D7["Answer and resolve customer enquiries"]
    end
    subgraph MO["Monitoring"]
        M1["Track order status end to end ★"]
        M2["Measure KPIs"]
        M3["Count and reconcile stock"]
    end
    subgraph CO["Control"]
        C1["Handle exceptions ★"]
        C2["Approve and escalate"]
        C3["Correct the plan and the rules"]
    end
    PL --> EN --> DO --> MO --> CO
    CO -.-> PL
```

## 3. Activity register

★ = not described by any stakeholder; identified from Phase 02 evidence.

| ID | Group | Activity | Problem it serves | Phase 02 evidence |
|---|---|---|---|---|
| BAM-01 | Planning | Plan demand and capacity | BP-02 | Peak raises lateness (OR 1.33) |
| BAM-02 | Planning | Plan replenishment | BP-03 | Approval 58.8 h |
| BAM-03 | Planning | Set targets and approval limits | BP-03, BP-06 | 95% target unreachable internally |
| BAM-04 | Enabling | **Maintain an accurate stock record ★** | BP-01 | Count accuracy 80.3% |
| BAM-05 | Enabling | Maintain product and customer data | BP-04, BP-07 | Spreadsheet sprawl |
| BAM-06 | Enabling | Maintain people skills and access | BP-10 | 6.8% have time to learn |
| BAM-07 | Enabling | Maintain systems and integrations | BP-01, BP-04 | ASM-03 unproven |
| BAM-08 | Enabling | **Maintain returns and approval rules ★** | BP-05 | Three returns rules |
| BAM-09 | Doing | Take and confirm the order | BP-02 | Site shows stale stock |
| BAM-10 | Doing | Release, pick, pack and dispatch | BP-02 | Release 56.2 h at weekends |
| BAM-11 | Doing | Move stock between sites | BP-01 | Transfers by email |
| BAM-12 | Doing | Buy and receive stock | BP-03 | Expedited freight 26.5% |
| BAM-13 | Doing | Deliver and hand over | BP-02 | 24.8% late |
| BAM-14 | Doing | Handle returns and refunds | BP-05 | Cycle 87.6 h |
| BAM-15 | Doing | Answer and resolve customer enquiries | BP-08 | 34.4% "where is my order" |
| BAM-16 | Monitoring | **Track order status end to end ★** | BP-08 | CS cannot see status |
| BAM-17 | Monitoring | Measure KPIs | BP-06 | Reporting by hand |
| BAM-18 | Monitoring | Count and reconcile stock | BP-01 | System overstates 12.6% |
| BAM-19 | Control | **Handle exceptions ★** | BP-02, BP-05 | Partial orders flagged by handwritten slip |
| BAM-20 | Control | Approve and escalate | BP-03 | 2.7% approved within 8 h |
| BAM-21 | Control | Correct the plan and the rules | BP-06 | No review loop for returns checks |

Four ★ activities are what the consensus adds: nobody named stock accuracy as an activity, nobody owned exceptions, nobody tracked an order from end to end, and nobody maintained the rules.

## 4. Decisions made while forming the consensus

| # | Decision | Reason |
|---|---|---|
| 1 | "Handle returns" is one activity with one standard (BAM-14), with a defined local variation rule: a store may change **how** it hands over a refund but not **which checks** are done | Returns leak 6.55% when the check is skipped (`D02.04`); stores value local flexibility (FG, survey O2) |
| 2 | Stock accuracy is an Enabling activity, not a Monitoring one | Counting detects error; maintaining accuracy prevents it |
| 3 | Customer-facing notification is part of BAM-16 | Storytelling STO-02: the customer was not told |
| 4 | Supplier and carrier interactions are interfaces, not separate activity groups | They are modelled in `D03.06` to `D03.08` |

## 5. Check against problems and objectives

Every BP-01 to BP-08 is served by at least one activity; BP-09 (inconsistent store processes) is served by BAM-08 and BAM-14; BP-10 (change capacity) by BAM-06. the objectives BO-01 to BO-06 are traced to activities in the inventory (`D03.03` §3).

> **Fictional case study.**
