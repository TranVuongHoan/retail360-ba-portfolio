# D06.09 — Acceptance Criteria

`R360_P06_AcceptanceCriteria_v1.0`
**Date:** 16 September 2026 · **Evidence type:** Simulated · **Owner:** Lead BA

> `[Applied knowledge: Ch 19 Acceptance criteria · Given–When–Then]`

> 81 scenarios for 44 stories. Each states one starting state (Given), one action (When) and one observable result (Then). Numbers such as 5% or AUD 250 are the proposed values in the rules catalog; they change if the owner changes them (ISS-04, 05, 08).

## Writing rules
1. One behaviour per scenario. 2. Observable result only, with no screen layout. 3. Include at least one negative or boundary scenario for every Must story. 4. Name the rule it tests where one applies.

## EP-01 — Shared stock record and counts
| AC | Story | Given | When | Then |
|---|---|---|---|---|
| AC-01.1 | US-01 | product P at site S has 10 on hand and 3 reserved | I search for P | I see on hand 10, reserved 3 and available 7 |
| AC-01.2 | US-01 | P is not stocked at S but is at another site | I search for P | I see not stocked here and the sites that hold it with their available quantity |
| AC-02.1 | US-02 | a completed count file for a site | I load it | each product at the site has an on-hand quantity equal to the count and a movement of type ADJUSTMENT is written |
| AC-02.2 | US-02 | a count file with a negative quantity | I load it | the row is rejected with a message and the other rows load |
| AC-03.1 | US-03 | a product with system quantity 20 | I enter a count of 18 | the variance shows -2 and the count is saved with my name and time |
| AC-03.2 | US-03 | a product with system quantity 20 | I enter a count of -1 | the system refuses it and asks for a valid number |
| AC-04.1 | US-04 | a count variance of -2 after recount | I accept the adjustment with reason "count" | a movement of -2 with that reason is written and on hand falls by 2 |
| AC-04.2 | US-04 | any stock record | I try to edit on-hand directly | the system does not allow it |
| AC-05.1 | US-05 | system quantity 100 and a count of 90 | the count is saved | a recount flag is raised and I am notified, because 10 exceeds the 5% tolerance |
| AC-05.2 | US-05 | system quantity 100 and a count of 98 | the count is saved | no flag is raised |
| AC-06.1 | US-06 | site A holds 12 units | I record a transfer of 5 to site B | status is "sent", A shows 7 and B shows 5 in transit |
| AC-06.2 | US-06 | site B confirms receipt | I mark it received | status is "received" and B on hand rises by 5 |
| AC-07.1 | US-07 | the POS export is available | one hour passes | the record is refreshed within 10 minutes of the hour |
| AC-07.2 | US-07 | the hourly export fails | the next scheduled refresh is due | the system falls back to the twice-daily refresh and tells IT |
| AC-08.1 | US-08 | a site with 400 products | the plan is built for the week | it lists a sample of products outside peak days |

## EP-02 — Order release and fulfilment
| AC | Story | Given | When | Then |
|---|---|---|---|---|
| AC-09.1 | US-09 | three paid orders waiting 2 h, 9 h and 30 h | I open the list | they appear oldest first with their ages |
| AC-09.2 | US-09 | an order released a minute ago | I open the list | it is not shown |
| AC-10.1 | US-10 | an order with available stock for every line, paid on Saturday | I release it on Saturday | stock is reserved and status is RELEASED |
| AC-10.2 | US-10 | a line with available 2 and ordered 3 | I release the order | release is refused and the short line is shown |
| AC-11.1 | US-11 | five released orders at my site | I open the pick list | all lines for those orders appear grouped by location |
| AC-11.2 | US-11 | an order released at another site | I open my pick list | it is not shown |
| AC-12.1 | US-12 | a line of 3 units | I confirm 3 | the line is picked and a SALE movement is written |
| AC-12.2 | US-12 | a line of 3 units but only 1 on the shelf | I record a shortfall of 2 | the line is short and an exception is raised (see US-17) |
| AC-13.1 | US-13 | a picked order | I enter carrier and tracking number | status is DISPATCHED with both stored |
| AC-14.1 | US-14 | a picked click and collect order | I mark it ready | status is READY |
| AC-14.2 | US-14 | a READY order | the customer collects | status is DELIVERED with the time |
| AC-15.1 | US-15 | an order dispatched yesterday | I open it | I see status, dates and any exceptions |
| AC-15.2 | US-15 | an order that does not exist | I search for it | I am told no order was found |
| AC-16.1 | US-16 | an order in PAID | someone tries to set DISPATCHED | the change is refused with a message |
| AC-16.2 | US-16 | an order in RELEASED with a short pick | it returns to PAID | an exception record exists |

## EP-03 — Exceptions and customer notice
| AC | Story | Given | When | Then |
|---|---|---|---|---|
| AC-17.1 | US-17 | a recorded shortfall | I confirm it | an exception with order, quantity, site and time exists and is OPEN |
| AC-17.2 | US-17 | a late delivery detected | the carrier scan is overdue | an exception of type late delivery is raised |
| AC-18.1 | US-18 | an open exception | I open it | I see alternate site, transfer, partial shipment and refund as options |
| AC-19.1 | US-19 | an OPEN exception on my order | it has been open 15 minutes | I have received one email or SMS with the new plan |
| AC-19.2 | US-19 | two exceptions on the same order | both are raised | I receive one notice per exception, not repeated notices |
| AC-19.3 | US-19 | a customer with no email or phone on file | an exception is raised | a call task is created for Customer Service and the exception can close only after the call is logged |
| AC-20.1 | US-20 | an exception with no notice sent | I try to close it | closing is refused |
| AC-20.2 | US-20 | an exception with a notice sent | I close it | it is CLOSED |
| AC-21.1 | US-21 | a customer contacts us about an order with a closed exception | I link the contact to the order | I see the exception and the notice sent |

## EP-04 — Purchase approval
| AC | Story | Given | When | Then |
|---|---|---|---|---|
| AC-22.1 | US-22 | a request flagged expedited | I submit without a reason code | submission is refused |
| AC-22.2 | US-22 | a request of AUD 5,000 with all fields | I submit | it is saved as SUBMITTED |
| AC-23.1 | US-23 | a request of AUD 7,999 | it is submitted | it goes to the Procurement Manager |
| AC-23.2 | US-23 | a request of AUD 26,000 | it is submitted | it goes to the CFO |
| AC-24.1 | US-24 | a request in my queue | I approve it | status is APPROVED with my name and time |
| AC-24.2 | US-24 | a request in my queue | I reject it without a note | the system asks for a note |
| AC-25.1 | US-25 | a COO-tier request open 12 hours | the half-clock point passes | the COO receives a reminder |
| AC-25.2 | US-25 | a COO-tier request open 24 hours | the clock expires | the request goes to the named delegate |
| AC-26.1 | US-26 | my request is approved | the status changes | I receive a message |

## EP-05 — Returns standard check and refund
| AC | Story | Given | When | Then |
|---|---|---|---|---|
| AC-27.1 | US-27 | an order delivered 5 days ago | I record a return | a request in REQUESTED is linked to the order |
| AC-27.2 | US-27 | an order number that does not exist | I record a return | the system rejects it |
| AC-28.1 | US-28 | a return request | I complete condition, proof and order match | the check is recorded complete with my name and time |
| AC-28.2 | US-28 | a return request | I skip one item | the check stays incomplete |
| AC-29.1 | US-29 | a request with an incomplete check | I try to approve the refund | approval is refused |
| AC-29.2 | US-29 | a request with a complete check | I approve the refund | status is APPROVED |
| AC-30.1 | US-30 | an order of AUD 100 with one returned item of AUD 40 | I open the refund | the proposal is AUD 40 |
| AC-30.2 | US-30 | a manual amount above the order value | I enter it | it is refused |
| AC-31.1 | US-31 | a refund of AUD 300 with the limit at AUD 250 | the agent approves | it goes to the supervisor before it is paid |
| AC-32.1 | US-32 | a return that moves through request, check, decision and refund | each step happens | each time is stored |

## EP-06 — Basic KPI view
| AC | Story | Given | When | Then |
|---|---|---|---|---|
| AC-33.1 | US-33 | a week of counts and releases | I open the view | I see count accuracy and the share of orders released within 4 hours |
| AC-33.2 | US-33 | no data for an indicator | I open the view | it is shown as "no data", not as zero |
| AC-46.1 | US-46 | a week of returns, approvals and contacts | I open the view | I see the return check rate, mean approval time, the number of where-is-my-order contacts and the share of in-scope users active that week |
| AC-46.2 | US-46 | a week with no returns | I open the view | return check rate shows no data, not 100% |
| AC-34.1 | US-34 | the weekly view | I choose export | a CSV file downloads with the same figures |

## EP-07 — Access, audit and data rules
| AC | Story | Given | When | Then |
|---|---|---|---|---|
| AC-35.1 | US-35 | a picker role | a user with it opens refund approval | access is refused |
| AC-35.2 | US-35 | a user leaves | I remove their roles | they can no longer sign in to any function |
| AC-36.1 | US-36 | a stock adjustment | it is saved | an audit entry shows user, time, before and after |
| AC-36.2 | US-36 | any user | they try to edit an audit entry | the system does not allow it |
| AC-37.1 | US-37 | an order with category "Unknown" | I try to save it | I get a message naming the rule and the field |
| AC-37.2 | US-37 | a delivered order without a delivery time | I try to save it | it is refused |

## EP-08 — Ways of working and adoption
| AC | Story | Given | When | Then |
|---|---|---|---|---|
| AC-38.1 | US-38 | the standard checklist | I run it at opening | every item has a done or not-done mark and a name |
| AC-38.2 | US-38 | an item not done | the checklist is submitted | the manager is told which item and the store |
| AC-39.1 | US-39 | the process list of 12 processes | the owner matrix is published | each has one owner and one deputy and no person owns more than three without approval |
| AC-39.2 | US-39 | a process with no deputy | the matrix is checked | the gap is shown and the matrix is not published |
| AC-40.1 | US-40 | a pilot site | before go-live | every in-scope user has a recorded training completion in paid hours |
| AC-40.2 | US-40 | a user without training | they ask for access | access waits until training is done |
| AC-43.1 | US-43 | a pilot store | before go-live | one named champion is recorded |
| AC-43.2 | US-43 | a store with no champion | go-live is requested | go-live is held and the Product Owner is told |
| AC-44.1 | US-44 | a training session for Customer Service | it is scheduled | cover for the hours is recorded beforehand |
| AC-44.2 | US-44 | no cover recorded | the session is requested | it is not scheduled |
| AC-45.1 | US-45 | a pilot site where the shared record is live | four weeks have passed | the private sheet is archived read-only |
| AC-45.2 | US-45 | a site that still updates the sheet | the weekly check runs | the use is reported to the process owner |

## Not written
US-41 and US-42 (Won't) have no scenarios. They are written when promoted.


---
> **Fictional case study.** Retail360 is an invented retailer. All figures are synthetic; interviews, workshops and sign-offs are simulated or role-played. AI use: see README, “How AI was used”.
