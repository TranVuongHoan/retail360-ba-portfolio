import openpyxl,json
from openpyxl.styles import Font,PatternFill,Alignment
from openpyxl.formatting.rule import CellIsRule
from openpyxl.utils import get_column_letter as L
OUT='../R360_P05_RiskSimulation_v1.0.xlsx'
mc=json.load(open('results_mc.json'))
wb=openpyxl.Workbook();Y=PatternFill('solid',fgColor='FFF2CC');H=PatternFill('solid',fgColor='1F3864');HF=Font(bold=True,color='FFFFFF');B=Font(bold=True)
def hdr(ws,row,vals):
    for i,v in enumerate(vals,1):
        c=ws.cell(row,i,v);c.fill=H;c.font=HF;c.alignment=Alignment(wrap_text=True,vertical='top')
ws=wb.active;ws.title='README'
for i,t in enumerate(['D05.10 Risk Simulation and Assessment Workbook (R360_P05_RiskSimulation_v1.0)',
'Evidence type: Actual calculation on ASSUMED inputs for the matrix and simulation; the Delphi sheet is SIMULATED (role-played panel).',
'Sheets: Risk-Matrix (live scoring), Heatmap (live counts), MonteCarlo (values from model/monte_carlo.py, seed 360, 10,000 trials), Drivers (rank correlations), Delphi (two simulated rounds).',
'Likelihood and impact are 1 to 5. Score = likelihood x impact. Rating: 15 or more High, 9 to 14 Medium, 8 or less Low. Yellow cells are judgements.',
'Monte Carlo values are pasted results, not live formulas; rerun the script to change them.'],1):ws.cell(i,1,t)
ws['A1'].font=Font(bold=True,size=13);ws.column_dimensions['A'].width=140
rm=wb.create_sheet('Risk-Matrix')
hdr(rm,1,['ID','Risk','Category','Likelihood','Impact','Score','Rating','Treatment','Residual likelihood','Residual impact','Residual score','Residual rating','Owner','Source'])
R=[('RSK-01','Staff do not adopt: low change capacity (D7 2.30), 2022 memory','People',4,5,'Co-design, paid-hours training, champions per store; policy first (OPT-01) to build habit',3,4,'ST-02 Daniel Nguyen','D01.09'),
('RSK-02','Stock data too dirty to migrate','Data',4,4,'Profile (D04.04, D04.11) and cleanse before any pilot; opening count',3,3,'ST-08 Craig Mulholland','D01.09'),
('RSK-03','Slip pushes pilot into the 17 Nov to 31 Jan freeze','Schedule',3,5,'Pilot after 1 Feb; OPT-01 and OPT-02 designed to land before freeze',2,4,'ST-04 Tom Whitfield','D01.09'),
('RSK-04','Cost overrun against thin cash (20.3 days of cover)','Financial',3,5,'Staged funding; stage release tied to measured recovery',2,4,'ST-03 Priya Raman','D01.09'),
('RSK-05','Scope creep from store requests','Scope',4,3,'Change rule; Product Owner prioritises',3,3,'ST-05 Aisha Karim','D01.09'),
('RSK-06','Legacy POS offers no usable interface','Technical',3,4,'IT spike; batch fallback',3,3,'ST-12 Vikram Desai','D01.09'),
('RSK-07','Customer data or access failure','Security',2,5,'Security requirements as testable NFRs; access review',2,4,'ST-16 Marcus Oyelaran','D01.09'),
('RSK-08','Partner delivers to unclear requirements','Delivery',3,3,'Definition of ready; traceability',2,3,'ST-04 Tom Whitfield','D01.09'),
('RSK-09','Benefits not realised because baselines were wrong','Benefits',3,4,'Re-measure (done in Phase 02); no benefit from asserted figures',2,4,'ST-03 Priya Raman','D01.09'),
('RSK-10','Customer Service has no capacity to take part','People',4,3,'Relief cover before workshops and UAT',3,3,'ST-10 Sophie Kowalski','D01.09'),
('RSK-11','Key-person dependency on Warehouse Manager and IT Manager','People',3,4,'Deputies named',3,3,'ST-02 Daniel Nguyen','D01.09'),
('RSK-12','Findings read as real-world evidence','Governance',3,2,'Labels on every document',1,2,'Lead BA','D02.18'),
('RSK-13','Findings only reflect how data was constructed','Governance',3,3,'Disclosure in D02.02',2,3,'Lead BA','D02.18'),
('RSK-14','Customer Service cannot spare time for fieldwork','People',4,3,'Short sessions; cover',3,3,'ST-10 Sophie Kowalski','D02.18'),
('RSK-15','95% on-time target unreachable by internal fixes (about 84.5%)','Benefits',5,3,'Stage the target (DEC-06 proposed)',3,2,'ST-02 Daniel Nguyen','D02.18'),
('RSK-16','Hourly stock export unproven (ASM-03)','Technical',3,4,'IT proof before OPT-02 build; fallback: twice-daily export',2,3,'ST-12 Vikram Desai','D02.18'),
('RSK-17','Warehouse Manager would own four processes (concentration)','People',3,3,'Split ownership; deputy',2,3,'ST-02 Daniel Nguyen','D03.13'),
('RSK-18','Business case rests on Low-graded and labour-time leakage (38.5% of pool Low)','Benefits',4,4,'Cashable adjustment; gate on measured recovery; do not fund on L-graded lines alone',3,3,'ST-03 Priya Raman','D05.07'),
('RSK-19','No agreed owner or method for measuring benefits','Benefits',3,4,'Name benefit owners; monthly measure from KPI dataset',2,3,'ST-05 Aisha Karim','D05.11'),
('RSK-20','Policy-only changes (OPT-01) lapse without system enforcement','People',4,3,'Weekly check by site; owner per process (D03.13)',3,3,'ST-08 Craig Mulholland','D05.06')]
for i,(rid,t,cat,l,im,tr,rl,ri,ow,src) in enumerate(R,2):
    rm.cell(i,1,rid);rm.cell(i,2,t);rm.cell(i,3,cat);Y_=rm.cell(i,4,l);rm.cell(i,5,im);Y_.fill=Y;rm.cell(i,5).fill=Y
    rm.cell(i,6,f'=D{i}*E{i}');rm.cell(i,7,f'=IF(F{i}>=15,"High",IF(F{i}>=9,"Medium","Low"))')
    rm.cell(i,8,tr);rm.cell(i,9,rl).fill=Y;rm.cell(i,10,ri).fill=Y
    rm.cell(i,11,f'=I{i}*J{i}');rm.cell(i,12,f'=IF(K{i}>=15,"High",IF(K{i}>=9,"Medium","Low"))');rm.cell(i,13,ow);rm.cell(i,14,src)
n=len(R)+1
rm.cell(n+2,2,'Count High (inherent)');rm.cell(n+2,4,f'=COUNTIF(G2:G{n},"High")')
rm.cell(n+3,2,'Count High (residual)');rm.cell(n+3,4,f'=COUNTIF(L2:L{n},"High")')
rm.cell(n+4,2,'Mean score: inherent / residual');rm.cell(n+4,4,f'=AVERAGE(F2:F{n})');rm.cell(n+4,5,f'=AVERAGE(K2:K{n})')
rm.cell(n+5,2,'Check: residual never above inherent');rm.cell(n+5,4,f'=IF(SUMPRODUCT(--(K2:K{n}>F2:F{n}))=0,"OK","CHECK")')
for c,w in zip('ABCDEFGHIJKLMN',[9,60,12,10,8,8,9,60,10,10,9,10,26,9]):rm.column_dimensions[c].width=w
for col in ('G','L'):
    for txt,color in (('High','F8CBAD'),('Medium','FFE699'),('Low','C6E0B4')):
        rm.conditional_formatting.add(f'{col}2:{col}{n}',CellIsRule(operator='equal',formula=[f'"{txt}"'],fill=PatternFill('solid',bgColor=color,fgColor=color)))
hm=wb.create_sheet('Heatmap');hm['A1']='Inherent risk count by likelihood (rows) and impact (columns)';hm['A1'].font=B
hdr(hm,2,['Likelihood \\ Impact',1,2,3,4,5])
for li in range(5,0,-1):
    r=2+(6-li);hm.cell(r,1,li)
    for im in range(1,6):hm.cell(r,1+im,f"=COUNTIFS('Risk-Matrix'!$D$2:$D${n},$A{r},'Risk-Matrix'!$E$2:$E${n},{L(1+im)}$2)")
hm['A9']='Total';hm['B9']='=SUM(B3:F7)';hm['C9']=f'=IF(B9=COUNTA(\'Risk-Matrix\'!A2:A{n}),"OK: all risks placed","CHECK")'
hm['A11']='Residual risk count by likelihood (rows) and impact (columns)';hm['A11'].font=B
hdr(hm,12,['Likelihood \\ Impact',1,2,3,4,5])
for li in range(5,0,-1):
    r=12+(6-li);hm.cell(r,1,li)
    for im in range(1,6):hm.cell(r,1+im,f"=COUNTIFS('Risk-Matrix'!$I$2:$I${n},$A{r},'Risk-Matrix'!$J$2:$J${n},{L(1+im)}$12)")
hm.column_dimensions['A'].width=22
# MC
m=wb.create_sheet('MonteCarlo');m['A1']=f"Monte Carlo of 3-year NPV (AUD), {mc['n']:,} trials, seed {mc['seed']} (values pasted from model/monte_carlo.py)";m['A1'].font=B
hdr(m,2,['Option','Mean NPV','5th percentile','Median','95th percentile','P(NPV > 0), 3 years','P(NPV > 0), 5 years','Mean NPV, 5 years','P(loss over AUD 50,000)'])
names={'OPT-01':'Policy and standards only','OPT-02':'Light automation','OPT-03':'Integrated modules as scoped','OPT-04':'Packaged system'}
for i,(o,v) in enumerate([(o,mc['results'][o]) for o in names],3):
    for j,x in enumerate([f'{o} {names[o]}',v['mean'],v['p5'],v['p50'],v['p95'],v['prob_pos'],v['prob_pos5'],v['mean5'],v['prob_loss_over_50k']],1):
        c=m.cell(i,j,x)
        if j in (2,3,4,5,8):c.number_format='#,##0;[Red]-#,##0'
        if j in (6,7,9):c.number_format='0%'
m['A8']='Simulated annual cashable pool (AUD): mean / 5th / 95th percentile';m['B8']=mc['results']['pool']['mean'];m['C8']=mc['results']['pool']['p5'];m['D8']=mc['results']['pool']['p95']
for c in 'BCD':m[f'{c}8'].number_format='#,##0'
m['A10']='Uncertain inputs (all assumptions): line values by evidence grade (High 0.95-1.05, Medium 0.7-1.2, Low 0.3-1.2 of the Phase 02 value, triangular); cashable factor for L3 and L5 triangular 0.2-0.8 (mode 0.5); recovery share triangular (worst, likely, best) with one shared random draw across options; ASM-03 holds with probability 0.7, otherwise multiplier triangular 0.4-0.8; costs triangular 0.9-1.4 of estimate; 25% chance of a delay that cuts year-1 benefit to half; discount rate triangular 8%-14%.'
m['A10'].alignment=Alignment(wrap_text=True);m.row_dimensions[10].height=75
m.column_dimensions['A'].width=60
for c in 'BCDEFGHI':m.column_dimensions[c].width=16
d=wb.create_sheet('Drivers');d['A1']='Spearman rank correlation between each input and 3-year NPV (larger absolute value = bigger driver)';d['A1'].font=B
dk=list(mc['drivers']['OPT-01']);hdr(d,2,['Input']+[o for o in names])
for i,k in enumerate(dk,3):
    d.cell(i,1,k)
    for j,o in enumerate(names,2):
        c=d.cell(i,j,round(mc['drivers'][o][k],2))
d.column_dimensions['A'].width=34
# Delphi
dl=wb.create_sheet('Delphi');dl['A1']='SIMULATED Delphi panel (role-played; numbers are authored for the case study, not evidence)';dl['A1'].font=Font(bold=True,color='C00000')
hdr(dl,2,['Panel member (role-played)','Q1 round 1: probability hourly stock export works','Q1 round 2','Q2 round 1: OPT-02 likely recovery share','Q2 round 2'])
panel=[('ST-12 IT Manager (Vikram Desai)',0.50,0.60,0.12,0.15),('ST-13 Solution Architect (Ingrid Larsen)',0.65,0.65,0.20,0.20),('ST-08 Warehouse Manager (Craig Mulholland)',0.80,0.70,0.30,0.25),('ST-09 Procurement Manager (Hamza Qureshi)',0.70,0.70,0.25,0.25),('ST-10 Customer Service Manager (Sophie Kowalski)',0.75,0.70,0.35,0.30),('CFO delegate (finance)',0.60,0.65,0.15,0.20)]
for i,p in enumerate(panel,3):
    for j,x in enumerate(p,1):dl.cell(i,j,x)
for r,lab,fn in ((10,'Median','MEDIAN({})'),(11,'First quartile','QUARTILE({},1)'),(12,'Third quartile','QUARTILE({},3)')):
    dl.cell(r,1,lab).font=B
    for c in 'BCDE':dl[f'{c}{r}']='='+fn.format(f'{c}3:{c}8')
dl['A13']='Spread (Q3 minus Q1)';
for c in 'BCDE':dl[f'{c}13']=f'={c}12-{c}11'
dl['A15']='Reading: the panel converged between rounds (spread narrowed), with a median below the model assumptions of 0.70 and 0.25. This is role-played consensus, so it is used only as a sensitivity (D05.07, D05.09), never as evidence.'
dl.column_dimensions['A'].width=50
for c in 'BCDE':dl.column_dimensions[c].width=22
wb.save(OUT)
