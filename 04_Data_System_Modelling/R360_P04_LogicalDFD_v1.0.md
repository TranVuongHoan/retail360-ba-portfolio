# D04.07 — LOGICAL DATA FLOW DIAGRAMS

`R360_P04_LogicalDFD_v1.0`
**Date:** 1 September 2026 · **Evidence type:** DESIGN-ONLY · **Owner:** Lead BA

> `[Applied knowledge: Ch 13 DFD · Logical vs physical · Context, Level 0, Level 1 · Balancing]`

A **logical** DFD shows *what* the business does with data, regardless of who or which tool does it. Notation: external entity = rectangle, process = rounded box, data store = open cylinder, flows labelled.

---

## 1. Level 0 (with stores)

```mermaid
flowchart LR
    CUS([Customer])
    SUP([Supplier])
    CAR([Carrier])
    P1(1.0 Take and confirm order)
    P2(2.0 Manage stock)
    P3(3.0 Fulfil and deliver)
    P4(4.0 Handle returns and refunds)
    P5(5.0 Procure and approve)
    P6(6.0 Serve and notify customer)
    D1[(D1 Orders)]
    D2[(D2 Stock)]
    D3[(D3 Returns)]
    D4[(D4 Purchasing)]
    D5[(D5 Contacts and exceptions)]
    CUS -->|order, payment| P1 --> D1
    D1 -->|paid order| P3
    P2 <-->|levels, movements| D2
    D2 -->|availability| P1
    D2 -->|picks, shortfalls| P3
    P3 -->|parcel| CAR
    CAR -->|tracking events| P3
    P3 -->|delivery status| D1
    P3 -->|exception| D5
    CUS -->|return request| P4 --> D3
    P4 -->|refund| CUS
    D1 -->|order data| P4
    P5 <-->|requests, approvals| D4
    SUP -->|goods, invoice| P5
    P5 -->|receipt| P2
    D5 --> P6
    P6 -->|updates, answers| CUS
    CUS -->|enquiry| P6
```

## 2. Level 1 — process 3.0 Fulfil and deliver

```mermaid
flowchart LR
    D1[(D1 Orders)]
    D2[(D2 Stock)]
    D5[(D5 Exceptions)]
    CAR([Carrier])
    P31(3.1 Release order)
    P32(3.2 Pick and check stock)
    P33(3.3 Pack and label)
    P34(3.4 Dispatch and track)
    P35(3.5 Raise exception)
    D1 -->|paid order| P31
    P31 -->|pick list| P32
    D2 -->|stock position| P32
    P32 -->|stock used| D2
    P32 -->|picked lines| P33
    P32 -->|shortfall| P35
    P33 -->|parcel| P34
    P34 -->|handover| CAR
    CAR -->|scan events| P34
    P34 -->|status| D1
    P35 -->|exception record| D5
```

## 3. Balancing check

| Level 0 flow into 3.0 | Appears at Level 1 |
|---|---|
| paid order | into 3.1 |
| availability and picks | into 3.2 |
| parcel and tracking events | 3.4 and Carrier |
| exception | 3.5 |
| delivery status | 3.4 to D1 |

All Level 0 flows of process 3.0 are accounted for; no flow appears at Level 1 that does not exist at Level 0.

## 4. Logical-to-data link

| Store | Tables (D04.03) |
|---|---|
| D1 Orders | customer_order, order_line, shipment |
| D2 Stock | stock_level, stock_movement, stock_count, stock_transfer, location, product |
| D3 Returns | return_request, refund |
| D4 Purchasing | purchase_request, approval, supplier |
| D5 Contacts and exceptions | customer_contact, exception_record, notification |

> **Fictional case study.**
