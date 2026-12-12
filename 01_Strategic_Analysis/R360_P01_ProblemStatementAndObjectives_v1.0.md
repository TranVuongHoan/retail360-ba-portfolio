# D01.06 — PROBLEM STATEMENT AND BUSINESS OBJECTIVES

`R360_P01_ProblemStatementAndObjectives_v1.0`
**Date:** 14 July 2026 · **Evidence type:** Actual analysis · **Owner:** Lead BA

> `[Applied knowledge: Ch 3 Problem definition and root-cause thinking · Ch 4 Business objectives (SMART) · Ch 5 Critical success factors]`

---

## 1. Problem statement

**Retail360's stock, order and customer information is held in disconnected tools and updated by hand. As a result, customers are promised stock that is not there, orders are released slowly and shipped with errors, and managers decide on figures that are days old and not trusted. Over two years revenue rose 20.6% while net profit before tax fell 55.4%, and cash cover fell to 20.3 days. The project must restore a trusted, shared view of stock and orders without disrupting the peak trading period.**

Source facts: `D01.03` §2, §4, §6; `D01.01` §5.

---

## 2. The ten business problems

| ID | Problem | Visible symptom | Primary stakeholder |
|---|---|---|---|
| BP-01 | Inventory data is not synchronised across stores, warehouses and the website | Overselling and stockouts | `ST-08` |
| BP-02 | Order processing is largely manual | Late deliveries and wrong orders | `ST-08` |
| BP-03 | Purchase approval runs through email | Slow replenishment | `ST-09` |
| BP-04 | Customer data is scattered across systems | Transaction history is hard to follow | `ST-05` |
| BP-05 | The returns process is inconsistent | Complaints and losses | `ST-10` |
| BP-06 | Management reports are built by hand in Excel | Slow decisions | `ST-03` |
| BP-07 | No role-based permissions and no audit trail | Security and control risk | `ST-16` |
| BP-08 | Customer service is overloaded | Long response times | `ST-10` |
| BP-09 | Each store works differently | Uneven service quality | `ST-07` |
| BP-10 | Staff resist changes to the systems | Implementation and adoption risk | `ST-17` |

### 2.1 Root-cause grouping (hypothesis, tested in Phase 02)

```mermaid
flowchart TB
    R1["R1  No single stock record<br/>(Excel + nightly file)"] --> BP01["BP-01"]
    R1 --> BP04["BP-04"]
    R2["R2  No workflow engine<br/>(email and manual release)"] --> BP02["BP-02"]
    R2 --> BP03["BP-03"]
    R2 --> BP05["BP-05"]
    R3["R3  No reporting layer<br/>(rebuilt by hand)"] --> BP06["BP-06"]
    R4["R4  No access control<br/>or audit trail"] --> BP07["BP-07"]
    R5["R5  No standard way of working<br/>and past change experience"] --> BP09["BP-09"]
    R5 --> BP10["BP-10"]
    BP01 --> BP08["BP-08<br/>(effect: contact volume)"]
    BP02 --> BP08
```

BP-08 is largely an **effect** of BP-01 and BP-02: customers contact the service team to ask where their order is or why an item is unavailable. This is a hypothesis; Phase 02 tests it through contact-reason analysis.

---

## 3. Business objectives

All objectives are SMART. "Full rollout" means all in-scope modules live in all 12 stores and both warehouses. Baselines are **management assertions** until Phase 02 verifies them.

| ID | Objective | Problems | CSF |
|---|---|---|---|
| BO-01 | Make stock records trustworthy in every channel: inventory accuracy at or above 98% and stockout rate at or below 5%, within 6 months of full rollout | BP-01 | CSF-01, CSF-03 |
| BO-02 | Fulfil orders faster and right first time: order processing at or below 4 hours, on-time delivery at or above 95%, order error rate at or below 2%, within 6 months of full rollout | BP-02 | CSF-02 |
| BO-03 | Replenish stock before it runs out: purchase approval at or below 8 hours | BP-03 | CSF-03 |
| BO-04 | Give customers one consistent experience: satisfaction at or above 90%, first response at or below 2 hours, every return handled on one standard process | BP-04, BP-05, BP-08 | CSF-04 |
| BO-05 | Give managers the same trusted numbers quickly and with control: management pack in 30 minutes; every stock, price and refund change traceable to a user | BP-06, BP-07 | CSF-05 |
| BO-06 | Make one way of working stick: 90% of in-scope users active each week and all 12 stores passing the same standard checklist | BP-09, BP-10 | CSF-06 |

### Coverage check

Every business problem BP-01 to BP-10 maps to at least one objective; every objective maps to at least one critical success factor (`D01.07`). See the Coverage-Check sheet in the CSF-KPI workbook.

---

## 4. What the objectives deliberately exclude

| Excluded | Reason |
|---|---|
| A revenue growth target | The project fixes reliability; growth is a possible consequence, not a promise |
| A headcount reduction target | Time released is redeployed (`D05` separates cash from time); the project is not a redundancy programme |
| Replacing the accounting or payroll systems | Out of scope (`D01.10`) |

---

## 5. Hand-off

| To | What |
|---|---|
| `D01.07` | KPI definitions and baselines for each objective |
| `D02` | Hypotheses to test: R1 to R5, the BP-08 effect, H-01 |
| `D05` | Objectives become the benefit categories in the business case |

> **Fictional case study.** Figures are invented and consistent with `D01.03`.
