# D06.03 — Functional Requirements Specification

`R360_P06_FunctionalRequirementsSpecification_v1.0`
**Date:** 16 September 2026 · **Evidence type:** Simulated · **Owner:** Lead BA

> `[Applied knowledge: Functional requirements · Use case to requirement · Business rules]`

> 46 functional requirements across 10 epics. 28 Must, 12 Should, 2 Could, 4 Won't. Won't items are recorded for completeness and not committed.

## EP-01 — Shared stock record and counts
Module: M-01 · Business requirement: BR-01 · Capability: CAP-06 · Priority: Must

| ID | Requirement | Priority | Source | Rules | Verification |
|---|---|---|---|---|---|
| FR-01 | The system shall hold one stock record per product per location showing on hand, reserved and available. | Must | BR-01; UC-02; ENT-04 | RULE-01 | Test |
| FR-02 | The system shall refresh the shared stock record from store and warehouse sales at least hourly, and at least twice daily if the hourly export is not available. | Must | BR-01; ASM-03; INT-08 | — | Test |
| FR-03 | The system shall let staff record a cycle count for a product at a location and shall calculate the variance against the system quantity. | Must | BR-01; UC-07; ENT-06 | RULE-12 | Test |
| FR-04 | The system shall change stock quantity only through a stock movement that carries a reason. | Must | BR-01, BR-08; ENT-05 | RULE-11 | Test |
| FR-05 | The system shall flag a count variance above the tolerance for recount and notify the Warehouse Manager. | Should | BR-01; UC-07 | RULE-12 | Test |
| FR-06 | The system shall show available stock by product and location to authorised staff, including other sites holding the product. | Must | BR-01; UC-02 | RULE-01 | Demonstration |
| FR-07 | The system shall record a stock transfer between sites with origin, destination, quantity and status. | Should | BR-01; UC-08; ENT-11 | — | Test |
| FR-08 | The system shall propose a weekly count plan per site. | Could | BR-01; PRC-06 | RULE-13 | Demonstration |
| FR-09 | The system shall load an opening stock balance from a physical count. | Must | BR-01; RSK-02 | — | Test |

## EP-02 — Order release and fulfilment
Module: M-02 · Business requirement: BR-02 · Capability: CAP-07 · Priority: Must

| ID | Requirement | Priority | Source | Rules | Verification |
|---|---|---|---|---|---|
| FR-10 | The system shall list paid orders awaiting release with their age in hours. | Must | BR-02; PRC-01 | RULE-02 | Demonstration |
| FR-11 | The system shall reserve stock when an order is released and refuse release when available stock is below the line quantity. | Must | BR-02; UC-03 | RULE-01 | Test |
| FR-12 | The system shall allow release at any time in trading hours, including weekend duty, by an authorised supervisor. | Must | BR-02; FND | RULE-02 | Test |
| FR-13 | The system shall produce a pick list for a site. | Must | BR-02; UC-03 | — | Demonstration |
| FR-14 | The system shall let a picker confirm each line as picked or record a shortfall with the quantity found. | Must | BR-02, BR-01; UC-03 | RULE-03 | Test |
| FR-15 | The system shall reject an order status change that is not on the allowed life cycle. | Should | BR-02; D04.06 | RULE-22 | Test |
| FR-16 | The system shall record dispatch with carrier and tracking number. | Must | BR-02; UC-06; ENT-10 | — | Test |
| FR-17 | The system shall hold a click and collect order as READY and record the collection. | Should | BR-02; PRC-02 | — | Test |
| FR-18 | The system shall show order status and age to Customer Service. | Must | BR-03; UC-04 | — | Demonstration |

## EP-03 — Exceptions and customer notice
Module: M-02, M-05 in part · Business requirement: BR-03 · Capability: CAP-10 · Priority: Must

| ID | Requirement | Priority | Source | Rules | Verification |
|---|---|---|---|---|---|
| FR-19 | The system shall create an exception record when a pick is short, an item is damaged or a delivery is late. | Must | BR-03; UC-04; ENT-12 | RULE-03 | Test |
| FR-20 | The system shall offer resolution options: alternate site, transfer, partial shipment or refund. | Should | BR-03; UC-04 | — | Demonstration |
| FR-21 | The system shall send the customer one notice per exception by email or SMS, or create a call task for Customer Service where the customer has neither on file. | Must | BR-03; ENT-21 | RULE-04 | Test |
| FR-22 | The system shall prevent an exception from closing until the customer has been notified. | Must | BR-03; D04.06 | RULE-04 | Test |
| FR-23 | The system shall link a customer contact to the order and its exceptions. | Should | BR-03; ENT-18 | — | Test |

## EP-04 — Purchase approval
Module: M-03 · Business requirement: BR-04 · Capability: CAP-05 · Priority: Must

| ID | Requirement | Priority | Source | Rules | Verification |
|---|---|---|---|---|---|
| FR-24 | The system shall let a requester submit a purchase request with value, reason and an expedited flag. | Must | BR-04; ENT-16 | — | Test |
| FR-25 | The system shall route a purchase request by value tier. | Must | BR-04; UC-13 | RULE-05 | Test |
| FR-26 | The system shall require a reason code when expedited freight is requested. | Must | BR-04, BR-09; L4 | RULE-07 | Test |
| FR-27 | The system shall send a reminder at half the clock limit and route the request to the named delegate when the limit expires. | Must | BR-04; D03.12 | RULE-06 | Test |
| FR-28 | The system shall let an approver approve or reject with a note. | Must | BR-04; UC-13 | RULE-05 | Test |
| FR-29 | The system shall tell the requester of each status change. | Should | BR-04 | — | Demonstration |

## EP-05 — Returns standard check and refund
Module: M-04 · Business requirement: BR-05 · Capability: CAP-09 · Priority: Must

| ID | Requirement | Priority | Source | Rules | Verification |
|---|---|---|---|---|---|
| FR-30 | The system shall record a return request against an order. | Must | BR-05; UC-09; ENT-13 | — | Test |
| FR-31 | The system shall present the standard return check (condition, proof, order match) and record its completion. | Must | BR-05; UC-11 | RULE-08 | Test |
| FR-32 | The system shall prevent refund approval until the standard check is complete. | Must | BR-05; UC-10; D04.06 | RULE-08 | Test |
| FR-33 | The system shall propose the refund amount from the order and shall not allow more than the order value. | Should | BR-05; UC-10 | RULE-09 | Test |
| FR-34 | The system shall route a refund above the agent limit to a supervisor. | Should | BR-05; UC-10 | RULE-10 | Test |
| FR-35 | The system shall record the time of each return step (request, check, decision, refund). | Should | BR-05; KPI-11 | — | Test |

## EP-06 — Basic KPI view
Module: M-06 in part · Business requirement: BR-07 · Capability: CAP-13 · Priority: Should

| ID | Requirement | Priority | Source | Rules | Verification |
|---|---|---|---|---|---|
| FR-36 | The system shall show weekly count accuracy, share of orders released within 4 hours, return check rate, mean approval time, contacts asking where the order is, and weekly active users of the new routines (from sign-in and audit entries). | Must | BR-07; D05.09 indicators | — | Demonstration |
| FR-37 | The system shall let managers export the indicator data to a spreadsheet. | Should | BR-07 | — | Demonstration |
| FR-38 | The system shall show the process owner and benefit owner beside each indicator. | Could | BR-07; DEC-09 | RULE-21 | Inspection |

## EP-07 — Access, audit and data rules
Module: M-07 · Business requirement: BR-08, BR-09 · Capability: CAP-16, CAP-02 · Priority: Must

| ID | Requirement | Priority | Source | Rules | Verification |
|---|---|---|---|---|---|
| FR-39 | The system shall limit what each user can see and change according to assigned roles. | Must | BR-08; ENT-19, ENT-20 | — | Test |
| FR-40 | The system shall write an audit entry for every change to stock, refunds and approvals. | Must | BR-08; ENT-22 | RULE-15 | Test |
| FR-41 | The system shall let the IT administrator assign and remove roles. | Should | BR-08 | — | Demonstration |
| FR-42 | The system shall enforce the entry-level validation rules and show a clear message when a rule fails. | Must | BR-09; D04.11 | RULE-16, RULE-17 | Test |

## EP-08 — Ways of working and adoption
Module: M-08 · Business requirement: BR-06, BR-10 · Capability: CAP-17, CAP-12 · Priority: Must

| ID | Requirement | Priority | Source | Rules | Verification |
|---|---|---|---|---|---|


## EP-09 — Single customer record and chatbot
Module: M-05 · Business requirement: BR-12 · Capability: CAP-11 · Priority: Won't

| ID | Requirement | Priority | Source | Rules | Verification |
|---|---|---|---|---|---|
| FR-43 | The system shall hold a single customer record matched across channels. | Won't | BR-12; M-05 | — | — |
| FR-44 | The system shall answer common order-status questions through a chatbot. | Won't | BR-12; M-05 | — | — |

## EP-10 — Integration and analytics
Module: M-06, INT-10 · Business requirement: BR-12 · Capability: — · Priority: Won't

| ID | Requirement | Priority | Source | Rules | Verification |
|---|---|---|---|---|---|
| FR-45 | The system shall exchange dispatch and tracking events with carriers in real time. | Won't | INT-10 | — | — |
| FR-46 | The system shall give forecasts and advanced analytics. | Won't | M-06 | — | — |

## Transition requirements
| ID | Requirement | Priority | Source | Verification |
|---|---|---|---|---|
| TR-01 | Every in-scope user completes paid-hours training before using the new routines. | Must | BR-10; ASM-02 | Inspection |
| TR-02 | One store champion is named per store before pilot. | Must | BR-10; RSK-01 | Inspection |
| TR-03 | All 12 stores adopt one standard checklist for counts, release, returns and approvals. | Must | BR-06; BO-06 | Inspection |
| TR-04 | An opening stock count is completed at pilot sites before the shared record goes live. | Must | BR-01; RSK-02 | Inspection |
| TR-05 | Relief cover is agreed for Customer Service before any workshop or training. | Must | RSK-10 | Inspection |
| TR-06 | Private stock spreadsheets at pilot sites are retired once the shared record is live. | Should | BR-01; RSK-18 S2 | Inspection |

## Use case cover
Every Must use case from D04.13 has at least one FR: UC-02 (FR-01, 06), UC-03 (FR-11, 13, 14), UC-04 (FR-19), UC-05 (FR-21, 22), UC-06 (FR-16), UC-10 (FR-32), UC-11 (FR-31), UC-13 (FR-25, 28), UC-16 (FR-40). UC-01 *Place order* is the existing web and store ordering and is not changed in this release (assumption: the order arrives as today and the new functions start at release).


---
> **Fictional case study.** Retail360 is an invented retailer. All figures are synthetic; interviews, workshops and sign-offs are simulated or role-played. AI use: see README, “How AI was used”.
