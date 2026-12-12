# D06.01 — Requirements Engineering Plan

`R360_P06_RequirementsEngineeringPlan_v1.0`
**Date:** 16 September 2026 · **Evidence type:** Simulated · **Owner:** Lead BA

> `[Applied knowledge: Ch 17 Requirements engineering framework · Elicitation · Analysis · Documentation · Validation · Management]`

> **Scope of this phase.** Per DEC-08 the committed route is OPT-01 (policy and standards) then OPT-02 (light automation). Requirements are written first for stock record, order release, exceptions, approvals and the return check. Customer record, chatbot and integration are recorded and deferred.

## 1. Purpose
This plan says how requirements for Retail360 are found, written, ranked, checked, changed and traced from Phase 06 to the pilot. It follows the five activities of the requirements engineering framework: elicitation, analysis, documentation, validation and management.

## 2. Activities and outputs
| Activity | What we do | Technique | Output | Deliverable |
|---|---|---|---|---|
| Elicitation | Re-use evidence from Phases 01 to 05; hold follow-up conversations K1 to K8 as simulated; read the To-Be steps (TB-01..13) and use cases (UC-01..16) | Document analysis, simulated interviews, process walk-through | Raw statements and open questions | D06.17 (Appendix B) |
| Analysis | Split statements into business, functional, non-functional, transition and rules; remove conflicts and vague words | Decomposition, conflict check, vague-word scan | Requirements Catalog | D06.06 |
| Prioritisation | Rank with MoSCoW against the DEC-08 route and the evidence-check conditions | MoSCoW with written criteria | Matrix and sprint plan | D06.07, D06.10 |
| Documentation | Write business, functional and non-functional specifications; user stories with acceptance criteria | BRD, FRS, NFR spec, Three Cs, Given–When–Then | Specifications and backlog | D06.02 to D06.05, D06.08 to D06.10 |
| Validation and verification | Check each requirement is well formed (verification) and meets the stakeholder need (validation) | Checklists, scripted checks, simulated walk-through | V&V report | D06.11, D06.12, D06.17 |
| Management | Control change, keep traceability, record sign-off | Change request, register, log, RTM | Change set and baseline | D06.13 to D06.16, D06.18 |

## 3. Requirement types and identifiers
| Type | ID | Meaning | Count |
|---|---|---|---|
| Business requirement | BR-nn | What the business needs, tied to a business objective (BO) | 12 |
| Functional requirement | FR-nn | What the system shall do | 46 |
| Transition requirement | TR-nn | What the organisation must do to adopt the change | 6 |
| Non-functional requirement | NFR-nn | How well the system must work | 16 |
| Business rule | RULE-nn | A policy or constraint the process and system enforce | 22 |
| Epic | EP-nn | A group of stories that deliver one outcome | 10 |
| User story | US-nn | One small piece of value for one role | 46 |
| Acceptance criterion | AC-nn.m | Given–When–Then scenario for a story | 81 |
| Change request | CR-nn | A proposed change to a baselined item | 4 |

Existing IDs from earlier phases are reused for traceability: BO, BP, M, PRC, TB, ENT, UC, VR, INT, KPI, RSK, ASM, DEC. New in this phase: `BR`, `FR`, `TR`, `NFR`, `RULE`, `EP`, `US`, `AC`, `CR`, `ISS-03..10`, `RSK-21`, `DEC-11`.

## 4. Attributes recorded for every requirement
ID, statement, type, source (document and stakeholder), business objective, priority (MoSCoW), release, owner, verification method, status, version, trace links. D06.06 holds the full set.

## 5. Statement quality rules
A requirement is accepted only if it is: singular (one thing), unambiguous (no word on the vague-word list without a measure), testable, traceable to a source, feasible within OPT-02, and consistent with other requirements. The vague-word list is: fast, quick, easy, user-friendly, appropriate, adequate, as needed, flexible, efficient, robust, seamless, reasonable, large, timely, soon, promptly, etc. A word on the list is allowed only when the measure column carries a number.

## 6. Prioritisation method
MoSCoW with written criteria (D06.07). Must means the evidence-check conditions in DEC-08 or a control in the charter cannot be met without it. Should means important but a manual workaround exists. Could means useful if capacity remains. Won't means recorded and deferred, not rejected. Guide: Must should not exceed about 60% of delivery effort; if it does, this is flagged and tested (D06.07 section 5).

## 7. Validation and verification
Verification (are we writing it right): scripted checks on every item for completeness, dangling links, priority consistency, vague words and duplicates, plus INVEST on every story. Validation (are we writing the right thing): walk-through against the simulated stakeholder statements and the baseline numbers, then role-played sign-off (D06.18). Findings are recorded in D06.17.

## 8. Change control
Before sign-off, changes are edited freely. After the baseline (v1.0), any change goes through a change request (D06.13), is entered in the Change Register (D06.14) and every edit to the baseline is recorded in the Change Log (D06.15).
| Change type | Decides | Rule |
|---|---|---|
| Schedule or gate date | Steering Committee (ST-02 chair) | Needs impact on the funding stages |
| Scope move between releases | Product Owner (ST-05) with Sponsor (ST-02) | Must not break DEC-08 conditions |
| Priority change of a story | Product Owner (ST-05) | Record reason and effect on sprint plan |
| Change above AUD 25,000 or above the AUD 140,000 envelope | CFO (ST-03) | RULE-05 tiers apply |
| Change during the freeze (17 Nov 2026 to 31 Jan 2027) | Steering Committee | Only emergency or build-side changes; no live change (RULE-19) |

## 9. Roles
| Role | Person | Responsibility |
|---|---|---|
| Lead BA | Cedric (case-study author) | Plan, elicit, write, check, maintain traceability |
| Product Owner | Aisha Karim (ST-05) | Owns backlog order and priority |
| Project Manager | Tom Whitfield (ST-04) | Schedule, change register, sign-off logistics |
| Sponsor | Daniel Nguyen (ST-02) | Scope and gate decisions |
| Domain owners | ST-08, ST-09, ST-10, ST-11, ST-12, ST-16 | Confirm rules and acceptance criteria in their area |
| Solution Architect | Ingrid Larsen (ST-13) | Feasibility review of FR and NFR |

## 10. Timeline (proposed)
| Step | Window | Output |
|---|---|---|
| Plan, BRD, rules | 14 to 15 Sep 2026 | D06.01, D06.02, D06.05 |
| Specifications, catalog, MoSCoW | 15 to 16 Sep 2026 | D06.03, D06.04, D06.06, D06.07 |
| Epics, stories, criteria, backlog, INVEST, DoR | 16 to 17 Sep 2026 | D06.08 to D06.12 |
| Change set, RTM, V&V | 17 Sep 2026 | D06.13 to D06.17 |
| Sign-off (role-played) | 18 Sep 2026 | D06.18 |
| Gate G3 | 2 Oct 2026 (re-baselined by CR-01) | Phase 07 to follow |

## 11. Risks to the requirements work
| ID | Risk | Response |
|---|---|---|
| RSK-21 | Must scope is larger than the funded team can deliver at the assumed velocity (ISS-07) | Measure velocity after sprint 2; Product Owner reviews demotion candidates (D06.07) |
| RSK-05 (existing) | Scope creep from store requests | Change control in section 8; Product Owner prioritises |
| RSK-17 (existing) | Warehouse Manager would own four processes (concentration) | RULE-14 limits ownership to three processes without Steering approval |
| ISS-03 to ISS-10 | Eight values or facts are not confirmed by their owners | Listed with owners in D06.17; none stops the baseline, several block individual stories (D06.12) |


---
> **Fictional case study.** Retail360 is an invented retailer. All figures are synthetic; interviews, workshops and sign-offs are simulated or role-played. AI use: see README, “How AI was used”.
