import json, os
from p12data import *
S=json.load(open(M12+'/sim_out.json')); M=S['money']; P=json.load(open(R+'/11_Deployment/model/p10_facts.json')); Q=json.load(open(M12+'/qms_out.json'))
SH=R+'/14_Portfolio_Showcase'
key=[
('1','Problem statement and objectives','Business understanding','../01_Strategic_Analysis/R360_P01_ProblemStatementAndObjectives_v1.0.md','Ten business problems, six objectives, each with a measurable KPI'),
('2','CSF and KPI framework','Measurement design','../01_Strategic_Analysis/R360_P01_CSF-KPI-Framework_v1.0.xlsx','13 KPIs, SMART check, three that fail it and why'),
('3','Findings report','Data analysis and evidence','../02_Business_Investigation/R360_P02_FindingsReport_v1.0.md','Eight baselines measured on 180,000 orders; four differ from what management asserted'),
('4','To-be process models','Process modelling','../03_Process_Modelling/R360_P03_ToBeProcessModels_v1.0.md','From as-is pain points to redesigned flows with owners'),
('5','Logical ERD','Data modelling','../04_Data_System_Modelling/R360_P04_LogicalERD_v1.0.md','Entities and rules behind one stock record'),
('6','Cost-benefit and ROI workbook','Financial analysis','../05_Business_Case/R360_P05_CostBenefit_v1.0.xlsx','Five options, NPV, sensitivity; the full platform is negative'),
('7','Business case decision record','Decision under uncertainty','../05_Business_Case/R360_P05_BusinessCaseDecisionRecord_v1.0.md','Staged funding with evidence checks (role-played decision)'),
('8','Business requirements document','Requirements engineering','../06_Requirements/R360_P06_BusinessRequirementsDocument_v1.0.md','80 requirements, MoSCoW, rules, conflicts'),
('9','Epic and user story catalogue','Agile requirements','../06_Requirements/R360_P06_EpicUserStoryCatalog_v1.0.md','46 stories with acceptance criteria'),
('10','Risk register','Risk management','../07_Planning/R360_P07_RiskRegister_v1.0.xlsx','49 risks, scored, with treatments and owners'),
('11','Canvas app prototype','Solution design and UX','../08_Design/R360_P08_CanvasAppPrototype_v1.0.html','Open in a browser; role and site switch; HTML mock-up'),
('12','Operations report (mock-up) and DAX catalogue','BI and reporting','../09_Automation_BI/R360_P09_PowerBIReport_v1.0.html','KPI cards from the data, same logic as the measure catalogue'),
('13','Test summary report','Quality and testing','../10_Testing_UAT/R360_P10_TestSummaryReport_v1.0.md','146 cases, 81 run, 17 defects, exit criteria not met'),
('14','Data mapping and reconciliation workbook','Data migration','../11_Deployment/R360_P11_DataMappingReconciliationWorkbook_v1.0.xlsx','Rehearsal on real files; six mapping gaps found'),
('15','Final traceability matrix','Traceability','../12_Evaluation_Closure/R360_P12_FinalRTM_v1.0.xlsx','Problem to requirement to test to simulated outcome'),
]
extra=[('KPI evaluation dashboard','../12_Evaluation_Closure/R360_P12_KPIEvaluationDashboard_v1.0.html'),('Benefits realisation report','../12_Evaluation_Closure/R360_P12_BenefitsRealisationReport_v1.0.md'),('Solution demo video (2 minutes)','../12_Evaluation_Closure/R360_P12_SolutionDemoVideo_v1.0.mp4')]
missing=[k[3] for k in key if not os.path.exists(os.path.normpath(os.path.join(SH,k[3])))]+[e[1] for e in extra if not os.path.exists(os.path.normpath(os.path.join(SH,e[1])))]
print('missing links',missing)
t=head('PortfolioCaseStudy','Retail360: portfolio case study','D12.11','Ch 1, 49 Portfolio presentation · Storytelling · Two-layer showcase · Career development','Actual','Lead BA')
t+=f"""> **Two layers.** Layer 1 (this page) takes 3 to 5 minutes. Layer 2 is the full repository (174 deliverables, 12 folders) for a reader who wants to check how the work was done. **Retail360 is an invented retailer and every number is synthetic. Nothing was built or signed, and every result after go-live is simulated.** That is stated here first because it is the main thing a reader needs to know.

## Layer 1: the case in one page

**The client (fictional).** Retail360 Australia: 12 stores, 2 warehouses, 180 staff, AUD 24.0 million revenue. Revenue rose 20.6% in two years while profit before tax fell 55.4% to AUD 420,000. The cause was not pricing. Stock, order and customer information sat in disconnected tools and was updated by hand.

**My role.** Lead business analyst, from the charter to the closing review, working on a synthetic dataset of 180,000 orders and 5,000 SKUs.

**What I found.** I measured eight of the KPIs that management had asserted. Four were off by more than 10%: satisfaction was 56.3% not 68%, order processing took 29.6 hours not 24, purchase approval 58.8 hours not 48. That changed the size of the problem before any solution was chosen.

**What I recommended.** Not the full platform. Of five options, the platform and the packaged system had negative net present value in every view; a staged route (policy and standards first, light automation after an evidence check) was positive at the likely value. A role-played Steering committee released AUD 20,000 first and AUD 120,000 only after conditions.

**What I specified and designed.** 80 requirements and 46 user stories with acceptance criteria; process, data and system models; a Power Platform design (Dataverse tables, canvas and model-driven app, 17 flows, Power BI model with row-level security) shown through HTML mock-ups and a replay of the rules on real rows.

**How I tested it.** 146 cases designed; 81 run on the mock-ups and files (63 passed, 18 failed); 17 defects found, two of them High design faults (no approver role for the largest purchases, and write access to orders that was too wide). User acceptance testing and sign-off are planned for March 2027 and **have not happened**.

**How I planned the go-live.** A pilot at three sites on 15 March 2027, then three waves. A rehearsal of the data load on the real files found six required columns with no source and that no open return refers to an open order. Readiness today: 2 of 38 items met, 0 of 5 conditions for a go decision.

**What the benefits look like (simulated).** About {M['p_pos']*100:.0f}% of 20,000 simulated runs recover the investment in three years; the staged route needs about {M['breakeven_share']*100:.0f}% of the cash leakage recovered to break even; no KPI reaches its target in the first year, so I defined evaluation bands for the first-year review and built a dashboard that applies them once real values exist.

**What I would do differently.** Get a working test environment before design; measure sample size for each KPI at requirements time; replace hand-typed figures with generated ones (10 of 34 quality non-conformances were that); ask for an independent review.

## The 15 deliverables that show the work

""" + tbl(['#','Deliverable','Shows','Open','Why look'],[[k[0],k[1],k[2],f'[open]({k[3]})',k[4]] for k in key])+f"""
Also from Phase 12: [{extra[0][0]}]({extra[0][1]}), [{extra[1][0]}]({extra[1][1]}), [{extra[2][0]}]({extra[2][1]}).

## Skills this case shows, and where

| Skill | Evidence |
|---|---|
| Elicitation, measurement, statistics | Phase 02: baselines with 95% intervals, eight hypothesis tests, leakage re-test |
| Process and data modelling | Phases 03 and 04: BPMN, DFDs, ERD, data dictionary, validation rules |
| Business case and decision support | Phase 05: cost-benefit, Monte Carlo risk, staged decision |
| Requirements and agile practice | Phases 06 and 07: BRD, stories, backlog, sprint plan, governance, RAID |
| Solution and automation design on Microsoft Power Platform | Phases 08 and 09: Dataverse, apps, flows, Power BI, security roles (design and mock-up) |
| Testing and quality management | Phase 10 and the quality registers: 146 cases, 17 defects, 34 non-conformances with causes |
| Deployment and data migration | Phase 11: strategy comparison, migration rehearsal, readiness checklist |
| Benefits management and traceability | Phase 12: simulated benefits, KPI evaluation bands, final traceability matrix |
| Honest reporting | Evidence labels on every deliverable; blank sign-off forms; "not run" never counted as pass |

## Limits a reviewer should know

- No Power Platform tenant: 60 of 146 cases not run, 5 blocked.
- Approvals are role-played; sign-off forms are blank.
- The analysis was produced with AI under one author's direction (see the README section “How AI was used”); no independent review ({Q['ncr']} non-conformances were all found by the author's own checks).
- Baselines come from synthetic data generated for this case; they show method, not a real company.
- The demo video shows mock-ups and replays with captions, not a working product.

## Talking about it in an interview (draft; adjust to your own words)

- "I built a twelve-phase business analysis case study for a fictional retailer, and I labelled every deliverable as actual, simulated or design-only, so a reader knows what is evidence and what is not."
- "The finding I am proudest of is not a feature: I measured the baselines before accepting the business case, and found that four of eight management figures were wrong by more than 10%."
- "My tests found that two of the worst defects were design faults, not coding faults, which is why I would put a tester in design review."
- "The biggest limit was that I had no Power Platform environment, so the build and acceptance tests are designed but not run."

## Career development: next steps (outside the 174 deliverables)

1. Get a working Power Platform environment (check Microsoft's current terms for a free developer environment) and build the first slice: stock lookup and order release. Re-run the 80 regression checks against it.
2. Prepare for the PL-900 exam; the project covers the topics but the exam tests the vocabulary and licensing.
3. Show the repository in two layers on a portfolio page: this document and the 15 links on top, the repository behind it.
4. Ask a practising business analyst to review three deliverables (the findings report, the business case decision record and the final traceability matrix) and record the feedback as lessons.
"""
w('R360_P12_PortfolioCaseStudy_v1.0.md',t,root=SH)
