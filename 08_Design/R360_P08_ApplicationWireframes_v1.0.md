# D08.08 — Application Wireframes

`R360_P08_ApplicationWireframes_v1.0`
**Date:** 6 November 2026 · **Evidence type:** Design-only · **Owner:** Lead BA

> `[Applied knowledge: Wireframing · Low-fidelity screens · Task flows · Accessibility]`

> Eight low-fidelity screens for the canvas app **Retail360 Floor** (tablet landscape), traced to stories and rules. Drawn by script as SVG so each can be viewed in a browser; they are not Figma or Visio files. The back-office screens come from table metadata and are in D08.10.

## 1. Design rules
1. One task per screen; the main button is large (used with gloves on a warehouse floor).
2. A button a user may not use is greyed with a reason, not hidden, except whole screens a role cannot open.
3. Every rule failure shows a message in plain words with the rule behind it (US-37, NFR-11).
4. Status never relies on colour alone: text and colour (NFR-10).
5. Any task on the pick path takes 3 actions or fewer (NFR-08).

## 2. Screens
### SCR-01 Stock lookup
`US-01 · FR-06 · NFR-01`

![SCR-01](wireframes/SCR-01_Stock.svg)

*Target: result within 3 s for 95% of lookups (NFR-01). Search only, 1 action after opening.*

### SCR-02 Paid orders waiting for release
`US-09, 10 · RULE-01, 02`

![SCR-02](wireframes/SCR-02_Orders.svg)

*Oldest first; colour by age (over 4 h amber, over 12 h red). Release button shown to warehouse supervisors only.*

### SCR-03 Pick list
`US-11, 12, 17 · NFR-08`

![SCR-03](wireframes/SCR-03_Pick.svg)

*Confirm a line in 2 actions after the pick list is open (NFR-08: 3 or fewer).*

### SCR-04 Exceptions
`US-18, 19, 20 · RULE-03, 04`

![SCR-04](wireframes/SCR-04_Exceptions.svg)

*Notice goes out within 15 minutes (NFR-16); if no contact method exists a call task is created for Customer Service.*

### SCR-05 Approvals
`US-23, 24, 25 · RULE-05, 06`

![SCR-05](wireframes/SCR-05_Approvals.svg)

*Tier limits and clocks are settings, not code (NFR-13).*

### SCR-06 Return check and refund
`US-27, 28, 29, 31 · RULE-08, 09, 10`

![SCR-06](wireframes/SCR-06_Returns.svg)

*Check is 4 items; the whole task takes 7 actions on the prototype (D08.12), above the 3-action target for the pick task.*

### SCR-07 Weekly indicators
`US-33, 46`

![SCR-07](wireframes/SCR-07_Indicators.svg)

*Layout only: no results are shown because none exist.*

### SCR-08 Settings and audit
`NFR-07, NFR-13`

![SCR-08](wireframes/SCR-08_Settings.svg)

*Read-only in the floor app; edits are made in the operations app by IT administrators.*

## 3. Task flows
| Task | Screens | Actions on the prototype |
|---|---|---|
| Look up stock | SCR-01 | 1 (search) |
| Release an order | SCR-02 | 2 (open screen, Release) |
| Confirm a pick line | SCR-03 | 2 |
| Record a shortfall | SCR-03 then automatic SCR-04 entry | 2 |
| Close an exception | SCR-04 | 4 (open, choose resolution, tell customer, close) |
| Approve a request | SCR-05 | 3 including the note |
| Check a return and refund | SCR-06 | 7 (open, four ticks, complete, refund) |

Actions were counted by script on the HTML prototype (D08.12). Typing in a field counts as one action; role and site selection do not count because a real user's role is fixed.

## 4. Not designed here
Offline use, barcode scanning, phone layout and the customer-facing views. Each is listed as a feedback item in D08.12.


---
> **Fictional case study.** Retail360 is an invented retailer. All figures are synthetic; meetings, walkthroughs and sign-offs are simulated or role-played. No Microsoft tenant, Power Apps Studio or Dataverse environment was used: designs and prototypes are specifications and HTML mock-ups. AI use: see README, “How AI was used”.