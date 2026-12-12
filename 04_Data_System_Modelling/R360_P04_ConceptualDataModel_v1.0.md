# D04.02 — CONCEPTUAL DATA MODEL (CHEN'S NOTATION)

`R360_P04_ConceptualDataModel_v1.0`
**Date:** 28 August 2026 · **Evidence type:** DESIGN-ONLY · **Owner:** Lead BA

> `[Applied knowledge: Ch 13 Conceptual ERD · Chen's notation · Entities, relationships, cardinality]`

> **Notation note.** Chen's notation draws entities as rectangles and relationships as diamonds, with the cardinality written on the lines. Mermaid has no native Chen symbols, so rectangles and diamonds are drawn with flowchart shapes. Attributes are listed in `D04.03` and `D04.09`, not drawn as ovals, to keep the diagram readable. A Visio redraw is an open item.

---

## 1. Purpose

A conceptual model shows **what the business needs to know**, without keys, types or tables. It is read by business people and agreed before design.

## 2. Model by subject area

### 2.1 Orders and customers

```mermaid
flowchart LR
    CUS["Customer"]
    ORD["Customer order"]
    LIN["Order line"]
    PRD["Product"]
    SHP["Shipment"]
    CAR["Carrier"]
    EXC["Exception"]
    NOT["Notification"]
    CON["Customer contact"]
    r1{"places"}
    r2{"contains"}
    r3{"appears on"}
    r4{"ships as"}
    r5{"carries"}
    r6{"raises"}
    r7{"triggers"}
    r8{"prompts"}
    r9{"makes"}
    CUS ---|1| r1 ---|0..N| ORD
    ORD ---|1| r2 ---|1..N| LIN
    PRD ---|1| r3 ---|0..N| LIN
    ORD ---|1| r4 ---|0..N| SHP
    CAR ---|1| r5 ---|0..N| SHP
    ORD ---|1| r6 ---|0..N| EXC
    ORD ---|1| r7 ---|0..N| NOT
    ORD ---|1| r8 ---|0..N| CON
    CUS ---|1| r9 ---|0..N| CON
```

### 2.2 Stock

```mermaid
flowchart LR
    LOC["Location"]
    PRD["Product"]
    LVL["Stock level"]
    MOV["Stock movement"]
    CNT["Stock count"]
    TRF["Stock transfer"]
    a1{"holds"}
    a2{"stocked as"}
    a3{"records"}
    a4{"moves in"}
    a5{"counts"}
    a6{"counted in"}
    a7{"sends"}
    a8{"receives"}
    LOC ---|1| a1 ---|0..N| LVL
    PRD ---|1| a2 ---|0..N| LVL
    LOC ---|1| a3 ---|0..N| MOV
    PRD ---|1| a4 ---|0..N| MOV
    LOC ---|1| a5 ---|0..N| CNT
    PRD ---|1| a6 ---|0..N| CNT
    LOC ---|1| a7 ---|0..N| TRF
    LOC ---|1| a8 ---|0..N| TRF
```

### 2.3 Returns, purchasing and access

```mermaid
flowchart LR
    ORD["Customer order"]
    RET["Return request"]
    REF["Refund"]
    SUP["Supplier"]
    PUR["Purchase request"]
    APP["Approval"]
    USR["User"]
    ROL["Role"]
    AUD["Audit log"]
    b1{"leads to"}
    b2{"results in"}
    b3{"supplies via"}
    b4{"needs"}
    b5{"approves"}
    b6{"grants"}
    b7{"performs"}
    ORD ---|1| b1 ---|0..N| RET
    RET ---|1| b2 ---|0..N| REF
    SUP ---|1| b3 ---|0..N| PUR
    PUR ---|1| b4 ---|1..N| APP
    USR ---|1| b5 ---|0..N| APP
    ROL ---|1| b6 ---|0..N| USR
    USR ---|1| b7 ---|0..N| AUD
```

## 3. Reading the model

| Business statement | Where it appears |
|---|---|
| "One order can have several parcels" | `ships as` 1 to 0..N |
| "An order can exist without a customer record" (guest checkout) | `places`: order side is optional through a nullable key |
| "A purchase request may need two approvals" | `needs` 1 to 1..N |
| "A refund can be partial and made more than once" | `results in` 1 to 0..N |
| "Stock is kept per product per place, not per product" | StockLevel sits between Location and Product |

## 4. Design decisions

| # | Decision | Reason |
|---|---|---|
| 1 | Stores, warehouses and the online channel are one entity (Location) | Stock, counts and transfers treat them identically |
| 2 | Stock movement is an entity | A quantity that is only overwritten cannot be reconciled (RC-01) |
| 3 | Exception and Notification are entities | They are the missing link between operations and the customer (STO-02) |
| 4 | Customer is optional on an order | Guest checkout exists; the single customer view (BP-04) is a matching task for later |

> **Fictional case study.**
