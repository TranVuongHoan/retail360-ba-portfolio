# PHASE 10 — COMPLETION CHECK AND HANDOVER TO PHASE 11

`R360_P10_Completion-Check_v1.0` · **Date:** 11 December 2026 · **Evidence for Gate:** G6 (12 March 2027, role-played)

> Phase 10 was done with no tenant and no build. It tests a mock-up, rule functions, sample files and synthetic data, and prepares the real test and UAT. Read every result below as "for the mock-up and files", not "for the product".

---

## 1. Definition of Done verification

| Criterion | Status | Evidence |
|---|---|---|
| All 17 Phase 10 deliverables exist (D10.01 to D10.17) | ✅ Pass | 8 Markdown documents plus the suite note and 1 svg, 9 workbooks, evidence folder, automation folder |
| Documents carry header and footer | ✅ Pass | Scripted check on all Markdown files, 0 missing |
| Workbooks recalculated with no error | ✅ Pass | 9 Phase 10 workbooks, RAID log, risk register, quality registers, deliverable register, coverage matrix: 0 errors |
| Every acceptance criterion has at least one case | ✅ Pass | 81 criteria, 104 functional cases (D10.04); 63 of 68 requirements have a case (D10.13) |
| Tests run and evidence kept | ✅ Pass | 81 cases run by 80 automated checks, two runs, 82 screenshots, SHA-256 manifest |
| Fixes verified by retest | ✅ Pass | 7 prototype defects fixed in a patched copy; run 2 shows 65 pass, no regression |
| Earlier suites still pass | ✅ Pass | Phase 08 canvas checks 12/12, Phase 09 report 10/10, chatbot 24/24 sessions |
| Cases run on a built system | ❌ Not met | No Power Platform build; 60 cases not run, 5 blocked |
| Exit criteria for UAT and G6 | ❌ Not met | 2 High defects open; 4 of 30 Must stories fully passed on the mock-up |
| UAT held and signed | ❌ Not met | Planned 1 to 12 March 2027; D10.17 is a blank form |
| Named tester and ENV-02 | ❌ Not met | RSK-45, DEP-15 |

## 2. What Phase 10 produced

1. **Plan and design:** master test plan, six test data sets, 44 story scenarios and 6 end-to-end scenarios, 146 cases (104 functional, 21 non-functional, 21 integration).
2. **Runs:** regression suite of 80 checks; run 1 on the original mock-up (58 pass, 18 fail, 5 blocked), run 2 on a patched copy (65, 11, 5).
3. **Defects:** 17 (2 High, 9 Medium, 6 Low); 10 open; each with an evidence trail and an owner.
4. **Reports:** daily report (one dry-run day), defect density, test summary with the exit-criteria table, updated traceability matrix with coverage.
5. **UAT:** plan, 24 scripts with a proxy dry run, an execution report with no user results, a blank sign-off record.

## 3. Corrections and changes to earlier phases

| Item | Change |
|---|---|
| RAID log and risk register | Added RSK-42 to RSK-45, ISS-23 to ISS-25, DEP-15; register now 45 risks |
| Quality registers | NCR-29 to NCR-32, QE-10, tests TC-27 to TC-32; the test count range was widened to include all earlier tests (the earlier count range stopped one test short) |
| Deliverable register | D10.01 to D10.17 complete; 149 of 174 |
| Knowledge coverage matrix | 24 Phase 10 rows updated; honest "In progress" where a tenant or real users are needed |
| Phase 08 mock-up | Not changed. The seven fixes exist only in `automation/sut/…_patched.html` |
| Executive summary | v0.9 replaced by v0.10 |

## 4. Limits

- Results are for a mock-up, not Power Apps; delegation, Dataverse security and Power Automate behaviour were not tested.
- The cases were designed and run by one author, who also built the mock-up. No independent review has been made.
- Device results are Chromium emulation; accessibility is an automated scan (axe-core), not a user test.
- Dates inside documents are 11 December 2026; the run files carry the real clock of the session.
- No stakeholder feedback, UAT result or sign-off is claimed. No time or dollar saving is claimed.

## 5. Decisions and actions for the next phase

| Item | Owner |
|---|---|
| Decide the COO-tier approver (DEF-06, ISS-23) | Sponsor, Product Owner |
| Column-level security on order status; verify in ENV-02 (DEF-12, RSK-43) | IT Manager |
| Correct connector IDs in the flow specifications (DEF-17, NCR-29) | Lead BA |
| Decide resolution list and clock boundary (DEF-04, DEF-09, ISS-24) | Product Owner |
| Legacy data treatment (ISS-25) | IT Manager, Lead BA |
| Name a tester and fix a date for ENV-02 (RSK-45, DEP-15) | Project Manager, IT Manager |
| Phase 11: deployment, training, go-live, rollback; uses the UAT and G6 conditions here | Lead BA |
