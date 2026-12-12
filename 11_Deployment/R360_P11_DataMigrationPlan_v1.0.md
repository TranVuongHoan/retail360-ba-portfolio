# D11.03 — Data Migration Plan

`R360_P11_DataMigrationPlan_v1.0`
**Date:** 11 December 2026 · **Evidence type:** Actual (rehearsal 1) with Design-only plan · **Owner:** Lead BA

> `[Applied knowledge: Ch 29 Data migration · Data mapping · Reconciliation · Rehearsal · Data quality rules]`

---

> What data goes into the new stock record, from where, in what order, and how we will know it arrived correctly. Rehearsal 1 was run today on the FY2026 synthetic files; its results are in section 6 and in D11.04. A real load needs a build, a real opening count and the POS feed.

## 1. Principle
The shared stock record starts from a **physical count**, not from the old system's quantity (US-02). Open work (orders, purchase requests, returns) is carried over so that nothing in flight is lost. **History is not loaded** into the operational tables: the capacity estimate (5.67 GB over three years against a 2 GB quota, ISS-17, RSK-32) does not allow it, and reporting already holds history in the Power BI model (D09.07). This is decision DEC-15, proposed.

## 2. Scope
| Data | Source | Target (D08.06) | Load | In scope |
|---|---|---|---|---|
| Sites (12 stores, 2 warehouses, online) | Location list | r360_location | Once, before the pilot | Yes: 15 rows |
| Products (SKUs) | POS product master export (INT-08) | r360_product | Once, then hourly with the export (US-07) | Yes: 5,000 SKUs in the files |
| Opening stock by site | Physical count (US-02) | r360_stock_level and r360_stock_movement | Per site on its go-live, after the count | Yes |
| Open orders, plus closed orders that open work refers to | POS and web feed (INT-08) | r360_customer_order, r360_order_line | At cutover, then live feed | Yes: 1,374 open and 62 referenced in the rehearsal |
| Open purchase requests | Procurement sheets and e-mail | r360_purchase_request, r360_approval | At cutover | Yes: 11 in the rehearsal |
| Open returns | Customer Service log | r360_return_request | At cutover | Yes: 62 in the rehearsal |
| Carriers, settings, roles | Administrator | r360_carrier, r360_setting, security roles | By hand with a checklist | Yes |
| Order, return and request history | Clean files, POS | Power BI model only | Not loaded to Dataverse | No (DEC-15) |
| Customer personal data | Web platform | — | Not copied (RULE-18, NFR-06) | No |
| Chatbot data | — | — | — | No (deferred, CR-02) |


## 3. Approach
1. **Load in dependency order:** sites, products, carriers and settings, users and roles, opening stock, open orders, open requests, open returns.
2. **Use dataflows** (Power Query) for sites, products and orders, and a one-off dataflow for the opening balance (D08.06 import plan). Every load writes a reject list.
3. **Opening stock writes a movement for each row** (type ADJUSTMENT, reason OPENING), so that the sum of movements equals the stock level from day one (RULE-11, RULE-15).
4. **Per-site loading:** each site is loaded when it goes live. Product and site tables are loaded once at the pilot.
5. **Freeze at the source** during the count window: no manual stock changes after the count closes; sales keep flowing from the POS and the feed picks them up after the load.

## 4. Data quality rules applied at load
| Rule | Check | Action on failure |
|---|---|---|
| VR-11, RULE-11 | Quantity is a whole number, not blank or negative | Reject to list; recount the line |
| Master match | SKU and site exist in the product and site tables | Reject to list; add to master or correct |
| Unique key | One opening line per site and SKU | Keep the latest, report the rest |
| VR-05, RULE-16 | Order has a known category | Fix list to Customer Service before load |
| VR-07, RULE-17 | Delivered orders have a delivery time (open orders are not delivered) | Fix list |
| VR-04, VR-15 | Order and request values positive | Reject to list |
| RULE-18 | No personal data columns | Stop the load |
| Foreign keys | A return points to an order that is in Dataverse | Load the order or hold the return |


## 5. Reconciliation
Control totals are taken from the source and the target and compared before the load is accepted (workbook D11.04):
- Row counts per entity: source = rejected + loaded.
- Opening stock: sum of quantity and sum of movements per site, and the counted figure signed by the site (stock level = movements = count sheet).
- Open orders: count and value against the POS extract at the cut time.
- A difference other than zero, or any unexplained reject, stops the cutover (D11.05).

## 6. Rehearsal 1 (11 December 2026, on the FY2026 synthetic files)
| Entity | Source rows | Rejected | Loaded | Result |
|---|---|---|---|---|
| Sites | 15 | 0 | 15 | Agrees |
| Products | 5,000 | 0 | 5,000 | Agrees; one category and class per SKU |
| Opening stock lines (latest per site and SKU) | 5,604 | 0 | 5,604 | Agrees; 376 older lines superseded; quantity 114,949; 29 zero-quantity lines |
| Opening movements | 5,604 | 0 | 5,604 | Sum of movements equals stock level at all 14 sites |
| Open orders at 30 Jun 2026 | 1,374 | 0 | 1,374 | AUD 135,038; 4 have category Unknown and would fail VR-05 (fix list) |
| Closed orders referred to by open returns | 62 | 0 | 62 | Must be loaded so that the link holds |
| Open purchase requests | 11 | 0 | 11 | Agrees |
| Open returns | 62 | 0 | 62 | Loads only with the orders above |


The control totals agree because, in the rehearsal, the opening quantity is copied into each movement; that check has real value only at the real load, where movements are written by the loader. The tests that told us something were the reject-path test and the mapping check.

**Reject-path test.** Five faults (a blank quantity, a negative quantity, an unknown SKU, an unknown site and a duplicate line) were placed in a copy of 201 opening lines: 5 of 5 were rejected and 196 were loaded.

**What rehearsal 1 found.**
- 6 required columns in Dataverse have **no source in the files**: product name, the four order-line fields (line number, SKU, quantity, unit price) and the urgent flag on purchase requests. The files give only a count of lines per order. These come from the POS and web feed (INT-08) and must be proved in rehearsal 2. Without order lines the reserved quantity cannot be set, so Wave 1 cannot be released against stock correctly until the feed is proved.
- The history has 546 orders with category Unknown and 1,141 without a delivery time (ISS-25). Because history is not loaded, only 4 open orders are affected in this rehearsal; this is the reason for DEC-15.
- **None of the 62 open returns refers to an open order**: all 62 refer to older orders. Because history is not loaded (DEC-15), those 62 orders must be loaded with the returns, or the return cannot point to its order (the same applies to open exceptions). The rule is therefore: load open orders and every order that open work refers to.
- The requester on a purchase request is a unit name, not a person; open requests need a named requester to route approvals.
- The opening count file covers 5,604 site and SKU lines, about 8% of the possible 70,000 combinations (5,000 SKUs at 14 sites). A real opening count must cover every SKU that is on the shelf.

**What rehearsal 1 does not show.** It was run in Python on files, not in Dataverse with a dataflow; load times, API limits, lookups and security were not tested. The count figures are an existing count file standing in for a physical count.

## 7. Plan for rehearsals
| Rehearsal | When | Where | Content | Exit |
|---|---|---|---|---|
| 1 | 11 Dec 2026 | Files, Python | Mapping, rules, control totals | Done; gaps in D11.04 |
| 2 | Feb 2027 | ENV-02 (DEP-15) | Real dataflows, POS feed sample, all roles, DS-06 | No gap in required columns; all control totals agree |
| 3 Mock cutover | Early Mar 2027 | ENV-02 reset | Timed run of the cutover script (D11.05) including a rollback | Duration known; no difference at reconciliation |


## 8. Decisions and owners
| Item | Owner | Needed by |
|---|---|---|
| DEC-15 (proposed): no history in Dataverse; open work and opening balance only | ST-02 Sponsor, ST-12 IT Manager | Before rehearsal 2 |
| Who runs the opening count at each site, and when (US-02 open question) | ST-08 Craig Mulholland; site managers | Feb 2027 |
| Where order lines and product names come from (INT-08 sample) | ST-12 IT Manager | Before rehearsal 2 |
| Named requester for open purchase requests | Procurement manager | Before cutover |
| Fix list for orders with Unknown category | Customer Service manager | Before cutover |


## 9. Risks
| Risk | Response |
|---|---|
| Count not finished in the window | WH-01 first; stores may start one day later; see D11.05 |
| Stock moves between the count and the load | Freeze manual changes; load deltas from the feed |
| Order lines missing | Feed sample proved in rehearsal 2; no pilot without it |
| Capacity above the quota | History stays out; check usage after each wave |
| Personal data copied by mistake | RULE-18 check stops the load |


---
> **Fictional case study.** Retail360 is an invented retailer. All figures are synthetic; meetings, rehearsals, go/no-go decisions and sign-offs are simulated, role-played or not yet held. AI use: see README, “How AI was used”.
