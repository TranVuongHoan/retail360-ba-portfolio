# D03.08 — BPMN CONVERSATION DIAGRAM

`R360_P03_BPMN-Conversation_v1.0`
**Date:** 24 August 2026 · **Evidence type:** DESIGN-ONLY · **Owner:** Lead BA

> `[Applied knowledge: Ch 12 BPMN 2.0 conversation diagram · Participants and conversations · High-level interaction map]`

> **Notation note.** A conversation diagram is the highest-level BPMN view: **participants** (pools) joined by **conversations** (hexagons), each a bundle of related messages. Mermaid hexagons are used. A `.vsdx` redraw is an open item.

---

## 1. Purpose

A one-page map of who talks to whom, used before the detailed models and as a scope check against the in-scope modules.

## 2. Conversation map

```mermaid
flowchart LR
    CU["Customer"]
    WEB["Website and platform"]
    WF["Order, stock and approval workflow (new)"]
    WHS["Warehouses WH-01 and WH-02"]
    STO["Stores (12)"]
    CS["Customer Service"]
    PRO["Procurement"]
    SUP["Suppliers (5 key)"]
    CAR["Carriers"]
    POS["Legacy POS"]
    FIN["Finance and accounting export"]
    MGT["Management"]

    k1{{"K1 Order and payment"}}
    k2{{"K2 Fulfilment and exceptions"}}
    k3{{"K3 Delivery and tracking"}}
    k4{{"K4 Stock position"}}
    k5{{"K5 Returns and refunds"}}
    k6{{"K6 Replenishment"}}
    k7{{"K7 Enquiries"}}
    k8{{"K8 Reporting and approvals"}}

    CU --- k1 --- WEB
    WEB --- k1b{{"K1b Order feed"}} --- WF
    WF --- k2 --- WHS
    WF --- k2
    k2 --- STO
    WHS --- k3 --- CAR
    CAR --- k3
    k3 --- CU
    POS --- k4 --- WF
    WHS --- k4
    STO --- k4
    CU --- k5 --- CS
    k5 --- WF
    k5 --- WHS
    PRO --- k6 --- SUP
    k6 --- WF
    k6 --- WHS
    CU --- k7 --- CS
    k7 --- WF
    WF --- k8 --- MGT
    k8 --- FIN
    k8 --- PRO
```

## 3. Conversations

| ID | Conversation | Participants | Messages bundled | Module |
|---|---|---|---|---|
| K1 | Order and payment | Customer, website | Order, payment, confirmation | Website (change only to read stock and send orders) |
| K1b | Order feed | Website, workflow | Paid orders | M-02 |
| K2 | Fulfilment and exceptions | Workflow, warehouses, stores | Pick tasks, transfers, exceptions | M-02 |
| K3 | Delivery and tracking | Warehouses, carriers, customer | Pickup, tracking, delivery | M-02 |
| K4 | Stock position | POS, warehouses, stores, workflow | Sales, receipts, counts, reservations | M-01 |
| K5 | Returns and refunds | Customer, Customer Service, workflow, warehouses | Case, decision, receipt, refund | M-04 |
| K6 | Replenishment | Procurement, suppliers, workflow, warehouses | Reorder, order, delivery | M-03 |
| K7 | Enquiries | Customer, Customer Service, workflow | Question, status, answer | M-05 |
| K8 | Reporting and approvals | Workflow, management, finance, procurement | KPI feed, approvals, export | M-06, M-07 |

## 4. Scope check

Every conversation maps to an in-scope module (M-01 to M-07). M-08 (standard store process and training) has no conversation of its own because it governs how stores take part in K2, K4 and K5. Finance receives an **export only** (scope exclusion); the legacy POS is a feeder, not replaced.

> **Fictional case study.**
