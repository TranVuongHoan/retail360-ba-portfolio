# D10.12 — Test Summary Report

`R360_P10_TestSummaryReport_v1.0`
**Date:** 11 December 2026 · **Evidence type:** Actual (dry run) with Design-only for what was not run · **Owner:** Lead BA

> `[Applied knowledge: Ch 26 Test summary reporting · exit criteria · residual risk · recommendation]`

---

> What was tested, what was found, what was not tested, and whether the exit criteria for UAT and G6 are met. The honest answer today is that they cannot be met: there is no build to test. This report covers test design and the dry runs on the mock-up.

## 1. Summary and recommendation
- **Recommendation.** Accept the test design (cases, data, scenarios, scripts, plan) as ready for the build. Do **not** use these results as evidence that the product works. Do not pass G6 on this report.
- 81 of 146 designed cases were run, on a mock-up, rule functions, sample files and clean data; 63 passed and 18 failed. 60 could not be run and 5 were blocked.
- 17 defects were found: 2 High, 9 Medium, 6 Low. 7 are fixed in a patched copy of the mock-up and verified. 10 are open, two of them High.
- Two defects need a decision before the build: no approver role for the COO tier (DEF-06, 414 of 1,250 FY2026 requests) and table-level write on orders for pickers and stores (DEF-12).

## 2. What was tested
| System under test | Cases run | Note |
|---|---|---|
| Canvas app mock-up (D08.09), run 1 and patched copy | 39 | A one-page simulation, not Power Apps |
| Rule functions (D09.03 tests) | 24 | Python, not flow expressions |
| Design files (role matrix, schema, inventory, plans) | 9 | Consistency and inspection |
| Clean data and sample files | 7 | Synthetic |
| Five HTML mock-ups (phone widths, accessibility) | 2 | Chromium emulation only |

## 3. Results by level
| Level | Designed | Pass | Fail | Blocked | Not run |
|---|---|---|---|---|---|
| Functional | 104 | 44 | 11 | 5 | 44 |
| Non-functional | 21 | 8 | 6 | 0 | 7 |
| Integration | 21 | 11 | 1 | 0 | 9 |
| **Total** | 146 | 63 | 18 | 5 | 60 |

After fixes in the patched copy (run 2) the functional results are 51 pass, 4 fail, 5 blocked, 44 not run.

## 4. Coverage
| Measure | Value |
|---|---|
| Requirements traced (D10.13) | 68 |
| With at least one case designed | 63 |
| With at least one case run | 40 |
| Must stories with acceptance criteria | 30 |
| Must stories where every case was run and passed (run 1) | 4 |
| Must stories with some cases run, none failed, some not run (run 1) | 5 |
| Must stories where every case passes (run 2, patched copy) | 7 |
| Must stories with a failing case (run 1) | 8 |
| Must stories with no case run at all | 13 |

## 5. Exit criteria
| Criterion (D07.14, D10.01) | Status | Evidence |
|---|---|---|
| Acceptance criteria passed for every Must story | **Not met** | 4 of 30 Must stories have every case run and passed on the mock-up; 8 have a failing case; 13 have nothing run |
| No Severity 1 or 2 open | **Not met** | 2 High open (DEF-06, DEF-12) |
| Sign-off by the Product Owner | **Not given** | UAT not held (D10.17) |
| Security sign-off (ST-16) | **Not given** | Role matrix has 3 defects (DEF-06, 12, 13) |
| Training records for pilot users (US-40) | **Not tested** | Phase 11 |
| Rollback ready | **Not tested** | Release plan only |

## 6. Deviations from the plan
1. No test environment exists (ENV-02 is due in sprint 3), so all runs used a mock-up and files.
2. A patched copy of the mock-up was made to verify fixes. The delivered Phase 08 file was not changed.
3. The date of the documents (11 December 2026) is the real date of the runs; run files carry the real clock.
4. No tester is named; the Lead BA designed and ran everything. No independent review of the cases has been made.

## 7. What the defects tell us
- The mock-up was mostly right where it was written to the acceptance criteria and wrong where it went beyond them (sorting, notes, duplicate clicks).
- The larger problems are between documents: the role matrix has no COO role and gives wide write on orders; the flow specifications cite connector IDs that belong to other connectors; two criteria disagree with the design (AC-18.1) or the rule (AC-25.2).
- The history would not pass the new data rules without a migration decision (546 unknown categories; 1,141 missing delivery times).

## 8. Residual risk
Everything that was not run carries the risk that it fails. In order of exposure: notice within 15 minutes (TC-N-21), stock lookup speed at 50 users (TC-N-01), the hourly import (TC-I-02), release without half-reserving (TC-I-05) and role removal (TC-I-16). The first full run on a real build will find more defects than this dry run did. Plan for that in SIT (RSK-45).

## 9. Actions before the build starts testing
| Action | Owner | By |
|---|---|---|
| Decide the COO approver (ISS-23, DEF-06) | Sponsor, Product Owner | Before flow F-07 is built |
| Add field-level security on order status and re-test in ENV-02 (DEF-12) | IT Manager | Sprint 3 |
| Fix connector IDs in the flow specifications (DEF-17) | Lead BA | Next week |
| Decide the resolution list and the clock boundary (DEF-04, DEF-09, ISS-24) | Product Owner | Sprint 2 |
| Decide the treatment of legacy data that breaks RULE-16 and the delivery-time rule (ISS-25) | IT Manager, Lead BA | Before the import step |
| Name a tester; date for ENV-02 and test users (RSK-45, DEP-15) | Project Manager, IT Manager | This month |


---
> **Fictional case study.** Retail360 is an invented retailer. All figures are synthetic; meetings, walkthroughs, UAT sessions and sign-offs are simulated or role-played. AI use: see README, “How AI was used”.
