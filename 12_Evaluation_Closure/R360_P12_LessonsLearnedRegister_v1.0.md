# D12.07 — Lessons Learned Register

`R360_P12_LessonsLearnedRegister_v1.0`
**Date:** 11 December 2026 · **Evidence type:** Simulated · **Owner:** Lead BA

> `[Applied knowledge: Ch 20, 26 Lessons learned · Retrospective · Continuous improvement · Evidence-based reflection]`

---

> **Read this first.** This register is the author's analysis of the project record: the registers, completion checks, test results and decisions of Phases 01 to 11. Each lesson cites its evidence. **The lessons-learned session and final retrospective (task 12.8) were not held**: nobody besides the author took part. The record of that session is in section 3 and is blank. Lessons marked "simulated" for the retrospective are the author's draft, to be confirmed or changed by the people who would attend.

## 1. Register

| ID | Area | What happened | Evidence | Lesson | Action next time | Rating |
|---|---|---|---|---|---|---|
| LL-01 | Measurement | Phase 02 measured the baselines. Four of eight asserted baselines differ by more than 10% (satisfaction 56.3% against 68%, processing 29.6 h against 24 h, approval 58.8 h against 48 h; first response better than asserted). | D02.18 | Measure the baseline before targets and the business case are fixed; do not carry a management figure into a case as if it were measured. | Budget an early measurement phase in every project; keep "asserted" and "measured" as separate columns. | Went well |
| LL-02 | Measurement | Targets were set before baselines. In the simulation no KPI reaches its target; about a quarter of each gap closes. DEC-06 had to re-set KPI-04. | D12.02, DEC-06 | Set an interim target with the baseline, and a first-year yardstick (the evaluation bands) as well as the long-term aim. | Write "first-year expectation" next to every target in the KPI framework. | Did not go well |
| LL-03 | Measurement | The pilot cannot show a satisfaction change: about 280 survey responses in four weeks at the pilot sites against about 1,520 needed to detect 5 points. The SMART check of Phase 01 had noted that the response rate was unknown. | D12.03, D01.07 | Check, at requirements time, that each KPI can be measured with enough data in the time the review allows. | Add a "sample size in the review window" line to the KPI SMART check. | Did not go well |
| LL-04 | Quality | 10 of 34 non-conformances are numbers or IDs typed or recalled instead of linked to the source (NCR-01, 03, 04, 07, 12, 17, 22, 24, 28, 29). The same cause returned in Phases 06, 08, 10. | D07.17, D12.03 | "Quote from the source file only" was written as the preventive action but was not enforced. A rule that relies on care does not hold; a script does. | Generate tables from source files; run a script that checks every cited ID against its register before a phase is closed. | Did not go well |
| LL-05 | Quality | 6 non-conformances come from text, criteria and design written at different times (NCR-06, 09, 19, 26, 30, 31); the open ones are about a boundary (24 hours) and a resolution list. | NCR-30, NCR-31 | Write the criterion, the rule and the screen from one table, and test boundary values. | Keep rules in one catalogue and generate the other documents from it. | Did not go well |
| LL-06 | Planning | 4 non-conformances are plan or date logic not checked against a constraint: sprints before funds (NCR-10), a Must story late (NCR-15), a briefing on Easter Monday (NCR-34). | NCR-10, 15, 18, 34 | Plans carry constraints (funding, freeze, public holidays) that a person does not see by reading. | Run the plan through a date and constraint check each time it changes. | Went well |
| LL-07 | Design | 8 non-conformances come from lists or templates instead of how the work happens. The role matrix had no approver for the COO tier (DEF-06) and gave table-level write on orders (DEF-12): both High, both found only when a role was walked through a process. | DEF-06, DEF-12, NCR-32 | Build access from the process (who does what at each step), not from the role list. | Walk each role through each process step during design review. | Did not go well |
| LL-08 | Testing | 6 non-conformances come from checks that were too narrow. The first chatbot routing test missed 16 of 56 held-out utterances (NCR-27). | NCR-27 | A test written by the author on the author's own examples proves little. | Keep a held-out set from the start and test boundaries. | Went well |
| LL-09 | Environment | No Power Platform tenant existed. Phases 08 to 11 are design, mock-up and files; 60 of 146 test cases are not run and 5 are blocked; DEP-15 and RSK-45 remain open. | D10.12, DEP-15 | The biggest limit of the project is an environment, not a method. Design-only work cannot show that the product works. | Make a working test environment an entry condition for the design phase; if not available, say so on every deliverable (as here). | Did not go well |
| LL-10 | Governance | Several gate decisions are role-played (G2, G3, DEC-06 to DEC-10). Later phases rest on them. | D05.13, D06.17 | A decision that nobody real took is a dependency. Keep a list of them with the real decider. | Register each role-played decision with who must confirm it and by when (done in D12.09). | Mixed |
| LL-11 | Governance | Gates moved repeatedly (G2 28 Aug to 11 Sep, G3 18 Sep to 2 Oct, G4 to 9 Nov, G6 29 Jan to 12 Mar, G7 2 Apr to 4 Jun, CR-01, CR-06, CR-07). Documents written earlier still quote old dates (ISS-14, NCR-19). | ISS-14, NCR-19 | A date copied into many documents goes stale as soon as it moves. | Keep dates in one file and link to it; check quoted dates by script at each phase close. | Did not go well |
| LL-12 | Data | Migration rehearsal 1 found six required columns without a source and that no open return refers to an open order; history orders must be loaded too. | D11.04, ISS-26 | These were findable in the data phase. Rehearsing the load at deployment is too late to change design. | Run a load rehearsal on real files as soon as the data model exists. | Did not go well |
| LL-13 | Testing | 6 of 17 Phase 10 defects were put in at requirement or design stage, including both High defects. The rest are mock-up (8), data (2) and documentation (1). | D10.08, D10.11 | Faults put in early are the costly kind in a real project; testers should read designs. | Review acceptance criteria and designs with a tester before build. | Mixed |
| LL-14 | Traceability | Stable IDs from Phase 01 (BP, BO, KPI, BR, FR, US, AC, TC) let the final matrix trace 62 of 68 requirements to a business problem and 65 to a KPI, and exposed that BP-04 is deliberately out of scope. | D12.08 | IDs that never change are what make a trace possible years later. | Keep one ID scheme and never reuse an ID. | Went well |
| LL-15 | Honesty | Every deliverable carries an evidence label (Actual, Simulated, Design-only); "not run" is never counted as a pass; sign-off forms are blank. | Deliverable Register (Evidence-Types), D10.12 | A portfolio that states its limits is easier to trust than one that does not. | Keep labels and blank forms; never invent a result. | Went well |
| LL-16 | Business case | The staged route kept the case robust: the full platform is negative on every view, the staged route positive at the likely value. But the simulated break-even recovery share is 19%, close to the likely 25%. | D05.13, D12.01 | Staged funding limits loss; thin margins need a leading indicator. | Track recovery share (adoption) monthly from pilot onward; review at the first evidence check. | Went well |
| LL-17 | Quality | The quality registers began in Phase 07; five NCRs have no phase recorded. | D07.17 | A register started late loses its earliest findings. | Start the quality registers in Phase 01 and record phase and cause when a defect is found. | Did not go well |
| LL-18 | Quality | All 34 non-conformances were found by the author's own checks. No independent review was made, so the register shows what one person's checks can find, not the true error rate. | D12.03 | A single-author project cannot show its own blind spots. | Arrange a peer review of key deliverables (BA community, mentor, lecturer). | Did not go well |
| LL-19 | Governance | 25 issues and 38 risks were open at the end of Phase 11; many wait for decisions by roles that do not exist in the case (COO approver, partner contract). | D07.08 | Open decisions accumulate faster than they close. | Give each open decision an owner and a date; review the oldest first in every phase close. | Mixed |
| LL-20 | Learning | Part VI tools (Excel features, Visio) are 25 "Planned" rows in the coverage matrix: the analysis ran in Python and diagrams in Mermaid, so those techniques were not demonstrated. | D12.10 | If a project is also a learning vehicle, tool choice decides what is learned. | Add short technique drills where the chosen tool differs from the syllabus, or choose the syllabus tool. | Mixed |
| LL-21 | Effort | Planned effort was 225 hours (plan estimate). Actual hours per phase were not recorded, so the estimate cannot be tested. | Plan | An estimate that is never compared with actuals teaches nothing. | Record hours per phase from the start. | Did not go well |
| LL-22 | Scope | 174 deliverables, of which many are plans for something unbuilt. A reader needs the 15 that matter and a guide to the rest. | D12.11 | Volume is not value; the layered portfolio (executive and full repository) exists for this reason. | Plan the showcase layer first and size the repository to it. | Mixed |

Rating: went well 6, did not go well 11, mixed 5 (of 22). The rating is the author's.

## 2. What the pattern says

1. **Most errors were mechanical, not conceptual.** Of 34 non-conformances, 10 are typed or recalled values and 6 are text and design written at different times: 16 (47%) that scripts can prevent. Only 8 come from design by list, and those were the costly ones (two High defects).
2. **The environment, not the method, limited the project.** No tenant meant no build, no run of 60 test cases, no real UAT, no measured benefit. Every later phase inherits this.
3. **Measurement came before targets only in part.** Baselines were measured in Phase 02, but the targets were set earlier; the simulation suggests the first-year result will be about a quarter of the gap.
4. **What held up:** stable IDs, evidence labels, staged funding, blank sign-off forms, scripted checks.

## 3. Final retrospective (task 12.8): agenda and record

| Item | Entry |
|---|---|
| Status | **Not held** |
| Proposed format | 60 minutes, Start / Stop / Continue on a shared board, then three actions voted |
| Proposed participants | Product Owner, Project Manager, Lead BA, IT Manager, one store manager, one warehouse representative, Customer Service Manager |
| Proposed timing | After hypercare, Fri 4 Jun 2027 (G7), with real results to hand |
| Draft Start (author) | Peer review of key deliverables; a working tenant before design; hours recorded per phase; quality registers from Phase 01 |
| Draft Stop (author) | Typing IDs and figures by hand; writing text before the numbers are final; copying dates into many files |
| Draft Continue (author) | Evidence labels; scripted checks; stable IDs; staged funding; blank forms until real sign-off |
| Date held | |
| Attendees | |
| Actions agreed | |
| Facilitator | **NOT SIGNED** |

## 4. Where the lessons go

Actions that change the backlog are in `D12.06`; actions on method are in the next project's start-up checklist (not part of this repository). The lessons feed the portfolio case study (`D12.11`) as "what I would do differently".


---
> **Fictional case study.** Retail360 is an invented retailer. All figures are synthetic. Every result after go-live is a simulated result from stated assumptions, not a business outcome; meetings, reviews and sign-offs are simulated, role-played or not yet held. AI use: see README, “How AI was used”.
