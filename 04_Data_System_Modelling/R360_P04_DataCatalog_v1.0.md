# D04.10 — DATA CATALOG

`R360_P04_DataCatalog_v1.0`
**Date:** 2 September 2026 · **Evidence type:** Mixed — source systems from the investigation (simulated), quality figures Actual from synthetic data · **Owner:** Lead BA

> `[Applied knowledge: Ch 13 Data catalogue · Sources, ownership, stewardship, lineage, quality]`

A catalog says **where data lives, who looks after it, how fresh and how good it is.** The dictionary says what a field means.

---

## 1. Data sources (DS)

| ID | Source | Content | Owner | Steward | Refresh | Used for | Sensitivity |
|---|---|---|---|---|---|---|---|
| DS-01 | Web platform order export | Online orders | ST-05 Aisha Karim | Order analyst | Daily | Orders, customer, KPI-01 | Personal (customer) |
| DS-02 | Store POS | In-store and assisted sales | ST-07 store managers | Store admin | End of day | Orders, stock sales | Low |
| DS-03 | Excel stock sheets (one per site) | Stock levels | ST-08 Craig Mulholland | Site stock controller | Manual, irregular | Stock level | Low |
| DS-04 | Cycle count sheets | Counted quantity | ST-08 | Site stock controller | Weekly sample | Stock count, accuracy 80.3% | Low |
| DS-05 | Carrier portal | Dispatch and tracking | ST-08 | Dispatch lead | Real time | Shipment | Low |
| DS-06 | Returns log | Returns, refunds, check flag | ST-10 Sophie Kowalski | Service lead | Daily | Return, refund | Personal |
| DS-07 | Service contact log | Contacts and response times | ST-10 | Service lead | Daily | Customer contact, KPI-10 | Personal |
| DS-08 | Purchase requests (email and form) | Requests and approvals | ST-09 Hamza Qureshi | Procurement analyst | Weekly | Purchase request, approval | Low |
| DS-09 | Finance system | Ledger | ST-03 Priya Raman | Finance analyst | Monthly | Reconciliation only (out of scope) | Financial |
| DS-10 | Identity directory | Staff accounts | ST-12 Vikram Desai | IT admin | On change | App user, role | Personal (staff) |

## 2. Lineage (As-Is to To-Be)

| Target table | As-Is source | To-Be source | Transformation |
|---|---|---|---|
| customer_order | DS-01, DS-02 | Operational store | Standardise channel, state, category (Phase 02 rules) |
| stock_level | DS-03 | Operational store | Opening balance from a physical count |
| stock_count | DS-04 | Staff app | Direct entry |
| return_request, refund | DS-06 | Staff app | Check flag becomes mandatory |
| customer_contact | DS-07 | Service tool | Link to order |
| purchase_request, approval | DS-08 | Staff app | Tier by value |
| customer, order_line, stock_movement, exception_record, notification, audit_log | none today | New | Created by the system |

## 3. Quality summary (Phase 02 baseline plus the schema test, D04.04)

| Source | Issue | Evidence |
|---|---|---|
| DS-01 | 546 orders with unknown category | VR-05 |
| DS-03 | Stock overstated on 12.6% of lines; counts accurate 80.3% | Phase 02 |
| DS-06 | 5,128 refunds without the standard check (about 31%) | VR-14 |
| DS-08 | 331 expedited freight requests without a reason | VR-16 |
| DS-01 | No order-line detail in the data supplied | VR-19 |
| DS-07 | No match to customer id (no customer table) | design gap, D04.03 |

## 4. Roles

| Role | Duty |
|---|---|
| Data owner (stakeholder in the table) | Accountable for definitions, access and quality of the entity |
| Data steward (operational lead) | Fixes errors, applies the rules, signs the monthly check |
| Data custodian (IT, ST-12) | Backup, access, retention |
| Security (ST-16) | Personal data policy, access review |

## 5. Retention and privacy (design position)

Customer, contact and refund data are personal information under the Australian Privacy Principles; the design keeps a purpose flag per attribute (6 flagged) and proposes a retention period to be decided with Legal in a later phase. No real personal data exists in this case study.

> **Fictional case study.**
