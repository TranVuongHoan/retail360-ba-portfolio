# D03.12 — PROCESS GAP ANALYSIS

`R360_P03_ProcessGapAnalysis_v1.0`
**Date:** 26 August 2026 · **Evidence type:** Actual (analysis) · **Owner:** Lead BA

> `[Applied knowledge: Ch 12 Process-level gap analysis · Current versus target state · Gap sizing and closure path]`

---

## 1. Method

For each process, compare **measured current state** (Phase 02) with the **target** set in the Charter, and with the **To-Be** design (`D03.05`). A gap is closed by one or more improvements (`D03.11`). A target that the evidence says cannot be reached is flagged, not hidden.

## 2. Measure-level gaps (from the KPI framework)

| KPI | Current (measured) | Charter target | Gap | Reachable by process fixes? |
|---|---|---|---|---|
| KPI-01 Inventory accuracy | 80.3% | 98% | 17.7 points | Unknown; needs system and behaviour (H-09) |
| KPI-02 Stockout rate | 14.4% | 5% | 9.4 points | Unknown; depends on replenishment and accuracy |
| KPI-03 Processing time | 29.6 h mean (median 17.5 h) | 4 h | 25.6 h | **Doubtful.** Only 14.8% of orders are processed within 4 h today; the mean is driven by waiting for release |
| KPI-04 On-time delivery | 75.2% | 95% | 19.8 points | **No.** Model: about 84.5% with all four internal drivers fixed |
| KPI-05 Order error rate | 7.8% | 2% | 5.8 points | Partly; counts only part of the cause |
| KPI-06 Approval time | 58.8 h | 8 h | 50.8 h | Uncertain; 2.7% meet 8 h today |
| KPI-07 Satisfaction | 56.3% | 90% | 33.7 points | Doubtful; target far above baseline |
| KPI-08 First response | 10.5 h | 2 h | 8.5 h | Phone already 2.7 h; email 18.3 h is the gap |
| KPI-11 Return cycle | 87.6 h | 72 h (proposed) | 15.6 h | Plausible |

Four targets (KPI-03, KPI-04, KPI-06, KPI-07) are far from the baseline. They are flagged for review with DEC-06 rather than silently kept.

## 3. Process-level gaps

| Gap | Process | Current | To-Be | Size | Closed by | Risk |
|---|---|---|---|---|---|---|
| GAP-01 | PRC-01 | Batch release twice daily, weekdays | Event release, 7 days | Large (56.2 h vs 18.4 h) | IMP-02, 09 | Staffing at WH-02 |
| GAP-02 | PRC-01 | Stock shown from nightly file | Reservation at payment, hourly sync | Large | IMP-10 | ASM-03 |
| GAP-03 | PRC-01, 07 | Transfers by email | Transfer tasks with status | Medium | IMP-11 | Adoption |
| GAP-04 | PRC-01, 05 | Exceptions on paper | Exception log | Medium | IMP-04 | Perceived monitoring |
| GAP-05 | PRC-05 | No customer notification | Shortfall and status notice | Large | IMP-07, 13 | Message quality |
| GAP-06 | PRC-03 | Email approvals; no escalation | Tiered workflow with clock | Large (58.8 h) | IMP-05, 12 | A-03 unresolved |
| GAP-07 | PRC-03 | Expedite not coded | Reason code | Small | IMP-06 | None |
| GAP-08 | PRC-04 | Three returns rules | One standard | Large | IMP-03, 14 | Store buy-in |
| GAP-09 | PRC-04, 06 | Returns not scanned back | Stock adjusts at close | Unknown | IMP-08 | H-09 |
| GAP-10 | All | Three steps without an owner | Named owner per process | Large, cheap | IMP-01 | Decision rights |
| GAP-11 | PRC-09 | Reports assembled by hand | KPI feed | Medium (KPI-09 3 days asserted) | Phase 09 | Data quality |
| GAP-12 | PRC-10 | Customer data in spreadsheets | Role-based access and audit | Medium | M-07 | Compliance |
| GAP-13 | PRC-11 | Training in own time; 6.8% can learn on shift | Paid training; co-design | Large | M-08 | Capacity, freeze |
| GAP-14 | PRC-12 | Carrier data not captured | Tracking returned | Unknown | IMP-13 | Carrier data access |

## 4. Gap-to-root-cause coverage

| Root cause | Gaps | Closed by |
|---|---|---|
| RC-01 Stock record | GAP-02, 03, 09 | IMP-08, 10, 11 |
| RC-02 Manual release | GAP-01 | IMP-02, 09 |
| RC-03 No owner | GAP-04, 10 | IMP-01, 04 |
| RC-04 Approvals | GAP-06, 07 | IMP-05, 06, 12 |
| RC-05 Returns | GAP-08 | IMP-03, 14 |
| RC-06 WH-02 | GAP-01 (partly) | IMP-15 |

Every root cause has at least one gap and one improvement.

## 5. Unclosed gaps

| Item | Why open |
|---|---|
| Carrier performance and out-of-region promise (odds ratio 2.58) | No process change addresses it; needs carrier data (GAP-14) |
| Targets for KPI-03, 04, 06, 07 | Beyond what the evidence supports |
| GAP-09 effect | H-09 untested |

> **Fictional case study.**
