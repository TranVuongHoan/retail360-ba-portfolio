# D04.11 — DATA VALIDATION RULES

`R360_P04_DataValidationRules_v1.0`
**Date:** 2 September 2026 · **Evidence type:** Actual (rules run as SQL on 180,000 synthetic orders and related tables) · **Owner:** Lead BA

> `[Applied knowledge: Ch 13 Data validation · Integrity, domain, range, referential and business rules · Entry versus batch checking]`

---

## 1. Rule register

Type: D = domain, R = range, U = uniqueness, X = cross-field, B = business rule, F = referential. Where enforced: **DB** = constraint in the schema, **APP** = application, **BATCH** = scheduled check.

| ID | Rule | Type | Enforced | Table | Result on Phase 02 data |
|---|---|---|---|---|---|
| VR-01 | Order id unique | U | DB | customer_order | 0 |
| VR-02 | Channel is one of the three standard labels | D | DB | order, return | 0 |
| VR-03 | Delivery state in SA, VIC, NSW, Other | D | DB | order | 0 |
| VR-04 | Order value above zero | R | DB | order, line | 0 |
| VR-05 | Category is known (not Unknown) | D | APP | order, product | **546** |
| VR-06 | Dispatch not before release | X | DB | order, shipment | 0 |
| VR-07 | Delivered status needs a delivery timestamp | X | DB | order | 0 |
| VR-08 | Return decision not before request | X | DB | return | 0 |
| VR-09 | Return id unique | U | DB | return | 0 |
| VR-10 | Refund not above order value | B | APP | refund | 0 |
| VR-11 | Reserved quantity not above on hand | B | APP | stock_level | not testable (no stock table) |
| VR-12 | Counted quantity not negative | R | DB | stock_count | 0 |
| VR-13 | Stock movement signed by type (sale negative, receipt positive) | B | APP | stock_movement | not testable (new) |
| VR-14 | Refund issued only after the standard check | B | APP | return, refund | **5,128** |
| VR-15 | Approval decided after request; tier matches value | X | APP | approval | 0 |
| VR-15b | Approved request has a decision timestamp | X | DB | approval | 0 |
| VR-16 | Expedited freight has a reason code | B | APP | purchase_request | **331** |
| VR-17 | Customer email unique and well formed | U | APP | customer | not testable (new) |
| VR-18 | Satisfaction score between 1 and 5 | R | DB | customer_contact | not tested |
| VR-19 | Every order has at least one line | B | APP / BATCH | order | **180,000** (no lines in dataset) |
| VR-20 | Transfer origin and destination differ | X | DB | stock_transfer | not testable (new) |
| VR-21 | Promised date not before order date | X | DB | order | 0 |
| VR-22 | First response not before contact | X | DB | customer_contact | 0 |
| FK | No orphan keys | F | DB | all | 0 |

22 numbered rules (plus VR-15b and an orphan-key check). 17 numbered rules ran on data; 5 (VR-11, 13, 17, 18, 20) could not be tested because the dataset lacks those tables or fields.

## 2. Findings that matter

| Rule | Business meaning | Link |
|---|---|---|
| VR-14 | About 31% of refunds had no standard check; leak 6.55% without versus 1.39% with | BP-05, PRC-04 |
| VR-16 | Expedited freight (26.5%) cannot be explained for 331 requests | BP-03 |
| VR-05 | 546 orders (0.3%) cannot be analysed by category | cleaning C-06 |
| VR-19 | Not a data defect; a missing source that blocks basket analysis | design gap |

## 3. Where to check: entry, application or batch

| Layer | Use for | Why |
|---|---|---|
| Database constraint | Domains, ranges, uniqueness, simple cross-field | Cannot be bypassed |
| Application | Business rules that need other records (VR-10, VR-14, VR-15) | Needs workflow context and a clear message to the user |
| Batch / monitoring | Rules that cannot be enforced per row (VR-19, drift) | Weekly report to the data steward |

## 4. Handling

Rejected on entry with a message (not silently corrected): DB and APP rules. Flagged for the steward: BATCH rules. Each failed rule writes to the audit log with rule id, record and user.

## 5. Limits

Results are on synthetic data built to carry known defects; rates are not real-world estimates. SQLite was used for the run.

> **Fictional case study.**
