# D06.05 — Business Rules Catalog

`R360_P06_BusinessRulesCatalog_v1.0`
**Date:** 16 September 2026 · **Evidence type:** Simulated · **Owner:** Lead BA

> `[Applied knowledge: Business rules · Constraint, derivation, action enabler, definition · Rule to requirement trace]`

> Rule types follow the usual four: Definition, Constraint, Derivation, Action enabler. Items marked *proposed* have no owner confirmation (ISS-04, 05, 08).

| ID | Name | Rule | Type | Source | Enforced by | Validation rule | Used by |
|---|---|---|---|---|---|---|---|
| RULE-01 | Available stock | Available = on hand minus reserved. An order line is released only if available is at least the line quantity. | Constraint | D04.05, BP-01 | Application | VR-11 | FR-01, FR-06, FR-11 |
| RULE-02 | Release timing | A paid order is released within 4 trading hours of payment (proposed). An order paid at a weekend is released by the on-duty supervisor within 12 hours, not held until Monday. | Action enabler | FND on release delay (56.2 h) | Process and application | — | FR-10, FR-12 |
| RULE-03 | Short pick | A short pick raises an exception before any substitute or partial shipment is chosen. | Constraint | UC-03, UC-04 | Application | — | FR-14, FR-19 |
| RULE-04 | Notify before close | An exception cannot be closed until the customer has been notified once. | Constraint | D04.06 | Application | — | FR-21, FR-22 |
| RULE-05 | Approval tiers | Under AUD 8,000: Procurement Manager. AUD 8,000 to 25,000: COO. Over AUD 25,000: CFO. | Definition | D01.09 | Application | VR-15 | FR-25, FR-28 |
| RULE-06 | Approval clock | Clock limits (proposed): Procurement 8 h, COO 24 h, CFO 48 h, working hours. Reminder at half the limit. At expiry the request goes to the named delegate. | Action enabler | D03.12, DEC-07 | Application | — | FR-27 |
| RULE-07 | Expedited freight reason | Expedited freight needs a reason code. | Constraint | FND, L4 | Application | VR-16 | FR-26 |
| RULE-08 | Check before refund | No refund is approved until the standard return check is complete. | Constraint | FND-11, PRC-04 | Application | VR-14 | FR-31, FR-32 |
| RULE-09 | Refund limit by order | A refund cannot exceed the order value; a partial refund needs a reason. | Constraint | D04.11 | Application | VR-10 | FR-33 |
| RULE-10 | Agent refund limit | Refunds above AUD 250 (proposed) need a supervisor. | Constraint | D03.13, to confirm with ST-10 | Application | — | FR-34 |
| RULE-11 | Stock changes are movements | Stock quantity is changed only by a recorded movement with a reason; no overwriting. | Constraint | D04.07, RC-01 | Application and database | VR-13 | FR-04 |
| RULE-12 | Count tolerance | A count differing from the system by more than 5% or 3 units (the larger) is recounted before adjustment (proposed). | Derivation | UC-07 | Application | VR-12 | FR-03, FR-05 |
| RULE-13 | Count timing | Counts follow a weekly plan per site and are not done during peak trading. | Constraint | RSK-02, POPIT | Process | — | FR-08 |
| RULE-14 | Owner and deputy | Each process has a named owner and a deputy; no person owns more than three processes without Steering approval (proposed). | Constraint | D03.13, RSK-17 | Process | — | process only |
| RULE-15 | Audit entry | Every change to stock, refund or approval writes an audit entry (user, time, before and after). | Constraint | BP-07 | Application and database | — | FR-40 |
| RULE-16 | Known category | An order must carry a known category. | Constraint | C-06 | Application | VR-05 | FR-42 |
| RULE-17 | Delivered needs a date | An order is DELIVERED only with a delivery time. | Constraint | D04.11 | Database | VR-07 | FR-42 |
| RULE-18 | No customer data in shared sheets | Personal customer data is not stored in the shared stock record. | Constraint | D05.09 S9 | Process and design | — | process only |
| RULE-19 | Freeze | No live operational change from 17 Nov 2026 to 31 Jan 2027; emergency changes need a change request. | Constraint | DEC-03 | Governance | — | process only |
| RULE-20 | Staged release | The second release of funds follows the evidence check (about 9 Nov). | Constraint | DEC-08, D05.13 | Governance | — | process only |
| RULE-21 | Benefit owner | Each leakage line has a named benefit owner who accepts the monthly measure. | Constraint | DEC-09 | Governance | — | FR-38 |
| RULE-22 | Valid order status moves | Order status changes only along the allowed life cycle. | Constraint | D04.06 | Application and database | — | FR-15 |

## Rules that rely on an unconfirmed value
RULE-02 (4 h and 12 h release limits, proposed), RULE-06 (clock limits, ISS-08), RULE-10 (AUD 250, ISS-05), RULE-12 (tolerance, ISS-04), RULE-14 (limit of three processes, proposed).


---
> **Fictional case study.** Retail360 is an invented retailer. All figures are synthetic; interviews, workshops and sign-offs are simulated or role-played. AI use: see README, “How AI was used”.
