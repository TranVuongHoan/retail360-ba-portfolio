# D03.05 — TO-BE PROCESS MODELS

`R360_P03_ToBeProcessModels_v1.0`
**Date:** 21 August 2026 · **Evidence type:** DESIGN-ONLY (nothing is built) · **Owner:** Lead BA

> `[Applied knowledge: Ch 12 Business process mapping · Process redesign · BPMN notation (approximated in Mermaid) · Exception handling · Hand-off reduction]`

> **Read this first.** These are designs, not results. Expected effects are associations from the Phase 02 model (`D02.04`) and are not promises. The designs depend on ASM-03 (hourly stock export), which is unproven, so each model states its **fallback**.

---

## 1. Design principles

| # | Principle | Because |
|---|---|---|
| 1 | One accountable owner for every step | RASCI AS-02, AS-08, AS-09 |
| 2 | Release on the event, not on the clock | Weekend wait 56.2 h; release delay raises odds of lateness |
| 3 | The stock record updates at the transaction | System overstates 12.6% of lines |
| 4 | Tell the customer what the business knows | Storytelling STO-02 |
| 5 | Rules are embedded in the workflow, not remembered | Returns check skipped leaks 6.55% |
| 6 | Local variation is allowed in **how**, not in **which checks** | Stores' valid concern; returns leakage |
| 7 | Every exception is visible | Handwritten slip invisible to Customer Service |

## 2. PRC-01 Online order to delivery — To-Be

```mermaid
flowchart TB
    subgraph CUS["Customer"]
        A(["Pays online"])
        N1["Receives confirmation<br/>and shortfall notice if any"]
        Z(["Receives complete order"])
    end
    subgraph SYS["Order and stock workflow"]
        B["Reserve stock at payment"]
        C{"Stock available at fulfilling site?"}
        D["Auto-release to pick queue<br/>every day of the week"]
        E["Create transfer task<br/>with status"]
        F["Notify customer<br/>of expected date"]
    end
    subgraph WHS["Warehouse"]
        G["Pick from queue<br/>scan location"]
        H{"Item at location?"}
        I["Raise exception<br/>visible to all"]
        J["Pack, label, dispatch"]
    end
    subgraph CAR["Carrier"]
        K["Collect and deliver<br/>tracking returned"]
    end
    A --> B --> C
    C -- yes --> D --> G
    C -- no --> E --> F --> N1
    E --> D
    G --> H
    H -- yes --> J
    H -- no --> I --> E
    J --> K --> Z
    B --> N1
    classDef fix stroke:#1e8449,stroke-width:3px,fill:#eafaf1,color:#000
    class B,D,E,F,I fix
```

| Change | Replaces | Root cause | Expected effect (association) |
|---|---|---|---|
| Release at the event, 7 days | Two weekday batches | RC-02 | Model: release within 4 h for every order, late 24.8% → 21.0% |
| Reserve and verify stock at payment | Nightly file | RC-01 | Model: no stock issue at pick, 24.8% → 24.2% on lateness; larger effect on cancellations and errors |
| Transfer task with status | Email | RC-01, RC-03 | Removes a hand-off; status visible |
| Exception raised in system | Handwritten slip | RC-03 | Customer Service sees it |
| Customer notice | None | STO-02 | Fewer "where is my order" contacts (34.4% today); effect not estimated |

**Fallback if ASM-03 fails:** release on the event still applies (no integration needed beyond the order export); stock reservation falls back to **nightly reservation plus hourly verification of the 200 highest-risk SKUs by store scan**. This is slower and less accurate and is the design basis for scenario "worst".

## 3. PRC-03 Purchase request and approval — To-Be

```mermaid
flowchart TB
    A(["Reorder point reached or urgent need"]) --> B["Request in workflow<br/>with quote and budget check"]
    B --> C{"Value tier"}
    C -- "under 8,000 and approved supplier" --> D["Auto-approve<br/>Procurement logs"]
    C -- "8,000 to 25,000" --> E["COO queue<br/>8-hour target"]
    C -- "over 25,000" --> F["CFO queue<br/>24-hour target"]
    D --> G["Raise purchase order"]
    E --> G
    F --> G
    E -.escalates after 8 h.-> H["Reminder and delegate"]
    F -.escalates after 24 h.-> H
    G --> I{"Urgent?"}
    I -- yes --> J["Expedite with reason code"]
    I -- no --> K["Standard freight"]
    classDef fix stroke:#1e8449,stroke-width:3px,fill:#eafaf1,color:#000
    class B,D,H,J fix
```

| Change | Root cause | Evidence |
|---|---|---|
| Missing information found at request, not by email chase | RC-04 | Test of A-03 pending; expected effect only if information-wait is confirmed |
| Fast lane for low-value approved suppliers | RC-04 | Only 2.7% approved in 8 h today |
| Escalation and delegate | RC-04 | CFO tier 86.1 h |
| Reason code for expedited freight | RC-04 | Freight cost not tied to delay today (L4) |

## 4. PRC-04 Returns and refunds — To-Be

```mermaid
flowchart TB
    A(["Customer requests return"]) --> B["Single return form<br/>any channel"]
    B --> C["Standard check embedded<br/>order, condition, reason"]
    C --> D{"Within agent limit<br/>and check passed?"}
    D -- yes --> E["Refund on rule<br/>target 72 h"]
    D -- no --> F["Customer Service Manager<br/>or delegate decides"]
    F --> E
    E --> G["Stock adjusted<br/>restock or write-off"]
    G --> H(["Closed with reason"])
    classDef fix stroke:#1e8449,stroke-width:3px,fill:#eafaf1,color:#000
    class B,C,E,G fix
```

| Change | Root cause | Evidence |
|---|---|---|
| One workflow for all channels | RC-05 | Three handlers 63.1 / 90.6 / 136.7 h |
| Check cannot be skipped | RC-05 | 6.55% vs 1.39% leak |
| Stock adjusts at close | RC-01 | Hypothesis H-09: unscanned returns cause stock errors |
| Target 72 h (from 87.6 h) | | KPI-11 proposed target |

## 5. PRC-05 Customer enquiry — To-Be

```mermaid
flowchart TB
    A(["Customer contacts or checks status"]) --> B{"Self-service answer?"}
    B -- yes --> C(["Resolved by status page or chatbot"])
    B -- no --> D["Agent sees one order view<br/>payment, pick, dispatch, delivery"]
    D --> E{"Cause visible?"}
    E -- yes --> F["Reply and resolve"]
    E -- no --> G["Raise task to owner<br/>with status"]
    G --> F
    F --> H(["Resolved with reason code"])
    classDef fix stroke:#1e8449,stroke-width:3px,fill:#eafaf1,color:#000
    class B,D,G fix
```

Expected: fewer lookups and chases (15.3% and 12.5% of agent time today); the effect is not estimated until the requirements and the business case (Phases 05 and 06). The chatbot is to take only status questions, with a visible handover to an agent, to respect the concern raised by Customer Service (INT 1.3).

## 6. As-Is versus To-Be: what changes for whom

| Role | Today | To-Be |
|---|---|---|
| Warehouse supervisor | Exports, sorts and re-keys orders twice a day | Manages exceptions and the pick queue |
| Picker | Searches for stock | Scans location; stock found or exception raised |
| Customer Service agent | Three systems and calls | One view; chases by exception only |
| Store associate | Local stock list and phone calls | Sees stock across sites; follows standard returns checks |
| Procurement | Email approvals; bridges delays with freight | Works the approval queue; fast lane |
| Customer | Told nothing | Told shortfall and expected date |

## 7. Limits and risks

These models assume the hourly export (ASM-03), adoption by stores (RSK-02), and that a single workflow suits all channels. They do not yet cover edge cases or exceptions at carrier level, and expected effects stay hypotheses until the Phase 08 prototype and Phase 10 testing.

> **Fictional case study.**
