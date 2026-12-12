# PHASE 04 — COMPLETION CHECK

**Phase:** 04 Data and System Modelling · **Dates:** 28 Aug – 3 Sep 2026 · **Status:** Complete (design deliverables)

## Deliverables

| ID | Deliverable | File | Evidence type |
|---|---|---|---|
| D04.01 | Entity and Relationship Inventory | R360_P04_EntityRelationshipInventory_v1.0.md | Actual (authored) |
| D04.02 | Conceptual Data Model (Chen) | R360_P04_ConceptualDataModel_v1.0.md | Design-only |
| D04.03 | Logical ERD (crow's foot) | R360_P04_LogicalERD_v1.0.md | Design-only |
| D04.04 | Physical Data Model | R360_P04_PhysicalDataModel_v1.0.md + sql/ | Actual (runs, loads) |
| D04.05 | UML Class Diagram | R360_P04_UMLClassDiagram_v1.0.md | Design-only |
| D04.06 | UML State Diagrams | R360_P04_UMLStateDiagrams_v1.0.md | Design-only |
| D04.07 | Logical DFD | R360_P04_LogicalDFD_v1.0.md | Design-only |
| D04.08 | Physical DFD (As-Is, To-Be) | R360_P04_PhysicalDFD_v1.0.md | As-Is simulated; To-Be design |
| D04.09 | Data Dictionary | .md + .xlsx | Design-only / Actual |
| D04.10 | Data Catalog | R360_P04_DataCatalog_v1.0.md | Mixed |
| D04.11 | Data Validation Rules | R360_P04_DataValidationRules_v1.0.md | Actual (run as SQL) |
| D04.12 | System Context Diagram | R360_P04_SystemContextDiagram_v1.0.md | Design-only |
| D04.13 | Use Case Diagram | R360_P04_UseCaseDiagram_v1.0.md | Design-only |
| D04.14 | Use Case Specifications | R360_P04_UseCaseSpecifications_v1.0.md | Design-only |

## Checks run

| Check | Result |
|---|---|
| Mermaid diagrams rendered with mmdc | 15 of 15 OK |
| DDL created in SQLite | 22 tables, 152 columns, 28 relationships |
| Phase 02 clean data loaded into schema | 180,000 orders; 16,413 returns and refunds; 1,250 requests and approvals; 28,612 contacts; 5,980 counts; no load errors |
| Validation rules run | 17 numbered rules + orphan check executed; 5 not testable |
| Rule findings | VR-05 546; VR-14 5,128; VR-16 331; VR-19 180,000 (no lines in dataset) |
| Numbers cross-checked to Phase 02 and 03 | Orders, rates, tiers, return leak and approval times match |
| ERD, DDL and dictionary generated from one script | Yes |

## Honest limits

1. Data models are **designs**. The dataset has no customer, order-line, movement or notification tables; those entities are new.
2. Mermaid approximates Chen, BPMN-style and use case notation; no Visio file was produced, so Visio rows in the coverage matrix stay Planned.
3. Tested on SQLite only.
4. Owners in the catalog are proposed from the register and not yet accepted.
5. MoSCoW priorities on use cases are drafts for Phase 06.

## Schedule note

Phase 03 ran 17–27 Aug, so Phase 04 ran 28 Aug – 3 Sep. Phase 05 moves to about 4–11 Sep; Gate G3 (18 Sep) is unchanged.

## New IDs

ENT-01..22, REL-01..28, VR-01..22 (+15b), DS-01..10, ACT-01..10, UC-01..16, INT-08..13.

## Next

Phase 05 Business Case & Feasibility Analysis, on request.
