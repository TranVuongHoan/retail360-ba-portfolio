# D06.12 — Definition of Ready

`R360_P06_DefinitionOfReady_v1.0`
**Date:** 16 September 2026 · **Evidence type:** Simulated · **Owner:** Lead BA

> `[Applied knowledge: Ch 19 Definition of Ready · Sprint entry criteria]`

A story enters a sprint only if every item below is true.
| # | Criterion | Where it is checked |
|---|---|---|
| 1 | Written as a user story with role, want and benefit | D06.08 |
| 2 | Linked to at least one requirement and a business objective | D06.16 |
| 3 | At least two Given–When–Then scenarios, one negative or boundary | D06.09 |
| 4 | INVEST has no Fail | D06.11 |
| 5 | Size of 8 points or less, estimated by the team | D06.10 |
| 6 | Dependencies are finished or in an earlier sprint | D06.10 |
| 7 | Every rule value it uses is confirmed by its owner (no open ISS) | D06.17 issue list |
| 8 | Data it needs exists (entity, attribute, rule VR) or a task to create it is in the backlog | D04.05, D04.11 |
| 9 | Product Owner has accepted the priority | D06.07 |
| 10 | No live change is needed during the freeze | RULE-19 |

Criteria 1 to 6 and 9 are checked by script on the data; 7 uses the issue list; 8 and 10 are judgements from the data model (D04.05) and the freeze rule, not scripted. Result:

| Status | Stories | Meaning |
|---|---|---|
| Ready | 29 | May enter a sprint now |
| Ready with open issue | 7 | Owner must confirm a value first; sprint entry waits for the issue |
| Not ready | 8 | One scenario only; needs rewriting before its sprint |
| Not assessed (deferred) | 2 | Won't stories |

## Stories with open issues
| Story | Issue | Owner | Sprint planned |
|---|---|---|---|
| US-10 | ISS-03 | ST-08 | 3 |
| US-03 | ISS-04 | ST-08 | 2 |
| US-05 | ISS-04 | ST-08 | 7 |
| US-31 | ISS-05 | ST-10 | 8 |
| US-36 | ISS-06 | ST-12 | 5 |
| US-25 | ISS-08 | ST-09 | 4 |
| US-40 | ISS-09 | ST-03 | 6 |
| US-07 | ISS-10 | ST-12 | 1 |

## Sprint 1 and 2 readiness
| Sprint | Story | DoR status |
|---|---|---|
| 1 | US-01 | Ready |
| 1 | US-02 | Ready |
| 2 | US-03 | Ready with open issue |
| 1 | US-07 | Ready with open issue |
| 2 | US-09 | Ready |
| 2 | US-22 | Ready |
| 2 | US-27 | Ready |
| 2 | US-38 | Ready |
| 1 | US-39 | Ready |

Sprint 1 and 2 stories with an open issue: US-03 (ISS-04), US-07 (ISS-10). Both issues have a fallback value, so work can begin with the proposed value and a flag.


---
> **Fictional case study.** Retail360 is an invented retailer. All figures are synthetic; interviews, workshops and sign-offs are simulated or role-played. AI use: see README, “How AI was used”.
