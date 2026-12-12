# D11.09 — User Manuals

`R360_P11_UserManuals_v1.0`
**Date:** 11 December 2026 · **Evidence type:** Design-only (draft against the mock-up) · **Owner:** Lead BA

> `[Applied knowledge: Ch 29 User documentation · Role-based guides · Quick reference · Job aids]`

---

> Short guides for each role, written the way the work is done. **Draft status:** they are based on the acceptance criteria (D06.09), the rules (D06.07) and the Canvas mock-up (D08.09), which is the only version of the screens that exists. Every step must be re-checked on the built app before training (checklist R-27). Settings that are still proposed are marked (proposed). Keep each guide to one page when printed.

## How to read the guides
Screens are named as in the design: SCR-01 Stock lookup, SCR-02 Orders waiting, SCR-03 Pick list, SCR-04 Exceptions, SCR-05 Approvals, SCR-06 Return check, SCR-07 Indicators (read only), SCR-08 Settings (administrators). You see only the screens your role is allowed to use.

## Guide 1. Store staff
**Look up stock (SCR-01)**
1. Type the product name or SKU and press **Search**.
2. Read **available** stock for your site and for other sites. Available = on hand minus reserved (RULE-01).
3. Promise a customer only what is available. If the product is not stocked at your site, the screen says so.

**Click and collect (store)**
1. When the order is ready, mark it ready so the customer is told.
2. When the customer collects, record the collection.

**Start a return**
1. Open the order and record the return request (reason, item). Do not refund anything yet.
2. Go to Guide 4 for the check.

## Guide 2. Warehouse (picker, supervisor, dispatcher)
**See what is waiting (SCR-02)**
1. Orders paid and waiting are listed oldest first, with how long each has waited.
2. A paid order is released within 4 trading hours, or 12 hours if paid at the weekend (RULE-02; proposed).

**Release an order (supervisor)**
1. Select the order and press **Release**. The stock is reserved for it.
2. If there is not enough available stock the app says "Cannot release" and why (RULE-01). Raise an exception (below) instead of releasing part of the order.

**Pick (SCR-03)**
1. Open your site's pick list; collect all lines in one walk.
2. For each line press **Picked** when you have it, or **Short** if you cannot find enough.
3. A short pick records an exception straight away; do not write it on a slip (RULE-03).

**Exceptions (SCR-04, supervisor)**
1. Open the exception and choose how to resolve it from the list agreed with the Product Owner (alternate site, transfer from another site, partial shipment or refund; the final list is still to be confirmed).
2. Press **Tell customer**. The customer is told once (RULE-04). Pressing it twice does not send two notices.
3. Press **Close** only after the customer has been told; the app refuses otherwise ("Cannot close: customer has not been told").

**Dispatch.** Record the carrier and tracking number so customers can be given tracking.

**Counts.** Record a cycle count. If the count differs from the system by more than 5% or 3 units, whichever is larger, recount before any adjustment (RULE-12; proposed). Change stock only through a movement with a reason (RULE-11).

## Guide 3. Customer Service
1. Find the order; read its status and age so you can answer without phoning the warehouse.
2. If the order has an exception, read what the customer was already told before you reply.
3. Do not tell the customer anything the app has not recorded; the notice is sent once by the system.
4. Where a call is needed (the customer cannot be reached by message), the app creates a call task; record the outcome.

## Guide 4. Returns and refunds (service agent and supervisor)
**Return check (SCR-06)**
1. Tick all four items of the standard check: condition, proof, order match and reason.
2. Press **Complete check**. Until all four are ticked the app says "The standard check is not complete" and blocks the refund (RULE-08).
3. The app proposes the refund amount. A refund cannot be more than the order value; a partial refund needs a reason (RULE-09).
4. If the refund is above AUD 250 (proposed), the button becomes **Send to supervisor** (RULE-10). The supervisor sees it and decides.

## Guide 5. Approvers (purchase requests)
1. Requests arrive by value: under AUD 8,000 the Procurement Manager; AUD 8,000 to 25,000 the COO tier; over AUD 25,000 the CFO (RULE-05). The approver for the middle tier is still to be named (ISS-23).
2. Open **Approvals (SCR-05)**; read the value, reason and whether expedited freight is asked for (a reason code is required, RULE-07).
3. Press **Approve** or **Reject**. A rejection needs a note so the requester knows why.
4. If you do not decide within your limit (Procurement 8 h, COO 24 h, CFO 48 h, working hours; proposed) a reminder goes at half the limit and then the request goes to your named delegate (RULE-06).

## Guide 6. Store managers
1. Use the weekly view (SCR-07) to see count accuracy, release delay and return check rate. It is read only.
2. Check that every process has an owner and a deputy (RULE-14) and use the standard checklist (US-38).
3. Support your champion: release them for questions and coaching (US-43).
4. Plan counts weekly and not in peak trading (RULE-13).

## Guide 7. Administrators (IT)
1. Assign roles by job, never "Everyone" (US-35, D08.07). Remove leavers' access the same day (ISS-16).
2. Settings (SCR-08): tiers, clocks, tolerances and the refund limit can be changed without a developer; every change is audited (NFR-13). Do not change a limit without a change request (D06.15).
3. Watch failed flow runs and the hourly import every day in hypercare (D11.07).

## Quick reference
| Rule | In plain words |
|---|---|
| RULE-01 | Release only if available stock covers the line |
| RULE-03 | A short pick raises an exception first |
| RULE-04 | Tell the customer once before closing an exception |
| RULE-08 | No refund before the return check is complete |
| RULE-10 | Refunds over AUD 250 (proposed) go to a supervisor |
| RULE-11 | Stock changes only by a movement with a reason |
| RULE-12 | Recount if the difference is over 5% or 3 units (proposed) |
| RULE-18 | Never put customer personal data in a shared sheet |

## What to do when something looks wrong
1. Do not work around a rule by changing stock by hand or typing over a figure (RULE-11).
2. Ask your champion (L1). If not fixed in 15 minutes, they log a ticket (D11.07).
3. If a refund, stock figure or approval looks wrong, stop and tell your supervisor first: it may be a Severity 1.
4. Use the manual routines until told otherwise during the 5 working days after go-live (D11.06).

## Maintenance
Guides are versioned with the solution: a change to a screen, rule or limit changes the matching guide in the same release. The Lead BA owns them until closure; the Product Owner then owns them.


---
> **Fictional case study.** Retail360 is an invented retailer. All figures are synthetic; meetings, rehearsals, go/no-go decisions and sign-offs are simulated, role-played or not yet held. AI use: see README, “How AI was used”.
