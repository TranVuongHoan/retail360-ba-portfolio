# D04.04 — PHYSICAL DATA MODEL

`R360_P04_PhysicalDataModel_v1.0` · script: `sql/R360_P04_physical_schema.sql` · test: `sql/check_physical_model.py`
**Date:** 31 August 2026 · **Evidence type:** Actual (the schema runs and loads data) for the structure; target platform design is DESIGN-ONLY · **Owner:** Lead BA

> `[Applied knowledge: Ch 13 Physical data model · Data types, constraints, indexes · Referential integrity]`

---

## 1. What this is

The logical model (`D04.03`) turned into tables, column types, constraints and indexes. The script uses PostgreSQL-style types and runs unchanged in SQLite, which is how it was tested. No platform has been chosen (Phase 08 selects among the options; the project's low-code direction suggests a Dataverse-style store, which would map these tables to its own types).

## 2. Contents

| Item | Count |
|---|---|
| Tables | 22 |
| Columns | 152 |
| Primary keys | 22 (two composite) |
| Foreign keys | 35 |
| CHECK constraints (domains and ranges) | 17 plus 14 boolean checks |
| Indexes (explicit) | 9 |

## 3. Design choices

| Choice | Reason |
|---|---|
| Domain values enforced by `CHECK` | Fixes the non-standard labels found in Phase 02 (C-02, C-03) at entry rather than at cleaning |
| Timestamps stored without time zone, in local trading time | One country, one set of reports; revisit if sites are added elsewhere |
| Money as `NUMERIC(10,2)` | Avoids floating-point rounding in refunds and leakage |
| Foreign keys on, with no cascade deletes | Orders, returns and audit records are never silently removed |
| Explicit indexes | Cover the queries behind the KPIs: orders waiting for release, open approvals, open exceptions, stock by product and place, audit by entity |
| Audit in its own table | Keeps M-07 independent of any one module |

## 4. Volume estimate (per year)

| Table | Rows | Basis |
|---|---|---|
| customer_order | 180,000 | Per year (Phase 02 dataset) |
| order_line | 303,615 | Estimated at 1.69 lines per order |
| shipment | 140,876 | Delivered orders, a few split |
| stock_movement | about 600,000 | Estimate: sales, receipts, transfers, adjustments |
| stock_count | 5,980 | Dataset (sample counts) |
| return_request | 16,413 | Per year |
| refund | 16,413 | Per year, mostly one refund each |
| customer_contact | 28,612 | Per year |
| purchase_request | 1,250 | Per year |
| approval | 1,250 | One per request in dataset; up to three in To-Be |
| audit_log | about 1,000,000 | Estimate: about 5 changes per order |
| notification | about 200,000 | Estimate |

Even at several million rows a year this is a small database; performance is not the design driver, data quality is.

## 5. Test: Phase 02 clean data loaded into the schema

The cleaned Phase 02 tables were loaded into this schema and the validation rules (`D04.11`) were run as SQL.

| Table | Rows loaded |
|---|---|
| customer_order | 180,000 |
| return_request | 16,413 |
| refund | 16,413 |
| purchase_request | 1,250 |
| approval | 1,250 |
| customer_contact | 28,612 |
| stock_count | 5,980 |
| product | 3,526 |
| location | 15 |

| Rule | Check | Violations |
|---|---|---|
| VR-01 | Order id unique | 0 |
| VR-02 | Channel in the three standard labels | 0 |
| VR-03 | Delivery state standard (SA, VIC, NSW, Other) | 0 |
| VR-04 | Order value above zero | 0 |
| VR-05 | Category known (not Unknown) | 546 |
| VR-06 | Dispatch not before release | 0 |
| VR-07 | Delivered status has a delivery timestamp | 0 |
| VR-08 | Return decision not before request | 0 |
| VR-09 | Return id unique | 0 |
| VR-10 | Refund not above order value | 0 |
| VR-12 | Counted quantity not negative | 0 |
| VR-14 | Refund issued only after the standard check was done | 5,128 |
| VR-15 | Approval decision not before request and tier matches value | 0 |
| VR-15b | Approved request without decision timestamp | 0 |
| VR-16 | Expedited freight has a reason code | 331 |
| VR-19 | Every order has at least one line | 180,000 |
| VR-21 | Promised date not before order date | 0 |
| VR-22 | First response not before contact | 0 |
| FK | Orphan keys (return, contact, stock count to missing parent) | 0 |

### What the test shows

1. **The structure fits the data.** All 180,000 orders, 16,413 returns, 1,250 purchase requests, 28,612 contacts and 5,980 counts load with no key, type or referential error.
2. **The three real findings are visible as rule violations.** 5,128 refunds were issued without the standard check (VR-14); 331 expedited freight requests have no reason code (VR-16); 546 orders have an unknown category (VR-05). Phase 02 found these as business problems; the schema would now stop or flag them.
3. **VR-19 fails for all orders** because the dataset has no order lines. This is a limit of the synthetic data, not of the model.
4. Rules VR-01 to VR-04, 06 to 10, 12, 15, 21 and 22 have zero violations because Phase 02 cleaned them (rules C-01 to C-12).

## 6. Limits

SQLite tests syntax, keys, checks and queries, not PostgreSQL or Dataverse behaviour; row counts for movements, audit and notifications are estimates; security (roles, row-level access) is specified in the requirements and design phases, not in this script.

> **Fictional case study.**
