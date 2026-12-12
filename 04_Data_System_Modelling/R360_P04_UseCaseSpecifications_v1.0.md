# D04.14 — USE CASE SPECIFICATIONS

`R360_P04_UseCaseSpecifications_v1.0`
**Date:** 3 September 2026 · **Evidence type:** DESIGN-ONLY · **Owner:** Lead BA

> `[Applied knowledge: Ch 14 Use case specification · Preconditions, main and alternative flows, postconditions · Business rules]`

Five key use cases are specified in full; the other eleven in `D04.13` are specified in Phase 06 as requirements.

---

## UC-03 — Pick order

| Field | Content |
|---|---|
| Actor | Picker (ACT-02); Carrier is not involved |
| Goal | Collect every line of a released order, with true stock |
| Trigger | Order reaches status RELEASED |
| Preconditions | Order paid; stock reserved; picker signed in with the Picker role |
| Data | customer_order, order_line, stock_level, stock_movement, exception_record |
| **Main flow** | 1. The app shows the pick list for the picker's site. 2. The picker scans or confirms each line (includes UC-02 check at the shelf). 3. The system writes a stock movement per line. 4. When all lines are picked the order moves to PICKED. |
| **Alternative flows** | A1 Shelf holds less than ordered: UC-04 Raise exception is extended; the picker records the quantity found; the order returns to PAID and is reassigned or split. A2 Wrong item in location: picker flags a count variance, which extends UC-07. |
| Postconditions | Order PICKED or exception OPEN; stock level and movements updated |
| Business rules | A line cannot be picked beyond reserved quantity (VR-11); a shortfall always creates an exception (state diagram, D04.06) |
| Measures | KPI-05 stock accuracy; stock issue at pick (baseline 8.06% of orders) |
| Source of need | BP-01, BP-02; PRC-01 |

## UC-04 — Raise exception

| Field | Content |
|---|---|
| Actor | Staff (picker, store, dispatcher) |
| Trigger | Shortfall, damage, wrong item or late carrier detected |
| Preconditions | The order exists and is not DELIVERED |
| **Main flow** | 1. Staff select the order and exception type. 2. The system records quantity, site and time. 3. The system proposes options (alternate site, transfer, partial shipment, refund). 4. Staff choose one. 5. UC-05 Notify customer is included and runs. 6. The exception moves to NOTIFIED then CLOSED when action completes. |
| Alternative flows | A1 Customer already contacted: link the contact and skip duplicate notice. A2 No option available: escalate to the order owner (Aisha Karim's team) |
| Postconditions | Exception record exists; customer told once; audit entry written |
| Business rules | Cannot close without NOTIFIED |
| Source | BP-08; gaps GAP series in D03 |

## UC-10 — Decide return and refund

| Field | Content |
|---|---|
| Actor | Service agent (ACT-05) |
| Trigger | Return request in status REQUESTED |
| Preconditions | Original order found; item within policy window |
| **Main flow** | 1. The agent opens the request and the order. 2. The standard check is run (UC-11 included): condition, proof, order match. 3. The agent approves or rejects. 4. If approved, the refund amount is proposed from the order lines. 5. The agent confirms; refund issued; customer notified. 6. Audit entry written (UC-16). |
| Alternative flows | A1 Partial refund: amount below line value with reason. A2 Item not received: refund held in APPROVED until receipt is recorded. A3 Value over agent limit: routes to a supervisor (limit to be decided in Phase 06) |
| Postconditions | Return REFUNDED or REJECTED |
| Business rules | VR-14 blocks approval without the check; VR-10 refund not above order value |
| Measures | Return cycle 87.6 h baseline; check done 68.8%; leak 6.55% without versus 1.39% with check |
| Source | BP-05; PRC-04; gaps with three units sharing the decision |

## UC-13 — Approve purchase request

| Field | Content |
|---|---|
| Actor | Approver (ACT-07: COO or CFO); Procurement manager for under AUD 8,000 |
| Trigger | A purchase request enters a review state |
| Preconditions | Request complete; value and reason present; expedited freight has a reason code (VR-16) |
| **Main flow** | 1. The system finds the tier from the value. 2. The approver gets a task with the request and history. 3. The approver approves or rejects with a note. 4. Status updates; the requester is told. 5. Audit entry written. |
| Alternative flows | A1 No decision within the time limit: a reminder, then escalation to the delegate. A2 Freeze period DEC-03 (17 Nov 2026 to 31 Jan 2027): only emergency approvals changed in the live system |
| Postconditions | Request APPROVED or REJECTED with timestamp |
| Business rules | Tiers: Procurement under 8,000; COO up to 25,000; CFO over 25,000; VR-15 |
| Measures | Approval mean 58.8 h baseline; CFO tier 86.1 h; 2.7% within 8 h |
| Source | BP-03; PRC-03; ISS and RSK on approver availability |

## UC-07 — Cycle count

| Field | Content |
|---|---|
| Actor | Staff |
| Trigger | Weekly count plan or a variance flag |
| Preconditions | Count list issued for the site; system quantity frozen for the line while counting |
| **Main flow** | 1. The app lists products to count. 2. Staff enter counted quantity. 3. The system compares with on hand and records the variance. 4. A variance within tolerance is adjusted automatically with a reason; above tolerance extends to UC-08 or a recount. 5. Stock level and movement updated. |
| Alternative flows | A1 Negative or missing entry rejected (VR-12). A2 Repeated variance on a product triggers a root-cause flag to the warehouse manager |
| Postconditions | Count recorded; stock level corrected |
| Business rules | Adjustments are movements, never overwrites; tolerance is a decision for Phase 06 |
| Measures | Count accuracy 80.3% baseline; system overstates 12.6% of lines |
| Source | BP-01; PRC-06 |

## Cross-check

| Use case | State diagram | Validation rules | Tables touched |
|---|---|---|---|
| UC-03 | Order, Exception | VR-11 | order, stock_level, stock_movement, exception |
| UC-04 | Exception | none new | exception, notification |
| UC-10 | Return | VR-10, 14 | return, refund |
| UC-13 | Purchase request | VR-15, 16 | purchase_request, approval |
| UC-07 | none | VR-12 | stock_count, stock_level, stock_movement |

> **Fictional case study.**
