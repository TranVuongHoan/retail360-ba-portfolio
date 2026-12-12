# D04.05 — UML CLASS DIAGRAM

`R360_P04_UMLClassDiagram_v1.0`
**Date:** 1 September 2026 · **Evidence type:** DESIGN-ONLY · **Owner:** Lead BA

> `[Applied knowledge: Ch 14 UML class diagram · Association, aggregation, composition, generalization · Multiplicity · Operations]`

---

## 1. Why a class diagram as well as an ERD

The ERD (`D04.03`) describes **stored data**. The class diagram adds **behaviour** (operations) and **inheritance**, which is what the Phase 07 build team needs to see rules such as "an approval is routed by value". Core business classes only; reference and audit tables are left out for readability.

## 2. Class diagram

```mermaid
classDiagram
    class Customer {
        +customer_id
        +name
        +email
        +merge(other)
    }
    class CustomerOrder {
        +order_id
        +channel
        +order_status
        +order_value
        +promised_date
        +place()
        +release()
        +cancel()
        +isLate() bool
    }
    class OrderLine {
        +line_no
        +qty
        +unit_price
        +lineTotal() decimal
    }
    class Product {
        +sku
        +category
        +unit_cost
    }
    class Location {
        +location_id
        +location_type
        +state
    }
    class StoreLocation
    class WarehouseLocation
    class OnlineChannel
    class StockLevel {
        +on_hand_qty
        +reserved_qty
        +available() int
        +reserve(qty)
        +adjust(qty, reason)
    }
    class StockMovement {
        +movement_type
        +qty
        +occurred_at
    }
    class StockCount {
        +counted_qty
        +system_qty
        +variance() int
    }
    class Shipment {
        +tracking_no
        +dispatched_at
        +delivered_at
    }
    class ReturnRequest {
        +return_id
        +reason
        +standard_check_done
        +accept()
        +decide()
    }
    class Refund {
        +refund_amount
        +issue()
    }
    class PurchaseRequest {
        +request_id
        +value_aud
        +expedited_freight
        +requiredTier() Tier
    }
    class Approval {
        +tier
        +decided_ts
        +approve()
        +reject()
    }
    class ExceptionRecord {
        +exception_type
        +raisedAt
        +resolve()
    }
    class AppUser {
        +user_id
        +name
    }
    class Role {
        +role_name
    }

    Location <|-- StoreLocation
    Location <|-- WarehouseLocation
    Location <|-- OnlineChannel
    Customer "1" --> "0..*" CustomerOrder : places
    CustomerOrder "1" *-- "1..*" OrderLine : contains
    Product "1" --> "0..*" OrderLine : appears on
    CustomerOrder "1" --> "0..*" Shipment : ships as
    CustomerOrder "1" --> "0..*" ExceptionRecord : raises
    CustomerOrder "1" --> "0..*" ReturnRequest : leads to
    ReturnRequest "1" *-- "0..*" Refund : results in
    Location "1" o-- "0..*" StockLevel : holds
    Product "1" --> "0..*" StockLevel : stocked as
    StockLevel "1" --> "0..*" StockMovement : changed by
    Location "1" --> "0..*" StockCount : counts
    PurchaseRequest "1" *-- "1..*" Approval : needs
    AppUser "1" --> "0..*" Approval : decides
    Role "1" o-- "0..*" AppUser : grants
```

## 3. Relationship types used

| UML relationship | Where | Meaning here |
|---|---|---|
| **Generalization** | Location to Store, Warehouse, Online | Shared attributes; store and warehouse differ in rules (stores hold click and collect, warehouses pick) |
| **Composition** (filled diamond) | Order to lines; return to refunds; purchase request to approvals | The part cannot exist without the whole; deleting is blocked, cancelling cascades logically |
| **Aggregation** (hollow diamond) | Location to stock levels; role to users | Parts can outlive or move between wholes |
| **Association** | All others | Plain navigation |

## 4. Key operations and the rule they carry

| Operation | Rule it implements | Source |
|---|---|---|
| `StockLevel.available()` | on hand minus reserved; never sold when below zero | BP-01, DEC-05 |
| `PurchaseRequest.requiredTier()` | under AUD 8,000 Procurement; up to 25,000 COO; over 25,000 CFO | D01.09, D03 |
| `ReturnRequest.decide()` | blocked until `standard_check_done` is true | VR-14 |
| `CustomerOrder.isLate()` | promised date earlier than delivered time (KPI-01) | KPI-01 |
| `ExceptionRecord.resolve()` | notifies the customer once (STO-02) | |

> **Fictional case study.**
