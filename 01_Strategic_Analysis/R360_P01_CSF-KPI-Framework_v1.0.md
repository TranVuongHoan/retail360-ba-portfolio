# D01.07 — CRITICAL SUCCESS FACTORS AND KPI FRAMEWORK

`R360_P01_CSF-KPI-Framework_v1.0` · companion workbook: `R360_P01_CSF-KPI-Framework_v1.0.xlsx`
**Date:** 14 July 2026 · **Evidence type:** Actual (framework); baselines are **asserted** · **Owner:** Lead BA

> `[Applied knowledge: Ch 4 SMART objectives · Ch 5 Critical success factors and KPIs]`

---

## 1. Purpose and the chain

Success must be measurable before the project starts, otherwise it will be declared on opinion at the end. The framework links each business problem to an objective, each objective to the factors that must go right, and each factor to measures.

```mermaid
flowchart LR
    BP["BP-01 to BP-10<br/>Business problems"] --> BO["BO-01 to BO-06<br/>Objectives"]
    BO --> CSF["CSF-01 to CSF-06<br/>Critical success factors"]
    CSF --> KPI["KPI-01 to KPI-13<br/>Measures"]
```

---

## 2. Critical success factors

| ID | Critical success factor | Objective | KPIs |
|---|---|---|---|
| CSF-01 | One trusted view of stock across stores, warehouses and the website | BO-01 | KPI-01, KPI-02 |
| CSF-02 | Orders are released, picked and delivered quickly and right first time | BO-02 | KPI-03, KPI-04, KPI-05 |
| CSF-03 | Replenishment decisions are made early enough to keep sellable stock | BO-01, BO-03 | KPI-06, KPI-02 |
| CSF-04 | Customers get fast, consistent answers and fair, consistent returns handling | BO-04 | KPI-07, KPI-08, KPI-11 |
| CSF-05 | Managers see the same numbers at the same time, with control over who changes what | BO-05 | KPI-09, KPI-12 |
| CSF-06 | Staff adopt the new way of working and every store follows one standard | BO-06 | KPI-10, KPI-13 |

---

## 3. KPI catalogue

KPI-01 to KPI-10 come from the approved plan. KPI-11 to KPI-13 are **proposed by the BA** to cover objectives that the ten plan KPIs do not measure (returns, audit trail, store consistency); their targets are proposals for the Steering Committee to confirm.

| ID | KPI | Baseline | Target | Direction | Baseline status | Owner |
|---|---|---|---|---|---|---|
| KPI-01 | Inventory Accuracy | 82% | 98% | Higher | Asserted | ST-08 |
| KPI-02 | Stockout Rate | 15% | 5% | Lower | Asserted | ST-09 |
| KPI-03 | Order Processing Time | 24 hours | 4 hours | Lower | Asserted | ST-08 |
| KPI-04 | On-time Delivery | 76% | 95% | Higher | Asserted | ST-08 |
| KPI-05 | Order Error Rate | 8% | 2% | Lower | Asserted | ST-08 |
| KPI-06 | Purchase Approval Time | 48 hours | 8 hours | Lower | Asserted | ST-09 |
| KPI-07 | Customer Satisfaction | 68% | 90% | Higher | Asserted | ST-10 |
| KPI-08 | Customer First Response Time | 12 hours | 2 hours | Lower | Asserted | ST-10 |
| KPI-09 | Management Reporting Time | 3 days | 30 minutes | Lower | Asserted | ST-03 |
| KPI-10 | System Adoption Rate | none | 90% | Higher | New measure | ST-05 |
| KPI-11 | Return and Refund Cycle Time | not measured | 72 hours (proposed) | Lower | Not measured | ST-10 |
| KPI-12 | Audit-trail Coverage | not measured | 100% | Higher | Not measured | ST-16 |
| KPI-13 | Store Process Consistency | not measured | 100% of stores | Higher | Not measured | ST-07 |

Full definitions, units, frequency, data sources, baseline sources and the SMART check are in the workbook (`KPI-Catalogue` and `SMART-Check` sheets).

### Baseline status: what "Asserted" means

| Status | Meaning | Count |
|---|---|---|
| Asserted | A figure from a manager, sample or tally; not independently verified | 9 |
| New measure | The system does not exist yet, so no baseline is possible | 1 |
| Not measured | Nothing records it today; a baseline must be created | 3 |

**Rule for the rest of the project.** No benefit is calculated, and no target is called achievable, from an asserted baseline. Phase 02 builds a dataset and re-measures KPI-01 to KPI-09 where the data allows. Where the evidence differs from the assertion, the evidence replaces it and the change is logged.

---

## 4. Known measurement weaknesses

| KPI | Weakness | Handling |
|---|---|---|
| KPI-01 | Baseline comes from counts at only three stores | Re-count a stratified sample in Phase 02 |
| KPI-04 | The promised date is set by the website and may not match what the warehouse committed | Define "promised date" before measuring |
| KPI-05 | Built from a mailbox tally, so it counts only errors customers report | Add warehouse returns and re-pick records |
| KPI-07 | Response rate is not recorded | Report response rate beside the score |
| KPI-09 | 30 minutes is a target for the pack, not for the underlying data refresh | Define "pack" scope in `D06` |
| KPI-11 to KPI-13 | No data exists | Create the measure at pilot go-live |

---

## 5. Coverage check

| Check | Result |
|---|---|
| Every BP maps to at least one BO | Pass (10 of 10) |
| Every BO maps to at least one CSF | Pass (6 of 6) |
| Every CSF has at least two KPIs | Pass (6 of 6) |
| Every KPI has an owner, a definition and a data source | Pass (13 of 13) |

> **Fictional case study.** Baselines and targets come from the scenario plan; KPI-11 to KPI-13 are proposed by the BA.
