# D08.06 — Dataverse Schema

`R360_P08_DataverseSchema_v1.0`
**Date:** 6 November 2026 · **Evidence type:** Design-only · **Owner:** Lead BA

> `[Applied knowledge: Ch 40 Dataverse · Tables and columns · Relationships · Common Data Model · Excel import via Power Query]`

> The schema is **derived by script from the Phase 04 model** (22 entities, 152 attributes), so the ERD, the SQL and this design agree. 21 tables and 141 columns are designed; nothing has been created in a tenant. The workbook `R360_P08_DataverseSchema_v1.0.xlsx` holds every table, column, choice, relationship and an import plan.

## 1. How the 22 D04 entities were treated
| Treatment | Entities | Reason |
|---|---|---|
| Created as tables (18) | location, product, stock_level, stock_movement, stock_count, customer_order, order_line, carrier, shipment, stock_transfer, exception_record, return_request, refund, supplier, purchase_request, approval, notification, audit_log | Needed by OPT-01 and OPT-02 stories |
| Native Dataverse (2) | app_user, role | Use the system user and security role tables (Entra sign-in, INT-13) |
| Deferred (2) | customer (US-41), customer_contact (FR-23, Should) | CR-02 defers the single customer record to OPT-03; personal contact data stays in the web platform (RULE-18, NFR-06) |
| Design additions (3) | setting, weekly_indicator, return_step | Settings as data (NFR-13); weekly indicators (US-33, 46); time-stamped return steps (US-32) |

The Common Data Model has standard tables such as Account, Contact and Product. The design **does not reuse them**: Retail360 tables are custom (`r360_` prefix) because the stock, exception and return concepts are specific, and a standard Contact would invite customer personal data into Dataverse (ADR-04). The standard `Product` table is the one real overlap; it was not chosen because it carries pricing and unit group structure that Retail360 does not use.

## 2. Tables
| Table | Display name | Source | Columns | Purpose |
|---|---|---|---|---|
| r360_product | Product | ENT-02 | 6 | A stock keeping unit sold or bought |
| r360_location | Location | ENT-03 | 5 | A store, warehouse or the online channel that holds or sells stock |
| r360_stock_level | StockLevel | ENT-04 | 6 | Current quantity of one product at one location |
| r360_stock_movement | StockMovement | ENT-05 | 9 | Every change to stock: sale, receipt, transfer, adjustment, return |
| r360_stock_count | StockCount | ENT-06 | 7 | A physical count compared with the system quantity |
| r360_customer_order | CustomerOrder | ENT-07 | 16 | A customer purchase in any channel |
| r360_order_line | OrderLine | ENT-08 | 6 | One product on an order |
| r360_carrier | Carrier | ENT-09 | 3 | A delivery carrier |
| r360_shipment | Shipment | ENT-10 | 6 | A parcel leaving a site for a customer |
| r360_stock_transfer | StockTransfer | ENT-11 | 9 | Movement of stock between two locations |
| r360_exception_record | ExceptionRecord | ENT-12 | 7 | A visible problem on an order (replaces the handwritten slip) |
| r360_return_request | ReturnRequest | ENT-13 | 10 | A customer request to return an item |
| r360_refund | Refund | ENT-14 | 5 | Money returned for a return |
| r360_supplier | Supplier | ENT-15 | 4 | A supplier of stock |
| r360_purchase_request | PurchaseRequest | ENT-16 | 9 | A request to buy stock |
| r360_approval | Approval | ENT-17 | 7 | A decision step on a purchase request |
| r360_notification | Notification | ENT-21 | 4 | A message sent to a customer |
| r360_audit_log | AuditLog | ENT-22 | 7 | Who changed what and when (M-07) |
| r360_setting | Setting | DC | 5 | Tier limits, clock limits, tolerances and refund limits as data, not code (NFR-13) |
| r360_weekly_indicator | WeeklyIndicator | DC | 6 | One row per indicator, site and week, written by a scheduled flow |
| r360_return_step | ReturnStep | DC | 4 | Time-stamped step of a return (requested, checked, decided, refunded) |

## 3. Naming and key rules
- Publisher prefix `r360_`; logical names lower case with underscores; display names in sentence case.
- Every table has a Dataverse GUID primary key. The D04 business identifier (`order_id`, `return_id`, `request_id`, `count_id`, `sku`, `location_id`) becomes a **text alternate key** so imports and flows can upsert without the GUID.
- Composite keys (stock_level: location and SKU) become one text key `r360_stock_key` = location, a pipe and SKU, written by the load flow. Whether a lookup pair can serve as an alternate key was not verified; the text key is the safe design.
- D04 `CHECK` lists (for example channel, order status, movement type) become **Choice** columns with the same values. The workbook lists them.
- Relationships are one-to-many lookups with restrict-delete behaviour; no user may delete anyway (D08.07).
- D04 timestamps become Date and time (user local in the app, stored in UTC): reports must state the time zone because three states are in use (SA, VIC and NSW).

## 4. Rules that cannot live in the schema
Dataverse columns cannot express VR-10, VR-11, VR-13 and VR-14 alone. They become business rules or flow checks (D08.11, F-02 and F-10). VR-19 (every order has a line) is a flow check after the order feed import, because order and line arrive separately.

## 5. Excel and Power Query import
See the workbook sheet *Import plan*: location list, product master, opening balance, order feed and carriers. The opening balance writes one ADJUSTMENT movement per row so the sum of movements equals the stock level from day one (RULE-11). Private stock sheets are imported once and retired (US-45).

## 6. Checks and limits
- Workbook checks: D04 entities = created + native + deferred (22); every lookup target exists; no customer personal data (only the supplier order email, a business contact).
- Not done: a trial import, a size test or delegation test. The only evidence is the design itself and the checks above.
- Volume risk: see D08.04 *Capacity estimate* (about 5.7 GB over three years on assumed volumes, against a quoted entitlement of 2 GB). The audit table is the largest part; RSK-32.


---
> **Fictional case study.** Retail360 is an invented retailer. All figures are synthetic; meetings, walkthroughs and sign-offs are simulated or role-played. No Microsoft tenant, Power Apps Studio or Dataverse environment was used: designs and prototypes are specifications and HTML mock-ups. AI use: see README, “How AI was used”.