# D10.07 — Regression Test Suite (how to run and maintain it)

`R360_P10_RegressionTestSuite_v1.0`
**Date:** 11 December 2026 · **Evidence type:** Actual (runs on a mock-up) · **Owner:** Lead BA

> `[Applied knowledge: Ch 26 Regression testing · test automation · smoke tests · selection of regression cases]`

---

> The suite itself is the workbook `R360_P10_RegressionTestSuite_v1.0.xlsx` (the list of checks, results of two runs, run details) and the code in `automation/`. This note says what is in it, how to run it and when it must change.

## What it is
80 automated checks behind 81 executed test cases. They run in about 22 seconds. Ten are the **smoke set**: one for each main flow plus the audit and role checks, run first on every deployment. A failing smoke check stops the cycle.

## How to run
```
python3 automation/suite10.py <mock-up .html> <run tag>     # writes evidence/runs/<tag>.json and screenshots
python3 automation/regress10.py                              # re-runs the Phase 08 and 09 browser suites in scratch copies
```
Run 1 used `08_Design/R360_P08_CanvasAppPrototype_v1.0.html`; run 2 used `automation/sut/R360_P10_CanvasAppPrototype_v1.1_patched.html`, which has the seven prototype defects fixed.

## Results of the two runs
| | Pass | Fail | Blocked |
|---|---|---|---|
| Run 1 (original mock-up) | 58 | 18 | 5 |
| Run 2 (patched copy) | 65 | 11 | 5 |

The seven checks that failed because of a prototype fault pass in run 2 (DEF-01, 02, 03, 04, 05, 07, 08). Nothing that passed in run 1 failed in run 2, so the fixes caused no regression. The eleven checks that still fail are open design, data or documentation defects, not prototype faults.

## Earlier browser suites (re-run, same day)
- P08 canvas app checks (test_proto.py): 12 checks, 0 failed, 0 page errors
- P09 report mock-up checks (test_report.py): 10 checks, 0 failed, 0 page errors
- P09 chatbot scripted sessions (test_chat.py): 24 checks, 0 failed, 0 page errors

## Rules for keeping it useful
1. Every defect that is fixed gets its failing case added to the suite before the fix is closed.
2. Case IDs never change; when the app exists the same IDs are rewritten against it.
3. A check that fails for a reason other than the product (a changed label) is repaired at once, not skipped.
4. The suite runs on each deployment to ENV-02 and before each UAT day; the smoke set takes under a minute.
5. Not-executable cases are kept in D10.04 with the reason, so the list of what is *not* protected stays visible.

## Limits
The suite checks a prototype. It cannot show that Power Apps delegation, Dataverse security or Power Automate behave as designed. Browser coverage is one engine.


---
> **Fictional case study.** Retail360 is an invented retailer. All figures are synthetic; meetings, walkthroughs, UAT sessions and sign-offs are simulated or role-played. AI use: see README, “How AI was used”.
