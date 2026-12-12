# PHASE 09 — COMPLETION CHECK AND HANDOVER TO PHASE 10

`R360_P09_Completion-Check_v1.0` · **Date:** 13 November 2026 · **Evidence for Gate:** G5 (26 February 2027 target, role-played)

> Prepared on the assumption that G4 (9 November) passed with its conditions still open (role-played; Phase 08 listed them). If G4 is deferred, these documents wait. Nothing in this phase needed a Power Platform tenant, and nothing was built in one.

---

## 1. Definition of Done verification

| Criterion | Status | Evidence |
|---|---|---|
| All 17 Phase 09 deliverables exist (D09.01 to D09.17) | ✅ Pass | 17 Markdown documents, 2 workbooks, 3 diagrams plus 3 conversation diagrams (svg), 4 HTML mock-ups, 6 flow definitions (JSON), 1 Power Query file, 4 sample files; register shows 17 Complete |
| Documents carry header (code, date, evidence type, applied knowledge) and footer | ✅ Pass | Scripted check, 0 missing; image embeds resolve |
| Workbooks recalculated with no error | ✅ Pass | Phase 09 workbooks, risk register, RAID log, quality registers, deliverable register, coverage matrix: 0 errors |
| Flow rules tested | ✅ Pass | 14 test cases from the specifications run as code (tiers and boundaries, clock, refund guard, count tolerance, close guard, stock refusal) |
| Flow definitions well formed | ✅ Pass | 6 JSON definitions: run-after targets exist, no cycle, one start |
| Power BI model keys hold | ✅ Pass | 20 relationships: one side unique, 0 orphans (after a date-table fix) |
| Measures reconcile with Phase 02 | ✅ Pass | 30 measures checked for references; 9 KPI values agree with the Phase 02 baselines |
| Power Query steps reproduced from raw data | ✅ Pass | Orders 180,000 rows and AUD 17,998,305; returns 16,413; counts 5,980; unpivot returns 142 rows |
| Row-level security roles tested | ✅ Pass | 7 role-view checks; state roles plus warehouse partition orders and returns exactly |
| Report and chatbot mock-ups tested in a browser | ✅ Pass | Report: 10 checks; chatbot: 24 scripted sessions end as intended; no page errors |
| Chatbot understanding | ⚠️ Partly | Fresh set of 28 utterances: 79% routed correctly, no wrong-topic routes; a rule-based stand-in, written by the same author |
| Built in Power Automate, Power BI or Copilot Studio | ❌ Not met | No tenant, no Power BI Desktop, no Copilot Studio; no .pbix exists |
| Chatbot inside the agreed scope | ❌ Not met | Deferred by CR-02; produced as design only (DEC-14 proposed) |

## 2. What Phase 09 produced

1. **Automation:** an opportunity assessment (14 candidates, 5 in Wave 1), specifications for 17 flows, six draft definitions, an approval workflow with a replay on 1,250 requests, a desktop flow design with a checked file reader, and an order process flow with stage clocks measured from the data.
2. **Business intelligence:** a 13-table star schema over 484,987 fact rows, Power Query steps reproduced from raw data, a 30-measure DAX catalog reconciled with the Phase 02 baselines, an HTML report mock-up, a service dashboard and phone layout design, and five row-level security roles.
3. **Chatbot (design for Stage 2):** a topic map, three conversation diagrams, an interactive rule-based prototype with routing tests, and an analytics report with sizing scenarios.
4. **Integration:** a 16-step replay from a stock shortage to a weekly indicator and a finance export, using real rows of the synthetic data.

## 3. What the replays found (all from synthetic FY2026 data)

- **5,128 of 16,413 refunds (31%) had no standard check** (AUD 399,015 of AUD 1,267,411); the refund guard would have blocked them.
- **1,115 of 1,250 purchase requests (89%) took longer than the proposed approval limits** when counted in elapsed hours; the limits (8, 24, 48 hours) may be unrealistic or may describe the change wanted. Steering must decide (ISS-20, RSK-37).
- **90 of 5,980 count lines (1.5%)** exceed the proposed tolerance; 80% match exactly.
- **14,512 orders a year have a stock issue** (mean 40 a day, busiest day 139); that is the notice volume.
- Late delivery is 1.7 times more likely when stock is missing at pick (simple comparison, not a model).

## 4. Corrections made during the phase

- Date table ended before the last return date (195 returns without a date); now built from the facts.
- Row-level security would have shown all purchase requests to store managers; filter added.
- Opportunity narrative said seven Wave 1 candidates; the scored workbook gives five; text rewritten.
- First chatbot routing test missed 16 of 56 held-out utterances; phrases were added and a **fresh** set was used for the reported result.
- Demo trace text claimed "line 2 of 1" for a single-line order; reworded.
- A quality-register builder script was damaged by an earlier edit and repaired before the registers were rebuilt.

## 5. Limits

- Everything is design, replay or mock-up. Test results show that rules and keys are coherent, not that Power Platform behaves as specified.
- DAX, Power Query M, flow expressions and Power Fx were never executed.
- The chatbot results come from phrases and tests written by one person; scripted-session telemetry is not customer behaviour.
- Prices are list prices from public pages read on 11 December 2026 (a real-world date later than this document); no quote exists.
- No saving in time or dollars is claimed anywhere: handling times were not measured.
- The non-conformance register holds only what the author's own checks found (28 so far).

## 6. Open items carried to Phase 10

| Item | Owner | Due |
|---|---|---|
| ISS-19 chatbot second factor, order lookup and hand-over queue; DEC-14 (design only until Stage 2) | ST-10, Steering | Stage 2 planning |
| ISS-20 approval clock limits and calibration | ST-09, Steering | Before pilot (15 Mar 2027) |
| ISS-21 Power BI capacity and viewer licences | ST-12 | With ISS-16 quote |
| ISS-22 contacts without a site | ST-10 | Before pilot |
| ISS-15 to ISS-18 from Phase 08 | See RAID log | G4 and sprint 1 |
| DEP-14 Power BI Desktop and tenant to build the .pbix and run the DAX | ST-12 | Sprint 8 |
| RSK-37 to RSK-41 | Named owners | Per register |

## 7. Handover

Phase 10 (Quality Assurance, Testing and UAT) can reuse: the 14 flow test cases and the 16-step trace as test scripts, the role-view checks as security tests, and the DAX reconciliation as the oracle for the first Power BI build. All of them must be re-run in a tenant. The first sprint should prove the stock lookup (RSK-35), the hourly export (T07) and the notice provider (ISS-15) before anything else in this phase is built.

---

> **Fictional case study.** Sign-offs are simulated and all data is synthetic. AI use: see README, “How AI was used”.
