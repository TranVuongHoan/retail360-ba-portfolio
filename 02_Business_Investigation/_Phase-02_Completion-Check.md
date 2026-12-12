# PHASE 02 — COMPLETION CHECK AND HANDOVER TO PHASE 03

`R360_P02_Completion-Check_v1.0` · **Date:** 14 August 2026 · **Gate:** G1 Investigation

---

## 1. Definition of Done verification

| Criterion | Status | Evidence |
|---|---|---|
| All 18 Phase 02 deliverables exist (D02.01 to D02.18) | ✅ Pass | 17 Markdown documents and 3 workbooks; D02.02 also ships generator scripts and data; see §5 |
| Every investigation question IQ-01 to IQ-12 is answered or its gap stated | ✅ Pass | Findings register `D02.18` §2 and mind map gaps `D02.16` §3 |
| Every KPI-01 to KPI-09 re-measured, or marked not measurable | ⚠️ 8 of 9 measured | KPI-09 stays asserted; KPI-10, 12, 13 not measurable here; KPI-11 baselined (`D02.18` §3) |
| Every leakage line L1 to L8 re-tested or marked untested | ✅ Pass | 8 of 8 graded; L5 untested and says so; total AUD 636,398 (`D02.18` §4) |
| Every finding carries a confidence grade and evidence lines | ✅ Pass | FND-01 to FND-12 (`D02.18` §2) |
| Every hypothesis has a disposition | ✅ Pass | H1 to H8, H-01 revised, H-09 new (`D02.18` §5) |
| Data cleaning rules logged and reconciled | ✅ Pass | 12 rules C-01 to C-12; reconciliation in `D02.03` |
| Every number in the findings traces to a results file | ✅ Pass | `data/results*.json`; spot checks in §3 |
| Evidence type recorded for every deliverable | ✅ Pass | Register column "Evidence Type" |
| Every Mermaid diagram renders | ✅ Pass | 3 diagrams rendered without error |
| Every `RC-xx`, `ROL-xx`, `FND-xx` is unique and referenced | ✅ Pass | RC-01..06, ROL-01..12, FND-01..12 |

---

## 2. Limitations carried forward (not hidden)

| # | Limitation | Consequence |
|---|---|---|
| 1 | **All Phase 02 data are synthetic** and built with embedded relationships (disclosed in `D02.02` §5) | Findings show method and internal consistency, not facts about any retailer |
| 2 | Interviews, focus groups, storytelling, survey, protocol analysis, activity sampling and workshop are **simulated** | Quotations and people are invented |
| 3 | "High confidence" means triangulation inside the case | Not external validity |
| 4 | The regression explains little (pseudo R² 0.029, AUC 0.61) | Counterfactuals are associations |
| 5 | The six analysis steps are named by the author | Not verified against the syllabus wording |
| 6 | No carrier data; no customer interviews; casual staff under-represented | Gaps listed in `D02.16` |
| 7 | Survey open-question shares are authored illustrations | Not computed from the response file |
| 8 | The plan formats (Visio, PDF, Excel) differ from several delivered formats | Markdown, Mermaid and xlsx used; convertible |

---

## 3. Consistency checks run

| Check | Result |
|---|---|
| Monthly on-time table vs `results.json` | Matches |
| KPI table in `D02.04` vs `D02.18` §3 | Matches (8 measured values) |
| Leakage lines sum to 636,398; H/M share 61.5% | Matches `results_scenario.json` |
| Storytelling order SO-070913 timestamps vs clean dataset | Matches (release, dispatch, delivery, contact, return) |
| Activity sampling counts and L3 arithmetic (6,691 h × 60% × AUD 38) | 152,555 ✓ |
| Survey table vs `results_survey.json` | Matches |
| New IDs do not collide with Phase 01 (`DEC-06`, `RSK-12..16`, `ASM-08`, `ISS-01`) | Pass; the first draft used DEC-03, which is already taken, and was corrected |

---

## 4. RAID and baseline changes arising

| Item | Detail |
|---|---|
| New risks | RSK-12 to RSK-14 (planning), RSK-15 95% on-time target unreachable, RSK-16 hourly export unproven |
| New assumption | ASM-08 no store-floor time in count week |
| Open assumptions | ASM-03 (unproven), ASM-07 (not testable with the survey) |
| New issue | ISS-01 no accountable owner for three order-to-resolution steps |
| Decision proposed | **DEC-06** Re-set the KPI-04 target (85% staged, 90% stretch) |
| Leakage | AUD 712,746 → **636,398**; 38.5% still graded L |
| DEC-05 | Satisfied: baselines for KPI-01 to 08 and 11 are now measured (working baselines) |

---

## 5. Deliverables and files

| Deliverable | File |
|---|---|
| D02.01 | `R360_P02_InvestigationPlan_v1.0.md` |
| D02.02 | `R360_P02_SyntheticDataset_v1.0.md` + `data/` (generator scripts, raw and clean tables) |
| D02.03 | `R360_P02_DataCleaning-Validation_v1.0.xlsx` |
| D02.04 | `R360_P02_StatisticalAnalysis_v1.0.md` + `figures/` + `R360_P02_KPI-Baseline-Update_v1.0.xlsx` |
| D02.05 | `R360_P02_ActivitySampling_v1.0.md` |
| D02.06 | `R360_P02_InterviewPlan_v1.0.md` |
| D02.07 | `R360_P02_InterviewFindings_v1.0.md` |
| D02.08 | `R360_P02_FocusGroupReport_v1.0.md` |
| D02.09 | `R360_P02_StorytellingSession_v1.0.md` |
| D02.10 | `R360_P02_SurveyQuestionnaireAndResults_v1.0.md` |
| D02.11 | `R360_P02_ProtocolAnalysis_v1.0.md` |
| D02.12 | `R360_P02_ScenarioAnalysis_v1.0.md` |
| D02.13 | `R360_P02_WorkshopMinutes_v1.0.md` |
| D02.14 | `R360_P02_UserRoleAnalysis_v1.0.md` |
| D02.15 | `R360_P02_RACI-RASCI_v1.0.xlsx` + `R360_P02_RACI-RASCI_Notes_v1.0.md` |
| D02.16 | `R360_P02_MindMap_v1.0.md` |
| D02.17 | `R360_P02_FishboneFiveWhys_v1.0.md` |
| D02.18 | `R360_P02_FindingsReport_v1.0.md` |

New identifiers: `IQ-01..12` · `FND-01..12` · `RC-01..06` · `ROL-01..12` · `PA-1..2` · `AS-01..11` · `H1..H8`, `H-09` · `INT-01..07` · `FG-01..05` · `STO-01..04` · `RSK-12..16` · `ASM-08` · `ISS-01` · `DEC-06` (proposed).

---

## 6. Phase 03 plan

Phase 03 (Business Activity and Process Modelling, 13 deliverables) starts from FND-01, 02, 09, 11 and H-09: As-Is maps for release, stock transfer and returns, a To-Be with a named process owner for each RASCI step, and a test of the information-wait versus approver-wait question (A-03). It begins after this pack is reviewed.
