# D07.16 — Quality Management Plan

`R360_P07_QualityManagementPlan_v1.0`
**Date:** 1 October 2026 · **Evidence type:** Simulated · **Owner:** Lead BA

> `[Applied knowledge: Ch 26 Quality management · ISO 9001 principles · Quality policy and objectives · Definition of Done · Nonconformance]`

> A plan for a project team of one author plus role-played stakeholders. It sets the rules; D07.17 holds the registers. Nothing here is an ISO 9001 certification claim: the project borrows the principles and the plan-do-check-act cycle.

## 1. Scope
Project deliverables (documents, workbooks, diagrams), later the Power Platform solution, tests, training and handover. Business-as-usual quality of Retail360 operations is the subject of the project, not of this plan.

## 2. Quality policy
Every deliverable is accurate to its source, traceable to a requirement or decision, honest about evidence (Actual, Simulated or Design-only) and checked before release. Nothing is claimed as measured that was not measured.

## 3. ISO 9001 principles applied
| Principle | How the project applies it |
|---|---|
| Customer focus | Acceptance criteria written with the Product Owner; champions see each increment from sprint 3 |
| Leadership | Sponsor owns the quality policy; Steering reviews quality events at gates |
| Engagement of people | Roles and decision rights in D07.01; training in paid hours (ISS-09) |
| Process approach | Each deliverable follows the same build, check, log, release steps (section 6) |
| Improvement | Every defect is logged and the cause fixed once; retrospectives (D07.15) |
| Evidence-based decisions | Numbers come from scripts or named sources; checks are listed in the Test Register |
| Relationship management | Partner contract names roles and quality duties (RSK-24) |

## 4. Quality objectives (SMART)
| ID | Objective | Measure | Target | Owner |
|---|---|---|---|---|
| QO-01 | Deliverables released with all scripted checks passing | Checks passed / checks run per phase | 100% before the zip is sent | Lead BA |
| QO-02 | Fewer defects found after a deliverable is released | Non-conformances found in later phases (NCR register) | Falling phase to phase; reported at each gate | Lead BA |
| QO-03 | Every requirement traced to a source and a test | Traceability gaps (D06.11 script) | 0 gaps at G5 | Lead BA |
| QO-04 | Must stories accepted at first review | Stories accepted / Must stories reviewed | 80% or more from sprint 3 (proposed) | Product Owner |
| QO-05 | No Severity 1 or 2 defect open at a gate | Open defects by severity | 0 at G5, G6 and each wave | Tester |
| QO-06 | Evidence labels correct | Deliverables with an evidence label | 100% | Lead BA |

Objectives for the business (count accuracy, return check rate, release within 4 h) are benefit measures in D05.09, not quality-plan objectives.

## 5. Quality manual: roles
| Role | Quality duty |
|---|---|
| Sponsor (ST-02) | Approves policy; decides on Severity 1 trade-offs |
| Project Manager (ST-04) | Runs quality events and gate evidence; owns the registers |
| Lead BA | Builds, runs the checks, logs non-conformances |
| Product Owner (ST-05) | Accepts or rejects stories against acceptance criteria |
| Tester (partner) | Test design, execution, defect log |
| Solution Architect (ST-13) | Design and security review |

## 6. Procedures
**P1 Build a deliverable.** Gather sources, build, add header (code, date, evidence type, applied knowledge) and footer.
**P2 Check.** Run scripts: formulas recalculated with zero errors, links resolve, IDs exist, numbers recomputed from data, labels present. Record in the Test Register.
**P3 Release.** Update the Deliverable Register, matrix, README; zip; send.
**P4 Change.** Any change to a baselined item goes through a change request (D06.15).
**P5 Nonconformance.** See section 9.

## 7. Definition of Done (stories)
Built in non-production and demonstrated; every acceptance criterion passed; rules and messages from D06 implemented; audit entry written where required; no open Severity 1 or 2 defect; test evidence saved; documentation and training note updated; accepted by the Product Owner. It sits on top of the Definition of Ready (D06.12).

## 8. Severity scale
| Severity | Meaning | Response | Example |
|---|---|---|---|
| 1 Critical | Stock, refund or audit data wrong or lost; no workaround | Stop the release; fix within 1 working day | A refund is allowed before the return check |
| 2 High | A Must story cannot be used; workaround exists but is costly | Fix before the next gate | Exception is not raised when stock is short |
| 3 Medium | Function works but with a wrong message or layout | Fix in the next sprint | Wrong error text |
| 4 Low | Cosmetic | Backlog | Spelling in a label |

## 9. Nonconformance procedure
1. Find or report. 2. Log in the Non-Conformance Register with source, severity and evidence. 3. Contain: correct the item or stop its release. 4. Find the cause (one line). 5. Correct and re-run the check that failed. 6. Add a preventive action if the cause can repeat (for example, a new script check). 7. Review totals at each gate.

## 10. Review and audit
The Lead BA runs the checks before each release. Once a phase, the next phase's start checks a sample of earlier numbers against their sources (a cross-phase check). External review is not available; the plan relies on scripts and role-played Steering review.

## 11. Measures and reporting
Objective results are reported at each gate from the Quality Event Register and NCR register. Honest limit: all defects so far were found by the author's own checks, so the register shows only what those checks could see.

## 12. Relation to testing
Test strategy, UAT plan and test cases are Phase 10 deliverables. The Test Register in D07.17 holds the project-document checks now and receives test cases later.


---
> **Fictional case study.** Retail360 is an invented retailer. All figures are synthetic; meetings, estimates and sign-offs are simulated or role-played. AI use: see README, “How AI was used”.
