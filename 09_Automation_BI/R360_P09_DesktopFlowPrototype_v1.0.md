# D09.05 — Desktop Flow Prototype

`R360_P09_DesktopFlowPrototype_v1.0`
**Date:** 13 November 2026 · **Evidence type:** Design-only; the parser stand-in run is Actual on a synthetic file · **Owner:** Lead BA

> `[Applied knowledge: Ch 43 Desktop flow (Power Automate Desktop) · attended and unattended runs · UI automation · file handling]`

---

> A desktop flow is only needed if the POS can neither drop a file nor offer an API (INT-02; T07 export proof). This prototype designs that fallback and checks the part that can be checked without the POS: reading and validating an export file. The prototype did **not** drive any POS screen.

## 1. When it applies

| Situation (found by T07) | Route |
|---|---|
| POS drops a CSV on a schedule | F-01 reads the file; **no desktop flow** |
| POS has a reports API | F-01 calls it through a connector; **no desktop flow** |
| POS only exports from its screen | Desktop flow below, run unattended on one workstation |
| None of these | Stock levels fall back to a twice-daily manual import (CR-04); this is the fallback and the expected result of RSK-16 |

## 2. Desktop flow design `R360-DF-01 PosHourlyExport`

| # | Action (Power Automate Desktop) | Detail |
|---|---|---|
| 1 | Run application | Open the POS back-office client on the service workstation |
| 2 | Wait for window | Window title contains "Back Office"; time out after 60 s |
| 3 | Sign in | Read the credential from the credential store (never in the flow or the repository); the service account has report rights only |
| 4 | Click menu | Reports, then Sales by line |
| 5 | Set filters | From: last run mark; to: now; all sites |
| 6 | Click Export, CSV | Save as `pos_YYYYMMDDHH.csv` in the drop folder |
| 7 | Wait for file | Up to 120 s; check size above 1 KB |
| 8 | Close application | Always, also on failure |
| 9 | Return output | File name and row count to the calling cloud flow |

**Error handling:** each UI step has a timeout and a screenshot on failure (stored without customer data on screen); three failed runs in a row stop the schedule and notify the Warehouse Manager. A POS update that changes labels breaks selectors; the workstation is excluded from automatic POS updates until the flow is re-tested.

**Run mode and licence:** unattended runs need a machine to be signed in and an unattended licence (unverified, ISS-16). One workstation, one flow at a time. It must not run during a POS maintenance window.

## 3. What was checked: the file reader

The sample file `samples/pos_export_sample.csv` is invented: 500 sale lines, four sites, 200 SKUs, plus six defects placed on purpose. A short Python stand-in (`model/build9c.py`) applies the validation F-01 would apply.

| Check | Result |
|---|---|
| Rows in the file (excluding the header) | 501 |
| Accepted | 496 |
| Rejected | 5 |
| Rejects by reason | negative quantity (1), quantity not a number (1), repeated header row (1), unknown SKU (1), unknown site (1) |
| All six placed defects found, no false rejects | check OK |

The test shows the validation rules are specific enough to be coded. It says nothing about speed, the real file layout, or screen automation.

## 4. Limits

- The real POS and its export are unknown (ISS-10 and T07 are open); column names are invented.
- Selectors, timings and the licence are untested. A desktop flow is the most fragile kind of automation; the design prefers a file drop or an API.
- No time saving is claimed.


---
> **Fictional case study.** Retail360 is an invented retailer. All figures are synthetic; meetings, walkthroughs and sign-offs are simulated or role-played. AI use: see README, “How AI was used”.
