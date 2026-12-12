# D03.07 — BPMN CHOREOGRAPHY DIAGRAM

`R360_P03_BPMN-Choreography_v1.0`
**Date:** 24 August 2026 · **Evidence type:** DESIGN-ONLY · **Owner:** Lead BA

> `[Applied knowledge: Ch 12 BPMN 2.0 choreography diagram · Message exchange sequences · Participant responsibility]`

> **Notation note.** A choreography shows only the **sequence of message exchanges between participants**, not what each does internally. Mermaid sequence diagrams are used as the closest renderable form. A `.vsdx` redraw is an open item.

---

## 1. Purpose

Agree the order and content of the conversations that must happen between parties for an order to succeed, independent of each party's internal process. It is the contract the departments and external parties are asked to keep.

## 2. Choreography A — Order with a stock shortfall (the SO-070913 case redesigned)

```mermaid
sequenceDiagram
    participant CU as Customer
    participant WF as Order workflow
    participant WH as Warehouse WH-02
    participant W1 as Warehouse WH-01
    participant CS as Customer Service
    participant CA as Carrier
    CU->>WF: Order and payment
    WF->>CU: Confirmation
    WF->>WF: Reserve stock and find shortfall
    WF->>W1: Transfer task for missing item
    WF->>CU: Shortfall notice with expected date
    WF->>WH: Pick task for items in stock
    W1->>WH: Transfer dispatched with status
    WH->>WF: Items packed
    WH->>CA: Pickup request
    CA->>WF: Tracking events
    CA->>CU: Delivery
    CU->>CS: Question
    CS->>WF: Query one order view
    WF->>CS: Status and cause
    CS->>CU: Answer from one source
```

## 3. Choreography B — Return

```mermaid
sequenceDiagram
    participant CU as Customer
    participant WF as Order workflow
    participant CS as Customer Service
    participant WH as Warehouse
    CU->>WF: Return request
    WF->>CS: Return case with embedded check
    CS->>WF: Decision within limit or escalation
    WF->>CU: Return label and refund terms
    CU->>WH: Item returned
    WH->>WF: Receipt and condition
    WF->>CU: Refund
    WF->>WF: Stock adjusted
```

## 4. Choreography C — Purchase approval

```mermaid
sequenceDiagram
    participant RQ as Requester
    participant WF as Approval workflow
    participant AP as Approver
    participant PR as Procurement
    participant SU as Supplier
    RQ->>WF: Request with quote
    WF->>WF: Budget check and tier
    WF->>AP: Approval task with deadline
    AP->>WF: Decision
    WF->>PR: Approved request
    PR->>SU: Purchase order
    SU->>PR: Confirmation and date
    SU->>PR: Delivery
```

## 5. Timing rules on the choreography

| Exchange | Rule | KPI |
|---|---|---|
| Pick task after payment | Within 4 hours, 7 days a week | KPI-03 |
| Shortfall notice | Within 1 hour of reservation | New |
| Exception acknowledged | Within 2 hours | KPI-08 |
| Approval decision | 8 hours (low tier), 24 hours (CFO tier) | KPI-06 |
| Refund decision | 72 hours | KPI-11 |

These are proposed targets and are tested in the Phase 08 prototype; they are not claimed as achievable.

> **Fictional case study.**
