# PHASE 11 — COMPLETION CHECK AND HANDOVER TO PHASE 12

`R360_P11_Completion-Check_v1.0` · **Date:** 11 December 2026 · **Evidence for Gate:** G6 (12 March 2027)

> Phase 11 plans how Retail360 goes live and runs one rehearsal of the data load on synthetic files. Nothing was deployed, no go/no-go meeting was held and nothing was signed. The pilot is 94 days away.

---

## 1. Definition of Done verification

| Criterion | Status | Evidence |
|---|---|---|
| All 13 Phase 11 deliverables exist (D11.01 to D11.13) | ✅ Pass | 11 Markdown documents, 2 workbooks |
| Documents carry header and footer | ✅ Pass | Scripted check, 0 missing |
| Workbooks recalculated with no error | ✅ Pass | 2 Phase 11 workbooks, RAID log, risk register, quality registers, deliverable register, coverage matrix: 0 errors |
| Migration rehearsal 1 run and reconciled | ✅ Pass | Locations 15, products 5,000, opening stock 5,604 lines at 14 sites, open orders 1,374, requests 11, returns 62; source = rejected + loaded in every row |
| Reject path works | ✅ Pass | 5 of 5 placed faults rejected |
| Mapping complete against the schema | ⚠️ Partly | 67 target columns checked; all exist; 6 required columns have no source (ISS-26) |
| Dates checked against the calendar | ✅ Pass | One date on Easter Monday found and moved (NCR-34) |
| Every ID cited exists in the registers | ✅ Pass | Scripted check |
| Readiness for G6 | ❌ Not met | 2 of 38 checklist items met; 0 of 5 G6 conditions met |
| Cutover, rollback, support, training rehearsed or staffed | ❌ Not met | Plans only; no mock cutover; nobody rostered |
| Go/no-go held and go-live signed | ❌ Not met | Records are blank; nobody has signed |
| Built and run in Power Platform | ❌ Not met | No tenant, no solution, no dataflow |

## 2. What Phase 11 produced

1. **Choice and plan:** a deployment strategy assessment (four options, seven criteria, 5,000 random re-weightings) and a go-live plan with waves, entry conditions, a first-week plan and communication.
2. **Data:** migration plan, a 67-column mapping with live counts, a reconciliation workbook with a blank cutover sheet, and the rehearsal results.
3. **Operations:** cutover runbook with five checkpoints, rollback plan in four levels, production support plan, hypercare plan.
4. **People:** training plan (about 500 hours across waves, proposed), seven role guides.
5. **Decision records:** readiness checklist (38 items), go/no-go record with evidence today, go-live sign-off form.

## 3. What the rehearsal found

- Six required Dataverse columns have no source in the files (ISS-26, RSK-48).
- None of the 62 open returns points to an open order; all point to history orders, so the loading rule must include orders that open work refers to.
- 4 of 1,374 open orders have category Unknown and would fail the rule; the history problem (546 and 1,141) stays outside the load.
- A purchase request records a unit, not a person; routing needs a named requester.
- The count file covers about 8% of the possible site and SKU combinations, so the real opening count is a bigger job than the file suggests.

## 4. Corrections and changes to earlier phases

| Item | Change |
|---|---|
| RAID log and risk register | Added RSK-46 to RSK-49, ISS-26, ISS-27, DEP-16, DEP-17; register now 49 risks |
| Quality registers | NCR-33, NCR-34, QE-11, tests TC-33 to TC-38 |
| Deliverable register | D11.01 to D11.13 complete; 162 of 174 |
| Knowledge coverage matrix | 10 Phase 11 rows updated |
| Executive summary | v0.10 replaced by v0.11 |
| Earlier decisions | DEC-15 is proposed, not agreed; it refines ISS-25 from Phase 10 |

## 5. Limits

- The rehearsal ran in Python on files, not in Dataverse; it says nothing about load time, limits, lookups or security. Some control totals agree by construction.
- "Open orders" were defined at 30 June 2026, the end of the data, as a stand-in for the cutover cut.
- Scores in the strategy assessment, response times, training hours and cutover times are proposals or judgement; nothing was measured on a live system.
- Manuals follow the mock-up and acceptance criteria; they must be re-checked on the build.
- No cost is claimed for training, support or migration; the rates are not in the project record.

## 6. Decisions and actions for Phase 12

| Item | Owner |
|---|---|
| Decide DEC-15 (no history; open work and referenced orders) | Sponsor, IT Manager |
| Get a POS and web feed sample with order lines and product names (ISS-26, DEP-16) | IT Manager |
| Name count teams and a weekend rota (RSK-47, ISS-03) | WH-01 lead, store managers |
| Decide the practice copy for training (RSK-46) | Project Manager, IT Manager |
| Roster support and hypercare; add partner on-call (RSK-49, DEP-17) | IT Manager, Project Manager |
| Phase 12: benefits evaluation, maintenance, closure; uses the hypercare exit and the pilot measures here | Lead BA |
