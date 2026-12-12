# D10.10 — Daily Test Report

`R360_P10_DailyTestReport_v1.0`
**Date:** 11 December 2026 · **Evidence type:** Actual (dry run) plus template · **Owner:** Lead BA

> `[Applied knowledge: Ch 26 Test monitoring and reporting · test progress · defect trends]`

---

> The one daily report that can be written today: the dry run on the mock-up (test day 0, 11 December 2026). Daily reports in SIT and UAT use the template in section 3. There is no series of days to show a trend because no build has been tested.

## 1. Test day 0 — 11 December 2026 (dry run on the mock-up)
| Item | Value |
|---|---|
| System tested | Canvas app mock-up (D08.09), rule functions, sample files, clean data |
| Test cycle | Dry run: run 1 (original) and run 2 (patched copy) |
| Cases in scope | 146 (146 designed); 81 run; 5 blocked; 60 not run |
| Run 1 | 58 pass, 18 fail, 5 blocked (22.3 seconds) |
| Run 2 | 65 pass, 11 fail, 5 blocked (21.5 seconds) |
| New defects | 17: Severity 2 2, Severity 3 9, Severity 4 6 |
| Defects fixed and retested | 7 (in the patched copy) |
| Open Severity 1 or 2 | 2: DEF-06 (no COO approver role), DEF-12 (table-level write on orders) |
| Blocked cases | 5, because the mock-up lacks a movement table, a location field, a status control, a stock adjustment and a count entry |
| Not run | 60, because no app, flow, feed or provider exists |

**Blockers and risks to the schedule.** No ENV-02 and no named tester (RSK-45). DEF-06 needs a Sponsor decision before the approval flow F-07 can be built (ISS-23). The notification provider is still not chosen (ISS-15).

**Plan for the next test day.** Walk the 24 UAT scripts with the Product Owner (script review); agree the resolution list (DEF-04) and the clock boundary (DEF-09); ask IT for the ENV-02 date.

## 2. What the day showed
- Eight of the 17 defects are faults in the mock-up. Seven defects were fixed in the patched copy and verified the same day (six mock-up faults and one list conflict); three mock-up faults (DEF-14, 15, 16) and seven design, data and documentation defects stay open as decisions or work for the build.
- The tests that found the most were not the screen tests but the checks across documents: role matrix against the mock-up, flow specification against the connector inventory, rule function against the criterion.

## 3. Template for SIT and UAT days
| Item | Fill in |
|---|---|
| Date and test day number | |
| Build and environment (version, ENV) | |
| Cases planned / run / pass / fail / blocked / not run | |
| Cumulative pass rate of cases run, and cases still not run | |
| New defects by severity; defects fixed and retested; open by severity | |
| Defects older than their target (Severity 1: 1 day; Severity 2: before the next gate) | |
| Blockers (environment, data, users) and who owns each | |
| Smoke set result at start of day | |
| Plan for the next day | |
| Decisions needed | |


---
> **Fictional case study.** Retail360 is an invented retailer. All figures are synthetic; meetings, walkthroughs, UAT sessions and sign-offs are simulated or role-played. AI use: see README, “How AI was used”.
