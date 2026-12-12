# D05.04 — BUSINESS CAPABILITY MAP

`R360_P05_BusinessCapabilityMap_v1.0`
**Date:** 7 September 2026 · **Evidence type:** Actual (authored from Phase 01 to 04 evidence); maturity ratings are judgement · **Owner:** Lead BA

> `[Applied knowledge: Ch 15–16 Capability map · Strategic, core and enabling capabilities · Heat map by gap]`

---

## 1. What a capability map is

A capability map describes **what the business can do**, independent of who does it or which tool is used. It stays stable when processes and systems change, so it is the right frame for deciding where to invest. Each box shows the capability and its **maturity: current to target** on a 1 to 5 scale (D05.05 defines the scale).

## 2. Map (colour shows the size of the gap)

Red = gap of 2 or more levels; amber = gap of 1; green = no gap.

```mermaid
flowchart TB
  subgraph Strategic["Strategic capabilities"]
    direction LR
    CAP01["Strategy and portfolio management<br/>3 to 3"]
    CAP02["Governance, risk and benefits management<br/>2 to 3"]
  end
  subgraph Core["Core capabilities"]
    direction LR
    CAP03["Range and merchandising<br/>3 to 3"]
    CAP04["Procurement and supplier management<br/>3 to 3"]
    CAP05["Purchase approval<br/>2 to 4"]
    CAP06["Inventory management<br/>2 to 4"]
    CAP07["Order management and release<br/>2 to 4"]
    CAP08["Fulfilment and delivery<br/>3 to 4"]
    CAP09["Returns and refunds<br/>2 to 4"]
    CAP10["Customer service and contact handling<br/>3 to 4"]
    CAP11["Customer data and single view<br/>1 to 3"]
    CAP12["Store operations<br/>2 to 3"]
  end
  subgraph Enabling["Enabling capabilities"]
    direction LR
    CAP13["Performance reporting and analytics<br/>2 to 4"]
    CAP14["Data governance and quality<br/>1 to 3"]
    CAP15["Integration and platform<br/>2 to 3"]
    CAP16["Security and access control<br/>2 to 3"]
    CAP17["Workforce capability and change<br/>2 to 3"]
  end
  Strategic --> Core
  Enabling --> Core
  class CAP01 ok
  class CAP02 mid
  class CAP03 ok
  class CAP04 ok
  class CAP05 big
  class CAP06 big
  class CAP07 big
  class CAP08 mid
  class CAP09 big
  class CAP10 mid
  class CAP11 big
  class CAP12 mid
  class CAP13 big
  class CAP14 big
  class CAP15 mid
  class CAP16 mid
  class CAP17 mid
  classDef big fill:#f8cbad,stroke:#c00
  classDef mid fill:#ffe699,stroke:#a60
  classDef ok fill:#c6e0b4,stroke:#4a7
```

## 3. Reading the map

1. **Gaps cluster in the core order-to-stock chain**: inventory, order release, returns and approvals (red) — the same chain where Phase 02 measured the leakage.
2. **Two enabling capabilities are as weak as the core ones they support**: data governance and customer data (maturity 1). Without them a platform would inherit untrusted data (RSK-02).
3. **Three capabilities need no change** (strategy, range, supplier management). Money spent there would not move the objectives.

## 4. Capability to module and process trace

| Capability | Module (D01.10) | Process (D03.03) | Objective |
|---|---|---|---|
| CAP-06 Inventory management | M-01 | PRC-06, PRC-07 | BO-01 |
| CAP-07 Order management | M-02 | PRC-01, PRC-02 | BO-02 |
| CAP-05 Purchase approval | M-03 | PRC-03 | BO-03 |
| CAP-09 Returns and refunds | M-04 | PRC-04 | BO-04 |
| CAP-10, CAP-11 Service, customer data | M-05 | PRC-05 | BO-04 |
| CAP-13 Reporting | M-06 | PRC-09 | BO-05 |
| CAP-16, CAP-02 Access, governance | M-07 | PRC-10 | BO-05 |
| CAP-17, CAP-12 Workforce, store operations | M-08 | PRC-11 | BO-06 |

> **Fictional case study.**
