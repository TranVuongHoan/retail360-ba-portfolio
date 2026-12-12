# D09.02 — Power Automate Flow Specifications

`R360_P09_FlowSpecifications_v1.0`
**Date:** 13 November 2026 · **Evidence type:** Design-only · **Owner:** Lead BA

> `[Applied knowledge: Ch 43 Power Automate · Triggers & Actions · connection references · error handling · test cases]`

---

> Seventeen flows (F-01 to F-17 from D08.01) specified as a developer would build them: trigger, connections, ordered actions, failure handling and test cases. Nothing here was imported into a tenant. Test cases marked **replayed** were run in Python against the same rules (D09.03).

## 1. Summary

| Flow | Name | Type | Trigger | Connections | Test cases |
|---|---|---|---|---|---|
| F-01 | Hourly stock load | Scheduled | Recurrence every 1 hour, 06:00 to 22:00 site time | Dataverse, POS export (CN-02, file drop) | 2 |
| F-02 | Apply stock movement | Automated | When a row is added to stock_movement | Dataverse | 2 |
| F-03 | Order feed import | Scheduled | Recurrence every 15 minutes | Dataverse, Web platform order feed (CN-05, HTTP) | 1 |
| F-04 | Release order | Instant | Power Apps button Release (supervisor team only, BR-DV-11) | Power Apps, Dataverse | 2 |
| F-05 | Customer notice for exception | Automated | When a row is added to exception | Dataverse, Notification provider (CN-07, not chosen: ISS-15) | 2 |
| F-06 | Exception close guard | Instant | Called by the app before Resolve, and by a Dataverse business rule where possible | Power Apps, Dataverse | 2 |
| F-07 | Approval routing | Automated | When a row is added to purchase_request with status Submitted | Dataverse, Approvals, Outlook | 3 |
| F-08 | Approval clock and reminder | Scheduled | Recurrence every 30 minutes, working hours | Dataverse, Approvals, Outlook | 2 |
| F-09 | Requester status notice | Automated | When purchase_request status changes | Dataverse, Outlook | 1 |
| F-10 | Return check and refund guard | Instant | Called by the app before a refund row is created | Power Apps, Dataverse | 3 |
| F-11 | Return step stamps | Automated | When return status changes | Dataverse | 1 |
| F-12 | Audit writer | Automated | When stock_movement, refund or approval rows change | Dataverse | 1 |
| F-13 | Count variance flag | Automated | When a stock_count row is saved | Dataverse, Outlook | 2 |
| F-14 | Weekly indicators | Scheduled | Recurrence Monday 05:00 | Dataverse, Service tool export (ISS-18) | 1 |
| F-15 | Finance export | Scheduled | Recurrence daily 01:00 | Dataverse, Finance drop (CN-10, file) | 1 |
| F-16 | User and role sync | Automated | When an Entra group membership changes | Microsoft Entra ID, Dataverse | 1 |
| F-17 | Weekly count plan | Scheduled | Recurrence Friday 14:00 | Dataverse | 1 |

## 2. Standards for every flow

- **Names:** `R360-<ID>-<Name>`; actions are named for what they do, not the default name.
- **Connections:** connection references in a solution; the flow service account SR-13 owns them; no personal accounts.
- **Solutions:** all flows live in one managed solution moved DEV, TEST, PROD (D08.03); environment variables for site, URLs and the drop folder.
- **Failure:** every flow has a failure branch (run after Failed or TimedOut) that writes a run row and alerts the owner; guard flows fail closed.
- **Data rules:** no customer personal data written (RULE-18); notification rows hold no message text; audit entries hold no customer names (NFR-07).
- **Freeze:** no change to live flows 17 Nov 2026 to 31 Jan 2027 except by change request (RULE-19).

## 3. Specifications

### F-01 Hourly stock load

**Type:** Scheduled · **Trigger:** Recurrence every 1 hour, 06:00 to 22:00 site time · **Stories:** US-07 · **Connections:** Dataverse, POS export (CN-02, file drop)

| # | Action | Kind | What it does |
|---|---|---|---|
| 1 | Get_export_file | File | Read the newest POS export from the drop folder; stop if none newer than the last run |
| 2 | Parse_rows | Compose | Split into sale lines; reject rows with unknown SKU or site to a reject list |
| 3 | Create_movements | Dataverse_Add | One stock_movement per line, type SALE, reason code SALE, quantity negative |
| 4 | Write_run_row | Dataverse_Add | Run log: rows read, written, rejected, seconds |

**Failure handling:** On failure: retry 3 times at 5 minutes; on the third failure notify the Warehouse Manager and switch the schedule note to twice daily (CR-04).

**Note from D08:** Depends on T07 spike; run time under 10 minutes (NFR-03)

| Test | Given | Expect |
|---|---|---|
| T-F01-1 | Export with 100 lines, 2 unknown SKU | 98 movements, 2 rejects logged, run row written |
| T-F01-2 | No new file | No movements, run row says no new file |

### F-02 Apply stock movement

**Type:** Automated · **Trigger:** When a row is added to stock_movement · **Stories:** US-04, US-03, US-06 · **Connections:** Dataverse

| # | Action | Kind | What it does |
|---|---|---|---|
| 1 | Get_level | Dataverse_Get | Read stock_level for site and SKU (one run at a time per site key) |
| 2 | Check_result | Condition | New on hand = on hand + quantity; if below zero, refuse |
| 3 | Update_level | Dataverse_Update | Write on hand and reserved |
| 4 | Mark_applied | Dataverse_Update | Set movement status Applied or Refused with reason |

**Failure handling:** Concurrency control set to 1 per site key; on update conflict retry 3 times, then mark movement Failed and notify the Warehouse Manager.

**Note from D08:** Run one at a time per site (concurrency control) to avoid lost updates (RSK-33)

| Test | Given | Expect |
|---|---|---|
| T-F02-1 | Sale of 2 with 5 on hand | On hand 3 |
| T-F02-2 | Sale of 2 with 1 on hand | Movement Refused, level unchanged (VR-11) |

### F-03 Order feed import

**Type:** Scheduled · **Trigger:** Recurrence every 15 minutes · **Stories:** US-09 · **Connections:** Dataverse, Web platform order feed (CN-05, HTTP)

| # | Action | Kind | What it does |
|---|---|---|---|
| 1 | Get_feed | HTTP | Request orders changed since the last high-water mark |
| 2 | Apply_to_each_order | Foreach | Upsert customer_order and order_line by order number |
| 3 | Strip_customer_fields | Compose | Drop name, email, phone, address before writing (RULE-18) |
| 4 | Save_mark | Dataverse_Update | Store the new high-water mark in setting |

**Failure handling:** If the feed returns an error twice in a row, raise an alert; orders are not lost because the mark does not advance.

**Note from D08:** Feed format unconfirmed (ISS-10)

| Test | Given | Expect |
|---|---|---|
| T-F03-1 | Feed with a new and a changed order | 1 created, 1 updated, no personal fields stored |

### F-04 Release order

**Type:** Instant · **Trigger:** Power Apps button Release (supervisor team only, BR-DV-11) · **Stories:** US-10 · **Connections:** Power Apps, Dataverse

| # | Action | Kind | What it does |
|---|---|---|---|
| 1 | Get_lines | Dataverse_List | Order lines of the order |
| 2 | Check_available | Condition | Each line: available (on hand minus reserved) at least quantity (RULE-01) |
| 3 | Reserve | Dataverse_Add | One RESERVE movement per line |
| 4 | Set_released | Dataverse_Update | Order status RELEASED with release time |
| 5 | Respond | Response | Return Released or the list of short lines to the app |

**Failure handling:** If reservation fails part-way, run Undo_reserve (reverse movements) and return Failed; never leave a half-reserved order.

**Note from D08:** Weekend release by on-duty supervisor (RULE-02)

| Test | Given | Expect |
|---|---|---|
| T-F04-1 | Two lines in stock | Released, 2 reserve movements |
| T-F04-2 | One line short | Not released, exception offered (RULE-03) |

### F-05 Customer notice for exception

**Type:** Automated · **Trigger:** When a row is added to exception · **Stories:** US-19 · **Connections:** Dataverse, Notification provider (CN-07, not chosen: ISS-15)

| # | Action | Kind | What it does |
|---|---|---|---|
| 1 | Get_order | Dataverse_Get | Order and channel; customer contact is read from the web platform at send time (RULE-18) |
| 2 | Contact_found | Condition | If no contact method, create a call task for the store and stop |
| 3 | Send_notice | Notify | One notice by the chosen channel, template by reason |
| 4 | Write_notification | Dataverse_Add | notification row: time, channel, template, outcome (no message body) |

**Failure handling:** Send failure: retry 3 times over 10 minutes, then create a call task; the exception stays open until a notification row exists.

**Note from D08:** Provider not chosen (ISS-15)

| Test | Given | Expect |
|---|---|---|
| T-F05-1 | Exception on an order with an email | Notice sent within 15 minutes (NFR-16), row written |
| T-F05-2 | Exception with no contact | Call task created |

### F-06 Exception close guard

**Type:** Instant · **Trigger:** Called by the app before Resolve, and by a Dataverse business rule where possible · **Stories:** US-20 · **Connections:** Power Apps, Dataverse

| # | Action | Kind | What it does |
|---|---|---|---|
| 1 | Count_notifications | Dataverse_List | notification rows for the exception |
| 2 | Guard | Condition | Zero rows: return Blocked with the message "Notify the customer first" (RULE-04) |
| 3 | Allow | Response | Return Allowed |

**Failure handling:** If the lookup fails return Blocked (fail closed).

**Note from D08:** Also a Dataverse business rule where possible

| Test | Given | Expect |
|---|---|---|
| T-F06-1 | Resolve with no notification | Blocked |
| T-F06-2 | Resolve after a notice | Allowed |

### F-07 Approval routing

**Type:** Automated · **Trigger:** When a row is added to purchase_request with status Submitted · **Stories:** US-23 · **Connections:** Dataverse, Approvals, Outlook

| # | Action | Kind | What it does |
|---|---|---|---|
| 1 | Get_limits | Dataverse_List | setting rows for tier limits and clock limits (NFR-13) |
| 2 | Choose_tier | Condition | Value under 8,000: Procurement Manager; 8,000 to 25,000 inclusive: COO; over 25,000: CFO (RULE-05) |
| 3 | Check_reason | Condition | Expedited freight without a reason code: return to requester (RULE-07) |
| 4 | Create_approval | Approval | Approval row with tier approver, due time from clock limit (RULE-06) |
| 5 | Update_request | Dataverse_Update | Status stays REQUESTED; write tier and due time |

**Failure handling:** If the approver cannot be resolved, route to the delegate and notify the Procurement Manager.

**Note from D08:** Tier limits read from setting table (NFR-13)

| Test | Given | Expect |
|---|---|---|
| T-F07-1 | Value 7,999.99 | Procurement Manager |
| T-F07-2 | Value 8,000 | COO (boundary) |
| T-F07-3 | Value 25,000.01 | CFO |

### F-08 Approval clock and reminder

**Type:** Scheduled · **Trigger:** Recurrence every 30 minutes, working hours · **Stories:** US-25 · **Connections:** Dataverse, Approvals, Outlook

| # | Action | Kind | What it does |
|---|---|---|---|
| 1 | List_open | Dataverse_List | Open approvals |
| 2 | Elapsed | Compose | Working hours since submitted, from the site calendar (ISS-08) |
| 3 | Remind | Condition | Elapsed at least half the limit and no reminder yet: send reminder |
| 4 | Escalate | Condition | Elapsed above limit: reassign to named delegate, write audit entry |

**Failure handling:** If the working-hours calendar is missing, use elapsed hours and flag the run (overstates breaches).

**Note from D08:** Working-hours calendar unconfirmed (ISS-08)

| Test | Given | Expect |
|---|---|---|
| T-F08-1 | Procurement request at 4.5 working hours | Reminder sent |
| T-F08-2 | COO request at 25 working hours | Reassigned to delegate |

### F-09 Requester status notice

**Type:** Automated · **Trigger:** When purchase_request status changes · **Stories:** US-26 · **Connections:** Dataverse, Outlook

| # | Action | Kind | What it does |
|---|---|---|---|
| 1 | Get_requester | Dataverse_Get | Requester and request |
| 2 | Send_status | SendEmail | Status and next approver, no values in the subject |

**Failure handling:** Email failure does not block the request.

**Note from D08:** Should, sprint 5

| Test | Given | Expect |
|---|---|---|
| T-F09-1 | Status moves to Approved | Requester gets one email |

### F-10 Return check and refund guard

**Type:** Instant · **Trigger:** Called by the app before a refund row is created · **Stories:** US-28, US-29, US-31 · **Connections:** Power Apps, Dataverse

| # | Action | Kind | What it does |
|---|---|---|---|
| 1 | Get_return | Dataverse_Get | Return and order |
| 2 | Check_done | Condition | standard_check_done is true, else Blocked (RULE-08) |
| 3 | Check_value | Condition | Refund not above order value; partial refund needs a reason (RULE-09) |
| 4 | Check_limit | Condition | Refund above the agent limit in setting (proposed AUD 250): route to supervisor (RULE-10) |
| 5 | Respond | Response | Allowed, NeedsSupervisor or Blocked with the reason |

**Failure handling:** Fail closed: any lookup error returns Blocked.

**Note from D08:** Refund limit AUD 250 is proposed (ISS-09)

| Test | Given | Expect |
|---|---|---|
| T-F10-1 | Check not done | Blocked |
| T-F10-2 | Refund 251 with check done | NeedsSupervisor |
| T-F10-3 | Refund above order value | Blocked |

### F-11 Return step stamps

**Type:** Automated · **Trigger:** When return status changes · **Stories:** US-32 · **Connections:** Dataverse

| # | Action | Kind | What it does |
|---|---|---|---|
| 1 | Write_step | Dataverse_Add | return_step row with step name, user, time |

**Failure handling:** Retry 3 times; log failures.

**Note from D08:** Should

| Test | Given | Expect |
|---|---|---|
| T-F11-1 | Return moves to Checked | One step row |

### F-12 Audit writer

**Type:** Automated · **Trigger:** When stock_movement, refund or approval rows change · **Stories:** US-36 · **Connections:** Dataverse

| # | Action | Kind | What it does |
|---|---|---|---|
| 1 | Build_entry | Compose | User, time, table, before and after values; no customer names (NFR-07) |
| 2 | Append_audit | Dataverse_Add | audit_log row (append only, BR-DV) |

**Failure handling:** If the audit write fails the source change is rolled back by the calling flow where possible; otherwise raise a high-priority alert.

**Note from D08:** Volume drives capacity (ISS-17)

| Test | Given | Expect |
|---|---|---|
| T-F12-1 | Refund created | Audit row with before and after |

### F-13 Count variance flag

**Type:** Automated · **Trigger:** When a stock_count row is saved · **Stories:** US-05, US-03 · **Connections:** Dataverse, Outlook

| # | Action | Kind | What it does |
|---|---|---|---|
| 1 | Difference | Compose | Absolute difference of counted and system quantity |
| 2 | Tolerance | Compose | Larger of 5% of system quantity and 3 units (RULE-12) |
| 3 | Flag | Condition | Difference above tolerance: set Recount required, notify Warehouse Manager |

**Failure handling:** None needed; flag is idempotent.

**Note from D08:** Should for the notice, Must for the variance

| Test | Given | Expect |
|---|---|---|
| T-F13-1 | System 100, counted 94 | Flag (6 above 5) |
| T-F13-2 | System 10, counted 12 | No flag (2 within 3) |

### F-14 Weekly indicators

**Type:** Scheduled · **Trigger:** Recurrence Monday 05:00 · **Stories:** US-33, US-46 · **Connections:** Dataverse, Service tool export (ISS-18)

| # | Action | Kind | What it does |
|---|---|---|---|
| 1 | Per_site | Foreach | For each site and indicator |
| 2 | Calculate | Compose | Count accuracy, release within 4 hours, return check rate, approval time, where-is-my-order contacts, weekly active users |
| 3 | Write_row | Dataverse_Add | weekly_indicator row (idempotent on week, site, indicator) |

**Failure handling:** A missing source marks the indicator Not measured; it is never written as zero.

**Note from D08:** Contacts count needs the service tool export (ISS-18)

| Test | Given | Expect |
|---|---|---|
| T-F14-1 | Week with 200 orders, 30 released within 4 h | Release indicator 15% |

### F-15 Finance export

**Type:** Scheduled · **Trigger:** Recurrence daily 01:00 · **Stories:** US-34 · **Connections:** Dataverse, Finance drop (CN-10, file)

| # | Action | Kind | What it does |
|---|---|---|---|
| 1 | List_changes | Dataverse_List | Refunds and approvals since the last run |
| 2 | Create_file | File | CSV with agreed columns, no customer data |
| 3 | Save_mark | Dataverse_Update | Store the mark |

**Failure handling:** Failed run is repeated the next night from the same mark.

**Note from D08:** Should

| Test | Given | Expect |
|---|---|---|
| T-F15-1 | No changes | Header-only file |

### F-16 User and role sync

**Type:** Automated · **Trigger:** When an Entra group membership changes · **Stories:** US-35 · **Connections:** Microsoft Entra ID, Dataverse

| # | Action | Kind | What it does |
|---|---|---|---|
| 1 | Map_group | Compose | Group to security role (SR-01 to SR-13) |
| 2 | Assign_or_remove | Dataverse_Update | Assign role on join; remove on leave the same day |

**Failure handling:** Unknown group: ignore and log.

**Note from D08:** Joiner, mover, leaver

| Test | Given | Expect |
|---|---|---|
| T-F16-1 | Person leaves a group | Role removed same day |

### F-17 Weekly count plan

**Type:** Scheduled · **Trigger:** Recurrence Friday 14:00 · **Stories:** US-08 · **Connections:** Dataverse

| # | Action | Kind | What it does |
|---|---|---|---|
| 1 | List_candidates | Dataverse_List | Locations and SKUs by ABC class and last count date |
| 2 | Skip_peak | Condition | No counts during peak trading (RULE-13) |
| 3 | Create_plan | Dataverse_Add | Proposed count list per site for next week |

**Failure handling:** None.

**Note from D08:** Could, sprint 10

| Test | Given | Expect |
|---|---|---|
| T-F17-1 | Peak week | No plan lines |

## 4. Limits

- Connector licence classes and premium use are unverified (ISS-16); Dataverse actions and HTTP are assumed premium.
- Working-hours logic in F-08 depends on a calendar nobody has confirmed (ISS-08).
- Throughput figures such as the 10-minute run time (NFR-03) are targets, not measured.


---
> **Fictional case study.** Retail360 is an invented retailer. All figures are synthetic; meetings, walkthroughs and sign-offs are simulated or role-played. AI use: see README, “How AI was used”.
