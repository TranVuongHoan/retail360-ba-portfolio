# D03.03 — BUSINESS PROCESS INVENTORY

`R360_P03_ProcessInventory_v1.0`
**Date:** 19 August 2026 · **Evidence type:** Actual (authored, built on D02 evidence) · **Owner:** Lead BA

> `[Applied knowledge: Ch 11 Core and supporting processes · Inputs, outputs, events, tasks and decisions · Process ownership]`

---

## 1. Classification rule

- **Core process:** directly creates or delivers value to a customer; if it stops, customers feel it within a day.
- **Supporting process:** keeps core processes running; failure shows up later.

Twelve processes were identified from the consensus BAM (`D03.02`). Process IDs `PRC-01` to `PRC-12` are frozen for later phases.

## 2. Inventory

| ID | Process | Class | BAM link | Problem | Owner today | Annual volume | Phase 02 measure |
|---|---|---|---|---|---|---|---|
| PRC-01 | Online order to delivery | Core | BAM-09, 10, 13 | BP-02 | **None** (AS-02) | 180,000 orders | 24.8% late; 7.8% error; 2.17% cancelled |
| PRC-02 | Store-assisted order and click and collect | Core | BAM-09, 10, 13 | BP-02, BP-09 | Store managers (12 owners) | 48.1% of orders | Store-assisted error 11.3% |
| PRC-03 | Purchase request and approval | Core | BAM-02, 12, 20 | BP-03 | Procurement Manager (approval at CFO or COO) | 1,250 requests | 58.8 h; expedited 26.5% |
| PRC-04 | Returns and refunds | Core | BAM-14 | BP-05 | **Three units** (AS-08, AS-09) | 16,413 returns | Cycle 87.6 h; leak 3.0% |
| PRC-05 | Customer enquiry and resolution | Core | BAM-15, 16 | BP-08 | Customer Service Manager (no ownership of cause) | 28,612 contacts | 34.4% "where is my order" |
| PRC-06 | Stock count and adjustment | Core | BAM-04, 18 | BP-01 | Warehouse Manager and store managers | Weekly snapshots | Accuracy 80.3% |
| PRC-07 | Inter-site stock transfer | Supporting | BAM-11 | BP-01 | **None** | Not recorded | By email, no status |
| PRC-08 | Receiving and putaway | Supporting | BAM-12 | BP-01 | Warehouse Manager | Not measured | Putaway not at location level |
| PRC-09 | Management reporting | Supporting | BAM-17 | BP-06 | Finance (by hand) | Monthly | KPI-09 asserted 3 days |
| PRC-10 | Access and customer-data handling | Supporting | BAM-05, 07 | BP-07 | IT Manager (informal) | n/a | Spreadsheet sprawl |
| PRC-11 | Training and store onboarding | Supporting | BAM-06 | BP-10 | Store managers | n/a | 6.8% have time to learn |
| PRC-12 | Carrier dispatch and tracking | Supporting | BAM-10, 13 | BP-02 | Warehouse supervisors | 134,168 delivered | Carrier data not in dataset |

Two processes have no owner today (PRC-01 at its stock-check step, PRC-07) and one has several (PRC-04). These match the RASCI broken steps AS-02, AS-08 and AS-09 (`D02.15`).

## 3. Process profiles (core processes)

Each profile lists inputs, outputs, events (what starts it), main tasks and decisions.

### PRC-01 Online order to delivery

| Element | Content |
|---|---|
| Trigger event | Customer pays online |
| Inputs | Paid order; stock sheet; carrier booking |
| Tasks | Export orders; check stock; release batch; pick; pack; label; dispatch; deliver |
| Decisions | Release now or wait for batch; substitute location; transfer or backorder |
| Outputs | Delivered order; dispatch notice; exception slip |
| Systems | Web platform export, Excel stock sheet, picking sheet, carrier portal |

### PRC-03 Purchase request and approval

| Element | Content |
|---|---|
| Trigger event | Stock below reorder point or urgent request |
| Inputs | Request email; supplier quote; budget |
| Tasks | Raise request; check budget; route by value; approve; raise purchase order; book freight |
| Decisions | Who approves (by value: under AUD 8,000 Procurement Manager; above, COO; above AUD 25,000, CFO); expedite or wait |
| Outputs | Purchase order; freight booking |

### PRC-04 Returns and refunds

| Element | Content |
|---|---|
| Trigger event | Customer requests a return |
| Inputs | Original order; item; returns rule |
| Tasks | Verify order; check item; decide refund; refund; restock or write off |
| Decisions | Refund before or after item arrives; accept or reject; who decides above limit |
| Outputs | Refund; stock adjustment |

### PRC-05 Customer enquiry and resolution

| Element | Content |
|---|---|
| Trigger event | Customer email, phone or chat |
| Inputs | Order number; status from three systems |
| Tasks | Look up; chase warehouse or store; reply; resolve |
| Decisions | Escalate or hold; offer compensation |
| Outputs | Reply; resolution record |

### PRC-06 Stock count and adjustment

| Element | Content |
|---|---|
| Trigger event | Scheduled count or a found discrepancy |
| Inputs | System quantity; shelf count |
| Tasks | Count; compare; investigate; adjust |
| Decisions | Adjust or investigate; write off |
| Outputs | Adjusted record; variance report |

## 4. Objective traceability

| Objective | Processes |
|---|---|
| BO-01 stock accuracy | PRC-06, 07, 08 |
| BO-02 fulfilment speed | PRC-01, 02, 12 |
| BO-03 purchasing speed | PRC-03 |
| BO-04 service and returns | PRC-04, 05 |
| BO-05 visibility and control | PRC-09, 10 |
| BO-06 adoption | PRC-11 |

## 5. Limits

Volumes for PRC-07, 08 and 12 are not measured in the synthetic dataset; PRC-01 is modelled once for online orders and PRC-02 differs mainly at handover, so PRC-02 is modelled only where it differs.

> **Fictional case study.**
