# D07.01 — Project Governance Framework

`R360_P07_ProjectGovernanceFramework_v1.0`
**Date:** 1 October 2026 · **Evidence type:** Simulated · **Owner:** Lead BA

> `[Applied knowledge: Ch 20 Project governance · Scrum roles (Ch 25) · RACI · Decision rights · Gate control]`

> Built on the charter (D01.09 section 8). This version adds Scrum roles, the re-baselined gates (CR-06) and the evidence-check rule from DEC-08.

## 1. Principles
Decisions are made at the lowest level that has the authority and the evidence. Every gate has written criteria. Nothing is called done without evidence. Anything that touches customer data or access control goes to Security first.

## 2. Bodies and cadence
| Body | Members | Purpose | Cadence |
|---|---|---|---|
| Steering Committee | Daniel Nguyen (chair, ST-02), Rebecca Holloway (ST-01), Priya Raman (ST-03), Aisha Karim (ST-05) | Gates, budget release, scope and risk decisions, window changes | Monthly and at each gate (G3 2 Oct, G4 9 Nov, G5 26 Feb, G6 12 Mar, G7 4 Jun) |
| Project Control Group | Tom Whitfield (ST-04, chair), Lead BA, Aisha Karim, Vikram Desai (ST-12), Craig Mulholland (ST-08) | Weekly status, RAID, change requests within delegated limits | Weekly, 30 minutes |
| Scrum team | Product Owner, Scrum Master, partner developers and tester, Lead BA | Deliver the sprint goal | Two-week sprints from 16 Nov (D07.15) |
| Security and Compliance review | Marcus Oyelaran (ST-16) | Security and privacy sign-off | At G4 and G6, and for any change to customer data or access control |
| Process owners forum | Owners named in D03.13 | Keep the new routines running (OPT-01) | Fortnightly from 5 Oct |

## 3. Roles
| Role | Person | Accountabilities | Notes |
|---|---|---|---|
| Sponsor | Daniel Nguyen (ST-02) | Outcome, funds, decisions beyond the Project Manager | Chair of Steering |
| Product Owner | Aisha Karim (ST-05) | Backlog order, acceptance, value | Assumed 40% of time (RSK-26) |
| Project Manager | Tom Whitfield (ST-04) | Schedule, cost, RAID, change control, gate packs | Also acts as Scrum Master until the partner names one (assumption) |
| Scrum Master | Partner delivery lead (to be named, ASM-04) | Process, impediments, ceremonies | Replaces the PM in this role at partner start |
| Lead BA | Case-study author | Requirements, traceability, evidence standard, refinement, UAT support | Single point of failure for requirements (RSK-11 related) |
| Solution Architect | Ingrid Larsen (ST-13) | Design authority, feasibility | Part-time |
| IT Manager | Vikram Desai (ST-12) | Environments, POS export, access | Owner of ISS-06, ISS-10, RSK-28 |
| Security | Marcus Oyelaran (ST-16) | Security sign-off | At G4 and G6 |
| Developers and tester | Partner team of four (ASM-04) | Build and test increments | From 16 Nov (ASM-04 updated) |

## 4. Decision rights
The charter table stands and is extended:

| Decision | Decides | Notes |
|---|---|---|
| Spend within a stage budget line up to AUD 5,000; schedule change up to 5 working days | Project Manager | Charter |
| Contingency use up to AUD 20,000; schedule change up to 15 working days | Sponsor, CFO informed | Charter |
| Contingency above AUD 20,000; any change to scope, gate date or stage budget | Steering Committee | Charter. CR-06 and CR-07 fall here |
| Story order and acceptance | Product Owner | Not a change request unless it moves a Must item to Won't |
| Release of the AUD 120,000 | Steering on the CFO's check of the five conditions | DEC-08 |
| Anything touching customer data or access control | Security review first | Charter |
| Definition of Done and quality standards | Product Owner with the Lead BA | D07.16 |

## 5. Gate criteria (re-baselined by CR-06)
| Gate | Date | Was | Criteria |
|---|---|---|---|
| G3 Requirements baselined and plan approved | 2 Oct 2026 | 18 Sep 2026 | Approve the plan, governance and the re-baselined gates |
| G4 Design approved and evidence check (OPT-02 release) | 9 Nov 2026 | 9 Oct 2026 | Evidence-check conditions (D05.13) met: release AUD 120,000; design and test approach approved; security sign-off of design |
| G5 Build ready (Must increment complete) | 26 Feb 2027 | 13 Nov 2026 | All Must stories done to the Definition of Done in non-production |
| G6 Pilot go / no-go | 12 Mar 2027 | 29 Jan 2027 | UAT exit; security sign-off; hypercare cover in place |
| G7 Closure | 4 Jun 2027 | 2 Apr 2027 | Accept handover; close the project |

The evidence check at G4 needs all of: IT proves the hourly export; count accuracy above 85% at pilot sites; return check rate above 90%; orders released within 4 h rising from 14.8%; process owners named (D05.13).

## 6. RACI for main activities
| Activity | Sponsor | PM | PO | Lead BA | IT | Security | Process owners |
|---|---|---|---|---|---|---|---|
| Approve gates and budget | A | R | C | C | C | C | I |
| Maintain the backlog | I | I | A | R | C | I | C |
| Accept stories | I | I | A | R | C | C | C |
| Manage change requests | A | R | C | R | C | C | I |
| Manage risks and RAID | A | R | C | R | C | C | C |
| Environments and POS export | I | C | I | C | A/R | C | I |
| Security sign-off | I | C | I | C | C | A/R | I |
| Training and adoption | I | C | A | R | I | I | R |
| Benefits measurement | A | C | R | R | C | I | R |

## 7. Escalation
Team impediment to Scrum Master (same day); to Project Manager (next day); to Sponsor if it needs a decision above the PM limits (three working days); to Steering at the next meeting or by circulation for a gate-critical item.

## 8. Reporting
Weekly one-page status (RAG on schedule, cost, scope, risk, quality) from the PM; sprint review notes; monthly Steering pack with burn-up, risk heat map and benefits indicators.

## 9. BA and PM working agreement
The BA owns what is needed and why; the PM owns when and with whom. Change requests are written by the BA, scheduled by the PM, decided by the owner of the authority (section 4). The RAID log (D07.08) is shared and reviewed weekly. Both attend refinement and gate preparation.

## 10. Decision DEC-12
This governance framework, with the re-baselined gates, is adopted for the rest of the project (role-played approved at G3, 2 Oct 2026).


---
> **Fictional case study.** Retail360 is an invented retailer. All figures are synthetic; meetings, estimates and sign-offs are simulated or role-played. AI use: see README, “How AI was used”.
