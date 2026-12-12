# D09.17 — Integration and Automation Demo

`R360_P09_IntegrationAndAutomationDemo_v1.0`
**Date:** 13 November 2026 · **Evidence type:** Simulated (replay on real synthetic rows); not a tenant demo · **Owner:** Lead BA

> `[Applied knowledge: Ch 49 Integrated Power Platform · Analyze–Act–Automate · Export flow · apps, flows, Power BI working together]`

---

> One scripted run through the staged-route solution, from a short pick to a weekly indicator on the report. Every step applies the rule functions (`model/rules9.py`) to real rows of the FY2026 synthetic data. It is a **replay**, not a recording of Power Platform running. Interactive page: `R360_P09_IntegrationAndAutomationDemo_v1.0.html` (press Next step). A short video was not made.

## 1. How the parts fit: Analyze, Act, Automate

| Layer | What | Phase 08/09 item |
|---|---|---|
| **Analyze** | Weekly indicators and the report show where the process fails | D09.07 to D09.12, F-14 |
| **Act** | Floor and operations apps let people release, count, approve, refund | D08.09, D08.10 |
| **Automate** | Flows apply the rules, notify and write the audit trail | D09.02 to D09.06 |

## 2. The run (trace)

| # | Flow | What happens | Result |
|---|---|---|---|
| 1 | F-04 | Supervisor presses Release on SO-024058 (paid 23 Aug 2025 19:13) | Available stock check fails for an item on the order (1 line(s); data: stock_issue=1): not released, exception offered (RULE-03) |
| 2 | F-05 | Exception row created for SO-024058 | Notice due within 15 minutes (NFR-16); contact read from web platform at send time; notification row written (no text stored) |
| 3 | F-06 | Operator presses Resolve before any notice | → Blocked (RULE-04) |
| 4 | F-06 | Operator presses Resolve after the notice | → Allowed |
| 5 | F-12 | Audit writer | audit_log row: exception, user, time, before and after |
| 6 | F-07 | Request PR-0035 submitted, AUD 12,022, expedited freight=0 | Tier → COO; due in 24 working hours (RULE-05, RULE-06) |
| 7 | F-08 | Clock check at 12 h | Remind (reminder at half the limit) |
| 8 | F-08 | Clock check at 25 h | Escalate (reassign to named delegate) |
| 9 | F-09 | Decision recorded | Requester emailed; data shows the real request took 39.6 h |
| 10 | F-10 | Agent tries to refund AUD 250.93 on RT-00428 (check not done) | → Blocked (RULE-08) |
| 11 | F-11 | Agent completes the standard check | return_step row written; check done |
| 12 | F-10 | Agent tries the same refund after the check | → NeedsSupervisor (above AUD 250, RULE-10) |
| 13 | F-13 | Count saved: SKU-4158 at STR-01, system 18, counted 13 | → Recount required; Warehouse Manager notified (RULE-12) |
| 14 | F-14 | Monday 05:00 weekly indicators for week of 9 Mar 2026 | orders 3,115; released within 4 h 15.0%; return check rate 70.8%; approvals mean 41.5 h; where-is-my-order contacts 185; count accuracy 87.6% |
| 15 | F-15 | Nightly finance export for 9 Mar 2026 | 16 refund rows and 4 approval rows written; personal-data column check: check OK |
| 16 | Power BI | Report refresh 05:30 and tile update | Overview card "Return check rate" now reads the new week; data alert fires if it is below the threshold |

## 3. What it shows

- Rules are enforced in the same place whichever screen starts the action: the refund guard blocks twice, then routes to a supervisor when the check is done and the amount is above AUD 250.
- The close guard makes a customer notice unskippable (step 3 blocked, step 4 allowed).
- The finance export holds no personal data columns; the two sample files are in `samples/`.
- The same week's figures feed the report (step 14); "Analyze" and "Automate" meet at `weekly_indicator` (F-14).

## 4. What it does not show

- No connector, permission, licence, concurrency or failure behaviour was exercised.
- The records are real rows of **synthetic** data; the notice is not sent and no refund was made.
- The run is one path through each flow; the error branches were not run.
- Timing is not shown. The 15-minute notice (NFR-16) and the 10-minute hourly load (NFR-03) are untested.

## 5. Hand-over to testing (Phase 10)

The trace gives Phase 10 ready test scripts: steps 3 and 4 (close guard), 6 to 8 (tier and clock), 10 to 12 (refund guard), 13 (count variance). The same cases must be run in a tenant.


---
> **Fictional case study.** Retail360 is an invented retailer. All figures are synthetic; meetings, walkthroughs and sign-offs are simulated or role-played. AI use: see README, “How AI was used”.
