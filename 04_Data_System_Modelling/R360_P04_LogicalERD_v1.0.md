# D04.03 — LOGICAL ERD (CROW'S FOOT NOTATION)

`R360_P04_LogicalERD_v1.0`
**Date:** 31 August 2026 · **Evidence type:** DESIGN-ONLY · **Owner:** Lead BA

> `[Applied knowledge: Ch 13 Logical ERD · Crow's foot notation · Keys, cardinality and multiplicity · Normalisation]`

> The diagram below is **generated from the same model definition** that produces the SQL (`D04.04`) and the data dictionary (`D04.09`), so the three cannot disagree. Mermaid draws crow's foot symbols natively.

---

## 1. Reading crow's foot notation

| Symbol | Meaning |
|---|---|
| `||` | exactly one |
| `o{` | zero or many |
| `|{` | one or many |
| PK, FK, UK | primary key, foreign key, unique key |

## 2. The logical model (22 entities, 152 attributes, 28 relationships)

```mermaid
erDiagram
    customer ||--o{ customer_order : places
    customer_order ||--|{ order_line : contains
    product ||--o{ order_line : appears_on
    location ||--o{ customer_order : fulfils
    customer_order ||--o{ shipment : ships_as
    carrier ||--o{ shipment : carries
    location ||--o{ stock_level : holds
    product ||--o{ stock_level : stocked_as
    location ||--o{ stock_movement : records
    product ||--o{ stock_movement : moves_in
    location ||--o{ stock_count : counts
    product ||--o{ stock_count : counted_in
    location ||--o{ stock_transfer : sends
    location ||--o{ stock_transfer : receives
    customer_order ||--o{ exception_record : raises
    customer_order ||--o{ return_request : leads_to
    return_request ||--o{ refund : results_in
    supplier ||--o{ purchase_request : supplies_via
    purchase_request ||--|{ approval : needs
    customer ||--o{ customer_contact : makes
    customer_order ||--o{ customer_contact : prompts
    customer_order ||--o{ notification : triggers
    role ||--o{ app_user : grants
    app_user ||--o{ audit_log : performs
    app_user ||--o{ purchase_request : requests
    app_user ||--o{ approval : approves
    app_user ||--o{ customer_contact : handles
    app_user ||--o{ return_request : decides
    customer {
        int customer_id PK
        str full_name
        str email UK
        str phone
        bool marketing_consent
        ts created_at
    }
    product {
        str sku PK
        str product_name
        str category
        str abc_class
        decimal unit_cost
        bool is_active
    }
    location {
        str location_id PK
        str location_type
        str location_name
        str state
        bool is_active
    }
    stock_level {
        str location_id PK
        str sku PK
        int on_hand_qty
        int reserved_qty
        ts updated_at
        str source
    }
    stock_movement {
        int movement_id PK
        str location_id FK
        str sku FK
        str movement_type
        int qty
        ts occurred_at
        str ref_type
        str ref_id
        int recorded_by FK
    }
    stock_count {
        str count_id PK
        date count_date
        str location_id FK
        str sku FK
        int system_qty
        int counted_qty
        int counted_by FK
    }
    customer_order {
        str order_id PK
        int customer_id FK
        str channel
        str store_id FK
        str delivery_state
        str fulfil_location_id FK
        ts order_ts
        ts payment_ts
        ts release_ts
        ts dispatch_ts
        date promised_date
        ts delivered_ts
        str order_status
        decimal order_value
        str category_main
        bool promo_week
        bool error_flag
    }
    order_line {
        str order_id PK
        int line_no PK
        str sku FK
        int qty
        decimal unit_price
        bool stock_issue
    }
    carrier {
        str carrier_id PK
        str carrier_name
        bool is_active
    }
    shipment {
        int shipment_id PK
        str order_id FK
        str carrier_id FK
        str tracking_no
        ts dispatched_at
        ts delivered_at
    }
    stock_transfer {
        int transfer_id PK
        str from_location_id FK
        str to_location_id FK
        str sku FK
        int qty
        str order_id FK
        str transfer_status
        ts requested_at
        ts received_at
    }
    exception_record {
        int exception_id PK
        str order_id FK
        str exception_type
        int raised_by FK
        ts raised_at
        ts resolved_at
        str note
    }
    return_request {
        str return_id PK
        str order_id FK
        ts request_ts
        str channel
        str handled_by_unit
        str reason
        str return_status
        bool standard_check_done
        ts decision_ts
        int decided_by FK
    }
    refund {
        int refund_id PK
        str return_id FK
        decimal refund_amount
        ts issued_at
        bool without_valid_return
    }
    supplier {
        int supplier_id PK
        str supplier_name
        str order_email
        bool is_active
    }
    purchase_request {
        str request_id PK
        int supplier_id FK
        int requested_by FK
        ts request_ts
        dec value_aud
        str request_status
        bool is_urgent
        bool expedited_freight
        str expedite_reason_code
    }
    approval {
        int approval_id PK
        str request_id FK
        int approver_id FK
        str tier
        ts due_ts
        ts decided_ts
        str decision
    }
    customer_contact {
        str contact_id PK
        int customer_id FK
        str order_id FK
        str channel
        str reason
        ts contact_ts
        ts first_response_ts
        ts resolved_ts
        int csat_score
        int handled_by FK
    }
    app_user {
        int user_id PK
        str user_name
        str role_id FK
        str location_id FK
        bool is_active
    }
    role {
        str role_id PK
        str role_name
        bool can_approve_refund
        decimal refund_limit_aud
    }
    notification {
        int notification_id PK
        str order_id FK
        str notification_type
        ts sent_at
    }
    audit_log {
        int audit_id PK
        int user_id FK
        str action
        str entity_name
        str entity_key
        ts occurred_at
        str detail
    }
```

## 3. Keys and multiplicity decisions

| Decision | Detail |
|---|---|
| Business keys kept | `order_id` (SO-nnnnnn), `return_id` (RT-nnnnnn), `request_id` (PR-nnnn), `contact_id` (CT-nnnnnn), `count_id` (SC-nnnnn), `sku`, `location_id` are existing identifiers in the dataset and stay as keys |
| Surrogate keys added | `customer_id`, `movement_id`, `shipment_id`, `transfer_id`, `exception_id`, `refund_id`, `approval_id`, `notification_id`, `audit_id`, `user_id`, `supplier_id` for entities that have no business key today |
| Composite keys | `stock_level (location_id, sku)`; `order_line (order_id, line_no)` |
| Optional relationships | `customer_order.customer_id` (guest checkout), `customer_contact.order_id`, `stock_transfer.order_id` |
| Mandatory many | An order must have at least one line (`1..N`); enforced by rule VR-19 because SQL cannot express it as a column constraint |
| Two relationships between the same pair | `stock_transfer` has `from_location_id` and `to_location_id` to Location |

## 4. Normalisation check

| Form | Check | Result |
|---|---|---|
| 1NF | No repeating groups; every attribute holds one value | Pass: items are in `order_line`, not a list on the order |
| 2NF | Every non-key attribute depends on the whole key | Pass: `stock_level.on_hand_qty` depends on location and product together; `order_line.unit_price` on order and line |
| 3NF | No non-key attribute depends on another non-key attribute | Pass, with two deliberate exceptions below |

**Deliberate denormalisations**

1. `customer_order.category_main` repeats information derivable from order lines. It is kept because the Phase 02 dataset and KPI reporting use it and the dataset has no lines. It is derived and refreshed from lines when lines exist.
2. `customer_order.order_value` is derivable from lines; kept to avoid recalculation in reports and to allow the cleaned history to load.
Both are tracked as rules (VR-04, VR-19).

## 5. Chen's versus crow's foot

| | Chen (`D04.02`) | Crow's foot (this document) |
|---|---|---|
| Strength | Shows relationships as things with their own name | Compact; maps directly to tables and keys |
| Best audience | Business agreement on meaning | Developers and database designers |
| Weakness | Space-hungry when attributes are shown | Hides the relationship as a concept |

## 6. Limits

The model is a design. No data from real systems was available; the dataset contains no customers, lines or movements. Names follow `snake_case` for the physical model.

> **Fictional case study.**
