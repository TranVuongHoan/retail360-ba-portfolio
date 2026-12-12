# PHASE 08 — COMPLETION CHECK AND HANDOVER TO PHASE 09

`R360_P08_Completion-Check_v1.0` · **Date:** 6 November 2026 · **Evidence for Gate:** G4 (9 November 2026, role-played)

---

## 1. Definition of Done verification

| Criterion | Status | Evidence |
|---|---|---|
| All 12 Phase 08 deliverables exist (D08.01 to D08.12) | ✅ Pass | 8 Markdown documents with companions, 3 workbooks, 1 architecture diagram (svg), 8 wireframes (svg), 2 HTML prototypes; register shows 12 Complete |
| Documents carry header (code, date, evidence type, applied knowledge) and footer | ✅ Pass | Scripted check, 0 missing |
| Workbooks recalculated with no error | ✅ Pass | Schema, role matrix, connector inventory, risk register, RAID log, quality registers, deliverable register, coverage matrix: 0 errors |
| Every D04 entity accounted for in the schema | ✅ Pass | 22 entities = 18 created + 2 native + 2 deferred (customer, customer contact: CR-02) |
| No customer personal data in Dataverse | ✅ Pass | Scripted check; one business contact column (supplier order email) allowed by name |
| Security rules hold in the matrix | ✅ Pass | No delete anywhere; audit log and stock movements not writable; refund create only for SR-05 and SR-06; approval write only for SR-07 and SR-08 |
| Prototype tasks tested as each role | ✅ Pass | Browser test: 12 checks, 0 page errors, after two defects were fixed |
| Every Must and Should story covered | ✅ Pass | Story trace scan found US-08 uncovered; flow F-17 (weekly count plan) added; every non-Won't story now appears in Phase 08 |
| Risk register and RAID log updated | ✅ Pass | 36 risks (RSK-32 to 36 added), 16 assumptions, 18 issues, 12 dependencies |
| Licence cost within the charter line | ⚠️ Partly | About AUD 31,431 a year at list price against the 70,000 line; a list price from one page, not a quote |
| Dataverse capacity within entitlement | ❌ Not met | About 5.7 GB needed over three years against a quoted 2 GB; pages disagree (ISS-17, RSK-32) |
| Built in Power Apps | ❌ Not met | No tenant; prototypes are HTML mock-ups |

## 2. What Phase 08 produced

1. A solution architecture, environment plan (DEV, TEST, PROD), data loss prevention and security design, and a log of AI prompts with how each answer was checked.
2. A 21-table Dataverse schema (141 columns, 21 relationships), a 13-role security matrix (252 permission rows) and a 12-connector inventory with licence and capacity estimates.
3. Eight wireframes, an interactive canvas app mock-up and a model-driven app mock-up, with Power Fx and configuration written out.
4. A simulated walkthrough with 10 feedback items.

## 3. Corrections made during the phase

- **DEF-01:** a store associate could release orders because release was derived from table write privilege. Release is now a separate action for the warehouse supervisor team (BR-DV-11).
- **DEF-02:** the executive viewer could open six screens; limited to indicators, product and location.
- **DEF-03:** the personal-data check failed on the supplier order email; the check now allows that one flagged business contact.
- Charter cited under the wrong ID (D01.10 for D01.09); fixed.
- Pricing date wording: the pricing page was read on 11 December 2026, after the case-study date; the licence sheet says so.
- US-08 had no design coverage; flow F-17 added.

## 4. Limits

- No Power Platform tenant, Power Apps Studio or Copilot was used. Mock-ups show intended behaviour only; Power Fx was written, not run.
- Walkthrough feedback, reviews and sign-offs are role-played.
- Licence is list price from one page; capacity entitlement is unconfirmed; connector licence classes are unverified.
- The architecture diagram is Mermaid, not Visio; Visio rows stay "Planned".
- The non-conformance register holds only what the author's own checks found.
- Return check takes 7 actions; the audit flow F-12 arrives in sprint 6, after stock movements start in sprint 2.

## 5. Open items carried to Phase 09

| Item | Owner | Due |
|---|---|---|
| ISS-15 notice flow needs the customer contact at send time (fallback: call task) | Lead BA with web platform owner | Before sprint 4 |
| ISS-16 to ISS-18 see RAID log | Named owners in RAID log | Before G4 |
| ISS-17 / RSK-32 Dataverse capacity and licence quote | CFO (ST-03), IT | Before G4, 9 Nov |
| RSK-33 to 36 see risk register | Named owners | Per register |
| FB-01 to FB-10 simulated feedback | Lead BA | Re-test on real app in Phase 09 |
| ST-16 security review, notification provider, hourly export proof (T07), measured evidence-check indicators | Named owners | G4, 9 Nov |
| ISS-11 to ISS-14 carried from Phase 07 | See Phase 07 check | Unchanged |

## 6. Handover

G4 on 9 November decides whether build starts on 16 November. If the open items above are not closed, the honest outcome is a conditional or deferred G4. Phase 09 (build and test) starts only after G4 and begins with a real tenant, so the mock-up results above must be re-tested there.

---

> **Fictional case study.** Sign-offs are simulated and all data is synthetic. AI use: see README, “How AI was used”.
