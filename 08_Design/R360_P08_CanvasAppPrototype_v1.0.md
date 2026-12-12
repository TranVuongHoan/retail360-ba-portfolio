# D08.09 — Canvas App Prototype

`R360_P08_CanvasAppPrototype_v1.0`
**Date:** 6 November 2026 · **Evidence type:** Simulated · **Owner:** Lead BA

> `[Applied knowledge: Ch 41 Canvas app · Power Apps Studio · Controls · Formulas and functions · Browse, detail, edit screens · Excel data source]`

> **What this is.** An interactive HTML mock-up (`R360_P08_CanvasAppPrototype_v1.0.html`, open in any browser) that behaves like the canvas app: eight screens, role switch, working rules and an audit list. **What it is not.** It is not a Power Apps app: no `.msapp`, no Dataverse, no Studio session. Its code is JavaScript. The Power Fx below is the formula **design** a maker would enter; it has not been run.

## 1. How to use the mock-up
Choose a role at the top (SR-01 to SR-12) and a site. Screens a role cannot open are greyed. Try: release an order as SR-04 (SO-100233 is refused: no stock), pick as SR-03 (Short raises an exception), close an exception as SR-04 (Close stays off until the customer is told), approve as SR-07 or SR-08, check and refund a return as SR-05 (refund stays off until the check is complete; RT-000872 goes to a supervisor).

## 2. Screens, controls and data
| Screen | Main controls | Data source (Dataverse table) | Stories |
|---|---|---|---|
| SCR-01 Stock lookup | Text input, gallery, label | r360_stock_level, r360_product, r360_location | US-01 |
| SCR-02 Orders waiting | Gallery with Release button | r360_customer_order, r360_order_line | US-09, 10 |
| SCR-03 Pick list | Gallery with Picked and Short buttons | r360_order_line, r360_exception_record | US-11, 12, 17 |
| SCR-04 Exceptions | Dropdown, buttons | r360_exception_record, r360_notification | US-18, 19, 20 |
| SCR-05 Approvals | Gallery, text input, buttons | r360_approval, r360_purchase_request | US-23, 24, 25 |
| SCR-06 Return check | Checkboxes, buttons | r360_return_request, r360_refund | US-27, 28, 29, 31 |
| SCR-07 Indicators | Read-only table | r360_weekly_indicator | US-33, 46 |
| SCR-08 Settings and audit | Read-only tables | r360_setting, r360_audit_log | US-35, 36 |

The course material uses an Excel file as a data source for a first canvas app. For Retail360 an Excel source is **not** used: it cannot enforce roles or relationships and would recreate the private-sheet problem (US-45). Excel appears only in the one-off import (D08.06).

## 3. Formula design (Power Fx, not run)
```
// SCR-01: available stock by site (delegable filter on indexed key)
Filter(r360_stock_level, 'r360 Product'.'SKU' = txtSearch.Text)
// available = on hand - reserved (RULE-01)
ThisItem.r360_on_hand_qty - ThisItem.r360_reserved_qty

// SCR-02: age in hours and colour (RULE-02)
DateDiff(ThisItem.r360_payment_ts, Now(), TimeUnit.Hours)
If(Value(lblAge.Text) > 12, Color.Red, If(Value(lblAge.Text) > 4, Color.Orange, Color.Green))

// SCR-02: Release button visible only to the supervisor team (BR-DV-11); the flow checks again
btnRelease.DisplayMode = If(User().Email in colSupervisors.Mail, DisplayMode.Edit, DisplayMode.Disabled)
btnRelease.OnSelect = 'R360-ReleaseOrder'.Run(ThisItem.r360_order_id)

// SCR-04: Close is available only after a notice exists (RULE-04)
btnClose.DisplayMode = If(CountRows(Filter(r360_notification, order_id = ThisItem.order_id)) > 0 && !IsBlank(ddResolution.Selected), DisplayMode.Edit, DisplayMode.Disabled)

// SCR-06: refund allowed only after the standard check (RULE-08) and by limit (RULE-10)
btnRefund.DisplayMode = If(ThisItem.r360_standard_check_done, DisplayMode.Edit, DisplayMode.Disabled)
btnRefund.Text = If(ThisItem.refund_amount > Value(LookUp(r360_setting, setting_key = "AGENT_REFUND_LIMIT").setting_value), "Send to supervisor", "Refund")
```
**Delegation.** Filters on non-indexed columns over large tables are not delegated and return only the first rows (500 by default, up to 2,000). Every gallery above filters on an indexed key or a site; the stock lookup spike in sprint 1 tests this with 50,000 rows (RSK-35).

## 4. What the mock-up proves and does not prove
Scripted run in a real browser (D08.12): every row below passed.

| Test | Result | Actions |
|---|---|---|
| T1 stock lookup (SR-01) | all sites listed | 1 |
| T2 release order (SR-04) | released, stock reserved | 2 |
| T2b release with no stock (SR-04) | refused (RULE-01) | 2 |
| T3 confirm a pick line (SR-03) | line picked | 2 |
| T4 record a shortfall (SR-03) | exception raised | 2 |
| T5 resolve exception (SR-04) | close disabled until notice: True / True, then enabled: True | 4 |
| T6 approve request (SR-07) | approved (note typed counts 1) | 3 |
| T7 return check and refund (SR-05) | refund disabled before check: True; incomplete check refused: True; refunded: True | 7 |
| T7b refund above agent limit (SR-05) | sent to supervisor | — |
| T8 store associate cannot release (SR-01) | Release disabled: True | — |
| T9 executive viewer sees one screen (SR-11) | enabled screens: 1 | — |
| T10 agent cannot read audit (SR-05) | audit hidden | — |

Does **not** prove: speed on real data, mobile behaviour, delegation, Dataverse security enforcement, or user acceptance.


---
> **Fictional case study.** Retail360 is an invented retailer. All figures are synthetic; meetings, walkthroughs and sign-offs are simulated or role-played. No Microsoft tenant, Power Apps Studio or Dataverse environment was used: designs and prototypes are specifications and HTML mock-ups. AI use: see README, “How AI was used”.