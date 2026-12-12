# D08.12 — Prototype Walkthrough and Feedback Report

`R360_P08_PrototypeWalkthroughAndFeedbackReport_v1.0`
**Date:** 6 November 2026 · **Evidence type:** Simulated · **Owner:** Lead BA

> `[Applied knowledge: Prototype review · Usability heuristics · Feedback log · Change control · Mobile testing preview]`

> Two kinds of evidence are kept apart. **Part A** is a scripted test of the two HTML prototypes in a real browser: it is measured. **Part B** is a walkthrough with role-played users: the comments are written by the author in the voice of people who do not exist, to exercise the feedback and change process. They are **not** evidence of what real staff prefer.

## Part A. Scripted test (measured)
Method: a browser script opened `R360_P08_CanvasAppPrototype_v1.0.html` as each role, performed a task, counted taps or selections, and checked the rule outcome. Typing counts as one action; choosing a role or site does not.

| Task | Actions | Outcome |
|---|---|---|
| T1 stock lookup (SR-01) | 1 | all sites listed |
| T2 release order (SR-04) | 2 | released, stock reserved |
| T2b release with no stock (SR-04) | 2 | refused (RULE-01) |
| T3 confirm a pick line (SR-03) | 2 | line picked |
| T4 record a shortfall (SR-03) | 2 | exception raised |
| T5 resolve exception (SR-04) | 4 | close disabled until notice: True / True, then enabled: True |
| T6 approve request (SR-07) | 3 | approved (note typed counts 1) |
| T7 return check and refund (SR-05) | 7 | refund disabled before check: True; incomplete check refused: True; refunded: True |
| T7b refund above agent limit (SR-05) | — | sent to supervisor |
| T8 store associate cannot release (SR-01) | — | Release disabled: True |
| T9 executive viewer sees one screen (SR-11) | — | enabled screens: 1 |
| T10 agent cannot read audit (SR-05) | — | audit hidden |

Result: 12 of 12 checks pass; page errors: 0. The model-driven mock-up was checked separately (rule banner, filter, role greying; no page errors).

**Against NFR-08** (a picker confirms a line in 3 actions or fewer): 2 actions. Passed on the prototype. **Not met by design intent:** the return check and refund takes 7 actions; NFR-08 limits only the pick task, but this is the longest path (FB-01).

**What the test found (defects in the design, now fixed):**
| ID | Finding | Cause | Fix |
|---|---|---|---|
| DEF-01 | A store associate could release an order | Release was derived from write privilege on the order table, and stores may write orders to mark click and collect as collected | Release became an action limited to the warehouse supervisor team (BR-DV-11, D08.07 section 6) |
| DEF-02 | The executive viewer could open six screens | Read access to stock and orders was granted to every role; navigation logic was too loose | Executive viewer limited to the indicators; navigation now follows read privilege per table; matrix check updated (11 roles read stock) |
| DEF-03 | Personal-data check failed on a business email | D04 flags the supplier order email as personal; the check had no exception | Check rewritten to allow only that one column (D08.06) |

## Part B. Walkthrough (simulated)
**Date (role-played):** 3 November 2026, 60 minutes. **Attendees (role-played):** Aisha Karim (Product Owner), Craig Mulholland (Warehouse Manager), Sophie Kowalski (Customer Service), a store champion, Vikram Desai (IT), Ingrid Larsen (Solution Architect). Not held with real people. Order: stock lookup, release, pick and shortfall, exception, approval, return.

| ID | Comment (simulated) | From (role-played) | Response | Decision | Where it goes |
|---|---|---|---|---|---|
| FB-01 | Return check takes 7 actions; can it be one tap? | Sophie Kowalski | Keep four ticks (the check is the control; RULE-08). Group them on one screen and keep the order of items fixed. Measure time in the pilot. | Partly accepted | Sprint 4 (US-28) |
| FB-02 | Pick buttons too small with gloves | Craig Mulholland | Minimum button height 48 px and spacing; test on a shared tablet | Accepted | Sprint 3 (US-12) |
| FB-03 | Stock lookup should start on my site and show the nearest site with stock | Store champion | Default to own site, sort other sites by distance (needs site distance list) | Accepted | Sprint 1 (US-01); distance list from ST-08 |
| FB-04 | Store staff should not see Settings | Aisha Karim | Screens hidden or greyed by role (done in the prototype) | Accepted, done | Done |
| FB-05 | Scan the barcode instead of typing the SKU | Craig Mulholland | Needs device scanner support and a barcode table; not in OPT-02 scope | Deferred | Backlog (new story, Could) |
| FB-06 | Customer notice wording must be approved by Customer Service | Sophie Kowalski | Draft three notice texts (short pick, late, damaged) for approval before sprint 6 | Accepted | Action: Lead BA with ST-10, by 18 Dec |
| FB-07 | Approver screen should show who the delegate is | Aisha Karim | Show delegate name and the expiry time on each request | Accepted | Sprint 2 (US-23) |
| FB-08 | Executives want charts, not tables | Aisha Karim | Model-driven charts first; Power BI in Phase 09 | Deferred to Phase 09 | Phase 09 |
| FB-09 | Wi-Fi drops at the back of WH-01 | Craig Mulholland | No offline design in OPT-02; the OPT-01 manual routine is the fallback; ask IT for a Wi-Fi survey | Risk logged (RSK-36) | Action: ST-12, survey before pilot |
| FB-10 | Do not rely on red and green only | Store champion | Text label beside every colour (done in the prototype); check contrast in build | Accepted, done | Sprint 1 |

Acceptance of the prototype is **not** claimed. The Product Owner's role-played verdict was: proceed to build, subject to FB-01, 03, 06 and 09. That verdict is a placeholder until G4.

## Part C. Heuristic check by the author
| Heuristic | Result on the mock-up | Note |
|---|---|---|
| Visibility of system status | Pass | Message area after every action |
| Match with the real world | Pass | Terms taken from staff vocabulary in D02 |
| User control | Partly | No undo for Picked; add undo within 5 minutes (new item) |
| Consistency | Pass | Same button styles and positions |
| Error prevention | Pass | Disabled buttons with a reason (RULE-04, 08) |
| Recognition over recall | Pass | Lists, not codes |
| Flexibility and efficiency | Partly | No shortcuts for experienced users; barcode deferred |
| Minimal design | Pass | One task per screen |
| Error recovery | Pass | Plain-language messages with rule |
| Help | Not done | Training guide is a US-40 item |

## Part D. Mobile testing and accessibility
Mobile and tablet testing is a Phase 10 task (D10.09). The mock-up was checked at tablet width in a desktop browser only; no phone or shared tablet was used. WCAG 2.1 AA was not audited; colour is paired with text.

## Part E. Change log from this review
Changes made now: DEF-01 to DEF-03, FB-04, FB-10. Changes planned: FB-01 to 03, 06, 07 (sprint stories updated at refinement). New risk: RSK-36 (connectivity at WH-01). New backlog candidates: FB-05 barcode scan (Could), undo within 5 minutes (Should). These do not change the 173-point baseline until a change request is raised (CR-08 not yet raised).

## Part F. Readiness for Gate G4 (9 Nov)
Design evidence ready: architecture, schema, roles, DLP, environments, wireframes, two prototypes. **Not ready:** security review by ST-16 (action), licence and capacity confirmation (ISS-17), notification provider (ISS-15), IT proof of the hourly export (T07), the measured evidence-check indicators (DEC-08 conditions). G4 cannot pass on this phase alone.


---
> **Fictional case study.** Retail360 is an invented retailer. All figures are synthetic; meetings, walkthroughs and sign-offs are simulated or role-played. No Microsoft tenant, Power Apps Studio or Dataverse environment was used: designs and prototypes are specifications and HTML mock-ups. AI use: see README, “How AI was used”.