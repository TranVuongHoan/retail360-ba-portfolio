import json, base64, html, re
from svgs_hand import *
R='/home/claude/retail360/'; OUT=R+'15_Dataset_Dashboard/'
S=json.load(open('/tmp/mm/svgs.json'))
def b64(p): return base64.b64encode(open(p,'rb').read()).decode()
def svgimg(p): return f'<img alt="" src="data:image/svg+xml;base64,{b64(R+p)}">'
def pngimg(p): return f'<img alt="" src="data:image/png;base64,{b64(R+p)}">'
def jpg(p): return f'<img alt="" src="data:image/jpeg;base64,{b64(p)}">'
def mm(k): return re.sub(r'<svg ','<svg role="img" ',S[str(k)],1)
def fig(body,title,how,wide=False):
    return f'<figure class="fig{" wide" if wide else ""}"><div class="figtitle">Model · {title}</div><div class="figbody" tabindex="0" role="button" aria-label="Enlarge: {title}">{body}</div><figcaption><b>How to read it.</b> {how}<span class="zoomhint"> Click to enlarge.</span></figcaption></figure>'
def more(t,figs): return f'<details class="more"><summary>{t}</summary>'+''.join(figs)+'</details>'
def stats(*a): return '<div class="stats">'+''.join(f'<div class="stat"><div class="n">{n}</div><div class="l">{l}</div></div>' for n,l in a)+'</div>'
def docs(*a): return '<div class="docs"><span>Read the documents:</span>'+''.join(f'<a href="../{p}" target="_blank" rel="noopener">{t}</a>' for t,p in a)+'</div>'
EV={'A':('Actual','#548235'),'S':('Simulated','#BF9000'),'D':('Design only','#7030A0')}
def tag(k): n,c=EV[k]; return f'<span class="tag" style="background:{c}">{n}</span>'
steps=[]
def step(n,phase,title,q,did,figs,shows,limit,ev,dl,nxt):
    steps.append(dict(n=n,phase=phase,title=title,q=q,did=did,figs=figs,shows=shows,limit=limit,ev=ev,dl=dl,nxt=nxt))

step(1,'Phase 01 · 10 deliverables','Understand the business and the problem',
 'What is going wrong at Retail360, and what exactly should the project fix?',
 ['Profiled the company: 12 stores, 2 warehouses, about AUD 18 million of online orders plus AUD 6 million of walk-in sales a year.','Wrote one problem statement and split it into <b>ten business problems</b> (BP-01 to BP-10).','Traced them to <b>five root causes</b>, then set six measurable objectives and 13 KPIs. Think of it as a doctor writing down symptoms before choosing a treatment.'],
 [fig(mm(4),'Root causes to business problems','Read top to bottom. Each box on the left is a root cause (for example "no single stock record"). Each arrow leads to a problem the business sees. BP-08 (overloaded customer service) is an effect of two other problems.'),],
 stats(('10','business problems'),('6','objectives (BO-01 to BO-06)'),('13','KPIs to measure them'),('−35.7%','operating profit in FY2026')),
 'KPI baselines at this point were management claims, not measurements. They are tested in Step 2.','A',
 [('Problem statement and objectives','01_Strategic_Analysis/R360_P01_ProblemStatementAndObjectives_v1.0.md'),('Project charter','01_Strategic_Analysis/R360_P01_ProjectCharter_v1.0.md'),('CSF and KPI framework','01_Strategic_Analysis/R360_P01_CSF-KPI-Framework_v1.0.md')],
 'Next: check the claims against data.')
step(2,'Phase 02 · 18 deliverables','Investigate with data, not opinions',
 'Are the problems real, how big are they, and what causes them?',
 ['Built a synthetic but realistic year of data: <b>180,000 orders</b>, 16,413 returns, 28,612 customer contacts, 1,250 purchase requests.','Measured the KPI baselines and tested eight hypotheses (all supported). Re-priced the "leakage" (money lost to errors and delays) at <b>AUD 636,398 a year</b>.','Grouped the causes in a fishbone diagram and a five-whys chain.'],
 [fig(mm(6),'Fishbone (cause and effect)','Every box on the left is a cause, grouped by theme (people, process, technology, data, policy, environment). All arrows meet at the effect on the right: late, wrong or cancelled orders.'),
  fig(pngimg('02_Business_Investigation/figures/fig1_monthly.png'),'Monthly orders and on-time delivery','Each month of FY2026. The peak from November to January is when late and wrong orders get worse, which is why the plan avoids that freeze period.')],
 stats(('75.2%','on-time delivery (claimed 76%)'),('29.6 h','order processing (claimed 24 h)'),('58.8 h','purchase approval (claimed 48 h)'),('56.3%','satisfaction (claimed 68%)'),('AUD 636k','leakage per year, re-tested')),
 'All data is synthetic, built with relationships on purpose. It shows the method, not facts about a real retailer.','A',
 [('Findings report','02_Business_Investigation/R360_P02_FindingsReport_v1.0.md'),('Synthetic dataset','02_Business_Investigation/R360_P02_SyntheticDataset_v1.0.md'),('Fishbone and five whys','02_Business_Investigation/R360_P02_FishboneFiveWhys_v1.0.md')],
 'Next: see how the work really flows today.')
step(3,'Phase 03 · 13 deliverables','Model how work is done today and how it should be',
 'Where does the process break, and who is responsible when it does?',
 ['Mapped 12 processes and drew four <b>As-Is</b> models with the measured delays and manual steps marked in red.','Drew the <b>To-Be</b> version of each, where every change links to a root cause.','Found three places where nobody clearly owns the decision (stock check, return acceptance, refund decision) and gave each one accountable owner.'],
 [fig(asis_tobe(),'As-Is versus To-Be: online order to delivery','Read each row left to right: first the step in the journey, then what happens today (red), then what happens after the change (green). Every green box is tied to a root cause found in Step 2.',wide=True),
  more('See the formal process diagrams (As-Is and To-Be)',[fig(mm(9),'As-Is: online order to delivery','Follow the arrows down from "Pays online". Red boxes are the manual steps.'),fig(mm(21),'To-Be: online order to delivery','Same journey after the change. Green boxes are new.')])],
 stats(('12','processes inventoried'),('21 of 21','activities serve a problem'),('3','ownership gaps closed'),('8','quick wins that need no system')),
 'The decision tree showed the scoped platform was not yet proven the best option. That became the question for Step 5.','A',
 [('As-Is process models','03_Process_Modelling/R360_P03_AsIsProcessModels_v1.0.md'),('To-Be process models','03_Process_Modelling/R360_P03_ToBeProcessModels_v1.0.md'),('Process improvement report','03_Process_Modelling/R360_P03_ProcessImprovementReport_v1.0.md')],
 'Next: describe the data and the system behind the process.')
step(4,'Phase 04 · 14 deliverables','Model the data and the system boundary',
 'What information does the business hold, who sends it where, and what states can an order be in?',
 ['Drew a <b>context diagram</b>: Retail360 platform in the middle, everyone who exchanges information with it around it.','Built a logical data model of <b>22 entities and 152 attributes</b> with a data dictionary and validation rules.','Drew life-cycle (state) diagrams for orders, returns, purchase requests and exceptions, so the rules have something to attach to.'],
 [fig(mm(33),'System context diagram','The circle is the platform. Each box around it is a person or system. Arrows show what flows in and out, with the label on the arrow. Anything not in the picture is out of scope.',wide=True),
  fig(mm(35),'Customer order life cycle','An order moves from top to bottom. A short pick sends the order back to PAID with an exception raised so stock can be reassigned. A cancelled order ends the flow. Each arrow label is the event that moves it.')],
 stats(('22','entities'),('152','attributes'),('4','life-cycle diagrams'),('16','use cases')),
 'These are designs. No database exists yet; Step 8 turns them into a schema.','D',
 [('Context diagram','04_Data_System_Modelling/R360_P04_SystemContextDiagram_v1.0.md'),('Logical ERD','04_Data_System_Modelling/R360_P04_LogicalERD_v1.0.md'),('State diagrams','04_Data_System_Modelling/R360_P04_UMLStateDiagrams_v1.0.md'),('Data dictionary','04_Data_System_Modelling/R360_P04_DataDictionary_v1.0.md')],
 'Next: is it worth the money?')
step(5,'Phase 05 · 13 deliverables','Build the business case',
 'Which option is worth doing, and how much money and risk is involved?',
 ['Compared options: do nothing, light fix (OPT-01), a scoped platform build (OPT-02/03) and a packaged system.','Mapped capabilities and where the gaps are, assessed risks and the organisation\'s readiness.','Recommended a <b>staged route</b>: do OPT-01 now (AUD 20,000), build OPT-02 (AUD 120,000) only after an evidence check.'],
 [fig(mm(40),'Business capability map','Each box is something the business must be able to do. Colour shows the size of the gap between today and the target: red is the largest gap, green is the smallest. Red boxes get attention first.'),
  fig(pngimg('12_Evaluation_Closure/figures/R360_P12_BreakEven_v1.0.png'),'How much leakage must be recovered to break even (simulated, from Step 12)','Horizontal axis: the share of the leakage the project recovers. Vertical axis: the chance the 3-year value is positive. The dashed line marks break-even at 19.1%: below it almost no simulated run makes money, above it most do.')],
 stats(('AUD 54,467','3-year value of the staged route (base case)'),('−AUD 247k','scoped platform build'),('AUD 200k','committed of a 450k envelope')),
 'The recovery shares are assumptions. Staging exists so the second payment waits for real evidence.','A',
 [('Full business case','05_Business_Case/R360_P05_FullBusinessCase_v1.0.md'),('Decision record','05_Business_Case/R360_P05_BusinessCaseDecisionRecord_v1.0.md'),('Capability map','05_Business_Case/R360_P05_BusinessCapabilityMap_v1.0.md')],
 'Next: turn the chosen scope into requirements.')
step(6,'Phase 06 · 18 deliverables','Turn the need into testable requirements',
 'What exactly must the solution do, in what order of importance, and how will we know it does?',
 ['Wrote <b>80 requirements</b> (12 business, 46 functional, 6 transition, 16 non-functional) and 22 business rules.','Split them into 10 epics and 46 user stories with 81 acceptance scenarios, then ranked them Must, Should, Could, Won\'t.','Built a traceability matrix so every requirement links back to a problem and forward to a test.'],
 [fig(thread(),'The golden thread (one real example)','Read left to right. A business problem becomes an objective, a measure, a requirement, a test and finally evidence. If any link is missing the matrix shows it, so nothing is built without a reason.',wide=True),
  fig(moscow(),'Requirements ranked by priority','Each bar is one type of requirement. Blue is Must, green Should, yellow Could, grey Won\'t. A long blue bar means most of that type is essential.')],
 stats(('80','requirements'),('22','business rules'),('46','user stories'),('81','acceptance scenarios'),('72%','of effort is Must')),
 'Stakeholder statements and sign-offs are role-played. Story points and velocity are the author\'s assumptions.','A',
 [('Requirements catalogue','06_Requirements/R360_P06_RequirementsCatalog_v1.0.xlsx'),('MoSCoW matrix','06_Requirements/R360_P06_MoSCoWPrioritizationMatrix_v1.0.md'),('Traceability matrix (final)','12_Evaluation_Closure/R360_P12_FinalRTM_v1.0.xlsx')],
 'Next: plan how to deliver it.')
step(7,'Phase 07 · 17 deliverables','Plan the delivery and governance',
 'Who decides what, when does each piece ship, and what could go wrong?',
 ['Compared delivery approaches and chose a hybrid (planned gates plus agile sprints).','Built the roadmap, release plan and ten sprint backlogs around public holidays and a peak-season change freeze.','Opened the risk register and RAID log, set up quality registers and the gate reviews.'],
 [fig(svgimg('07_Planning/R360_P07_ProjectRoadmap_v1.0.svg'),'Project roadmap (Gantt chart)','Time runs left to right. Each bar is a block of work; diamonds are decision gates. The red band is the peak-trading freeze when no change goes live.',wide=True)],
 stats(('Hybrid','delivery approach'),('10','sprints planned'),('7','gates G0 to G7'),('17 Nov–31 Jan','change freeze')),
 'Gate dates moved several times as earlier phases ran long; the roadmap shows the re-baselined dates.','A',
 [('Project roadmap','07_Planning/R360_P07_ProjectRoadmap_v1.0.md'),('Risk register','07_Planning/R360_P07_RiskRegister_v1.0.xlsx'),('RAID log','07_Planning/R360_P07_RAIDLog_v1.0.xlsx')],
 'Next: design the solution.')
step(8,'Phase 08 · 12 deliverables','Design the solution on Power Platform',
 'What would the system look like, who can do what in it, and does it feel right to use?',
 ['Designed the architecture and a <b>21-table Dataverse schema</b> (141 columns), 13 security roles and 12 connectors.','Built clickable HTML mock-ups of the model-driven app and the canvas app and walked through them (simulated).','The walk-through found three defects, for example a store associate could release orders. All fixed in the design.'],
 [fig(svgimg('08_Design/R360_P08_SolutionArchitecture_v1.0.svg'),'Solution architecture','Four layers. Users work in the apps on the left; flows in the middle apply the business rules; data sits in Dataverse at the top right; integrations to finance, web and identity are at the bottom right. Arrows show who talks to whom.',wide=True),
  fig(jpg('/tmp/shots/md.jpg'),'Mock-up: model-driven app (Operations)','Screenshot of the HTML mock-up. The left menu is the sitemap; the table is the orders view a warehouse supervisor would see. Menu items greyed out are hidden from this role.'),
  fig(jpg('/tmp/shots/cv.jpg'),'Mock-up: canvas app (Floor)','The simple screen for staff on the shop floor: look up stock by product and site. Green numbers are available stock, red is none.')],
 stats(('21','Dataverse tables'),('13','security roles'),('252','permission rows'),('12','connectors'),('3','design defects fixed')),
 'These are HTML mock-ups, not a built app. No tenant exists.','D',
 [('Solution architecture','08_Design/R360_P08_SolutionArchitectureDocument_v1.0.md'),('Dataverse schema','08_Design/R360_P08_DataverseSchema_v1.0.xlsx'),('Security role matrix','08_Design/R360_P08_SecurityRoleMatrix_v1.0.xlsx'),('Model-driven mock-up','08_Design/R360_P08_ModelDrivenAppPrototype_v1.0.html')],
 'Next: design the automation, reports and chatbot.')
step(9,'Phase 09 · 17 deliverables','Design automation, reporting and a chatbot',
 'Which tasks can a flow do, what do managers need to see, and can the rules run on real rows?',
 ['Scored 14 automation candidates (5 in the first wave) and specified <b>17 flows</b>, including a purchase-approval flow replayed on all 1,250 requests.','Designed a 13-table Power BI star schema (484,987 fact rows) with 30 DAX measures that reproduce the Phase 02 numbers.','Designed a chatbot for Stage 2 only. Replayed the rules on the data to see what they would have caught.'],
 [fig(svgimg('09_Automation_BI/R360_P09_BusinessProcessFlow_v1.0.svg'),'Order process flow with stage rules','The stages an order passes (placed, paid, released, picked, dispatched, delivered). Text on each arrow is the rule that must be true to move on, for example RULE-01 means stock must be available.'),
  fig(jpg('/tmp/shots/bi.jpg'),'Mock-up: Power BI report','HTML imitation of the management report. Each card is a KPI calculated from the dataset; red numbers are below target.'),
  fig(svgimg('09_Automation_BI/R360_P09_PowerBIDataModel_v1.0.svg'),'Power BI data model (star schema)','Centre-bottom boxes are facts (orders, returns, contacts). Boxes on top are dimensions (date, site, channel). Lines show how facts connect to dimensions so any chart can be sliced by site or month.')],
 stats(('17','flow specifications'),('30','DAX measures'),('31%','refunds had no standard check (5,128 of 16,413)'),('89%','approvals slower than proposed limits')),
 'These are replays on synthetic data, not a live automation. Steering has to decide whether the approval limits are realistic.','D',
 [('Automation assessment','09_Automation_BI/R360_P09_AutomationOpportunityAssessment_v1.0.md'),('Approval workflow','09_Automation_BI/R360_P09_ApprovalWorkflow_v1.0.md'),('Power BI report','09_Automation_BI/R360_P09_PowerBIReport_v1.0.html'),('Chatbot prototype','09_Automation_BI/R360_P09_ChatbotPrototype_v1.0.html')],
 'Next: test it.')
step(10,'Phase 10 · 17 deliverables','Test it and be honest about what passed',
 'Does what exists work, and what has not been proven yet?',
 ['Wrote a master test plan and <b>146 test cases</b> (104 functional, 21 non-functional, 21 integration).','Ran 81 of them on the mock-up, the rule functions and the data, with screenshots and file hashes as evidence.','Logged 17 defects and wrote the UAT plan and scripts. UAT itself was <b>not held</b>, so the sign-off record is blank.'],
 [fig(funnel(),'Test funnel','Top bar is everything designed. Each lower bar is a subset. Green is passed, red failed. Grey and yellow boxes are the cases that gave no evidence, and they are shown, not hidden.'),
  fig(svgimg('10_Testing_UAT/R360_P10_DefectDensity_v1.0.svg'),'Defect density','Bars show where defects clustered. A tall bar means that area needs more fixing before it can be trusted.')],
 stats(('146','cases designed'),('63 / 18','passed / failed'),('60','not run'),('17','defects (10 open)')),
 'A pass here means the mock-up or rule works. It is not evidence that a built system works.','A',
 [('Master test plan','10_Testing_UAT/R360_P10_MasterTestPlan_v1.0.md'),('Defect register','10_Testing_UAT/R360_P10_DefectRegister_v1.0.xlsx'),('Test summary report','10_Testing_UAT/R360_P10_TestSummaryReport_v1.0.md')],
 'Next: plan the go-live.')
step(11,'Phase 11 · 13 deliverables','Plan the go-live and the move to operations',
 'How would the business switch over safely, and is it ready?',
 ['Scored four deployment approaches on seven criteria; <b>phased</b> won in all 5,000 random re-weightings.','Wrote the cutover runbook, rollback plan, support and training plans, seven user manuals and a 38-item readiness checklist.','Rehearsed the data load once on synthetic files. It found six required fields with no source.'],
 [fig(waves(),'Go-live timeline','Left to right: the go/no-go gate, a small pilot at three sites, three waves, hypercare (extra support), then project closure. Red dots are decisions; blue dots are rollout steps.',wide=True)],
 stats(('Phased','chosen approach'),('2 of 38','readiness items met'),('0 of 5','G6 conditions met'),('6','fields with no data source')),
 'No go/no-go meeting was held and nothing is signed. These are plans and one rehearsal.','D',
 [('Go-live plan','11_Deployment/R360_P11_GoLivePlan_v1.0.md'),('Readiness checklist','11_Deployment/R360_P11_DeploymentReadinessChecklist_v1.0.xlsx'),('Data migration plan','11_Deployment/R360_P11_DataMigrationPlan_v1.0.md')],
 'Next: measure the benefits and close.')
step(12,'Phase 12 · 12 deliverables','Evaluate the benefits and close the project',
 'Did it pay off, how will we keep improving it, and what did we learn?',
 ['Ran a <b>20,000-draw simulation</b> of the benefits and a KPI evaluation dashboard with bands (ahead, on plan, behind).','Wrote the maintenance plan, a draft service level agreement, a 39-item improvement backlog and 22 lessons learned.','Finished the traceability matrix (68 requirements) and a closure report that says plainly: documented and designed, not delivered.'],
 [fig(pngimg('12_Evaluation_Closure/figures/R360_P12_KPIGapClosed_v1.0.png'),'Share of each KPI gap closed in year one (simulated)','Each row is one KPI. The blue bar is the 10th to 90th percentile of simulated outcomes and the dark line is the median. The dashed red line on the right is the full target (100% of the gap closed). Every bar sits far from it, so the dashboard grades progress in bands rather than pass or fail.'),
  fig(pngimg('12_Evaluation_Closure/figures/R360_P12_CumulativeCash_v1.0.png'),'Cumulative cash over three years (simulated)','The shaded band covers the 10th to 90th percentile of simulated outcomes and the dark line is the median. Everything starts below zero (the build cost); the median crosses zero during year three, and the lower edge of the band stays below zero.')],
 stats(('AUD 35.7k','mean 3-year value (simulated)'),('64.4%','runs with positive value'),('19.1%','recovery needed to break even'),('62 of 68','requirements trace to a problem')),
 'Every number here is simulated from stated assumptions. It is not a business outcome. Closure is conditional and not signed.','S',
 [('Benefits report','12_Evaluation_Closure/R360_P12_BenefitsRealisationReport_v1.0.md'),('Lessons learned','12_Evaluation_Closure/R360_P12_LessonsLearnedRegister_v1.0.md'),('Closure report','12_Evaluation_Closure/R360_P12_ProjectClosureReport_v1.0.md')],
 'Finally: explore the data yourself.')

# ---- assemble
dash=open(OUT+'R360_Dashboard_Web_v1.1.html').read()
nav=''.join(f'<a href="#s{s["n"]}" data-n="{s["n"]}"><span>{s["n"]:02d}</span>{s["title"]}</a>' for s in steps)
body=''
for s in steps:
    body+=f'''<section class="step" id="s{s["n"]}"><div class="stephead"><div class="num">{s["n"]:02d}</div><div><div class="eyebrow">STEP {s["n"]} OF 12 · {s["phase"]} {tag(s["ev"])}</div><h2>{s["title"]}</h2></div></div>
<div class="q"><b>The question this step answers</b><p>{s["q"]}</p></div>
<div class="cols"><div><h3>What I did</h3><ol>{''.join(f'<li>{x}</li>' for x in s["did"])}</ol></div><div><h3>What it showed</h3>{s["shows"]}<p class="limit"><b>Limit.</b> {s["limit"]}</p></div></div>
{''.join(s["figs"])}{s["dl"] and docs(*s["dl"])}<div class="next">{s["nxt"]} ↓</div></section>'''
page=f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Retail360 — the project in 12 steps</title>
<style>
:root{{--ink:#1f2937;--mut:#5b6b7f;--navy:#12294a;--b:#1f4e79;--acc:#2e75b6;--bg:#f3f6fa}}
*{{box-sizing:border-box}}html{{scroll-behavior:smooth;scroll-padding-top:12px}}body{{margin:0;font-family:Inter,system-ui,Segoe UI,Arial,sans-serif;color:var(--ink);background:var(--bg);line-height:1.55}}
.hero{{background:linear-gradient(135deg,#0c1d38,#1f4e79);color:#fff;padding:56px 24px 48px}}.hero .in{{max-width:1180px;margin:auto}}.hero h1{{font-size:clamp(30px,5vw,52px);line-height:1.1;margin:8px 0 14px}}.hero p{{max-width:760px;font-size:18px;opacity:.92;margin:0 0 10px}}.kick{{letter-spacing:.14em;font-size:12px;opacity:.7}}
.pills{{display:flex;gap:10px;flex-wrap:wrap;margin-top:22px}}.pill{{background:rgba(255,255,255,.12);border:1px solid rgba(255,255,255,.25);border-radius:999px;padding:6px 14px;font-size:13px}}
.layout{{max-width:1280px;margin:auto;display:grid;grid-template-columns:260px 1fr;gap:28px;padding:24px}}
aside{{position:sticky;top:16px;align-self:start;max-height:calc(100vh - 32px);overflow:auto}}aside .t{{font-size:12px;color:var(--mut);letter-spacing:.1em;margin:0 0 8px}}
aside a{{display:flex;gap:10px;align-items:baseline;padding:7px 10px;border-radius:8px;text-decoration:none;color:var(--ink);font-size:13.5px}}aside a span{{font-weight:700;color:var(--acc);font-size:12px;min-width:20px}}aside a.on{{background:#fff;box-shadow:0 1px 3px rgba(0,0,0,.1);font-weight:600}}
.panel{{background:#fff;border-radius:14px;padding:22px 24px;box-shadow:0 1px 3px rgba(0,0,0,.08);margin-bottom:22px}}
.how{{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:14px}}.how div{{background:var(--bg);border-radius:10px;padding:12px 14px;font-size:14px}}.how b{{display:block;color:var(--b);margin-bottom:2px}}
.step{{background:#fff;border-radius:16px;padding:26px 28px 22px;box-shadow:0 1px 3px rgba(0,0,0,.08);margin-bottom:26px}}
.stephead{{display:flex;gap:18px;align-items:center;margin-bottom:14px}}.num{{font-size:52px;font-weight:800;color:#c9d9ea;line-height:1}}.eyebrow{{font-size:12px;letter-spacing:.08em;color:var(--mut);display:flex;gap:10px;align-items:center;flex-wrap:wrap}}
h2{{margin:4px 0 0;font-size:clamp(22px,3vw,30px);color:var(--navy)}}h3{{font-size:15px;margin:0 0 8px;color:var(--b)}}
.tag{{color:#fff;border-radius:10px;padding:2px 10px;font-size:11px;letter-spacing:0;font-weight:600}}
.q{{background:#eef5fc;border-left:4px solid var(--acc);border-radius:8px;padding:10px 16px;margin-bottom:18px}}.q b{{font-size:12px;letter-spacing:.06em;color:var(--b);text-transform:uppercase}}.q p{{margin:4px 0 0;font-size:18px;font-weight:600;color:var(--navy)}}
.cols{{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:26px;margin-bottom:18px}}.cols ol{{margin:0;padding-left:20px}}.cols li{{margin-bottom:8px}}
.stats{{display:grid;grid-template-columns:repeat(auto-fit,minmax(120px,1fr));gap:10px}}.stat{{background:var(--bg);border-radius:10px;padding:10px 12px}}.stat .n{{font-size:21px;font-weight:800;color:var(--b)}}.stat .l{{font-size:12px;color:var(--mut);line-height:1.3}}
.limit{{font-size:13px;color:#7a4b00;background:#fff7e6;border-radius:8px;padding:8px 12px;margin:12px 0 0}}
.fig{{margin:16px 0;border:1px solid #dbe4ee;border-radius:12px;overflow:hidden;background:#fff}}.figtitle{{background:var(--b);color:#fff;font-size:12.5px;font-weight:600;padding:7px 14px;letter-spacing:.03em}}
.figbody{{padding:10px;cursor:zoom-in;display:flex;justify-content:center;align-items:flex-start}}.figbody svg,.figbody img{{max-width:100%;height:auto}}.fig.wide .figbody svg,.fig.wide .figbody img{{width:100%}}details.more{{margin:14px 0}}details.more summary{{cursor:pointer;font-weight:600;color:var(--b);padding:8px 0}}
figcaption{{font-size:13.5px;padding:10px 14px;background:#fafbfd;border-top:1px solid #e6edf4;color:#374151}}.zoomhint{{color:var(--acc);font-weight:600}}
.docs{{display:flex;flex-wrap:wrap;gap:8px;align-items:center;font-size:13px;margin-top:8px}}.docs span{{color:var(--mut)}}.docs a{{color:var(--b);border:1px solid #cbd8e6;border-radius:999px;padding:4px 12px;text-decoration:none}}.docs a:hover{{background:#eef5fc}}
.next{{margin-top:16px;text-align:center;font-weight:700;color:var(--acc);font-size:15px}}
#explore{{scroll-margin-top:12px}}iframe{{width:100%;height:1150px;border:0;border-radius:12px;background:var(--bg)}}
.warnbox{{background:#fff7e6;border-left:4px solid #ed7d31;padding:14px 18px;border-radius:8px}}.warnbox li{{margin-bottom:6px}}
#ov{{position:fixed;inset:0;background:rgba(10,20,40,.88);display:none;z-index:50;overflow:auto;padding:30px}}#ov.on{{display:block}}#ov .c{{background:#fff;border-radius:12px;padding:16px;width:max-content;max-width:none;margin:auto;min-width:min(1200px,92vw)}}#ov svg,#ov img{{width:1500px;max-width:none;height:auto;display:block;margin:auto}}#ov .x{{position:fixed;top:12px;right:18px;color:#fff;font-size:30px;cursor:pointer;z-index:51;background:none;border:0}}
footer{{text-align:center;color:var(--mut);font-size:12.5px;padding:26px 16px 40px}}
@media(max-width:900px){{.layout{{grid-template-columns:1fr;padding:14px}}aside{{position:static;max-height:none}}aside nav{{display:flex;gap:6px;overflow:auto}}aside a{{white-space:nowrap}}.cols{{grid-template-columns:1fr}}.step{{padding:18px}}}}
</style></head><body>
<header class="hero"><div class="in"><div class="kick">FICTIONAL CASE STUDY · BUSINESS ANALYST PORTFOLIO · CEDRIC TRAN</div><h1>Retail360: one project, told in 12 steps</h1>
<p>A retailer loses money because its stock, orders and returns are handled by hand. This page walks through how a business analyst goes from that complaint to a tested design, a business case and a closure report, one step at a time.</p>
<p>Read from top to bottom. Each step answers one question, shows what was done, draws a model of it, and hands over to the next step.</p>
<div class="pills"><span class="pill">12 phases</span><span class="pill">174 deliverables</span><span class="pill">180,000 synthetic orders</span><span class="pill">Nothing built or signed: designs, mock-ups and simulations</span></div></div></header>
<div class="layout"><aside><div class="t">THE 12 STEPS</div><nav>{nav}<a href="#explore" data-n="13"><span>★</span>Explore the data</a><a href="#honest" data-n="14"><span>!</span>What is real</a></nav></aside>
<main>
<div class="panel" id="how"><h3>How to read this page</h3><div class="how"><div><b>Question</b>The plain-language question each step answers.</div><div><b>What I did</b>The work, in three lines.</div><div><b>Model</b>A diagram or chart. Click it to enlarge. The caption tells you how to read it.</div><div><b>Label</b><span class="tag" style="background:#548235">Actual</span> <span class="tag" style="background:#BF9000">Simulated</span> <span class="tag" style="background:#7030A0">Design only</span></div></div>
<p style="margin:14px 0 0;font-size:14px"><b>The golden thread.</b> Every requirement can be followed from a business problem to a measured fact. Step 6 shows one example in full.</p></div>
{body}
<section class="step" id="explore"><div class="stephead"><div class="num">★</div><div><div class="eyebrow">TRY IT YOURSELF</div><h2>Explore the data behind the story</h2></div></div><div class="q"><b>What you can do here</b><p>Filter the 180,000 orders by channel, state and category, check the KPIs against targets, and slide the benefit assumption.</p></div>
<iframe title="Retail360 interactive dashboard" srcdoc="{html.escape(dash,quote=True)}"></iframe>
<div class="docs"><span>Also in the package:</span><a href="R360_Analytics_Workbook_v1.0.xlsx">Excel workbook with pivot tables</a><a href="datasets/orders.csv">orders.csv</a></div></section>
<section class="panel" id="honest"><h3>What is real and what is not</h3><ul class="warnbox"><li><b>Real work:</b> the analysis, models, requirements, test cases, plans and the reproducible calculations on the data.</li><li><b>Synthetic:</b> every number comes from invented data; no real company exists.</li><li><b>Simulated or role-played:</b> interviews, stakeholder statements, approvals and all benefits after go-live.</li><li><b>Not done:</b> no system was built, user acceptance testing was not held, no go/no-go meeting happened and nothing was signed. The closure report says "documented and designed, not delivered".</li></ul></section>
</main></div>
<div id="ov"><button class="x" aria-label="Close">×</button><div class="c" id="ovc"></div></div>
<footer><b>Fictional case study.</b> Retail360 is an invented retailer. All figures are synthetic and every result after go-live is simulated. AI use: see README, “How AI was used”.</footer>
<script>
const ov=document.getElementById('ov'),ovc=document.getElementById('ovc');
document.querySelectorAll('.figbody').forEach(f=>{{const open=()=>{{ovc.innerHTML=f.innerHTML;ov.classList.add('on');ov.scrollTop=0}};f.onclick=open;f.onkeydown=e=>{{if(e.key==='Enter')open()}}}});
ov.onclick=e=>{{if(e.target===ov||e.target.className==='x')ov.classList.remove('on')}};document.addEventListener('keydown',e=>{{if(e.key==='Escape')ov.classList.remove('on')}});
const links=[...document.querySelectorAll('aside a')];const secs=links.map(a=>document.querySelector(a.getAttribute('href')));
const io=new IntersectionObserver(es=>es.forEach(e=>{{if(e.isIntersecting){{links.forEach(l=>l.classList.toggle('on',l.getAttribute('href')==='#'+e.target.id))}}}}),{{rootMargin:'-20% 0px -70% 0px'}});secs.forEach(s=>s&&io.observe(s));
</script></body></html>'''
open(OUT+'R360_Project_Walkthrough_v1.0.html','w').write(page); print(len(page)//1024,'KB')
