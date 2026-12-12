from p6lib import *
from collections import Counter
nF=len(FR);nT=len(TR);nN=len(NFR);nB=len(BR);nR=len(RULES);nU=len(US);nA=len(AC)
WON="Won't"
mu=Counter(f[3] for f in FR)
pts=Counter(u[7] for u in US);totpts=sum(pts.values())
live=totpts-pts["Won't"]
# ---------- D06.01 RE Plan
t=head('RequirementsEngineeringPlan','Requirements Engineering Plan','D06.01','Ch 17 Requirements engineering framework · Elicitation · Analysis · Documentation · Validation · Management')
t+="""> **Scope of this phase.** Per DEC-08 the committed route is OPT-01 (policy and standards) then OPT-02 (light automation). Requirements are written first for stock record, order release, exceptions, approvals and the return check. Customer record, chatbot and integration are recorded and deferred.

## 1. Purpose
This plan says how requirements for Retail360 are found, written, ranked, checked, changed and traced from Phase 06 to the pilot. It follows the five activities of the requirements engineering framework: elicitation, analysis, documentation, validation and management.

## 2. Activities and outputs
"""
t+=tbl(['Activity','What we do','Technique','Output','Deliverable'],[
('Elicitation','Re-use evidence from Phases 01 to 05; hold follow-up conversations K1 to K8 as simulated; read the To-Be steps (TB-01..13) and use cases (UC-01..16)','Document analysis, simulated interviews, process walk-through','Raw statements and open questions','D06.17 (Appendix B)'),
('Analysis','Split statements into business, functional, non-functional, transition and rules; remove conflicts and vague words','Decomposition, conflict check, vague-word scan','Requirements Catalog','D06.06'),
('Prioritisation','Rank with MoSCoW against the DEC-08 route and the evidence-check conditions','MoSCoW with written criteria','Matrix and sprint plan','D06.07, D06.10'),
('Documentation','Write business, functional and non-functional specifications; user stories with acceptance criteria','BRD, FRS, NFR spec, Three Cs, Given–When–Then','Specifications and backlog','D06.02 to D06.05, D06.08 to D06.10'),
('Validation and verification','Check each requirement is well formed (verification) and meets the stakeholder need (validation)','Checklists, scripted checks, simulated walk-through','V&V report','D06.11, D06.12, D06.17'),
('Management','Control change, keep traceability, record sign-off','Change request, register, log, RTM','Change set and baseline','D06.13 to D06.16, D06.18')])
t+="""
## 3. Requirement types and identifiers
"""
t+=tbl(['Type','ID','Meaning','Count'],[('Business requirement','BR-nn','What the business needs, tied to a business objective (BO)',nB),('Functional requirement','FR-nn','What the system shall do',nF),('Transition requirement','TR-nn','What the organisation must do to adopt the change',nT),('Non-functional requirement','NFR-nn','How well the system must work',nN),('Business rule','RULE-nn','A policy or constraint the process and system enforce',nR),('Epic','EP-nn','A group of stories that deliver one outcome',len(EPICS)),('User story','US-nn','One small piece of value for one role',nU),('Acceptance criterion','AC-nn.m','Given–When–Then scenario for a story',nA),('Change request','CR-nn','A proposed change to a baselined item',4)])
t+="""
Existing IDs from earlier phases are reused for traceability: BO, BP, M, PRC, TB, ENT, UC, VR, INT, KPI, RSK, ASM, DEC. New in this phase: `BR`, `FR`, `TR`, `NFR`, `RULE`, `EP`, `US`, `AC`, `CR`, `ISS-03..10`, `RSK-21`, `DEC-11`.

## 4. Attributes recorded for every requirement
ID, statement, type, source (document and stakeholder), business objective, priority (MoSCoW), release, owner, verification method, status, version, trace links. D06.06 holds the full set.

## 5. Statement quality rules
A requirement is accepted only if it is: singular (one thing), unambiguous (no word on the vague-word list without a measure), testable, traceable to a source, feasible within OPT-02, and consistent with other requirements. The vague-word list is: fast, quick, easy, user-friendly, appropriate, adequate, as needed, flexible, efficient, robust, seamless, reasonable, large, timely, soon, promptly, etc. A word on the list is allowed only when the measure column carries a number.

## 6. Prioritisation method
MoSCoW with written criteria (D06.07). Must means the evidence-check conditions in DEC-08 or a control in the charter cannot be met without it. Should means important but a manual workaround exists. Could means useful if capacity remains. Won't means recorded and deferred, not rejected. Guide: Must should not exceed about 60% of delivery effort; if it does, this is flagged and tested (D06.07 section 5).

## 7. Validation and verification
Verification (are we writing it right): scripted checks on every item for completeness, dangling links, priority consistency, vague words and duplicates, plus INVEST on every story. Validation (are we writing the right thing): walk-through against the simulated stakeholder statements and the baseline numbers, then role-played sign-off (D06.18). Findings are recorded in D06.17.

## 8. Change control
Before sign-off, changes are edited freely. After the baseline (v1.0), any change goes through a change request (D06.13), is entered in the Change Register (D06.14) and every edit to the baseline is recorded in the Change Log (D06.15).
"""
t+=tbl(['Change type','Decides','Rule'],[('Schedule or gate date','Steering Committee (ST-02 chair)','Needs impact on the funding stages'),('Scope move between releases','Product Owner (ST-05) with Sponsor (ST-02)','Must not break DEC-08 conditions'),('Priority change of a story','Product Owner (ST-05)','Record reason and effect on sprint plan'),('Change above AUD 25,000 or above the AUD 140,000 envelope','CFO (ST-03)','RULE-05 tiers apply'),('Change during the freeze (17 Nov 2026 to 31 Jan 2027)','Steering Committee','Only emergency or build-side changes; no live change (RULE-19)')])
t+="""
## 9. Roles
"""
t+=tbl(['Role','Person','Responsibility'],[('Lead BA','Cedric (case-study author)','Plan, elicit, write, check, maintain traceability'),('Product Owner','Aisha Karim (ST-05)','Owns backlog order and priority'),('Project Manager','Tom Whitfield (ST-04)','Schedule, change register, sign-off logistics'),('Sponsor','Daniel Nguyen (ST-02)','Scope and gate decisions'),('Domain owners','ST-08, ST-09, ST-10, ST-11, ST-12, ST-16','Confirm rules and acceptance criteria in their area'),('Solution Architect','Ingrid Larsen (ST-13)','Feasibility review of FR and NFR')])
t+="""
## 10. Timeline (proposed)
"""
t+=tbl(['Step','Window','Output'],[('Plan, BRD, rules','14 to 15 Sep 2026','D06.01, D06.02, D06.05'),('Specifications, catalog, MoSCoW','15 to 16 Sep 2026','D06.03, D06.04, D06.06, D06.07'),('Epics, stories, criteria, backlog, INVEST, DoR','16 to 17 Sep 2026','D06.08 to D06.12'),('Change set, RTM, V&V','17 Sep 2026','D06.13 to D06.17'),('Sign-off (role-played)','18 Sep 2026','D06.18'),('Gate G3','2 Oct 2026 (re-baselined by CR-01)','Phase 07 to follow')])
t+="""
## 11. Risks to the requirements work
"""
t+=tbl(['ID','Risk','Response'],[('RSK-21','Must scope is larger than the funded team can deliver at the assumed velocity (ISS-07)','Measure velocity after sprint 2; Product Owner reviews demotion candidates (D06.07)'),('RSK-05 (existing)','Scope creep from store requests','Change control in section 8; Product Owner prioritises'),('RSK-17 (existing)','Warehouse Manager would own four processes (concentration)','RULE-14 limits ownership to three processes without Steering approval'),('ISS-03 to ISS-10','Eight values or facts are not confirmed by their owners','Listed with owners in D06.17; none stops the baseline, several block individual stories (D06.12)')])
w('R360_P06_RequirementsEngineeringPlan_v1.0.md',t)

# ---------- D06.02 BRD
t=head('BusinessRequirementsDocument','Business Requirements Document','D06.02','Ch 17 Documentation · Business requirements · Scope and constraints')
t+="""> **Reading note.** Numbers are the baselines from Phase 02 (synthetic). Targets marked *proposed* are mine and have not been accepted by the owner. 

## 1. Purpose and background
Retail360 sells through 12 stores and a web channel. Phase 02 found 180,000 orders a year with 75.2% on time, 7.8% in error and a stock record that is right in only 80.3% of counted lines. Approvals take 58.8 hours on average and only 68.8% of returns get the standard check. The cashable leakage pool is AUD 518,377 a year. DEC-08 funds a staged route: policy and standards (OPT-01, AUD 20,000) and light automation (OPT-02, AUD 120,000) after an evidence check around 9 Nov 2026.

## 2. Business objectives served
BO-01 stock you can trust; BO-02 orders out on time; BO-03 faster approvals; BO-04 fewer failed deliveries and returns leaks; BO-05 management can see and trace; BO-06 one way of working across stores.

## 3. Scope
**In scope (this release, OPT-01 and OPT-02):** shared stock record and counts (M-01); order release and exceptions (M-02); purchase request and approval (M-03); returns standard check and refund control (M-04); basic weekly indicator view (part of M-06); roles, audit trail and entry rules (M-07); standard routines, training and adoption (M-08).

**Out of scope (recorded, deferred):** single customer record and chatbot (M-05); full dashboard and forecasting (rest of M-06); real-time carrier integration (INT-10). These sit in OPT-03, which is not committed.

## 4. Stakeholders
ST-01 CEO, ST-02 COO (sponsor), ST-03 CFO, ST-04 Project Manager, ST-05 Product Owner, ST-07 store managers, ST-08 Warehouse Manager, ST-09 Procurement Manager, ST-10 Customer Service Manager, ST-11 Marketing Manager, ST-12 IT Manager, ST-13 Solution Architect, ST-16 Security, ST-17 frontline staff, ST-18 customers, ST-19 suppliers. The stakeholder register (D01.08) is the authority.

## 5. Business requirements
"""
t+=tbl(['ID','Requirement','Objective','Problem','Measure (baseline to staged target)','Owner','Priority'],[(b[0],b[1],b[2],b[3],b[4],b[5],b[6]) for b in BR])
t+="""
## 6. Assumptions, constraints and dependencies
"""
t+=tbl(['ID','Type','Statement'],[('ASM-02','Assumption','Staff can be released for paid training (TR-01)'),('ASM-03','Assumption','IT can export store sales hourly; unproven (ISS-10)'),('CON (charter)','Constraint','Total spend within the charter envelope; staged release of AUD 90,000 follows the evidence check (RULE-20)'),('DEC-03','Constraint','No live operational change 17 Nov 2026 to 31 Jan 2027 (RULE-19)'),('DEC-08','Dependency','OPT-02 funds are released only if the evidence-check conditions hold'),('DEC-11 (new)','Decision','Requirements baseline v1.0 is the Phase 06 scope; later change goes through D06.13 (role-played)')])
t+="""
## 7. Success measures
"""
t+=tbl(['Measure','Baseline','Staged target','Source KPI'],[('Count accuracy (pilot sites)','80.3%','85% by week 8; 90% interim','KPI-01 (98% long term)'),('Orders released within 4 h','14.8%','60% (proposed)','KPI-03'),('Return check rate','68.8%','95%','KPI-11 related'),('Approval time (mean)','58.8 h','36 h interim (proposed)','KPI-06'),('Where-is-my-order contacts','34.4% of 28,612','Falling (hypothesis, not a target)','KPI-08 related'),('Active use of new routines','none','70% by week 12 of pilot','KPI-10')])
t+="""
## 8. Release plan
OPT-01 (policy, standards, owners, training plan) runs from Oct 2026 and uses the AUD 20,000 released at G2. The AUD 120,000 for OPT-02 is released only after the evidence check (about 9 Nov 2026), so build sprints 1 to 9 (D06.10) start about 16 Nov 2026 at the earliest. The freeze (17 Nov to 31 Jan) stops live change, not build. Must items finish in about mid-March 2027; pilot go-live is about April 2027. Until the evidence check passes, the requirements are refined but nothing is built.

## 9. Risks (summary)
RSK-01 adoption, RSK-02 stock data too dirty to migrate, RSK-05 scope creep, RSK-10 Customer Service capacity, RSK-17 ownership concentration, RSK-18 to 20 from Phase 05, and new RSK-21 (scope exceeds capacity). See D05.10 and D06.17.

## 10. Glossary
Available stock = on hand minus reserved. Short pick = fewer units found than ordered. Exception = a record that an order cannot be filled as promised. Standard return check = condition, proof and order match. Evidence check = the ~9 Nov review in DEC-08.
"""
w('R360_P06_BusinessRequirementsDocument_v1.0.md',t)

# ---------- D06.03 FRS
t=head('FunctionalRequirementsSpecification','Functional Requirements Specification','D06.03','Functional requirements · Use case to requirement · Business rules')
t+=f"> {nF} functional requirements across 10 epics. {mu['Must']} Must, {mu['Should']} Should, {mu['Could']} Could, {mu[WON]} Won't. Won't items are recorded for completeness and not committed.\n\n"
for e in EPICS:
    fs=[f for f in FR if f[1]==e[0]]
    t+=f"## {e[0]} — {e[1]}\nModule: {e[2]} · Business requirement: {e[3]} · Capability: {e[4]} · Priority: {e[5]}\n\n"
    t+=tbl(['ID','Requirement','Priority','Source','Rules','Verification'],[(f[0],f[2],f[3],f[4],f[5] or '—',f[6]) for f in fs])+'\n'
t+="""## Transition requirements
"""
t+=tbl(['ID','Requirement','Priority','Source','Verification'],TR)
t+="""
## Use case cover
Every Must use case from D04.13 has at least one FR: UC-02 (FR-01, 06), UC-03 (FR-11, 13, 14), UC-04 (FR-19), UC-05 (FR-21, 22), UC-06 (FR-16), UC-10 (FR-32), UC-11 (FR-31), UC-13 (FR-25, 28), UC-16 (FR-40). UC-01 *Place order* is the existing web and store ordering and is not changed in this release (assumption: the order arrives as today and the new functions start at release).
"""
w('R360_P06_FunctionalRequirementsSpecification_v1.0.md',t)

# ---------- D06.04 NFR
t=head('NonFunctionalRequirementsSpecification','Non-functional Requirements Specification','D06.04','Non-functional requirements · Quality attributes · Measurable criteria')
t+="> Figures marked *proposed* have no supporting measurement in the case evidence; they are starting points for the Solution Architect (ST-13) and IT Manager (ST-12) to confirm.\n\n"
t+=tbl(['ID','Category','Requirement','Measure','Priority','Source','Verification'],NFR)
t+="""
## Notes
1. NFR-06 and NFR-07 pull in different directions (privacy against a long audit trail). The resolution is that audit entries carry IDs, not customer contact details (conflict C5 in D06.17).
2. NFR-14 is a release rule. It is checked by inspection of change records, not by testing.
3. Capacity (NFR-12) is an analysis item: it is checked against D01.03 volumes, not load-tested in this case study.
"""
w('R360_P06_NonFunctionalRequirementsSpecification_v1.0.md',t)

# ---------- D06.05 Business rules
t=head('BusinessRulesCatalog','Business Rules Catalog','D06.05','Business rules · Constraint, derivation, action enabler, definition · Rule to requirement trace')
t+="> Rule types follow the usual four: Definition, Constraint, Derivation, Action enabler. Items marked *proposed* have no owner confirmation (ISS-04, 05, 08).\n\n"
usedby={r[0]:[f[0] for f in FR if r[0] in f[5]] for r in RULES}
t+=tbl(['ID','Name','Rule','Type','Source','Enforced by','Validation rule','Used by'],[(r[0],r[1],r[2],r[3],r[4],r[5],r[6] or '—',', '.join(usedby[r[0]]) or 'process only') for r in RULES])
t+="""
## Rules that rely on an unconfirmed value
RULE-02 (4 h and 12 h release limits, proposed), RULE-06 (clock limits, ISS-08), RULE-10 (AUD 250, ISS-05), RULE-12 (tolerance, ISS-04), RULE-14 (limit of three processes, proposed).
"""
w('R360_P06_BusinessRulesCatalog_v1.0.md',t)
