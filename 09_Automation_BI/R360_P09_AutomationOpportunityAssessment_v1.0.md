# D09.01 — Automation Opportunity Assessment

`R360_P09_AutomationOpportunityAssessment_v1.0`
**Date:** 13 November 2026 · **Evidence type:** Actual (volumes from synthetic data); scores are judgement · **Owner:** Lead BA

> `[Applied knowledge: Ch 43 Power Automate · Analyze–Act–Automate · automation fit (volume, rules, risk) · AI Builder fit]`

---

> Fourteen candidates for automation are scored on six criteria. Five reach Wave 1, three Wave 2 and six are not now. Weights and scores are in `R360_P09_AutomationOpportunityAssessment_v1.0.xlsx` (formulas live; yellow weights can be changed). No time saving is claimed, because the time per step was not measured.

## 1. Method

Each candidate is scored 1 to 5 on: Volume (20%), Rule clarity (20%), Data readiness (15%), Risk if wrong (5 = low) (15%), Few blockers (5 = none) (15%), Link to a leakage line or KPI (15%). A candidate is **Wave 1** when the weighted score is 4.0 or more and it has at least some chance of starting (blocker score 2 or more); **Wave 2** at 3.4 or more; otherwise **Not now**. Volumes are counted from the FY2026 synthetic data (D02.02), so they are as reliable as that data and no more.

## 2. Ranking

| Rank | ID | Candidate | Volume | Score | Wave | Basis |
|---|---|---|---|---|---|---|
| 1 | A-02 | Return check and refund guard | 16,413 returns a year | 4.35 | Wave 1 | None |
| 2 | A-04 | Order release check and reserve | 180,000 orders a year | 4.25 | Wave 1 | None |
| 3 | A-01 | Approval routing, clock and reminders | 1,250 requests a year | 4.20 | Wave 1 | None |
| 4 | A-05 | Stock movement apply | about 200,000 movements a year (orders plus walk-in sales) | 4.10 | Wave 1 | None |
| 4 | A-06 | Count variance flag | 5,980 count lines in the sample | 4.10 | Wave 1 | None |
| 6 | A-03 | Exception notice and close guard | 14,512 stock-issue orders a year | 3.90 | Wave 2 | None |
| 7 | A-07 | Weekly indicators | 52 weeks by 6 indicators | 3.75 | Wave 2 | None |
| 8 | A-11 | Role sync from Entra groups | joiners and leavers only | 3.45 | Wave 2 | None |
| 9 | A-10 | Finance export | 365 files a year | 3.30 | Not now | None |
| 10 | A-08 | Hourly stock load from POS export | 8,760 runs a year | 3.25 | Not now | None |
| 11 | A-14 | Chatbot for where-is-my-order | 9,833 contacts a year | 3.10 | Not now | None |
| 12 | A-09 | Order feed import | 96 runs a day | 3.05 | Not now | None |
| 13 | A-12 | Legacy POS export by desktop flow | 8,760 runs a year if no file drop | 2.90 | Not now | None |
| 13 | A-13 | AI Builder classification of contacts | 28,612 contacts a year | 2.90 | Not now | None |

## 3. What the ranking says

- **Wave 1 is returns, release, stock movement, approvals and count variance.** These have firm rules, high volume or low blockers, and carry Must stories (D07.11).
- **The score measures readiness to automate, not importance.** The exception notice (Wave 2), hourly stock load and order feed (Not now) still carry Must stories. They are built anyway, but each has an open blocker: the notice provider (ISS-15), the export proof (T07, CR-04) and the feed format (ISS-10). The score shows why they are risky, not that they can be skipped.
- **The desktop flow, the chatbot and AI Builder classification are Not now.** The desktop flow is only needed if the POS has no export or API. The chatbot is deferred by CR-02 (EP-09). Classifying contacts adds little, because the service tool already records the reason (28,612 contacts a year, 34% "where is my order").
- **Replays on FY2026 data show where the rules bite** (D09.03): 5,128 of 16,413 refunds had no standard check; 1,115 of 1,250 approvals ran past their proposed clock when measured in elapsed hours; 90 of 5,980 count lines exceed the proposed tolerance.

## 4. Limits

- Scores are judgement. A different reader could move a candidate by one place; the weights are open in the workbook.
- The approval clock replay uses elapsed hours, not working hours, because the working-hours calendar is unconfirmed (ISS-08). It overstates breaches.
- Volumes of stock movements outside the dataset (about 200,000) are an estimate: orders plus walk-in sales lines.
- AI Builder was assessed from its description only; no tenant or Copilot Studio was available.


---
> **Fictional case study.** Retail360 is an invented retailer. All figures are synthetic; meetings, walkthroughs and sign-offs are simulated or role-played. AI use: see README, “How AI was used”.
