# D04.01 — ENTITY AND RELATIONSHIP INVENTORY

`R360_P04_EntityRelationshipInventory_v1.0`
**Date:** 28 August 2026 · **Evidence type:** Actual (authored from Phase 02 and 03 text) · **Owner:** Lead BA

> `[Applied knowledge: Ch 13 Noun–verb technique · Entity identification · Relationship and cardinality discovery]`

---

## 1. Method: noun–verb technique

Read the evidence already collected (interviews, protocol analysis, process models, the cleaned dataset's table headers). **Nouns** that the business keeps track of are candidate **entities**; **verbs** that connect two nouns are candidate **relationships**. Each candidate is then tested:

| Test | Question |
|---|---|
| Identity | Can one instance be told apart from another (does it need a key)? |
| Persistence | Must the business remember it after the transaction? |
| Attributes | Does it have properties of its own? |
| Not a system | Is it a thing the business tracks, rather than a tool (Excel, portal)? |

## 2. Source sentences and what they yield

| # | Source sentence (paraphrased) | Nouns | Verbs |
|---|---|---|---|
| 1 | A customer places an online order that contains several items | Customer, Order, Item (Order line), Product | places, contains |
| 2 | The warehouse releases the order, picks it and hands a parcel to a carrier | Warehouse (Location), Parcel (Shipment), Carrier | releases, picks, hands |
| 3 | If the item is not on the shelf, someone emails the other warehouse for a transfer | Item, Transfer, Location | emails, transfers |
| 4 | A handwritten slip says the order is partial | Slip (Exception) | writes, flags |
| 5 | The stock sheet says two, the shelf has none | Stock sheet (Stock level), Shelf (Location) | says, counts |
| 6 | Cycle counts compare the system quantity with the count | Count, Quantity | compares, adjusts |
| 7 | A customer asks to return an item and the agent decides the refund | Return request, Refund, Agent (User) | requests, decides, refunds |
| 8 | A purchase request goes to the approver by email | Purchase request, Approver, Supplier | requests, approves, supplies |
| 9 | The customer contacts Customer Service about an order | Contact, Order | contacts, concerns |
| 10 | The customer is told of a shortfall | Notification | notifies |
| 11 | Every change must be traceable | Audit record, User, Role | changes, grants |

## 3. Candidate nouns: kept and rejected

| Candidate | Decision | Reason |
|---|---|---|
| Customer | **Keep** ENT-01 | Identity, persistent; today only fragments exist (BP-04) |
| Product | **Keep** ENT-02 | |
| Location (store, warehouse, online) | **Keep** ENT-03 | One entity with a type, because stock and orders treat them alike |
| Stock level | **Keep** ENT-04 | Association of product and location |
| Stock movement | **Keep** ENT-05 | Without it the record cannot be reconciled |
| Stock count | **Keep** ENT-06 | Exists in the dataset |
| Order | **Keep** ENT-07 | |
| Order line | **Keep** ENT-08 | An order has many items |
| Carrier, Shipment | **Keep** ENT-09, 10 | A shipment has its own tracking and dates |
| Stock transfer | **Keep** ENT-11 | Today an email |
| Exception | **Keep** ENT-12 | Today a handwritten slip |
| Return request, Refund | **Keep** ENT-13, 14 | A refund can be partial or multiple |
| Supplier | **Keep** ENT-15 | |
| Purchase request, Approval | **Keep** ENT-16, 17 | An approval is a step with its own timing (KPI-06) |
| Customer contact | **Keep** ENT-18 | |
| User, Role | **Keep** ENT-19, 20 | From `D02.14` |
| Notification | **Keep** ENT-21 | Needed for STO-02 |
| Audit log | **Keep** ENT-22 | M-07 |
| Excel stock sheet, carrier portal, web platform | Reject | Systems, not data the business tracks; they appear in the catalog (`D04.10`) |
| Batch (9am and 2pm release) | Reject | An event or attribute of release, not an entity |
| Warehouse supervisor, store manager, agent | Reject as entities | Roles of a User |
| Promotion week, peak period | Reject | Attribute of an order (`promo_week`) or a date calendar |
| Pick list | Defer | A view of released orders; not stored separately in this phase |
| Purchase order line, supplier invoice | Out of scope | Accounting is an export only (scope exclusion) |

**Result: 22 entities.**

## 4. Relationship inventory (28)

| # | Entity A | Relationship | Entity B | A to B | B to A | Foreign key |
|---|---|---|---|---|---|---|
| REL-01 | Customer | places | CustomerOrder | one | zero or many | order.customer_id (nullable, guest checkout) |
| REL-02 | CustomerOrder | contains | OrderLine | one | one or many | |
| REL-03 | Product | appears on | OrderLine | one | zero or many | |
| REL-04 | Location | fulfils | CustomerOrder | one | zero or many | |
| REL-05 | CustomerOrder | ships as | Shipment | one | zero or many | split shipments |
| REL-06 | Carrier | carries | Shipment | one | zero or many | |
| REL-07 | Location | holds | StockLevel | one | zero or many | |
| REL-08 | Product | stocked as | StockLevel | one | zero or many | |
| REL-09 | Location | records | StockMovement | one | zero or many | |
| REL-10 | Product | moves in | StockMovement | one | zero or many | |
| REL-11 | Location | counts | StockCount | one | zero or many | |
| REL-12 | Product | counted in | StockCount | one | zero or many | |
| REL-13 | Location | sends | StockTransfer | one | zero or many | from |
| REL-14 | Location | receives | StockTransfer | one | zero or many | to |
| REL-15 | CustomerOrder | raises | ExceptionRecord | one | zero or many | |
| REL-16 | CustomerOrder | leads to | ReturnRequest | one | zero or many | |
| REL-17 | ReturnRequest | results in | Refund | one | zero or many | partial refunds |
| REL-18 | Supplier | supplies via | PurchaseRequest | one | zero or many | |
| REL-19 | PurchaseRequest | needs | Approval | one | one or many | tiers |
| REL-20 | Customer | makes | CustomerContact | one | zero or many | |
| REL-21 | CustomerOrder | prompts | CustomerContact | one | zero or many | |
| REL-22 | CustomerOrder | triggers | Notification | one | zero or many | |
| REL-23 | Role | grants | AppUser | one | zero or many | |
| REL-24 | AppUser | performs | AuditLog | one | zero or many | |
| REL-25 | AppUser | requests | PurchaseRequest | one | zero or many | |
| REL-26 | AppUser | approves | Approval | one | zero or many | |
| REL-27 | AppUser | handles | CustomerContact | one | zero or many | |
| REL-28 | AppUser | decides | ReturnRequest | one | zero or many | |

## 5. Link to earlier work

| Entity group | Problem and process |
|---|---|
| Stock (04, 05, 06, 11) | BP-01; PRC-06, 07, 08; RC-01 |
| Order (07, 08, 09, 10, 12, 21) | BP-02, BP-08; PRC-01 |
| Return (13, 14) | BP-05; PRC-04 |
| Purchase (15, 16, 17) | BP-03; PRC-03 |
| Customer (01, 18) | BP-04, BP-08; PRC-05 |
| Access and audit (19, 20, 22) | BP-07; PRC-10 |

## 6. Limits

The inventory comes from simulated interviews and a synthetic dataset; the dataset has no customer table, no order lines and no stock movements, so ENT-01, 05, 08, 12, 21 and 22 are new designs, not extracts. Attributes will be validated against real data sources in Phase 08.

> **Fictional case study.**
