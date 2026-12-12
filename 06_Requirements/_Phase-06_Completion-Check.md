# PHASE 06 — COMPLETION CHECK AND HANDOVER TO PHASE 07

`R360_P06_Completion-Check_v1.0` · **Date:** 18 September 2026 · **Evidence for Gate:** G3 (re-baselined from 18 Sep to 2 Oct 2026 by CR-01)

---

## 1. Definition of Done verification

| Criterion | Status | Evidence |
|---|---|---|
| All 18 Phase 06 deliverables exist (D06.01 to D06.18) | ✅ Pass | 15 Markdown documents and 3 workbooks (catalog, backlog, RTM) |
| Every business requirement has a requirement or story | ✅ Pass | 12 of 12 (D06.16 coverage sheet) |
| Every Must FR and TR has a story and at least one scenario | ✅ Pass | 0 gaps; D06.16 |
| No requirement links to a missing ID | ✅ Pass | 0 dangling links (`model/r6checks.py`) |
| Story priority equals highest linked requirement priority | ✅ Pass | 0 mismatches |
| Vague words carry a measure | ✅ Pass | 5 hits; 1 rewritten, 4 with a number |
| Conflicts recorded and resolved or owned | ⚠️ Partly | 7 found; 5 resolved, 2 open (ISS-04, ISS-09) |
| Stories pass INVEST | ⚠️ Partly | Only the 2 deferred stories fail; 8 Should or Could stories have one scenario |
| Definition of Ready applied | ✅ Pass | 29 ready, 7 ready with an open issue, 8 not ready, 2 deferred |
| Workbooks recalculated with no error | ✅ Pass | Catalog, backlog and RTM: 0 errors, three "check OK" or expected-value checks |
| Changes controlled | ✅ Pass | CR-01 to CR-04, 12 log entries |
| Sign-off recorded and labelled role-played | ✅ Pass | D06.18, DEC-11 |

## 2. What Phase 06 produced

1. 12 business, 46 functional, 6 transition and 16 non-functional requirements; 22 business rules.
2. 10 epics, 46 stories, 81 Given–When–Then scenarios and a 9-sprint backlog.
3. One gap found by the walk-through: the adoption indicator was missing from FR-36. Fixed.
4. **Must is 72% of effort**, above the 60% guide. Flagged as RSK-21 with three demotion candidates; not fixed.

## 3. Limitations carried forward

| # | Limitation | Consequence |
|---|---|---|
| 1 | All stakeholder statements and sign-offs are simulated or role-played | Requirements reflect the case evidence, not real people |
| 2 | Story points and the velocity of 20 are my assumptions (ISS-07) | The sprint plan shows order and size, not a forecast |
| 3 | Eight rule values are proposals (ISS-03 to ISS-10) | Seven stories wait for an owner to confirm |
| 4 | No cost estimate of the scope exists | Phase 08 may show OPT-02 cannot buy all Must items |
| 5 | DEC-08 releases the AUD 120,000 only after the evidence check (about 9 Nov) | Build sprint 1 starts about 16 Nov; pilot go-live about April 2027. A first draft assumed 5 Oct and was corrected |
| 6 | Whether early build work may use the AUD 20,000 is not stated in D05.13 | CFO to confirm |

## 4. New identifiers
`BR-01..12` · `FR-01..46` · `TR-01..06` · `NFR-01..16` · `RULE-01..22` · `EP-01..10` · `US-01..46` · `AC-nn.m` (81) · `CR-01..04` · `PB-001..046` · `ISS-03..10` · `RSK-21` · `DEC-11` (role-played).

## 5. Handover to Phase 07
Phase 07 starts from baseline v1.0 and the sprint 1 and 2 stories (US-01, 02, 07, 39; US-03, 09, 22, 27, 38). Open before sprint 2: ISS-04 and ISS-10. Phase 07 plans sprints from 16 Nov, conditional on the evidence check, and should confirm the two open conflicts.
