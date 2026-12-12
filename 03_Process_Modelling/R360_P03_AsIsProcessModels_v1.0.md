# D03.04 — AS-IS PROCESS MODELS

`R360_P03_AsIsProcessModels_v1.0`
**Date:** 20 August 2026 · **Evidence type:** Actual (models); step times come from synthetic data and simulated observation · **Owner:** Lead BA

> `[Applied knowledge: Ch 12 Business process mapping · Flow charts · BPMN notation (approximated in Mermaid) · Bottleneck, rework and hand-off analysis]`

> **Notation note.** The plan asks for Visio (.vsdx) and PDF. These models are Mermaid swimlane flow charts that render on GitHub and approximate BPMN: rounded start/end, rectangles for tasks, diamonds for gateways. A `.vsdx` redraw is an open item. Red-outlined steps are problems found in Phase 02.

---

## 1. How to read the models

| Marker | Meaning |
|---|---|
| Pain (red) | Bottleneck, rework, hand-off or workaround proven in Phase 02 |
| Lane | Who does the step |
| Label | Phase 02 measure where one exists |

## 2. PRC-01 Online order to delivery — As-Is

```mermaid
flowchart TB
    subgraph CUS["Customer"]
        A(["Pays online"])
        Z(["Receives order or a gap"])
    end
    subgraph WEB["Website and platform"]
        B["Shows stock from nightly file"]
        C["Takes payment"]
    end
    subgraph WHS["Warehouse supervisor"]
        D["Export paid orders to CSV<br/>twice a day, weekdays"]
        E{"Stock sheet shows stock?"}
        F["Email other warehouse<br/>for transfer"]
        G["Re-key release into pick sheet"]
    end
    subgraph PCK["Pickers"]
        H["Walk to shelf"]
        I{"Item there?"}
        J["Search nearby bays<br/>or substitute location"]
        K["Pack, label<br/>handwritten slip if partial"]
    end
    subgraph CAR["Carrier"]
        L["Collect and deliver"]
    end
    A --> B --> C --> D --> E
    E -- yes --> G
    E -- no --> F --> G
    G --> H --> I
    I -- yes --> K
    I -- no --> J --> K
    K --> L --> Z
    classDef pain stroke:#c0392b,stroke-width:3px,fill:#fdecea,color:#000
    class B,D,F,G,J,K pain
```

| Step | Problem | Measure | Type |
|---|---|---|---|
| Show stock | Stock up to 24 hours stale | Count accuracy 80.3%; system overstates 12.6% of lines | Data |
| Export twice a day | Wait for batch | Weekend-paid wait 56.2 h vs 18.4 h (H2) | **Bottleneck** |
| Email for transfer | Untracked hand-off | No status; storytelling SO-070913 | **Hand-off** |
| Re-key release | Duplicate entry | Part of 28.6% avoidable warehouse time | **Rework** |
| Search and substitute | Local knowledge replaces data | Stock not found at pick: 8.1% of orders | **Workaround** |
| Handwritten slip | Exception not visible to customer or CS | Partial orders invisible | Control gap |

**Whole-process measures:** mean processing 29.6 h, median 17.5 h; late 24.8%; error 7.8%; cancelled 2.17%.

## 3. PRC-03 Purchase request and approval — As-Is

```mermaid
flowchart TB
    subgraph REQ["Requester"]
        A(["Needs stock"])
        B["Email request with quote"]
    end
    subgraph PRO["Procurement Manager"]
        C{"Under AUD 8,000?"}
        D["Approve"]
        E["Forward by email"]
        K["Phone supplier to hold price"]
        L{"Supplier holds?"}
        M["Book express freight"]
        N["Raise purchase order"]
    end
    subgraph APR["COO or CFO"]
        F{"Over AUD 25,000?"}
        G["COO decides"]
        H["CFO decides"]
    end
    A --> B --> C
    C -- yes --> D --> N
    C -- no --> E --> F
    F -- no --> G --> N
    F -- yes --> H --> N
    E -.waiting.-> K --> L
    L -- yes --> N
    L -- no --> M --> N
    classDef pain stroke:#c0392b,stroke-width:3px,fill:#fdecea,color:#000
    class B,E,K,M pain
```

| Step | Problem | Measure |
|---|---|---|
| Approval by email | Waits on information, not only the approver (to test, A-03) | Mean 58.8 h, median 47.2 h; only 2.7% within 8 h |
| CFO tier | Slowest tier | 86.1 h (COO 59.9, Procurement Manager 54.9) |
| Express freight bridge | Cost not recorded as caused by delay | Expedited 26.5% of requests; median approval 76.6 h vs 39.1 h (H5) |

## 4. PRC-04 Returns and refunds — As-Is

```mermaid
flowchart TB
    subgraph CUS["Customer"]
        A(["Requests return"])
    end
    subgraph STO["Store"]
        B{"Returned at store?"}
        C["Refund at counter<br/>item checked later"]
    end
    subgraph CSR["Customer Service"]
        D["Verify original order"]
        E{"Standard check done?"}
        F["Check from memory<br/>or skip"]
        G["Decide refund<br/>within agent limit"]
        H["Key refund in portal<br/>note in spreadsheet"]
    end
    subgraph WHS["Warehouse"]
        I["Wait for item<br/>then check"]
        J["Restock or write off"]
    end
    A --> B
    B -- yes --> C --> J
    B -- no --> D --> E
    E -- yes --> G
    E -- no --> F --> G
    G --> I --> H --> J
    classDef pain stroke:#c0392b,stroke-width:3px,fill:#fdecea,color:#000
    class C,F,H,I pain
```

| Step | Problem | Measure |
|---|---|---|
| Three routes, three rules | No standard | Handlers: store 63.1 h, Customer Service 90.6 h, warehouse 136.7 h (H7) |
| Check from memory | Check is optional | Leak 6.55% without check vs 1.39% with (H6); check done 68.8% |
| Double entry | Portal and spreadsheet | Part of CS avoidable time |

Cycle mean 87.6 h; returns rate 9.12%; leakage on the re-test AUD 20,011 a year (L6).

## 5. PRC-05 Customer enquiry — As-Is

```mermaid
flowchart TB
    A(["Customer emails, rings or chats"]) --> B["Agent reads contact"]
    B --> C["Look up in web platform"]
    C --> D["Open warehouse sheet"]
    D --> E{"Answer found?"}
    E -- yes --> H["Reply"]
    E -- no --> F["Ring warehouse or store"]
    F --> G["Wait for call back"]
    G --> H
    H --> I(["Resolved"])
    classDef pain stroke:#c0392b,stroke-width:3px,fill:#fdecea,color:#000
    class C,D,F,G pain
```

Contacts: 28,612 a year (78.4 a day); first response mean 10.5 h overall (email 18.3 h, web chat 6.8 h, phone 2.7 h). 41.4% of agent time is avoidable lookups, chasing and re-keying (`D02.05`).

## 6. Problem summary across the four models

| Type | Count | Examples |
|---|---|---|
| Bottleneck | 3 | Batch release; CFO tier; waiting for warehouse call back |
| Hand-off by email or phone | 5 | Transfer, approval forward, warehouse chase |
| Rework or double entry | 4 | Re-key release; refund keyed twice |
| Workaround replacing data | 4 | Substitute location; check from memory |
| Missing control | 3 | Partial-order slip; optional check; no status |

## 7. Limits

Models describe the dominant path; edge cases (backorders, gift orders, carrier exceptions) are not drawn. Step durations come from simulated protocol analysis (`D02.11`) and are indicative. PRC-02, 06, 07 and 08 are not drawn separately: PRC-02 differs mainly at handover, and PRC-06, 07 and 08 are covered in the stock path of PRC-01 and by the To-Be stock design in `D03.05`.

> **Fictional case study.**
