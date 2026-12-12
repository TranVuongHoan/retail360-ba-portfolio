# D04.13 — USE CASE DIAGRAM

`R360_P04_UseCaseDiagram_v1.0`
**Date:** 3 September 2026 · **Evidence type:** DESIGN-ONLY · **Owner:** Lead BA

> `[Applied knowledge: Ch 14 Use case diagram · Actors, association, include, extend, generalization]`

> Mermaid has no UML use-case type, so the diagram is a flowchart with actors as boxes, use cases as ovals and stereotyped links (`include`, `extend`). A formal UML tool redraw is an open item.

---

## 1. Actors

| ID | Actor | Stakeholder link |
|---|---|---|
| ACT-01 | Customer | ST-18 |
| ACT-02 | Warehouse picker | ST-17 |
| ACT-03 | Store staff (generalizes Warehouse and store users as *Staff*) | ST-07, ST-17 |
| ACT-04 | Warehouse manager | ST-08 |
| ACT-05 | Service agent | ST-10 |
| ACT-06 | Procurement manager | ST-09 |
| ACT-07 | Approver (COO or CFO) | ST-02, ST-03 |
| ACT-08 | Product owner | ST-05 |
| ACT-09 | IT administrator | ST-12 |
| ACT-10 | Carrier (system) | ST-19-type external |

## 2. Diagram

```mermaid
flowchart LR
    CUS[Customer]
    PIC[Picker]
    STF[Staff]
    WHM[Warehouse manager]
    AGT[Service agent]
    PRO[Procurement manager]
    APP[Approver]
    OWN[Product owner]
    ADM[IT administrator]
    CAR[Carrier system]
    PIC -->|is a| STF
    WHM -->|is a| STF

    UC01((UC-01 Place order))
    UC02((UC-02 Check availability))
    UC03((UC-03 Pick order))
    UC04((UC-04 Raise exception))
    UC05((UC-05 Notify customer))
    UC06((UC-06 Dispatch and track))
    UC07((UC-07 Cycle count))
    UC08((UC-08 Transfer stock))
    UC09((UC-09 Request return))
    UC10((UC-10 Decide return and refund))
    UC11((UC-11 Standard return check))
    UC12((UC-12 Submit purchase request))
    UC13((UC-13 Approve purchase request))
    UC14((UC-14 View KPI dashboard))
    UC15((UC-15 Manage users and roles))
    UC16((UC-16 Record audit entry))

    CUS --- UC01
    CUS --- UC09
    UC01 -.->|include| UC02
    PIC --- UC03
    UC03 -.->|include| UC02
    UC04 -.->|extend: shortfall| UC03
    UC04 -.->|include| UC05
    STF --- UC04
    STF --- UC07
    WHM --- UC08
    STF --- UC06
    CAR --- UC06
    AGT --- UC10
    UC10 -.->|include| UC11
    UC09 -.->|include| UC11
    PRO --- UC12
    APP --- UC13
    OWN --- UC14
    WHM --- UC14
    ADM --- UC15
    UC13 -.->|include| UC16
    UC10 -.->|include| UC16
    UC07 -.->|extend: variance above threshold| UC08
```

## 3. Use case list and trace

| ID | Use case | Process | Problem solved | Priority (MoSCoW draft) |
|---|---|---|---|---|
| UC-01 | Place order | PRC-01, PRC-02 | BP-02 | Must |
| UC-02 | Check availability | PRC-06 | BP-01 | Must |
| UC-03 | Pick order | PRC-01, PRC-02 | BP-01, BP-02 | Must |
| UC-04 | Raise exception | PRC-01 | BP-08 | Must |
| UC-05 | Notify customer | PRC-05 | BP-08 | Must |
| UC-06 | Dispatch and track | PRC-12 | BP-02 | Must |
| UC-07 | Cycle count | PRC-06 | BP-01 | Should |
| UC-08 | Transfer stock | PRC-07 | BP-01 | Should |
| UC-09 | Request return | PRC-04 | BP-05 | Should |
| UC-10 | Decide return and refund | PRC-04 | BP-05 | Must |
| UC-11 | Standard return check | PRC-04 | BP-05 | Must |
| UC-12 | Submit purchase request | PRC-03 | BP-03 | Should |
| UC-13 | Approve purchase request | PRC-03 | BP-03 | Must |
| UC-14 | View KPI dashboard | PRC-09 | M-01..08 | Should |
| UC-15 | Manage users and roles | PRC-10 | BP-07 | Could |
| UC-16 | Record audit entry | PRC-10 | M-07 | Must |

Priorities are drafts for Phase 06 requirements prioritisation, not decisions.

## 4. Relationship rules used

| Type | Meaning | Example |
|---|---|---|
| Association | Actor takes part | Picker and Pick order |
| Include | Always executed as part of the base | Return decision includes the standard check |
| Extend | Optional, under a condition | Raise exception extends Pick order when stock is short |
| Generalization | Specialised actor | Picker and Warehouse manager are Staff |

> **Fictional case study.**
