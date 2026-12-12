# D10.16 — UAT Execution Report

`R360_P10_UATExecutionReport_v1.0`
**Date:** 11 December 2026 · **Evidence type:** Simulated (proxy dry run only; UAT not held) · **Owner:** Lead BA

> `[Applied knowledge: Ch 28 UAT execution · acceptance results · defects found in UAT · lessons learned]`

---

> **UAT has not been held.** It is planned for 1 to 12 March 2027 and there is no build and no environment. This report records the only thing that can be done now: a proxy dry run of the 24 scripts against the mock-up and the rule functions, to find out which scripts could be run and where a script or a requirement is wrong. It is not user acceptance and no user took part.

## 1. What was done
Each script in D10.15 is linked to automated cases. Where those cases could be run, they were run on the mock-up (run 1) and on the patched copy (run 2). Where the feature is not in the mock-up, the script is marked "not possible". No user result, no feedback and no sign-off is claimed.

## 2. Results of the dry run
| Script | Priority | Dry run |
|---|---|---|
| UAT-01 | Must | Dry run: passes on the patched copy (failed in run 1, fixed in patched copy) |
| UAT-02 | Must | Dry run: passes on the patched copy |
| UAT-03 | Should | Not possible: the feature is not in the mock-up |
| UAT-04 | Must | Dry run: passes on the patched copy (failed in run 1, fixed in patched copy) |
| UAT-05 | Must | Dry run: passes on the patched copy |
| UAT-06 | Must | Dry run: passes on the patched copy (failed in run 1, fixed in patched copy) |
| UAT-07 | Must | Dry run: passes on the patched copy (failed in run 1, fixed in patched copy) |
| UAT-08 | Must | Dry run: passes on the patched copy |
| UAT-09 | Should | Not possible: the feature is not in the mock-up |
| UAT-10 | Must | Dry run: passes on the patched copy (failed in run 1, fixed in patched copy) |
| UAT-11 | Must | Dry run: fails (TC-F-058) |
| UAT-12 | Should | Not possible: the feature is not in the mock-up |
| UAT-13 | Must | Dry run: passes on the patched copy |
| UAT-14 | Should | Dry run: passes on the patched copy (failed in run 1, fixed in patched copy) |
| UAT-15 | Must | Not possible: the feature is not in the mock-up |
| UAT-16 | Could | Not possible: the feature is not in the mock-up |
| UAT-17 | Must | Not possible: the feature is not in the mock-up |
| UAT-18 | Must | Dry run: passes on the patched copy |
| UAT-19 | Must | Dry run: passes on the patched copy |
| UAT-20 | Should | Not possible: the feature is not in the mock-up |
| UAT-21 | Should | Not possible: the feature is not in the mock-up |
| UAT-22 | Should | Not possible: the feature is not in the mock-up |
| UAT-23 | Must | Not possible: the feature is not in the mock-up |
| UAT-24 | Should | Not possible: the feature is not in the mock-up |

**Summary.** 13 of 24 scripts could be dry-run; 12 pass on the patched copy and 1 still fails (UAT-11, no COO approver). 11 scripts cannot be dry-run because the feature is not in the mock-up (transfers, order lookup, request entry, returns entry, indicators, export, access removal, checklist, training, champion, dispatch and collection).

## 3. What the dry run taught about the scripts
| Finding | Effect on the script or the plan |
|---|---|
| UAT-11 cannot be run as written: there is no role that approves the COO tier (DEF-06) | The script stays; the role must exist before UAT |
| UAT-05 expects pick lines grouped by location; the mock-up has no location | Keep the step; confirm the field in the app design |
| UAT-07 expects a notice within 15 minutes; this needs a clock and a provider | Script notes "test inbox"; the 15 minutes are measured by the tester |
| UAT-04 and UAT-07 passed only after fixes in the patched copy (sorting, duplicate notice, resolution list) | These are likely to matter to real users; keep them in the Must set |
| UAT-14 needed a limit boundary (AUD 250) to be written into the script | Added to the pass criteria |
| Eleven scripts have no executable counterpart today | They rely on people and a real build; they are the part of UAT that cannot be simulated |

## 4. Defects raised
None in UAT. The 17 defects of the dry runs are in D10.08; those that affect scripts are DEF-02, 03, 04, 05, 06, 07, 08 and DEF-09.

## 5. Actions before the real UAT
1. Review the scripts with the Product Owner and one person from each role (script review, about 2 hours).
2. Name the COO-tier approver and add the role (DEF-06).
3. Agree the resolution list and the clock boundary (DEF-04, DEF-09).
4. Book participants and cover (TR-05, RSK-27).
5. Get ENV-02 and the test users (DEP-15).

## 6. What the real report will contain
| Item | Result |
|---|---|
| UAT window and environment (build version) | |
| Participants and attendance by role | |
| Scripts run / passed / failed / blocked | |
| "I could do my job this way" answers (yes, yes with changes, no) | |
| Defects raised by severity; fixed and retested; still open | |
| Acceptance decision proposed to the Product Owner | |
| Lessons for the pilot | |


---
> **Fictional case study.** Retail360 is an invented retailer. All figures are synthetic; meetings, walkthroughs, UAT sessions and sign-offs are simulated or role-played. AI use: see README, “How AI was used”.
