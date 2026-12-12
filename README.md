# Retail360 — Business Analysis Portfolio

**Client (fictional):** Retail360 Australia Pty Ltd — omnichannel retailer (consumer electronics, home and lifestyle, accessories), Adelaide, South Australia
**Role performed in this case study:** Lead Business Analyst
**Status of this pack:** **All 12 phases complete (174 of 174 deliverables). Gate G0 passed 17 July 2026; Gate G1 passed 14 August 2026; Gate G2 passed 11 September 2026 (role-played): a staged route, not the full platform. Gate G3 (2 October 2026) is role-played approved with re-baselined later gates (G4 9 Nov, G5 26 Feb, G6 12 Mar, G7 4 Jun 2027). All sign-offs are simulated.** Phase 08 is a design with HTML mock-ups, not a built system; Gate G4 (9 November) is still to be reviewed. Phase 09 is design, replay and mock-up work (no tenant); the chatbot items are design only (DEC-14 proposed). Phase 10 is test design plus dry runs on the mock-ups and files: 146 cases designed, 81 run, 17 defects found, UAT not held and not signed; it is not evidence that a built system works. Phase 11 is plans and a migration rehearsal on synthetic files (no build, no go/no-go held, nothing signed): the pilot is 94 days away and 0 of 5 G6 conditions are met today. Phase 12 begins after review. **Phase 12 is a simulated benefits evaluation, maintenance and service plans, a final traceability matrix, lessons, a closure report and a silent demo video: every result after go-live is a simulated result, not a business outcome; no project closure is signed and Gate G7 (4 June 2027) has not been held.**

> **This is a fictional case study.** Retail360, its people, figures and quotations are invented for portfolio purposes. It demonstrates end-to-end business analysis method, not a real engagement. Drafting was assisted by AI; the analytical direction, scoping and review were mine.

**Start here:** `01_Strategic_Analysis/R360_P01_FinancialAnalysis_v1.0.md` · `R360_P01_ProblemStatementAndObjectives_v1.0.md` · `R360_P01_ProjectCharter_v1.0.md` · `01_Strategic_Analysis/_Phase-01_Completion-Check.md`

---

## What this project is

Retail360 has 12 stores, 2 warehouses and 180 staff. Revenue grew 20.6% in two years to AUD 24.0 million while net profit before tax fell 55.4% to AUD 420,000. The cause is not pricing; gross margin is mid-range against illustrative peers. It is stock, order and customer information held in disconnected tools and updated by hand.

The project delivers a shared stock record and standard workflows for orders, purchasing and returns, with reporting, access control and a service chatbot, inside AUD 450,000 (released in stages) and a 9-month window, with a hard freeze on store and warehouse change during peak trading (17 November to 31 January).

---

## Evidence standard

| Label | Meaning |
|---|---|
| **Actual** | Analysis or authoring done for real on the data in the pack |
| **Simulated** | Depends on role-played people, events or results (surveys, interviews, approvals) |
| **Design-only** | Specified but not built or executed (for example Power Apps, Power BI, Visio files) |

KPI baselines were **asserted** by management in Phase 01; Phase 02 measured eight of them on a **synthetic** dataset, and those are working baselines only. Peer benchmarks are illustrative. Value-leakage figures are graded hypotheses, not a business case.

---

## Phase roadmap

| Phase | Name | Deliverables | Status |
|---|---|---|---|
| 01 | Project Initiation and Strategic Analysis | 10 | ✅ Complete |
| 02 | Business Investigation and Data Analysis | 18 | ✅ Complete |
| 03 | Business Activity and Process Modelling | 13 | ✅ Complete |
| 04 | Data and System Modelling | 14 | ✅ Complete |
| 05 | Business Case and Feasibility Analysis | 13 | ✅ Complete |
| 06 | Requirements Engineering and Management | 18 | ✅ Complete |
| 07 | Project Planning, Agile and Governance | 17 | ✅ Complete |
| 08 | Solution Design and Prototyping | 12 | ✅ Complete |
| 09 | Workflow Automation, BI and Chatbot | 17 | ✅ Complete |
| 10 | Quality Assurance, Testing and UAT | 17 | ✅ Complete |
| 11 | Deployment, Go-live and Transition | 13 | ✅ Complete |
| 12 | Benefits Evaluation, Maintenance and Closure | 12 | ✅ Complete |
| | **Total** | **174** | |

Note: the source plan states 161 deliverables; its own deliverable lists total 174, which is the count used here.

---

## Deliverable index (completed)

| Folder | Deliverable | What it is | Decision it drove |
|---|---|---|---|
| `00_Project_Overview` | `Project-Overview`, `Executive-Summary`, `Master-Project-Roadmap` | Orientation, gate-by-gate summary, dated roadmap | Single starting point |
| | `Deliverable_Register.xlsx` | All 174 deliverables with owner, evidence type, status, file link | Tracks completeness honestly |
| `01_Strategic_Analysis` | `D01.01` Company Profile | Business, channels, footprint, systems landscape | Showed there is no warehouse management system |
| | `D01.02` Organisational Structure | Reporting lines and where processes cross them | Found four processes that cross three reporting lines with no single owner |
| | `D01.03` Financial Analysis (+ xlsx) | Three-year accounts, unit economics, leakage, liquidity, benchmark | Set the cash constraint behind staged funding |
| | `D01.04` Culture Assessment | Simulated 8-dimension pulse survey with method limits | Set a freeze on peak change and paid-hours training |
| | `D01.05` SWOT | SWOT with TOWS | Showed the case is internal, not market-driven |
| | `D01.06` Problem Statement and Objectives | Ten problems, six SMART objectives, root-cause hypotheses | Fixed what the project must prove |
| | `D01.07` CSF and KPI Framework (+ xlsx) | Chain from problem to KPI; 13 KPIs with baseline status | Established the measures every benefit is tested against |
| | `D01.08` Stakeholder Register (+ xlsx) | 19 stakeholders, grid, attitude gaps, strategies | Identified CFO, store managers and frontline as the three to win |
| | `D01.09` Project Charter | Budget, gates, governance, risks, decisions | Released Stage 1 funds only |
| | `D01.10` Preliminary Scope | Eight modules, exclusions, change rule | Set the boundary all later change is judged against |
| | `_Phase-01_Completion-Check` | Definition of Done, limits, hand-off | Passed Gate G0 |
| `02_Business_Investigation` | `D02.01` Investigation Plan | Twelve investigation questions, techniques, bias controls, confidence grading | Fixed how evidence would be graded |
| | `D02.02` Synthetic Dataset (+ `data/`) | 180,000 orders and related tables with disclosed embedded relationships and reproducible scripts | Made every later number traceable |
| | `D02.03` Data Cleaning and Validation (xlsx) | Twelve cleaning rules and reconciliation | Showed what was fixed and what was dropped |
| | `D02.04` Statistical Analysis (+ `figures/`, KPI workbook) | KPI re-measurement, eight hypotheses, regression, counterfactuals | Replaced four asserted baselines; showed 95% on-time is out of reach by internal fixes |
| | `D02.05`–`D02.11` Activity sampling, interviews, focus groups, storytelling, survey, protocol analysis | Simulated qualitative evidence, triangulated with the data | Located the stock record and manual release as the main causes |
| | `D02.12` Scenario Analysis | Worst, likely and best with sensitivity | Showed adoption moves the result more than technology |
| | `D02.13`–`D02.17` Workshop, user roles, RACI/RASCI, mind map, fishbone and five whys | Agreed root causes RC-01 to RC-06, 12 roles, three broken ownership steps | Fixed what Phase 03 must model |
| | `D02.18` Findings Report | FND-01 to FND-12 with confidence grades, baselines, leakage re-test AUD 636,398 | Proposed re-setting the KPI-04 target (DEC-06) |
| | `_Phase-02_Completion-Check` | Definition of Done, limits, RAID changes, hand-off | Passed Gate G1 |
| `03_Process_Modelling` | `D03.01`–`D03.02` Stakeholder and consensus business activity models | Four viewpoints merged into 21 activities, four of them missing from every viewpoint | Showed nobody owned stock accuracy, exceptions, order tracking or the rules |
| | `D03.03` Process Inventory | 12 processes, core or supporting, with owners today | Found processes with no owner or several |
| | `D03.04`–`D03.05` As-Is and To-Be process models | Four processes drawn before and after, tied to Phase 02 measures | Linked each change to a root cause |
| | `D03.06`–`D03.08` BPMN collaboration, choreography, conversation | Who talks to whom, in what order, and which conversation belongs to which module | Checked scope against modules |
| | `D03.09` Service Blueprint | Buying and returning journeys, front and back stage | Ranked the fail points customers feel |
| | `D03.10` Decision Tree (+ xlsx) | Four automation options with expected value on stated assumptions | Showed the scoped platform is not yet shown to be best |
| | `D03.11`–`D03.12` Improvement Report and Gap Analysis | 15 improvements, 14 gaps, KPI targets tested against evidence | Separated no-system quick wins from automation; flagged four unreachable targets |
| | `D03.13` Process Ownership Matrix (+ xlsx) | One proposed owner per process and per step | Surfaced the Warehouse Manager's four-process load |
| | `_Phase-03_Completion-Check` | Definition of Done, limits, RAID, corrections | Evidence for Gate G2 |
| `04_Data_System_Modelling` | `D04.01` Entity and Relationship Inventory | 22 entities and 28 relationships found by the noun-verb technique | Fixed the data scope |
| | `D04.02`–`D04.04` Conceptual (Chen), logical (crow's foot) and physical models, with `sql/` | One model definition generates the ERD, SQL and dictionary; schema loaded with 180,000 orders and related tables | Showed the data fits, and where it does not |
| | `D04.05`–`D04.06` UML class and state diagrams | Operations, inheritance and allowed life cycles for order, return, purchase request, exception | Turned leakage paths into forbidden transitions |
| | `D04.07`–`D04.08` Logical and physical DFD | As-Is spreadsheets, email and slips versus a single store | Linked data flow to root causes |
| | `D04.09`–`D04.11` Data dictionary (+ xlsx), catalog, validation rules | 152 attributes, 10 sources, 22 rules run as SQL | Quantified VR-05 546, VR-14 5,128, VR-16 331 |
| | `D04.12`–`D04.14` Context diagram, use case diagram, five use case specifications | 16 use cases, 10 actors, traced to processes and problems | Input to Phase 06 requirements |
| | `_Phase-04_Completion-Check` | Definition of Done, limits | Evidence for Gate G2 |
| `05_Business_Case` | `D05.01`–`D05.03` Organisational gap analysis, Nadler-Tushman, McKinsey 7S | Nine gaps (seven not technology); congruence 2.5 of 5; 7S alignment 2.4 | Showed technology is not the main gap |
| | `D05.04`–`D05.05` Capability map and gap assessment | 17 capabilities scored by gap and importance | Located the priority set: stock, release, approval, returns, data |
| | `D05.06` Solution options evaluation | Five options, two weight sets | OPT-01 then OPT-02 rank top two on both |
| | `D05.07` Cost-benefit and ROI (+ xlsx) | NPV, ROI, IRR, break-even on a cashable pool of AUD 518,377 | Scoped platform negative on every view |
| | `D05.08`–`D05.09` POPIT, business risk analysis (SWIFT, bowtie, Delphi) | Staged route is a smaller step on four of five dimensions; 6 High risks before treatment, none after | Fixed the evidence check conditions |
| | `D05.10` Risk simulation workbook (+ `model/`) | 20 risks; Monte Carlo of 10,000 trials | OPT-02 positive in 65% of trials, OPT-03 in 0.2% |
| | `D05.11`–`D05.13` Business case, presentation script, decision record | Five-case document; decisions DEC-06 to DEC-10 | Staged AUD 140,000 release; hold the rest |
| `06_Requirements` | `D06.01`–`D06.02` Requirements engineering plan, business requirements document | 12 business requirements traced to objectives; scope limited to the DEC-08 route | Sets what is built and what is deferred |
| | `D06.03`–`D06.05` Functional and non-functional specifications, business rules | 46 FR, 16 NFR, 22 rules | Values marked proposed are not owner-confirmed |
| | `D06.06`–`D06.07` Requirements catalog (xlsx), MoSCoW matrix | 80 requirements; Must is 72% of effort, above the 60% guide | Flagged as RSK-21 |
| | `D06.08`–`D06.12` Epics and stories, acceptance criteria, backlog (xlsx), INVEST, Definition of Ready | 10 epics, 46 stories, 81 scenarios, 9 sprints | Build waits for the evidence check (about 9 Nov) |
| | `D06.13`–`D06.15` Change request form, register, log | 4 change requests, 12 log entries | Approvals role-played |
| | `D06.16`–`D06.18` Initial traceability matrix (xlsx), V&V report, sign-off record | 7 conflicts, 5 vague-word hits, 1 gap found (adoption indicator) | Sign-off role-played (DEC-11) |
| `07_Planning` | `D07.01`–`D07.04` Governance framework, project management plan, roadmap (+ svg), Gantt (xlsx) | 23 tasks, gates re-baselined (G4 9 Nov, G5 26 Feb, G6 12 Mar, G7 4 Jun 2027) | Fixed dates after DEC-08 |
| | `D07.05` SDLC and delivery approach assessment (+ xlsx) | Hybrid scores 4.70 of 5; first on three weight sets | Chose a hybrid approach |
| | `D07.06`–`D07.09` Risk plan, register (xlsx), RAID log (xlsx), response and contingency plan | 31 risks (5 High before treatment, 0 after); 13 assumptions, 14 issues, 10 dependencies | Schedule risk simulated: Must done by sprint 7 in about 45% of trials |
| | `D07.10`–`D07.14` Release plan, sprint backlogs, estimation workbook, capacity tracker, Kanban board | 10 sprints, 173 points in 44 stories; three releases | Plan fits capacity; G5 is a target, G6 the defended date |
| | `D07.15`–`D07.17` Ceremony records, quality management plan, quality registers | 19 non-conformances logged, 11 tests recorded | Ceremonies simulated; no sprint has run |
| | `_Phase-07_Completion-Check` | Definition of Done, limits, corrections | Evidence for Gate G3 |
| `08_Design` | `D08.01`–`D08.02` Solution architecture document (+ svg), AI prompt and validation log | 3 environments, 17 flows, 7 architecture decisions; 8 logged prompts | Design only; no tenant used |
| | `D08.03`–`D08.05` Environment design, connector inventory (xlsx), DLP and security design | 12 connectors; licence about AUD 31,431 a year at list price | Capacity above quoted entitlement (ISS-17) |
| | `D08.06`–`D08.07` Dataverse schema (xlsx + md), security role matrix (xlsx + md) | 21 tables, 141 columns; 13 roles, 252 permission rows, all rule checks OK | Customer data kept out |
| | `D08.08`–`D08.10` Wireframes (8 svg), canvas app prototype (html), model-driven prototype (html) | 12 browser checks pass; 2 defects found and fixed | Mock-ups, labelled Simulated |
| | `D08.11`–`D08.12` App configuration documentation, walkthrough and feedback report | 10 feedback items, role-played | Return check takes 7 actions |
| | `_Phase-08_Completion-Check` | Definition of Done, limits, corrections | Evidence for Gate G4 |
| `09_Automation_BI` | `D09.01`–`D09.02` Automation opportunity assessment (xlsx + md), flow specifications | 14 candidates scored, 5 in Wave 1; 17 flows specified | Scores are judgement; no time saving claimed |
| | `D09.03`–`D09.06` Automated cloud flows (6 JSON drafts), approval workflow, desktop flow prototype, business process flow | 14 rule tests pass; 89% of FY2026 approvals exceed proposed limits; 31% of refunds had no check | Not imported into a tenant |
| | `D09.07`–`D09.09` Power BI data model, Power Query documentation, DAX measure catalog (xlsx + md) | 13 tables, 20 relationships, 0 orphans; 30 measures, 9 reconciled to baselines | DAX and M not run in Power BI |
| | `D09.10`–`D09.12` Report (html), service dashboard (html), row-level security | 10 browser checks; 5 roles tested; purchase-request exposure found and closed | No .pbix; HTML mock-ups |
| | `D09.13`–`D09.16` Chatbot topic map, conversation diagrams (3 svg), prototype (html), analytics report | Fresh-set routing 79%, no wrong-topic routes; sizing scenarios only | Deferred scope (CR-02): design only |
| | `D09.17` Integration and automation demo (html) | 16-step replay on real synthetic rows | Replay, not a tenant demo |
| | `_Phase-09_Completion-Check` | Definition of Done, limits, corrections | Evidence for Gate G5 |
| | `_Phase-05_Completion-Check` | Definition of Done, limits, corrections | Evidence for Gate G2 |
| `10_Testing_UAT` | `D10.01`–`D10.03` Master test plan, test data workbook (6 sets), test scenario catalog (44 stories + 6 end-to-end) | Levels, entry and exit criteria; scenarios scored by risk | Risk-first testing |
| | `D10.04`–`D10.07` Functional (104), non-functional (21) and integration (21) cases; regression suite (80 automated checks, md + xlsx) | 81 cases run on mock-up, rule functions and data: 63 pass, 18 fail; 60 not run | Not run is not a pass |
| | `D10.08`–`D10.13` Defect register (17), evidence (run files, 82 screenshots, SHA-256 manifest), daily report, defect density (svg), test summary, updated traceability matrix | 2 High defects open (no COO approver role, wide write on orders); 7 fixed in a patched copy and retested | Exit criteria not met |
| | `D10.14`–`D10.17` UAT plan, 24 UAT scripts, execution report (proxy dry run only), sign-off record (blank) | UAT 1–12 Mar 2027 not held; nobody has signed | No sign-off invented |
| | `_Phase-10_Completion-Check` | Definition of Done, limits, corrections | Evidence for Gate G6 |
| `11_Deployment` | `D11.01`–`D11.02` Deployment strategy assessment, go-live plan | Four approaches scored on seven criteria; pilot then three waves (15 Mar, 12 Apr, 3 May, 17 May 2027) | Scores are judgement |
| | `D11.03`–`D11.04` Data migration plan, mapping and reconciliation workbook (67 target columns) | Rehearsal 1 on FY2026 files; 6 required columns have no source; open returns need history orders | No history in Dataverse (DEC-15 proposed) |
| | `D11.05`–`D11.08` Cutover plan, rollback plan, production support plan, user training plan | Five checkpoints; four rollback levels; about 500 training hours (proposed) | Times and hours not measured |
| | `D11.09`–`D11.10` User manuals (7 guides), readiness checklist (38 items) | 2 of 38 items met today | Manuals checked only against the mock-up |
| | `D11.11`–`D11.13` Go/no-go record, go-live sign-off, hypercare plan | G6 conditions 0 of 5 met today; decision and signatures blank | No sign-off invented |
| | `_Phase-11_Completion-Check` | Definition of Done, limits, corrections | Evidence for Gate G6 |
| `12_Evaluation_Closure` | `D12.01`–`D12.03` Benefits realisation report, KPI evaluation dashboard (html), post-implementation review | Simulated: mean NPV AUD 35,732, 64% chance NPV above zero, break-even recovery 19.1%; no KPI reaches target in year one; pilot cannot judge satisfaction | Evaluation bands, not targets alone |
| | `D12.04`–`D12.06` Maintenance plan, service level agreement draft, continuous improvement backlog (39 items) | ISO/IEC 14764 types; 11 service levels; maintenance budget and analyst not set | Unsigned draft; gaps stated |
| | `D12.07`–`D12.09` Lessons learned register (22), final RTM (68 requirements), project closure report | 62 of 68 trace to a business problem; closure conditional and not signed | Retrospective not held |
| | `D12.10` Knowledge coverage matrix (final, 49 chapters) | 235 applied, 84 in progress, 25 not demonstrated, 1 not forced | In `13_Knowledge_Coverage` |
| | `D12.11` Portfolio case study | One-page case, 15 key deliverables, interview points | In `14_Portfolio_Showcase` |
| | `D12.12` Solution demo video (mp4, about 2 minutes, no audio) and narration script | Stills of mock-ups, replay and dashboard | Silent; script for own voice-over |
| | `_Phase-12_Completion-Check` | Definition of Done, limits, corrections | Evidence for Gate G7 |
| `13_Knowledge_Coverage` | `KnowledgeCoverageMatrix.xlsx` | Syllabus chapters against where applied (Chapters sheet reconciles all 49) | Shows what has and has not been demonstrated |
| `14_Portfolio_Showcase` | `R360_P12_PortfolioCaseStudy_v1.0.md` | Portfolio layer: case, key deliverables, skills, limits | For readers who open one file |
| `15_Dataset_Dashboard` | `R360_Project_Walkthrough_v1.0.html` (start here), `R360_Analytics_Workbook_v1.0.xlsx`, `R360_Dashboard_Web_v1.1.html`, `datasets/*.csv` | Datasets, Excel dashboard with pivot tables, interactive web dashboard (all from the Phase 02 synthetic data and the Phase 12 simulation) | Extra, outside the 174 deliverables |

---

## Identifier convention

`BP` business problem · `BO` objective · `CSF` critical success factor · `KPI` measure · `ST` stakeholder · `M` module · `CON` constraint · `ASM` assumption · `RSK` risk · `DEC` decision · `L` leakage line · `H` hypothesis. Phase 02 adds `IQ` investigation question · `FND` finding · `RC` root cause · `ROL` user role · `PA` protocol analysis · `AS` as-is process step. Phase 05 adds `OG` organisational gap · `CAP` capability. Phase 04 adds `ENT` entity · `REL` relationship · `VR` validation rule · `DS` data source · `ACT` actor · `UC` use case. Phase 03 adds `BAM` activity · `PRC` process · `IMP` improvement · `GAP` process gap · `OPT` automation option · `TB` to-be step.
Phase 12 adds `RSK-50..53` · `ISS-28..30` · `DEP-18` · `NCR-35..38` · `QE-12` · `TC-39..44` · `DEC-16` (proposed) · `LL-01..22` lesson · `CI-001..039` improvement item · `SL-01..11` service level · `PIR-0..3` review point. Phase 11 adds `RSK-46..49` · `ISS-26..27` · `DEP-16..17` · `NCR-33..34` · `QE-11` · `TC-33..38` · `DEC-15` (proposed) · `R-01..38` readiness item · `CP1..5` cutover checkpoint. Phase 10 adds `RSK-42..45` · `ISS-23..25` · `DEP-15` · `NCR-29..32` · `QE-10` · `TC-27..32` · `DEF-01..17` defect · `TC-F/N/I-nnn` test case · `E2E-01..06` end-to-end scenario · `UAT-01..24` script · `DS-01..06` data set. Phase 09 adds `RSK-37..41` · `ISS-19..22` · `ASM-17..18` · `DEP-13..14` · `DEC-14` (proposed) · `M-01..30` DAX measure · `A-01..14` automation candidate · `T-Fxx` flow test · `RLS` role · `PRM`/`TC-17..26` tests. Phase 08 adds `SR` security role · `ENV` environment · `CN` connector · `F` flow · `SCR` screen · `ADR` architecture decision · `BR-DV` Dataverse rule · `TH` threat · `PRM` prompt · `FB` feedback · `DEF` defect · `RSK-32..36` · `ISS-15..18` · `ASM-14..16` · `DEP-11..12`. Phase 07 adds `CR-05..07` · `RSK-22..31` · `ASM-09..13` · `ISS-11..14` · `DEP-01..10` · `DEC-12` · `T01..T23` task · `NCR` non-conformance · `QO` quality objective; gates G3 to G7 re-baselined. Phase 06 adds `BR` business requirement · `FR` functional · `TR` transition · `NFR` non-functional · `RULE` business rule · `EP` epic · `US` story · `AC` acceptance criterion · `CR` change request · `ISS-03..10` · `RSK-21` · `DEC-11`. Later phases add `DEP`, `SCR`, `TC`, `DEF`, `LL`.

File naming: `R360_P0X_<Document>_v1.0.<ext>`. Versions: v0.1 draft, v0.2 revised, v0.9 review, v1.0 baselined.

---

## How to read this repository

Every document opens with its code, date, evidence type and the syllabus chapters applied. Every number is either a live formula in a workbook or is traced to a named source in another document. Mermaid diagrams render directly on GitHub.
