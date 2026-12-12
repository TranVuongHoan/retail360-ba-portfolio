# D10.11 — Defect Density Report

`R360_P10_DefectDensityReport_v1.0`
**Date:** 11 December 2026 · **Evidence type:** Actual (small sample) · **Owner:** Lead BA

> `[Applied knowledge: Ch 26 Defect metrics · defect density · defect distribution and injection phase]`

---

> How the 17 defects are spread across epics, test levels, techniques and origins. With so few defects and a prototype under test, the numbers show where to look first, not how good the product is. There is no code size to divide by, so density is per executed case and per story.

![Defects by epic and severity, and where the fault was put in](R360_P10_DefectDensity_v1.0.svg)

## 1. By epic (functional cases only, plus cross-cutting)
| Epic | Cases designed | Cases run | Defects | Defects per 10 cases run |
|---|---|---|---|---|
| EP-01 | 21 | 11 | 1 | 0.9 |
| EP-02 | 18 | 9 | 1 | 1.1 |
| EP-03 | 10 | 6 | 3 | 5.0 |
| EP-04 | 15 | 12 | 3 | 2.5 |
| EP-05 | 16 | 12 | 1 | 0.8 |
| EP-06 | 5 | 0 | 0 | n/a |
| EP-07 | 7 | 5 | 2 | 4.0 |
| EP-08 | 10 | 0 | 0 | n/a |
| Cross-cutting (non-functional and integration) | 42 | 26 | 6 | 2.3 |

EP-06 (indicators) and EP-08 (ways of working) have no run cases, so they show no defects only because they were not tested. EP-03 (exceptions) and EP-04 (approvals) have the most defects per case run; with 6 to 12 cases run in each epic, the rate points to where to look first and is not a measure.

## 2. By test level
| Level | Cases run | Defects found | Per 10 run |
|---|---|---|---|
| Functional | 55 | 11 | 2.0 |
| Non-functional | 14 | 5 | 3.6 |
| Integration | 12 | 1 | 0.8 |

Non-functional and consistency checks found more per case than screen checks: they look across documents, which is where the Phase 08 design was least reviewed.

## 3. Where the fault was put in
| Origin | Defects | Phase it belongs to |
|---|---|---|
| Mock-up | 8 | 08 |
| Design | 3 | 08 |
| Data and migration | 2 | 02 and 08 |
| Requirement conflict | 1 | 06 and 08 |
| Mock-up and flow design | 1 | 08 |
| Requirement ambiguity | 1 | 06 and 07 |
| Documentation | 1 | 08 |

13 of the 17 come from Phase 08 work (the mock-up, the design and its documents). That is expected: Phase 08 is the part that was tested. It does not mean Phase 06 requirements were sound; they were tested only through the criteria that the mock-up implements.

## 4. By severity and status
| Severity | Count | Open | Fixed and retested |
|---|---|---|---|
| 1 | 0 | 0 | 0 |
| 2 | 2 | 2 | 0 |
| 3 | 9 | 4 | 5 |
| 4 | 6 | 4 | 2 |

## 5. Reading the numbers
- The overall rate is 17 defects in 81 cases run (about 2.1 per 10). It has no benchmark here: the cases were designed by the same author who built the mock-up, and Not run cases hide whatever defects they would have found.
- Defects by test technique: Scenario (given, when, then) 7, Negative 3, Role and rule consistency 1, Consistency check 1, Least-privilege check 1, Device emulation 1, Automated accessibility scan 1, Demonstration 1, Scenario 1. Rule functions held at every boundary except the one where the criterion and the rule state the limit differently (DEF-09).
- Two defects (DEF-10, DEF-11) are about data, not software: 546 and 1,141 FY2026 orders would fail the new rules. They would only appear when history is loaded.
- Target for the build: no Severity 1 or 2 open at UAT start; fewer than 2 Severity 3 defects per 10 cases run in SIT (proposed, to be agreed with the Product Owner).


---
> **Fictional case study.** Retail360 is an invented retailer. All figures are synthetic; meetings, walkthroughs, UAT sessions and sign-offs are simulated or role-played. AI use: see README, “How AI was used”.
