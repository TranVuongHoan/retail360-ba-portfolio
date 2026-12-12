# D10.09 — Test Evidence

`R360_P10_TestEvidence_v1.0`
**Date:** 11 December 2026 · **Evidence type:** Actual · **Owner:** Lead BA

> `[Applied knowledge: Ch 26 Test evidence · traceability of results · evidence retention]`

---

> Where the proof of each result is kept and how to check it. Evidence is the run files, the screenshots and the test code. A result with no evidence file is not reported as run.

## What is kept
| Item | Where | Count |
|---|---|---|
| Run 1 (original mock-up) | `evidence/runs/run01.json` | 81 results |
| Run 2 (patched copy) | `evidence/runs/run02.json` | 81 results |
| Earlier suites re-run | `evidence/runs/prior_suites.json` | 3 suites |
| Screenshots of the page after each browser case | `evidence/screens/run01/`, `run02/` | 82 |
| File list with size and SHA-256 | `evidence/MANIFEST.csv` | 85 files |
| Test code | `automation/suite10.py`, `regress10.py`, `sut/` | 3 files |

## What a run file holds
The system tested and its fingerprint, the browser and the tool version, the real-clock time of the run, and for each check: the result, the observed text and the screenshot path. Run 1 was made on `08_Design/R360_P08_CanvasAppPrototype_v1.0.html` (fingerprint adf2ef5a2b4ae2ae), run 2 on the patched copy (fingerprint 253edee305fb4cb2). Both ran in Chromium (Google Chrome) 158.0.8127.107, Playwright 1.63.0. Page errors: 0 and 0.

## Example: one defect from finding to retest
| Step | Evidence |
|---|---|
| Test | TC-F-022, criterion AC-09.1: waiting orders appear oldest first |
| Run 1 observed | waiting hours in list order = [19, 3, 41] (expected oldest first = [41, 19, 3]) |
| Screenshot, run 1 | ![run 1](evidence/screens/run01/AC-09.1.png) |
| Run 2 observed | waiting hours in list order = [41, 19, 3] (expected oldest first = [41, 19, 3]) |
| Screenshot, run 2 | ![run 2](evidence/screens/run02/AC-09.1.png) |
| Defect | DEF-02 in D10.08, status "Fixed in patched copy; verified by retest run02" |

## How to check it
1. Compare the SHA-256 values in `MANIFEST.csv` with the files.
2. Re-run `suite10.py` with the same mock-up; results should match the run file (timestamps differ).
3. Open a screenshot and read the observed text in the run file: they should describe the same page.

## Retention and limits
Evidence is kept with the project until closure (Phase 12) and then with the archive. Screenshots show the mock-up, not a build, and do not show the page state before the action. They carry no personal data because none exists. Times in the run files are the real clock of the build session (11 December 2026); the case-study documents carry their own dates.


---
> **Fictional case study.** Retail360 is an invented retailer. All figures are synthetic; meetings, walkthroughs, UAT sessions and sign-offs are simulated or role-played. AI use: see README, “How AI was used”.
