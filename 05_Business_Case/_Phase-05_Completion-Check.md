# PHASE 05 — COMPLETION CHECK

**Phase:** 05 Business Case and Feasibility Analysis · **Dates:** 4 to 11 Sep 2026 · **Gate:** G2 (re-baselined to 11 Sep) · **Status:** Complete (analysis and role-played decision)

## Deliverables

| ID | Deliverable | File | Evidence type |
|---|---|---|---|
| D05.01 | Organizational Gap Analysis | R360_P05_OrganizationalGapAnalysis_v1.0.md | Actual (authored) |
| D05.02 | Nadler-Tushman Analysis | R360_P05_NadlerTushmanAnalysis_v1.0.md | Actual (judgement ratings) |
| D05.03 | McKinsey 7S Assessment | R360_P05_McKinsey7SAssessment_v1.0.md | Actual (judgement ratings) |
| D05.04 | Business Capability Map | R360_P05_BusinessCapabilityMap_v1.0.md | Actual (Mermaid) |
| D05.05 | Capability Gap Assessment | R360_P05_CapabilityGapAssessment_v1.0.md | Actual (scored) |
| D05.06 | Solution Options Evaluation | R360_P05_SolutionOptionsEvaluation_v1.0.md | Actual calculation on assumed inputs |
| D05.07 | Cost-Benefit and ROI Analysis | R360_P05_CostBenefitROI_v1.0.md + `R360_P05_CostBenefit_v1.0.xlsx` | Actual calculation on assumed inputs |
| D05.08 | POPIT Impact Assessment | R360_P05_POPITImpactAssessment_v1.0.md | Actual (judgement) |
| D05.09 | Business Risk Analysis | R360_P05_BusinessRiskAnalysis_v1.0.md | Actual; Delphi simulated |
| D05.10 | Risk Simulation and Assessment Workbook | `R360_P05_RiskSimulation_v1.0.xlsx` + `model/` | Actual calculation; Delphi simulated |
| D05.11 | Full Business Case | R360_P05_FullBusinessCase_v1.0.md | Actual synthesis |
| D05.12 | Executive Presentation | R360_P05_ExecutiveBusinessCasePresentation_v1.0.md | Actual (script, not a .pptx) |
| D05.13 | Decision Record | R360_P05_BusinessCaseDecisionRecord_v1.0.md | Simulated |

## Checks run

| Check | Result |
|---|---|
| Cost-benefit workbook recalculated in LibreOffice | 0 errors; check cell "OK"; base sensitivity column equals the main NPV for all options |
| Workbook NPVs reproduced independently in Python (`model/p5inputs.py`) | Match: OPT-01 109,054; OPT-02 74,467; OPT-03 −247,031; OPT-04 −783,774 (3 yr) |
| Probabilities sum to 1 | OK |
| Scoring weights sum to 1 (both sets) | OK |
| Risk workbook: heat map places all 20 risks; residual never above inherent | OK |
| Monte Carlo | 10,000 trials, seed 360; reproducible |
| Mermaid diagrams (capability map, 7S, bowtie) rendered with mmdc | All OK |
| Leakage pool reconciles to Phase 02 | 142,243 + 134,698 + 152,555 + 48,495 + 47,856 + 20,011 + 46,000 + 44,540 = 636,398 |
| Cross-document numbers | Baselines (75.2%, 80.3%, 58.8 h, 87.6 h, 56.3%), cash cover 20.3 days, envelope and stage amounts match Phases 01 to 04 |

## Corrections and changes made

1. D02.18 labels for L5 and L8 corrected to match D01.03; values unchanged.
2. D05.07 supersedes D03.10 for the decision (adds run costs, discounting, cashable adjustment). Rankings change between OPT-01 and OPT-02 only; OPT-03 and OPT-04 remain negative.
3. Store operations maturity rated 2 (stores differ, BP-09), not 3.
4. Staged route NPV set to 54,467 (OPT-02 NPV less OPT-01 cost) so that OPT-01's cost is not omitted.

## Honest limits

1. Every recovery share, option cost, run cost, cashable factor and the 10% rate is an **assumption**. The result is a comparison, not a forecast.
2. 38.5% of the Phase 02 pool is graded Low; the cashable adjustment is judgement.
3. Maturity, congruence, 7S, POPIT and scorecard ratings are judgement.
4. The Delphi panel and the Steering decision are role-played.
5. The presentation is a slide script; no .pptx or PDF was produced.
6. No vendor quotes; OPT-03 and OPT-04 costs follow the charter and an assumed 2× multiple.
7. Cash released from stock and avoided lost sales are excluded.

## Schedule note

Gate G2 passed on 11 Sep (role-played). Phase 06 (18 deliverables) and Phase 07 (17) were planned to start 31 Aug and finish by Gate G3 on 18 Sep. With Phase 05 ending on 11 Sep, only five working days remain: **proposal to re-baseline Gate G3 to about 2 Oct 2026**, with downstream gates re-planned in Phase 07. Recorded in the Master Roadmap as a proposal, not yet a decision.

## New IDs

OG-01..09 (organisational gaps), CAP-01..17 (capabilities), RSK-18..20, DEC-08..10, S1..S10 (SWIFT items).

## Next

Phase 06 Requirements Engineering and Management, on request. Scope first: stock record, release, exceptions, approvals, return check (the OPT-01 and OPT-02 scope).
