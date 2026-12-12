# D04.06 — UML STATE DIAGRAMS

`R360_P04_UMLStateDiagrams_v1.0`
**Date:** 1 September 2026 · **Evidence type:** DESIGN-ONLY · **Owner:** Lead BA

> `[Applied knowledge: Ch 14 UML state diagram · States, transitions, guards, events]`

State diagrams show the allowed life cycle of a record. A transition not drawn is **forbidden**, which becomes a rule in the build.

---

## 1. Customer order (`customer_order.order_status`)

```mermaid
stateDiagram-v2
    [*] --> PLACED : customer submits
    PLACED --> PAID : payment confirmed
    PLACED --> CANCELLED : customer cancels
    PAID --> RELEASED : stock reserved [available >= qty]
    PAID --> CANCELLED : cancel after payment
    RELEASED --> PICKED : pick complete
    RELEASED --> PAID : short pick, reassign [exception raised]
    PICKED --> DISPATCHED : parcel handed to carrier
    PICKED --> READY : click and collect, staged
    DISPATCHED --> DELIVERED : carrier scan
    READY --> DELIVERED : customer collects
    DELIVERED --> [*]
    CANCELLED --> [*]
```

| Guard / rule | Note |
|---|---|
| `RELEASED` only if available stock covers the lines | Prevents the 8.06% stock issue at pick turning into silent partial shipments |
| Back-transition RELEASED to PAID | The only backward move; always writes an exception record |
| Release timing | To-Be: continuous release (TB steps), not two batches; weekend-paid orders no longer wait 56.2 h |
| Cancellation after payment | Counted as 2.17% of orders in the baseline; needs a reason code |

## 2. Return request

```mermaid
stateDiagram-v2
    [*] --> REQUESTED : customer asks
    REQUESTED --> CHECKED : standard check done
    REQUESTED --> REJECTED : outside policy
    CHECKED --> APPROVED : decision made
    CHECKED --> REJECTED : fails check
    APPROVED --> REFUNDED : refund issued
    REFUNDED --> [*]
    REJECTED --> [*]
```

The path REQUESTED to APPROVED with no CHECKED state is exactly the leakage in Phase 02 (5,128 refunds without the check, VR-14). The To-Be makes the check a **precondition** of APPROVED.

## 3. Purchase request

```mermaid
stateDiagram-v2
    [*] --> SUBMITTED
    SUBMITTED --> PROCUREMENT_REVIEW : value under 8,000
    SUBMITTED --> COO_REVIEW : 8,000 to 25,000
    SUBMITTED --> CFO_REVIEW : over 25,000
    PROCUREMENT_REVIEW --> APPROVED
    COO_REVIEW --> APPROVED
    CFO_REVIEW --> APPROVED
    PROCUREMENT_REVIEW --> REJECTED
    COO_REVIEW --> REJECTED
    CFO_REVIEW --> REJECTED
    APPROVED --> ORDERED
    ORDERED --> [*]
    REJECTED --> [*]
```

Baseline: approval mean 58.8 h; CFO tier 86.1 h; only 2.7% inside 8 h. Reminder and escalation events (To-Be) are timers on the review states, not new states.

## 4. Exception record

```mermaid
stateDiagram-v2
    [*] --> OPEN : raised at pick or dispatch
    OPEN --> ACTIONED : replacement, transfer or refund chosen
    ACTIONED --> NOTIFIED : customer told
    NOTIFIED --> CLOSED
    CLOSED --> [*]
```

`NOTIFIED` is mandatory before `CLOSED`. This is the structural fix for "where is my order" contacts (34.4% of 28,612).

> **Fictional case study.**
