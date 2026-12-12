# D08.02 — AI Prompt and Validation Log

`R360_P08_AIPromptAndValidationLog_v1.0`
**Date:** 6 November 2026 · **Evidence type:** Actual · **Owner:** Lead BA

> `[Applied knowledge: Ch 38 Microsoft Copilot · Prompt refinement · Responsible AI · AI limitations and ethical risks · Document and web summarisation · Technical consultation]`

> The pack was produced with Claude (Anthropic) under the author's direction; see the README section “How AI was used”. This log records the AI-assisted **design tasks of Phase 08**, what was checked, and what the checks found. Prompt text is **summarised, not verbatim**. **Microsoft Copilot was not used**: there is no tenant. Where Copilot would help is in section 5.

## 1. Log
| ID | Task | Prompt (summary) | Output | How checked | What the check found | Decision |
|---|---|---|---|---|---|---|
| PRM-01 | Derive the Dataverse schema from the Phase 04 model | Write a script that turns the 22-entity model into table, column, choice and relationship lists, treating deferred and native entities separately | D08.06 | Counts: 22 entities = 18 created + 2 native + 2 deferred; every lookup target exists; no customer data | A check on personal data failed on the supplier email (a business contact). The check was too strict; rewritten (DEF-03) | Used, with corrected check |
| PRM-02 | Draft the security role matrix | Propose create, read, write, delete scope per role and table from stories and rules; make audit and movements append only | D08.07 | Script rules (10) plus a browser test as each role | Test found a store associate could release orders and the executive viewer could read too much (DEF-01, 02). Matrix and rule text corrected | Used after two corrections |
| PRM-03 | Summarise Microsoft licence pages | Find the AU list price of Power Apps Premium and the included Dataverse capacity | D08.04 | Price read from the AU page; capacity compared across pages | Pages disagree on included capacity (2 GB on one page, 250 MB on others); logged as ISS-17 and not resolved. A price rise from 1 Jan 2027 was found in USD only | Used with the conflict stated |
| PRM-04 | Estimate Dataverse volume | Estimate yearly rows and size per table from the FY2026 order count | D08.04 | Formulas recomputed in the workbook; assumptions listed | Dataset has no order lines, so lines per order is a guess. Result (about 5.7 GB over 3 years) is an assumption, not a measurement | Used as an assumption |
| PRM-05 | Classify connectors as standard, premium or custom | List connectors for the interfaces and say which licence class each needs | D08.04, D08.05 | Not validated: needs a tenant and current Microsoft documentation | Marked "to verify in tenant" on every row; risk RSK-32 | Unvalidated, flagged |
| PRM-06 | Design DLP groups and threats | Propose policy groups, classification and nine threats with controls | D08.05 | Reviewed against NFR-05 to 07 and RULE-18; not reviewed by a security person | Role-played review action only; no review held | Draft for ST-16 |
| PRM-07 | Write the HTML prototypes | Build a clickable canvas-style app and a model-driven-style app from the stories and rules; permissions read from the matrix | D08.09, D08.10 | Browser script: 12 checks on the canvas mock-up, plus the model-driven mock-up (3 checks); no page errors | Defects DEF-01 and DEF-02 found by this test | Used |
| PRM-08 | Write Power Fx for key rules | Express RULE-01, 04, 08, 10 as Power Fx | D08.09 | Not run (no Power Apps Studio) | Syntax and function names unverified; marked "not run" | Unvalidated, flagged |

## 2. Prompt refinement (example)
**Version 1:** *Create a security role matrix for Retail360.* Output: a generic table of ten roles with 'Read/Write' on a few tables, no scopes, no link to stories.
**Version 2:** *Using ROL-01 to ROL-11 (D02.14), the 21 tables (D08.06), stories US-01 to US-46 and rules RULE-04, 08, 11, 15, write one row per role and table with Create, Read, Write, Delete as none, user, business unit or organisation. Stock movements and audit are append only. Refunds only after the check. Give a reason per exception.* Output: a full matrix that could be checked by script.
**Lesson:** the second prompt names sources, scope codes, hard rules and the form of the answer, so the result can be tested. The test still found two faults.

## 3. Responsible AI use in this project
| Principle | How applied | Gap |
|---|---|---|
| Reliability and safety | Scripted checks and browser tests before anything is released | Platform behaviour (delegation, security) is untested |
| Privacy | No real personal data was used or pasted; all data is synthetic; the design keeps customer data out of Dataverse | — |
| Fairness | Design avoids profiling of staff; indicators are site-level, not person-level (D05.09) | Weekly active users could be misused to rank people; kept at site level |
| Transparency | Evidence labels on every document; this log; AI-use statement in the README | — |
| Accountability | The BA owns every decision; AI output is a draft; sign-offs are role-played and labelled | No real reviewer |
| Inclusiveness | Text with colour; large controls | No accessibility audit |

## 4. AI limitations and ethical risks seen in this phase
- **Confident but wrong detail:** connector classes, Power Fx names and platform limits can be stated with certainty and be wrong. Response: mark unverified, verify in a tenant.
- **Conflicting sources:** two Microsoft pages gave different Dataverse capacity; the AI must show the conflict, not pick one.
- **Out-of-date facts:** prices and licence rules change (a rise from 1 Jan 2027 is announced).
- **Invented evidence:** simulated feedback could be mistaken for real feedback; each such item is labelled Simulated.
- **Over-trust in tests:** a mock-up passing tests says little about the real platform.
- **Confidentiality:** a real project must not paste customer or financial data into an AI tool without approval.

## 5. Where Microsoft Copilot would fit (not used)
Copilot in Power Apps could draft a first canvas app from a table; Copilot in Power Automate could draft a flow from a sentence; Copilot Studio is for the chatbot deferred to OPT-03 (CR-02). In each case the output would go through the same checks: compare with a requirement, run it, log the finding.

## 6. Validation procedure used
Level 1: does it run (script, browser). Level 2: does it match the source (IDs, numbers, rules). Level 3: does a person with authority agree (role-played here, so **not achieved**). Every row above is marked with the level reached.

## 7. Technical consultation
Questions for the Solution Architect and IT before G4: capacity entitlement, backup retention, notification provider, contact access, delegation with 50,000 rows, shared-tablet sign-in, pipelines. They are collected as ISS-15 to ISS-18 and RSK-32 to RSK-36.


---
> **Fictional case study.** Retail360 is an invented retailer. All figures are synthetic; meetings, walkthroughs and sign-offs are simulated or role-played. No Microsoft tenant, Power Apps Studio or Dataverse environment was used: designs and prototypes are specifications and HTML mock-ups. AI use: see README, “How AI was used”.