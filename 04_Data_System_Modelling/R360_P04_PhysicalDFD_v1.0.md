# D04.08 — PHYSICAL DATA FLOW DIAGRAMS (AS-IS AND TO-BE)

`R360_P04_PhysicalDFD_v1.0`
**Date:** 2 September 2026 · **Evidence type:** As-Is based on simulated investigation (Phase 02); To-Be DESIGN-ONLY · **Owner:** Lead BA

> `[Applied knowledge: Ch 13 Physical DFD · Who and what tool does the work · Data movement between systems]`

A **physical** DFD names the people, tools and media. Compare with the logical view (`D04.07`).

---

## 1. As-Is physical

```mermaid
flowchart LR
    CUS([Customer])
    WEB[Web platform]
    POS[Store POS]
    XLS[(Excel stock sheet per site)]
    EML[Email inbox]
    SLIP[Handwritten slip]
    CP[Carrier portal]
    CRM[(Service log)]
    FIN[Finance system]
    CUS -->|order| WEB
    CUS -->|in-store order| POS
    WEB -->|paid order export| XLS
    POS -->|sales end of day| XLS
    XLS -->|manual lookup| WH{{Warehouse staff}}
    WH -->|shortfall| SLIP
    WH -->|transfer request| EML
    EML --> WH2{{Other warehouse}}
    WH -->|parcel data keyed| CP
    CP -->|tracking| CUS
    CUS -->|where is my order| CRM
    SLIP -->|rekeyed| CRM
    EML -->|approval chain| APPR{{Approvers}}
    APPR -->|decision| EML
    WEB -->|monthly extract| FIN
```

**Observed weaknesses (Phase 02):** stock is overstated on 12.6% of lines; the transfer lives in email; slips are re-keyed; the customer is not told (contacts "where is my order" 34.4%); approvals take 58.8 h on average.

## 2. To-Be physical (design, platform not yet chosen)

```mermaid
flowchart LR
    CUS([Customer])
    WEB[Web platform]
    POS[Store POS]
    HUB[(Operational data store: 22-table model)]
    API[Integration layer]
    UI[Staff app: pick, count, transfer, return, approve]
    NTF[Notification service]
    CP[Carrier API]
    FIN[Finance system]
    BI[Power BI dashboards]
    CUS --> WEB --> API
    CUS --> POS --> API
    API <--> HUB
    UI <--> HUB
    HUB -->|exception and status events| NTF
    NTF -->|SMS, email| CUS
    API <--> CP
    HUB -->|nightly export| FIN
    HUB -->|dataset| BI
```

| Change | Fixes |
|---|---|
| One data store replaces per-site spreadsheets | stock accuracy (80.3%), overstated lines |
| Staff app writes counts and transfers | email and slips removed |
| Notification service driven by exception state | "where is my order" contacts |
| Carrier API instead of portal keying | dispatch delay and errors |
| Approvals inside the app with timers | 58.8 h approval mean |

Whether the integration layer and store are low-code or custom is a Phase 08 decision; the diagram shows roles, not products.

> **Fictional case study.**
