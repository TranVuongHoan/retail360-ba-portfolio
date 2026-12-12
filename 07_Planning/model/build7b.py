from p7data import *
import json
from openpyxl.styles import Font,PatternFill,Alignment
from openpyxl.utils import get_column_letter
from openpyxl.formatting.rule import CellIsRule
mc=json.load(open('mc_schedule.json'))
HF=PatternFill('solid',fgColor='1F3864')
# ---------- D07.05 SDLC
crit=[('Requirements stability',15,'Rules and thresholds are still proposals; stories will be refined'),('Fixed budget and staged funds',10,'Gates tied to money (DEC-02, DEC-08)'),('User involvement and adoption',15,'RSK-01 is the top risk; co-design needed'),('Early evidence and risk containment',15,'Evidence check at 9 Nov; pilot before rollout'),('Freeze and peak trading limits',10,'No live change 17 Nov to 31 Jan'),('Team size and low-code skills',10,'Four partner staff, Power Platform style'),('Control and documentation needs',10,'Audit trail, privacy, gates, finance oversight'),('Time to first working increment',15,'Cash cover is 20.3 days; early value matters')]
appr=[('Waterfall',[2,4,2,2,3,3,5,1]),('V-model',[2,4,2,3,3,3,5,1]),('Iterative / Spiral',[4,3,4,4,3,3,3,3]),('Scrum (agile)',[5,2,5,4,4,4,2,5]),('Kanban',[4,2,4,3,4,4,2,4]),('XP',[5,2,4,4,3,2,2,4]),('FDD',[4,3,3,3,3,3,3,3]),('DSDM',[5,4,5,4,4,3,4,4]),('RAD / JAD / end-user computing',[4,2,4,3,3,4,1,5]),('Hybrid: gated plan, Scrum build',[5,4,5,5,5,4,4,5])]
wb=openpyxl.Workbook();ws=wb.active;ws.title='Scoring'
ws.append(['Approach']+[c[0] for c in crit]+['Weighted score (of 5)','Rank'])
ws.append(['Weight (%)']+[c[1] for c in crit]+[f'=SUM(B2:{get_column_letter(1+len(crit))}2)',''])
for c in ws[1]:c.fill=HF;c.font=Font(bold=True,color='FFFFFF');c.alignment=Alignment(wrap_text=True,vertical='top')
L=get_column_letter(1+len(crit))
for i,(a,sc) in enumerate(appr,3):
    ws.append([a]+sc+[f'=SUMPRODUCT(B{i}:{L}{i},$B$2:${L}$2)/100',f'=RANK({get_column_letter(2+len(crit))}{i},${get_column_letter(2+len(crit))}$3:${get_column_letter(2+len(crit))}${2+len(appr)})'])
ws.column_dimensions['A'].width=34
for i in range(2,len(crit)+4):ws.column_dimensions[get_column_letter(i)].width=14
# sensitivity
ss=wb.create_sheet('Sensitivity')
ss.append(['Approach','Equal weights','Control-heavy weights','Agile-heavy weights'])
for c in ss[1]:c.fill=HF;c.font=Font(bold=True,color='FFFFFF')
ss['F1']='Weight sets (%)';
wsets={'Equal':[12.5]*8,'Control-heavy':[5,20,5,5,10,5,35,15],'Agile-heavy':[25,5,20,15,5,5,0,25]}
ss['F2']='Criterion';ss['G2']='Equal';ss['H2']='Control-heavy';ss['I2']='Agile-heavy'
for j,c in enumerate(crit):
    ss.cell(3+j,6,c[0]);ss.cell(3+j,7,wsets['Equal'][j]);ss.cell(3+j,8,wsets['Control-heavy'][j]);ss.cell(3+j,9,wsets['Agile-heavy'][j])
ss.cell(11,6,'Sum');
for k,col in enumerate('GHI'):ss.cell(11,7+k,f'=SUM({col}3:{col}10)')
for i,(a,sc) in enumerate(appr,2):
    ss.cell(i,1,a)
    for k,col in enumerate('GHI'):
        ss.cell(i,2+k,'=SUMPRODUCT(Scoring!B%d:%s%d,TRANSPOSE($%s$3:$%s$10))/100'%(i+1,L,i+1,col,col))
ss.column_dimensions['A'].width=34;ss.column_dimensions['F'].width=34
wb.save('/tmp/sdlc_raw.xlsx')
# compute in python for text (and avoid TRANSPOSE array issue by writing values with python for sensitivity)
def score(sc,wts):return sum(a*b for a,b in zip(sc,wts))/sum(wts)
base=[c[1] for c in crit]
res={a:(score(sc,base),score(sc,wsets['Equal']),score(sc,wsets['Control-heavy']),score(sc,wsets['Agile-heavy'])) for a,sc in appr}
for i,(a,sc) in enumerate(appr,2):
    for k in range(3):ss.cell(i,2+k,round(res[a][1+k],2))
ss.cell(14,1,'Sensitivity values are computed in Python from the same scores (workbook values, not formulas) because array formulas are fragile across tools. The main weighted score on the Scoring sheet is a live formula.')
wb.save(f'{ROOT7}/R360_P07_SDLCAssessment_v1.0.xlsx')
rk=sorted(res.items(),key=lambda x:-x[1][0])
t=head('SDLCDeliveryApproachAssessment','SDLC and Delivery Approach Assessment','D07.05','Ch 23 SDLC · Waterfall · V-model · Iterative/Spiral · Agile · Hybrid · JAD/RAD/EUD · Ch 24 Agile Manifesto · XP, FDD, DSDM')
t+="> The scores are my judgement, made after DEC-01 (hybrid) was already chosen at initiation. That is a risk of confirmation bias, so the assessment is tested with two opposite weight sets. The workbook is `R360_P07_SDLCAssessment_v1.0.xlsx`.\n\n## 1. Criteria and weights\n"
t+=tbl(['Criterion','Weight %','Why it matters here'],crit)
t+="\n## 2. Approaches compared\n"
t+=tbl(['Approach','Idea','Fits this project when','Weak here because'],[('Waterfall','Phases in sequence, sign-off at each','Requirements fixed, heavy control','Rules still change; value arrives at the end'),('V-model','Each build phase paired with a test phase','Safety or audit-critical systems','Same as waterfall; little early evidence'),('Iterative / Spiral','Repeat cycles with risk review','Large uncertain builds','Heavy for a four-person team'),('Scrum','Two-week sprints, roles, ceremonies, backlog','Changing needs, frequent feedback','Weak on gates, funding control and audit'),('Kanban','Continuous flow with WIP limits','Support and small changes','No time-box; poor fit for staged funding'),('XP','Pairing, test-first, small releases','Engineering-heavy builds','Low-code context; skills not present'),('FDD','Feature-driven, model-first','Large teams on big models','Overhead beyond the project size'),('DSDM','Time-boxed, MoSCoW, business-led governance','Fixed time and cost, flexible scope','Close to the chosen hybrid; heavier process'),('RAD / JAD / end-user computing','Workshops and fast prototypes; users build','Small tools for one team','Weak control and audit; we need access and audit trail'),('Hybrid','Gates and funding in plan-driven form; Scrum sprints for build','Fixed money and window, evolving detail','Needs two kinds of discipline')])
t+="\n## 3. Result\n"
t+=tbl(['Rank','Approach','Weighted score (of 5)','Equal weights','Control-heavy','Agile-heavy'],[(i+1,a,round(v[0],2),round(v[1],2),round(v[2],2),round(v[3],2)) for i,(a,v) in enumerate(rk)])
top_c=max(res.items(),key=lambda x:x[1][2])[0];top_a=max(res.items(),key=lambda x:x[1][3])[0]
t+=f"\nThe hybrid is first on the base weights. Under control-heavy weights the first place is **{top_c}**; under agile-heavy weights it is **{top_a}**. {'The hybrid stays first on all three sets, but the margin narrows when control is weighted heavily.' if top_c==top_a=='Hybrid: gated plan, Scrum build' else 'The choice therefore depends on weights; the hybrid is chosen because it is the only approach that scores 4 or more on both control and agility criteria.'}\n\n## 4. Decision (confirms DEC-01)\nThe hybrid stands: charter gates and staged funds stay (plan-driven); build is Scrum in two-week sprints; support and OPT-01 follow-up use a Kanban board (D07.14). DSDM ideas are borrowed: MoSCoW priority and a fixed time-box with variable scope. XP, FDD and RAD/JAD/EUD are not used.\n\n## 5. Agile Manifesto in practice\n"
t+=tbl(['Manifesto value','What we do'],[('Individuals and interactions over processes and tools','Champions and process owners are part of refinement and reviews'),('Working software over comprehensive documentation','Documentation is light after the baseline; each sprint gives a working increment'),('Customer collaboration over contract negotiation','Product Owner and head-office users accept stories; partner contract is paid by the Definition of Done'),('Responding to change over following a plan','Sprints re-order the backlog; scope can move, dates and money cannot without a change request')])
t+="\n## 6. Agile lifecycle used\nEnvisioning (P01 to P05) → roadmap and release planning (P07) → sprint cycles with planning, daily scrum, review and retrospective (D07.15) → release to pilot and rollout (P11) → benefits review (P12). Increments are listed in D07.03 and D07.10.\n\n## 7. Limits\nScores are not data. No team has worked together yet. The assessment would change if the partner is unfamiliar with Scrum, in which case more coaching time (not budgeted) is needed.\n"
w('R360_P07_SDLCDeliveryApproachAssessment_v1.0.md',t)
print({a:round(v[0],2) for a,v in res.items()})

# ---------- D07.06 Risk Management Plan
t=head('RiskManagementPlan','Risk Management Plan','D07.06','Ch 21 ISO 31000 principles · Risk identification techniques · Ch 22 Qualitative and quantitative analysis')
t+="## 1. Principles (ISO 31000) applied\n"
t+=tbl(['Principle','How it shows up here'],[('Integrated','Risk is a standing item in the weekly Project Control Group and every gate pack'),('Structured and comprehensive','One register (D07.07), one scale, one owner per risk'),('Customised','Scales use the project: cash cover of 20.3 days and AUD 450,000 envelope'),('Inclusive','Owners are the stakeholders who can act (ST-xx), not only the PM'),('Dynamic','Reviewed weekly; re-scored after each sprint review and at each gate'),('Best available information','Scores cite evidence or are marked as judgement; Monte Carlo used where inputs exist'),('Human and cultural factors','Adoption and capacity risks are scored with the D7 culture measures'),('Continual improvement','Retrospective actions feed the register')])
t+="\n## 2. Risk appetite\nThe business has 20.3 days of cash cover. **Low appetite** for any risk that could add cost beyond the contingency or touch customer data. **Medium appetite** for delay that stays inside the extended window. Any risk scored High after treatment goes to Steering.\n\n## 3. Scales\n**Likelihood:** 1 rare (below 10%), 2 unlikely (10 to 30%), 3 possible (30 to 50%), 4 likely (50 to 80%), 5 almost certain (above 80%) over the project. **Impact:** 1 negligible, 2 minor (under 5 working days or AUD 5,000), 3 moderate (under 15 working days or AUD 20,000), 4 major (gate date or stage budget changes, or a Steering decision), 5 severe (project stops, or a customer data breach). Score = likelihood × impact. **High 15 or more, Medium 9 to 14, Low 8 or less** (same as D05.10).\n\n## 4. Process\n"
t+=tbl(['Step','What','Who','Output'],[('Identify','Three techniques below','Everyone; BA facilitates','Candidate risks'),('Analyse','Score likelihood and impact; add schedule Monte Carlo where inputs exist','BA with owner','Inherent score'),('Evaluate','Compare with appetite and thresholds','PM','Priority list'),('Treat','Choose avoid, reduce, share/transfer or retain (D07.09)','Owner','Response and trigger'),('Monitor','Weekly review; triggers; re-score','PM','Updated register'),('Communicate','Weekly status; Steering pack; heat map','PM','Reports')])
t+="\n## 5. Identification techniques used\n"
t+=tbl(['Technique','How it was applied','Risks found'],[('Objective-based','Asked of each objective BO-01 to BO-06 and of the funding and window: what could stop us reaching it?','RSK-22, 25, 28'),('Scenario-based','Three scenarios walked through: evidence check fails; Easter during the pilot; a developer leaves in sprint 3','RSK-22, 24, 30'),('Common risk checking','Checked categories: scope, schedule, resource, technology, data, people, funding, requirements, benefits against a standard list','RSK-23, 26, 27, 29, 31')])
t+="\n## 6. Quantitative analysis\nPhase 05 ran a Monte Carlo of option value (D05.10). Phase 07 adds one for schedule: velocity per full sprint is drawn from a triangular distribution 12 / 20 / 24 points (an **assumption**; no team history), 10,000 trials, seed 370, capacity scaled by working days.\n\n"
t+=tbl(['Result','Value'],[('Mean velocity',round(mc['mean_velocity'],1)),('Probability Must (126 points) is done by the end of sprint 7 (G5, 26 Feb)',f"{mc['p_must_by_s7']*100:.0f}%"),('Probability Must is done by the end of sprint 8 (G6, 12 Mar)',f"{mc['p_must_by_s8']*100:.0f}%"),('Probability Must is done by the end of sprint 9 (26 Mar)',f"{mc['p_must_by_s9']*100:.0f}%"),('Probability all 44 planned stories (173 points) are done by sprint 10 (9 Apr)',f"{mc['p_all_by_s10']*100:.0f}%")])
t+="\nRead this as: on an unproven velocity, G5 on 26 Feb is a **target, not a likely date**. Sprint 8 is the buffer and G6 on 12 Mar is the date to defend. The script is `model/mc_schedule.py`.\n\n## 7. Roles\nSponsor owns appetite; PM owns the process and register; each risk has one owner; BA keeps the analysis; Security reviews data and access risks.\n\n## 8. Triggers and thresholds\nA risk moves to Steering when its residual score is 15 or more, when it has been High for two reviews, or when its response needs a budget above AUD 20,000.\n\n## 9. Review\nWeekly (PCG), after every sprint review, at every gate. The register is closed at G7.\n"
w('R360_P07_RiskManagementPlan_v1.0.md',t)

# ---------- D07.07 Risk Register xlsx
src=openpyxl.load_workbook('/home/claude/retail360/05_Business_Case/R360_P05_RiskSimulation_v1.0.xlsx',data_only=True)['Risk-Matrix']
old=[]
for r in src.iter_rows(min_row=2,values_only=True):
    if r[0] and str(r[0]).startswith('RSK'):old.append(r)
assert len(old)==20,len(old)
rows=[]
for r in old:
    st='Open';note='From D05.10, unchanged'
    L,I,tr,rl,ri=r[3],r[4],r[7],r[8],r[9]
    if r[0]=='RSK-03':
        L,I=2,4;rl,ri=1,4;st='Re-assessed';note='Pilot is now planned after the freeze (15 Mar), so the risk shifts to RSK-25'
    rows.append((r[0],r[1],r[2],L,I,tr,rl,ri,r[12],st,note,r[13]))
for n in RISK_NEW:
    if n[0]=='RSK-21':
        rows.append((n[0],n[1],n[2],n[3],n[4],n[5],int(n[6]),int(n[7]),n[8],'Open','Raised in Phase 06',n[9]));continue
    rows.append((n[0],n[1],n[2],n[3],n[4],n[5],int(n[6]),int(n[7]),n[8],'Open','New in Phase 07',n[9]))
wb=openpyxl.Workbook();ws=wb.active;ws.title='Register'
H=['ID','Risk','Category','Likelihood','Impact','Score','Rating','Response','Residual likelihood','Residual impact','Residual score','Residual rating','Owner','Status','Note','Source']
ws.append(H)
for c in ws[1]:c.fill=HF;c.font=Font(bold=True,color='FFFFFF');c.alignment=Alignment(wrap_text=True,vertical='top')
for k,r in enumerate(rows,2):
    ws.append([r[0],r[1],r[2],r[3],r[4],f'=D{k}*E{k}',f'=IF(F{k}>=15,"High",IF(F{k}>=9,"Medium","Low"))',r[5],r[6],r[7],f'=I{k}*J{k}',f'=IF(K{k}>=15,"High",IF(K{k}>=9,"Medium","Low"))',r[8],r[9],r[10],r[11]])
n=len(rows)+1
for c,wd in zip('ABCDEFGHIJKLMNOP',[9,56,12,8,8,7,9,50,9,9,8,9,22,12,34,14]):ws.column_dimensions[c].width=wd
for row in ws.iter_rows(min_row=2):
    for c in row:c.alignment=Alignment(wrap_text=True,vertical='top')
ws.freeze_panes='C2'
red=PatternFill('solid',bgColor='F8CBAD');amb=PatternFill('solid',bgColor='FFE699');grn=PatternFill('solid',bgColor='C6E0B4')
for col in ('G','L'):
    ws.conditional_formatting.add(f'{col}2:{col}{n}',CellIsRule(operator='equal',formula=['"High"'],fill=red))
    ws.conditional_formatting.add(f'{col}2:{col}{n}',CellIsRule(operator='equal',formula=['"Medium"'],fill=amb))
    ws.conditional_formatting.add(f'{col}2:{col}{n}',CellIsRule(operator='equal',formula=['"Low"'],fill=grn))
hm=wb.create_sheet('Heatmap')
hm['A1']='Risk chart: count of risks by likelihood (rows) and impact (columns), live formulas';hm['A1'].font=Font(bold=True)
for name,(lc,ic,r0) in {'Inherent':('D','E',3),'Residual':('I','J',12)}.items():
    hm.cell(r0,1,name);
    hm.cell(r0+1,1,'L \\ I')
    for i in range(1,6):hm.cell(r0+1,1+i,i)
    for l in range(5,0,-1):
        rr=r0+2+(5-l);hm.cell(rr,1,l)
        for i in range(1,6):
            hm.cell(rr,1+i,f'=COUNTIFS(Register!${lc}$2:${lc}${n},$A{rr},Register!${ic}$2:${ic}${n},{get_column_letter(1+i)}${r0+1})')
hm.column_dimensions['A'].width=12
sm=wb.create_sheet('Summary',0)
sm['A1']='Risk Register summary (D07.07), live formulas';sm['A1'].font=Font(bold=True)
sm.append([]);sm.append(['Measure','Inherent','Residual'])
for c in sm[3]:c.fill=HF;c.font=Font(bold=True,color='FFFFFF')
for i,rt in enumerate(['High','Medium','Low']):
    sm.append([rt,f'=COUNTIF(Register!G2:G{n},"{rt}")',f'=COUNTIF(Register!L2:L{n},"{rt}")'])
sm.append(['Total',f'=SUM(B4:B6)',f'=SUM(C4:C6)'])
sm.append(['Check: total equals register rows',f'=IF(B7=COUNTA(Register!A2:A{n}),"check OK","MISMATCH")',f'=IF(C7=COUNTA(Register!A2:A{n}),"check OK","MISMATCH")'])
sm.append(['Check: residual never above inherent (count of breaches)',f'=SUMPRODUCT(--(Register!K2:K{n}>Register!F2:F{n}))',''])
sm.append(['Check: heat map total equals register rows (inherent)','=IF(SUM(Heatmap!B5:F9)=B7,"check OK","MISMATCH")',''])
sm.append(['Residual High risks to take to Steering','=C4',''])
sm.column_dimensions['A'].width=58
wb.save(f'{ROOT7}/R360_P07_RiskRegister_v1.0.xlsx')
json.dump(rows,open('riskrows.json','w'))
print(len(rows))
