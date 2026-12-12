# D06.08 — Epic and User Story Catalog

`R360_P06_EpicUserStoryCatalog_v1.0`
**Date:** 16 September 2026 · **Evidence type:** Simulated · **Owner:** Lead BA

> `[Applied knowledge: Ch 19 User story · Three Cs (Card, Conversation, Confirmation) · Epic]`

> 10 epics, 46 stories. Story points use a simple 2, 3, 5, 8, 13 scale and are my relative estimates (no team exists to estimate; ISS-07). Won't stories keep an estimate only to show size.

## Epics
| Epic | Title | Modules | Business req. | Capability | Priority | Stories | Points |
|---|---|---|---|---|---|---|---|
| EP-01 | Shared stock record and counts | M-01 | BR-01 | CAP-06 | Must | 8 | 37 |
| EP-02 | Order release and fulfilment | M-02 | BR-02 | CAP-07 | Must | 8 | 32 |
| EP-03 | Exceptions and customer notice | M-02, M-05 in part | BR-03 | CAP-10 | Must | 5 | 20 |
| EP-04 | Purchase approval | M-03 | BR-04 | CAP-05 | Must | 5 | 20 |
| EP-05 | Returns standard check and refund | M-04 | BR-05 | CAP-09 | Must | 6 | 22 |
| EP-06 | Basic KPI view | M-06 in part | BR-07 | CAP-13 | Should | 3 | 11 |
| EP-07 | Access, audit and data rules | M-07 | BR-08, BR-09 | CAP-16, CAP-02 | Must | 3 | 15 |
| EP-08 | Ways of working and adoption | M-08 | BR-06, BR-10 | CAP-17, CAP-12 | Must | 6 | 16 |
| EP-09 | Single customer record and chatbot | M-05 | BR-12 | CAP-11 | Won't | 2 | 26 |
| EP-10 | Integration and analytics | M-06, INT-10 | BR-12 | — | Won't | 0 | 0 |

## The Three Cs
**Card:** the one-line story. **Conversation:** the question to settle with the owner before the sprint. **Confirmation:** the acceptance criteria (D06.09).

### EP-01 — Shared stock record and counts
| ID | Card | Pts | Priority | Conversation (open question) | Confirmation | Requirements |
|---|---|---|---|---|---|---|
| US-01 | As a store staff member, I want to see available stock for a product at my site and other sites, so that I can promise the customer only what is there. | 5 | Must | What does a picker do today when two sites hold stock? Which sites may see each other's stock? | AC-01.1, AC-01.2 | FR-01, FR-06 |
| US-02 | As a warehouse manager, I want to load an opening balance from a physical count, so that the shared record starts from the truth. | 5 | Must | Who runs the opening count and when, given peak weeks? | AC-02.1, AC-02.2 | FR-09, TR-04 |
| US-03 | As a store staff member, I want to record a cycle count, so that differences between shelf and system are found. | 5 | Must | Do pickers or a stock controller do counts? What device is used? | AC-03.1, AC-03.2 | FR-03 |
| US-04 | As a warehouse manager, I want to correct stock only through a movement with a reason, so that every change can be explained later. | 3 | Must | Which reasons are allowed? (count, damage, theft, transfer) | AC-04.1, AC-04.2 | FR-04 |
| US-05 | As a warehouse manager, I want to be told when a count variance is above tolerance, so that large errors are recounted before they are accepted. | 3 | Should | Is 5% or 3 units right for each product group? (ISS-04) | AC-05.1, AC-05.2 | FR-05 |
| US-06 | As a stock controller, I want to record a transfer between two sites, so that transfers stop living in email. | 5 | Should | Who confirms receipt at the destination site? | AC-06.1, AC-06.2 | FR-07 |
| US-07 | As a IT manager, I want the shared record to refresh hourly from the POS, so that stock matches what stores sold. | 8 | Must | Can IT export hourly? What time do stores close? (ISS-10) | AC-07.1, AC-07.2 | FR-02, NFR-03 |
| US-08 | As a warehouse manager, I want a weekly count plan for my site, so that counts are done in a steady rhythm. | 3 | Could | Which products should be counted weekly, which monthly? | AC-08.1 | FR-08 |

### EP-02 — Order release and fulfilment
| ID | Card | Pts | Priority | Conversation (open question) | Confirmation | Requirements |
|---|---|---|---|---|---|---|
| US-09 | As a picker, I want to see paid orders waiting for release and how long they have waited, so that the oldest are done first. | 3 | Must | Should a list be per site or for all sites? | AC-09.1, AC-09.2 | FR-10 |
| US-10 | As a warehouse supervisor, I want to release an order and reserve its stock, also at weekends, so that weekend-paid orders do not wait until Monday. | 5 | Must | Who is on duty at weekends at each site? (ISS-03) | AC-10.1, AC-10.2 | FR-11, FR-12 |
| US-11 | As a picker, I want a pick list for my site, so that I collect all lines in one walk. | 3 | Must | Pick by order or by wave? | AC-11.1, AC-11.2 | FR-13 |
| US-12 | As a picker, I want to confirm each line or record a shortfall, so that the system knows what was really picked. | 5 | Must | What does a picker do when the product is on another shelf? | AC-12.1, AC-12.2 | FR-14 |
| US-13 | As a dispatcher, I want to record dispatch with carrier and tracking number, so that customers can be given tracking. | 3 | Must | Which carriers need which tracking format? | AC-13.1 | FR-16 |
| US-14 | As a store staff member, I want to hold a click and collect order as ready and record collection, so that the customer knows when to come. | 5 | Should | How long is a click and collect order held? | AC-14.1, AC-14.2 | FR-17 |
| US-15 | As a service agent, I want to see the status and age of an order, so that I can answer without phoning the warehouse. | 3 | Must | Which roles in Customer Service may see order detail? | AC-15.1, AC-15.2 | FR-18 |
| US-16 | As a product owner, I want the system to refuse status changes outside the life cycle, so that orders always follow the agreed path. | 5 | Should | Which backward moves are allowed (for example RELEASED to PAID)? | AC-16.1, AC-16.2 | FR-15 |

### EP-03 — Exceptions and customer notice
| ID | Card | Pts | Priority | Conversation (open question) | Confirmation | Requirements |
|---|---|---|---|---|---|---|
| US-17 | As a picker, I want to raise an exception when stock is short, so that the problem is recorded, not written on a slip. | 5 | Must | Who may raise a late-delivery exception? | AC-17.1, AC-17.2 | FR-19 |
| US-18 | As a warehouse supervisor, I want to choose how to resolve an exception, so that the customer gets a fair outcome fast. | 5 | Should | Who decides between transfer and refund? | AC-18.1 | FR-20 |
| US-19 | As a customer, I want to be told once when my order cannot be filled as promised, so that I do not have to chase. | 5 | Must | What wording and which channel does the customer prefer? | AC-19.1, AC-19.2, AC-19.3 | FR-21, NFR-16 |
| US-20 | As a warehouse supervisor, I want exceptions not to close until the customer is notified, so that no customer is left unaware. | 2 | Must | Can a supervisor override with a reason? | AC-20.1, AC-20.2 | FR-22 |
| US-21 | As a service agent, I want to see exceptions on an order when the customer contacts us, so that I know what they were already told. | 3 | Should | Does a contact always link to one order? | AC-21.1 | FR-23 |

### EP-04 — Purchase approval
| ID | Card | Pts | Priority | Conversation (open question) | Confirmation | Requirements |
|---|---|---|---|---|---|---|
| US-22 | As a requester, I want to submit a purchase request with value, reason and an expedited flag, so that the right person decides quickly. | 5 | Must | Which reason codes for expedited freight? (Procurement to list) | AC-22.1, AC-22.2 | FR-24, FR-26 |
| US-23 | As a approver, I want requests to reach me by value tier, so that I see only what I must decide. | 5 | Must | Who is the delegate for each tier? (D03.13) | AC-23.1, AC-23.2 | FR-25 |
| US-24 | As a approver, I want to approve or reject with a note, so that the requester knows why. | 3 | Must | Is a note required on approval or only on rejection? | AC-24.1, AC-24.2 | FR-28 |
| US-25 | As a delegate, I want to receive a request when the approver has not decided in time, so that the request is not stuck. | 5 | Must | Are limits in working hours? (ISS-08) | AC-25.1, AC-25.2 | FR-27 |
| US-26 | As a requester, I want to be told when my request changes status, so that I can plan replenishment. | 2 | Should | Email or in-app message? | AC-26.1 | FR-29 |

### EP-05 — Returns standard check and refund
| ID | Card | Pts | Priority | Conversation (open question) | Confirmation | Requirements |
|---|---|---|---|---|---|---|
| US-27 | As a service agent, I want to record a return request against an order, so that every return starts the same way. | 3 | Must | What is the return window? (policy not in evidence) | AC-27.1, AC-27.2 | FR-30 |
| US-28 | As a service agent, I want to complete the standard check for a return, so that condition, proof and order match are always checked. | 5 | Must | Which proofs are accepted? | AC-28.1, AC-28.2 | FR-31 |
| US-29 | As a service agent, I want refunds to be blocked until the check is complete, so that no refund leaks without the check. | 3 | Must | Can the check be waived for low value? | AC-29.1, AC-29.2 | FR-32 |
| US-30 | As a service agent, I want the system to propose the refund amount, so that I do not recalculate by hand. | 5 | Should | How are partial returns of bundles priced? | AC-30.1, AC-30.2 | FR-33 |
| US-31 | As a supervisor, I want refunds above the agent limit to come to me, so that large refunds get a second look. | 3 | Should | Is AUD 250 right? (ISS-05) | AC-31.1 | FR-34 |
| US-32 | As a product owner, I want each return step to be time-stamped, so that the return cycle can be measured. | 3 | Should | Which timestamps already exist in the return data? | AC-32.1 | FR-35 |

### EP-06 — Basic KPI view
| ID | Card | Pts | Priority | Conversation (open question) | Confirmation | Requirements |
|---|---|---|---|---|---|---|
| US-33 | As a product owner, I want a weekly view of count accuracy and release delay, so that I can see whether stock and release are improving. | 5 | Must | Which week starts the view, Monday? | AC-33.1, AC-33.2 | FR-36 |
| US-46 | As a product owner, I want the weekly view to include return check rate, approval time, where-is-my-order contacts and weekly active users, so that I see the whole picture in one place. | 3 | Must | Is a week with no returns shown as no data or as 100%? | AC-46.1, AC-46.2 | FR-36 |
| US-34 | As a manager, I want to export the indicator data, so that I can use it in my own reports. | 3 | Should | Which export format do managers use today? | AC-34.1 | FR-37 |

### EP-07 — Access, audit and data rules
| ID | Card | Pts | Priority | Conversation (open question) | Confirmation | Requirements |
|---|---|---|---|---|---|---|
| US-35 | As a IT administrator, I want to assign roles to users, so that people can do only what their job needs. | 5 | Must | How many roles, and who approves a role? (D04.13 UC-15) | AC-35.1, AC-35.2 | FR-39, FR-41 |
| US-36 | As a security officer, I want an audit entry for each change to stock, refunds and approvals, so that changes can be traced. | 5 | Must | How long must entries be kept? (ISS-06) | AC-36.1, AC-36.2 | FR-40 |
| US-37 | As a store staff member, I want a clear message when entered data breaks a rule, so that I can fix it at once. | 5 | Must | Which messages are needed first (VR-05, VR-14, VR-16)? | AC-37.1, AC-37.2 | FR-42 |

### EP-08 — Ways of working and adoption
| ID | Card | Pts | Priority | Conversation (open question) | Confirmation | Requirements |
|---|---|---|---|---|---|---|
| US-38 | As a store manager, I want to use one standard checklist, so that my store works the same way as the others. | 3 | Must | Who writes and owns the checklist? | AC-38.1, AC-38.2 | TR-03 |
| US-39 | As a chief operating officer, I want a named owner and deputy for each process, so that no step is left without an owner. | 2 | Must | Does the COO accept the deputy list as drafted? | AC-39.1, AC-39.2 | BR-06 |
| US-40 | As a store staff member, I want paid-hours training before I use the new routines, so that I can learn without losing pay or service. | 5 | Must | How many hours per user, and who covers the shift? (ISS-09) | AC-40.1, AC-40.2 | TR-01 |
| US-43 | As a store manager, I want a champion named for my store, so that staff have a peer to ask. | 2 | Must | How is the champion released from normal duties? | AC-43.1, AC-43.2 | TR-02 |
| US-44 | As a customer service manager, I want relief cover agreed before training or workshops, so that my team can take part without service falling. | 2 | Must | Which agents are taken off the phones, when? | AC-44.1, AC-44.2 | TR-05 |
| US-45 | As a warehouse manager, I want private stock sheets to be retired once the shared record is live, so that there is one version of the stock truth. | 2 | Should | Who checks the private sheets are retired? | AC-45.1, AC-45.2 | TR-06 |

### EP-09 — Single customer record and chatbot
| ID | Card | Pts | Priority | Conversation (open question) | Confirmation | Requirements |
|---|---|---|---|---|---|---|
| US-41 | As a customer service manager, I want a single customer record, so that history is not scattered. | 13 | Won't | Which systems hold customer records today? | to write when promoted | FR-43 |
| US-42 | As a customer, I want a chatbot that answers order-status questions, so that I get answers outside office hours. | 13 | Won't | Which questions does the chatbot answer? | to write when promoted | FR-44 |

### EP-10 — Integration and analytics
| ID | Card | Pts | Priority | Conversation (open question) | Confirmation | Requirements |
|---|---|---|---|---|---|---|



---
> **Fictional case study.** Retail360 is an invented retailer. All figures are synthetic; interviews, workshops and sign-offs are simulated or role-played. AI use: see README, “How AI was used”.
