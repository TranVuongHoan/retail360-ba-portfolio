# D03.06 — BPMN COLLABORATION DIAGRAM

`R360_P03_BPMN-Collaboration_v1.0`
**Date:** 24 August 2026 · **Evidence type:** DESIGN-ONLY (To-Be collaboration) · **Owner:** Lead BA

> `[Applied knowledge: Ch 12 BPMN 2.0 collaboration diagram · Pools, lanes, message flows · Supplier and carrier interaction]`

> **Notation note.** BPMN 2.0 is approximated in Mermaid: each **pool** is a subgraph (a participant with its own process); dotted arrows are **message flows** between pools; solid arrows are **sequence flows** inside a pool. A `.vsdx` redraw is an open item.

---

## 1. Purpose

Show how the departments, suppliers and carrier **interact** in the To-Be order-to-delivery and replenishment flows. A collaboration diagram answers: who sends what to whom, and where each participant's own process starts and ends.

## 2. Participants

| Pool | Role in the collaboration | Owner |
|---|---|---|
| Customer | Orders, receives, returns | n/a (external) |
| Order and stock workflow | New system: reservation, release, status | Owner of PRC-01 (`D03.13`) |
| Warehouse | Picks, packs, dispatches, receives | Warehouse Manager |
| Customer Service | Resolves exceptions and returns | Customer Service Manager |
| Procurement | Replenishes stock | Procurement Manager |
| Supplier | Delivers stock | n/a (external) |
| Carrier | Delivers orders | Warehouse supervisors (carrier management, PRC-12) |

## 3. Collaboration: order to delivery and replenishment

```mermaid
flowchart LR
    subgraph CUS["Pool: Customer"]
        c1(["Place and pay for order"])
        c2["Receive confirmation"]
        c3["Receive order"]
        c4["Request return"]
    end
    subgraph WF["Pool: Order and stock workflow"]
        w1["Reserve stock"]
        w2{"Available?"}
        w3["Release to pick queue"]
        w4["Create transfer task and notice"]
        w5["Update tracking status"]
        w6["Open return case"]
    end
    subgraph WH["Pool: Warehouse"]
        h1["Pick and scan"]
        h2{"Item found?"}
        h3["Raise exception"]
        h4["Pack and hand to carrier"]
        h5["Receive supplier stock<br/>put away at location"]
    end
    subgraph CS["Pool: Customer Service"]
        s1["Review exception"]
        s2["Decide return and refund"]
    end
    subgraph PR["Pool: Procurement"]
        p1["Raise purchase order<br/>from reorder trigger"]
    end
    subgraph SU["Pool: Supplier"]
        u1["Confirm and ship"]
    end
    subgraph CA["Pool: Carrier"]
        a1["Collect and deliver"]
    end
    c1 -.order and payment.-> w1
    w1 --> w2
    w2 -- yes --> w3
    w2 -- no --> w4
    w4 -.shortfall notice.-> c2
    w3 -.pick task.-> h1
    h1 --> h2
    h2 -- yes --> h4
    h2 -- no --> h3
    h3 -.exception.-> s1
    s1 -.resolution.-> w5
    h4 -.pickup request.-> a1
    a1 -.tracking events.-> w5
    a1 -.parcel.-> c3
    w5 -.status.-> c2
    c4 -.return request.-> w6
    w6 -.case.-> s2
    s2 -.refund and stock instruction.-> w5
    w1 -.low stock.-> p1
    p1 -.purchase order.-> u1
    u1 -.stock delivery.-> h5
    h5 -.putaway confirmation.-> w1
```

## 4. Message flows

| # | From → To | Message | Today | To-Be |
|---|---|---|---|---|
| M1 | Customer → Workflow | Order and payment | Web platform | Same |
| M2 | Workflow → Warehouse | Pick task | CSV export, twice daily | Event-based queue |
| M3 | Workflow → Customer | Confirmation and shortfall notice | Confirmation only | Both |
| M4 | Warehouse → Customer Service | Exception | Phone or handwritten slip | System task |
| M5 | Warehouse → Carrier | Pickup request | Carrier portal | Same, tracking returned |
| M6 | Carrier → Workflow | Tracking events | Not captured | Captured |
| M7 | Workflow → Procurement | Low-stock trigger | Email or memory | Reorder trigger |
| M8 | Procurement → Supplier | Purchase order | Email | Email or supplier form (see §5) |
| M9 | Supplier → Warehouse | Stock delivery | Receipt on paper | Receipt scanned, putaway at location |
| M10 | Customer → Workflow → Customer Service | Return request and case | Three routes | One workflow |

## 5. Supplier interface and constraint

Five key suppliers (ST-19) currently receive orders by email. The To-Be keeps email as an accepted channel and adds a standard order template; no supplier integration is assumed (consistent with the scope exclusions). A supplier portal is a Phase 05 option, not a commitment.

## 6. What the diagram does not show

Payment gateway, accounting export and the legacy POS are outside this collaboration (POS is the stock-sync feeder, shown in `D03.08`). Exceptions inside the carrier's own process are not modelled.

> **Fictional case study.**
