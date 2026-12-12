# D09.03 — Automated Cloud Flows

`R360_P09_AutomatedCloudFlows_v1.0`
**Date:** 13 November 2026 · **Evidence type:** Design-only; replays on synthetic data are Actual · **Owner:** Lead BA

> `[Applied knowledge: Ch 43 Automated, Scheduled and Instant cloud flows · Triggers & Actions · Compose · flow templates]`

---

> Six of the 17 flows are drafted as workflow definitions (JSON, in `09_Automation_BI/flows/`), and 14 of their test cases were run as code. The definitions are skeletons that have **not** been imported into Power Automate; no tenant was available. The replays show what the rules would have caught in FY2026 data; they do not show that the flows work in a tenant.

## 1. Flow definitions

| Flow | Name | Actions | Run-after targets exist | No cycle | Start points | Check |
|---|---|---|---|---|---|---|
| F-05 | Customer notice for exception | 5 | yes | yes | 1 | check OK |
| F-07 | Approval routing | 6 | yes | yes | 1 | check OK |
| F-08 | Approval clock and reminder | 5 | yes | yes | 1 | check OK |
| F-10 | Return check and refund guard | 6 | yes | yes | 1 | check OK |
| F-13 | Count variance flag | 4 | yes | yes | 1 | check OK |
| F-14 | Weekly indicators | 4 | yes | yes | 1 | check OK |

Each definition has one trigger, a chain of actions with `runAfter`, and a `Handle_failure` branch that runs when any step fails or times out. They start in the Stopped state. Types: F-05 and F-07 and F-13 Automated, F-08 and F-14 Scheduled, F-10 Instant (called from the canvas app). A template library (flow templates) is not used because the flows depend on custom tables; the definitions can serve as team templates later.

## 2. Test cases run as code

Rule functions in `model/rules9.py` mirror the specification (D09.02). Each case is a row from the specification.

| Test | Result | Expected | Status |
|---|---|---|---|
| T-F02-1 | ('Applied', 3) | ('Applied', 3) | Pass |
| T-F02-2 | ('Refused', 1) | ('Refused', 1) | Pass |
| T-F06-1 | Blocked | Blocked | Pass |
| T-F06-2 | Allowed | Allowed | Pass |
| T-F07-1 | Procurement Manager | Procurement Manager | Pass |
| T-F07-2 | COO | COO | Pass |
| T-F07-3 | CFO | CFO | Pass |
| T-F08-1 | Remind | Remind | Pass |
| T-F08-2 | Escalate | Escalate | Pass |
| T-F10-1 | Blocked | Blocked | Pass |
| T-F10-2 | NeedsSupervisor | NeedsSupervisor | Pass |
| T-F10-3 | Blocked | Blocked | Pass |
| T-F13-1 | True | True | Pass |
| T-F13-2 | False | False | Pass |

All 14 pass. This tests the rule, not the connector, trigger or permissions.

## 3. Replay of the rules on FY2026 synthetic data

| Rule (flow) | What it checks | Result on the data |
|---|---|---|
| RULE-05 tier (F-07) | Value to approver | 0 of 1,250 requests were routed to a different tier than the tier rule gives; the data already follows the tiers |
| RULE-06 clock (F-08) | Elapsed hours against limits (8, 24, 48) | 1,208 would get a reminder and 1,115 would pass to the delegate; elapsed hours overstate working-hours breaches (ISS-08) |
| RULE-07 (F-07) | Expedited freight | 331 of 1,250 requests were expedited; the data has no reason code, so the rule cannot be replayed |
| RULE-08 (F-10) | Refund without the standard check | 5,128 of 16,413 refunds (AUD 399,015 of AUD 1,267,411) |
| RULE-09 (F-10) | Refund above order value | 0 cases |
| RULE-10 (F-10) | Refund above AUD 250 (proposed) | 342 refunds would go to a supervisor |
| RULE-12 (F-13) | Count tolerance | 90 of 5,980 count lines flagged (1.5%); stores 1.8%, warehouses 1.1% |
| RULE-04 (F-05, F-06) | Orders with a stock issue needing a notice | 14,512 a year; mean 39.8 a day, busiest day 139 |

**What the replay does not show.** It does not show that staff would have behaved differently, or that the AUD 399,015 in refunds without a check was wrongly paid (the leakage estimate in D02 counts AUD 37,796 as leaked). Blocking all unchecked refunds would also delay legitimate ones; the check takes time (return cycle already averages 87.6 hours, KPI-11).

## 4. Limits

- Skeletons, not importable flows. Real expressions, connection references and environment variables come when a tenant exists.
- Replay counts use elapsed hours and the proposed values for limits (ISS-08, ISS-09).
- Error branches are described, not exercised.
- The freeze (17 Nov 2026 to 31 Jan 2027) applies to live changes; building in DEV during the freeze is allowed.


---
> **Fictional case study.** Retail360 is an invented retailer. All figures are synthetic; meetings, walkthroughs and sign-offs are simulated or role-played. AI use: see README, “How AI was used”.
