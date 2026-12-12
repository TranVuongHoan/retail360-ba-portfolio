# PHASE 03 — COMPLETION CHECK AND HANDOVER TO PHASE 04

`R360_P03_Completion-Check_v1.0` · **Date:** 27 August 2026 · **Evidence for Gate:** G2 (re-baselined from 28 Aug to about 11 Sep 2026; see Master Roadmap)

---

## 1. Schedule note

The roadmap placed Phase 03 in 20 Jul to 14 Aug, concurrent with Phase 02. Because the process models depend on Phase 02 findings (root causes RC-01 to RC-06, RASCI results, measured step times), Phase 03 was run **after Gate G1**, on 17 to 27 August. Gate G2 was later re-baselined to about 11 September, after Phase 04; the Master Roadmap records the change.

## 2. Definition of Done verification

| Criterion | Status | Evidence |
|---|---|---|
| All 13 Phase 03 deliverables exist (D03.01 to D03.13) | ✅ Pass | 12 Markdown documents and 2 workbooks; see §6 |
| Every activity in the consensus BAM serves a problem (BP) | ✅ Pass | `D03.02` §3, 21 of 21 |
| Every process classed core or supporting with owner today, inputs, outputs, events and decisions | ✅ Pass | `D03.03`: 12 processes; profiles for the 5 core processes with models |
| As-Is models show bottlenecks, hand-offs, rework with Phase 02 measures | ✅ Pass | `D03.04`: 4 models, problem summary §6 |
| Every To-Be change links to a root cause | ✅ Pass | `D03.05` §2 to §5; `D03.12` §4 |
| Every root cause RC-01 to RC-06 has a gap and an improvement | ✅ Pass | `D03.12` §4 |
| Every process has one named accountable owner | ✅ Pass (as proposal) | `D03.13`; 13 of 13 To-Be steps pass the one-A check |
| Decision tree inputs and limits stated | ✅ Pass | `D03.10` §1, §8; assumptions yellow in workbook |
| Every Mermaid diagram renders | ✅ Pass | 16 diagrams rendered without error |
| Evidence type recorded for every deliverable | ✅ Pass | Deliverable Register |

## 3. What Phase 03 found

1. **The three ownership failures are in the stock check, the return acceptance and the refund decision** (AS-02, AS-08, AS-09). Each To-Be step now has one accountable role.
2. **Quick wins need no system.** Eight improvements (IMP-01 to IMP-08) can start after Gate G2 and finish before the 17 November freeze.
3. **The decision tree does not support the scoped platform on its assumptions.** Net value over three years: light automation AUD 230,019; policy only AUD 174,897; scoped platform AUD 110,030; packaged system AUD −217,463. On High and Medium graded leakage alone the scoped platform is negative. **This does not show the Charter scope is wrong**: it shows it is not yet shown to be best. Phase 05 must test it.
4. **Four KPI targets are far beyond what the evidence supports** (KPI-03 4 h, KPI-04 95%, KPI-06 8 h, KPI-07 90%); flagged under DEC-06.
5. **Carrier performance and the out-of-region promise are unaddressed** by any process change.

## 4. Limitations carried forward

| # | Limitation | Consequence |
|---|---|---|
| 1 | Diagrams are Mermaid approximations of BPMN, not Visio files | `.vsdx` and PDF redraw is open; Visio rows in the coverage matrix stay Planned |
| 2 | Stakeholder BAMs are role-played | Perspectives, not evidence |
| 3 | The decision tree's costs, recovery shares and probabilities are assumptions | Not a business case |
| 4 | Proposed owners were not consulted | Appointments are the sponsor's decision |
| 5 | Customers were not interviewed (service blueprint customer actions are inferred) | Inferred only |
| 6 | To-Be depends on ASM-03 (unproven); a fallback is stated | See RSK-16 |
| 7 | Expected effects come from an associational model (pseudo R² 0.029) | Hypotheses until Phase 08 and 10 |

## 5. RAID and corrections

| Item | Detail |
|---|---|
| New risk **RSK-17** | Warehouse Manager would own four processes (concentration) |
| New decision **DEC-07** (proposed) | Sponsor confirms or changes the 12 process owners |
| New issue **ISS-02** | The scoped platform (OPT-03) is not yet shown to be the best option; Phase 05 to test OPT-01 and OPT-02 as alternatives |
| DEC-06 widened | Also review KPI-03, KPI-06 and KPI-07 targets |
| ASM-03 | Still open; now on the critical path of OPT-02 and OPT-03 |
| **Corrections to Phase 02** | Workshop attendee names aligned to the stakeholder register (COO Daniel Nguyen, CFO Priya Raman, PM Tom Whitfield); descriptions of broken RASCI steps AS-02, AS-08, AS-09 aligned to the workbook |

## 6. Deliverables and files

| Deliverable | File |
|---|---|
| D03.01 | `R360_P03_StakeholderBAMs_v1.0.md` |
| D03.02 | `R360_P03_ConsensusBAM_v1.0.md` |
| D03.03 | `R360_P03_ProcessInventory_v1.0.md` |
| D03.04 | `R360_P03_AsIsProcessModels_v1.0.md` |
| D03.05 | `R360_P03_ToBeProcessModels_v1.0.md` |
| D03.06 | `R360_P03_BPMN-Collaboration_v1.0.md` |
| D03.07 | `R360_P03_BPMN-Choreography_v1.0.md` |
| D03.08 | `R360_P03_BPMN-Conversation_v1.0.md` |
| D03.09 | `R360_P03_ServiceBlueprint_v1.0.md` |
| D03.10 | `R360_P03_DecisionTree_v1.0.md` + `.xlsx` |
| D03.11 | `R360_P03_ProcessImprovementReport_v1.0.md` |
| D03.12 | `R360_P03_ProcessGapAnalysis_v1.0.md` |
| D03.13 | `R360_P03_ProcessOwnershipMatrix_v1.0.md` + `R360_P03_ProcessOwnership_v1.0.xlsx` |

New identifiers: `BAM-01..21` · `PRC-01..12` · `IMP-01..15` · `GAP-01..14` · `OPT-01..04` · `TB-01..13` · `K1..K8` (conversations) · `RSK-17` · `DEC-07` (proposed) · `ISS-02`.

## 7. Phase 04 plan

Phase 04 (Data and System Modelling, 14 deliverables) takes the conversation map (`D03.08`, K4 stock position in particular), the process profiles and the roles (`D02.14`) into entity-relationship and system models, starting with the stock and order entities. It begins after this pack is reviewed.
