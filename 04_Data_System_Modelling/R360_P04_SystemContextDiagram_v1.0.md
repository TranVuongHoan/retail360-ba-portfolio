# D04.12 — SYSTEM CONTEXT DIAGRAM

`R360_P04_SystemContextDiagram_v1.0`
**Date:** 2 September 2026 · **Evidence type:** DESIGN-ONLY · **Owner:** Lead BA

> `[Applied knowledge: Ch 14 System context diagram · Boundary, external entities, interfaces]`

---

## 1. Context

```mermaid
flowchart LR
    CUS([Customers])
    STF([Store and warehouse staff])
    SVC([Customer service agents])
    PRO([Procurement and approvers])
    MGT([Management: COO, CFO, Product Owner])
    SUP([Suppliers])
    CAR([Carriers])
    FIN([Finance system])
    WEB([Web platform and POS])
    SYS((Retail360 operations platform))
    CUS -->|orders, return requests, enquiries| SYS
    SYS -->|status, notifications, refunds| CUS
    WEB -->|orders, sales| SYS
    SYS -->|availability, reservations| WEB
    STF -->|picks, counts, transfers, exceptions| SYS
    SYS -->|pick lists, stock position| STF
    SVC -->|contact notes, return decisions| SYS
    SYS -->|order and exception history| SVC
    PRO -->|requests, decisions| SYS
    SYS -->|approval tasks, reminders| PRO
    SUP -->|delivery notices| SYS
    SYS -->|purchase orders| SUP
    SYS -->|dispatch requests| CAR
    CAR -->|tracking events| SYS
    SYS -->|nightly export| FIN
    SYS -->|KPI dashboards| MGT
```

## 2. Boundary

| Inside | Outside |
|---|---|
| Stock position and counts, order release and exceptions, returns, approvals, notifications, audit | Web storefront, POS, payment, accounting ledger, carrier systems, HR |

## 3. Interfaces

| ID | Interface | Direction | Content | Frequency |
|---|---|---|---|---|
| INT-08 | Web and POS to platform | In | Orders, sales | Near real time |
| INT-09 | Platform to web and POS | Out | Availability | Near real time |
| INT-10 | Carrier API | Both | Dispatch, tracking | Real time |
| INT-11 | Finance export | Out | Refunds, approvals | Nightly |
| INT-12 | Notification | Out | SMS, email | Event |
| INT-13 | Identity | In | Users and roles | On change |

(INT-01..07 are the As-Is interfaces recorded in Phase 02.)

## 4. Consistency with the logical DFD

Level 0 in `D04.07` shows customer, supplier and carrier as external entities; staff, approvers and management are users of the platform (shown as actors here and as processes performing work there). Customer, supplier and carrier flows match the context diagram.

> **Fictional case study.**
