import openpyxl,sys
from openpyxl.styles import Font,PatternFill,Alignment
from openpyxl.utils import get_column_letter as L
from p5inputs import *
OUT='../R360_P05_CostBenefit_v1.0.xlsx'
wb=openpyxl.Workbook()
Y=PatternFill('solid',fgColor='FFF2CC');H=PatternFill('solid',fgColor='1F3864');HF=Font(bold=True,color='FFFFFF');B=Font(bold=True)
def hdr(ws,row,vals,c0=1):
    for i,v in enumerate(vals):
        c=ws.cell(row,c0+i,v);c.fill=H;c.font=HF;c.alignment=Alignment(wrap_text=True,vertical='top')
def inp(c):c.fill=Y
ws=wb.active;ws.title='README'
for i,t in enumerate(['D05.07 Cost-Benefit and ROI workbook (R360_P05_CostBenefit_v1.0)',
'Evidence type: Actual calculation on ASSUMED inputs. Yellow cells are assumptions (Design-only); change them and every result updates.',
'Fictional case study. Leakage values are the Phase 02 re-test (D02.18). Recovery shares, option costs, ongoing costs, cashable factors and the discount rate are the author\'s assumptions, not evidence.',
'Sheets: Inputs, Pool (leakage lines and cashable adjustment), Options, CashFlow (year 0 to 5), Summary (results and sensitivity), Scoring (D05.06 weighted evaluation).',
'Excluded on purpose: cash released from excess stock (about AUD 318,000 excess) and sales not lost; both would be upside, neither is measured.',
'Differences from Phase 03 decision tree (D03.10): adds ongoing run cost, discounting at the rate below, and a cashable adjustment for labour-time lines.'],1):ws.cell(i,1,t)
ws['A1'].font=Font(bold=True,size=13);ws.column_dimensions['A'].width=150
# Inputs
wi=wb.create_sheet('Inputs');hdr(wi,1,['Input','Value','Source / note'])
rows=[('Discount rate',RATE,'Assumption; CFO to confirm hurdle rate (DEC-08 asks)'),
('Probability the hourly stock export works (ASM-03)',P_ASM03,'Assumption; unproven (RSK-16)'),
('Benefit multiplier if ASM-03 fails (options that depend on it)',M_ASM03,'Assumption'),
('Benefit ramp Year 1',RAMP[0],'Assumption: half a year of benefit in year 1'),
('Benefit ramp Year 2',RAMP[1],''),('Benefit ramp Year 3',RAMP[2],''),('Benefit ramp Year 4',RAMP[3],''),('Benefit ramp Year 5',RAMP[4],''),
('Probability: worst scenario',PROB[0],'Same as D03.10'),('Probability: likely scenario',PROB[1],'Same as D03.10'),('Probability: best scenario',PROB[2],'Same as D03.10'),
('Check: probabilities sum to 1','=IF(ABS(SUM(B10:B12)-1)<0.0001,"OK","CHECK")',''),
('Pool basis (1 = full Phase 02 pool, 2 = cashable pool, 3 = cashable pool graded High or Medium only)',2,'Base case = 2'),
('ASM-03 factor for dependent options','=B3+(1-B3)*B4','Expected multiplier')]
for i,(a,b,c) in enumerate(rows,2):
    wi.cell(i,1,a);x=wi.cell(i,2,b);wi.cell(i,3,c)
    if not (isinstance(b,str) and b.startswith('=')):inp(x)
wi.column_dimensions['A'].width=70;wi.column_dimensions['C'].width=55
# NOTE rows: B2 rate,B3 p,B4 m,B5..B9 ramp,B10..B12 probs,B13 check,B14 basis,B15 factor
# fix references: ramp Y1..Y5 = B5..B9 ; factor formula uses B3,B4 OK
# Pool
wp=wb.create_sheet('Pool');hdr(wp,1,['ID','Leakage line','Phase 02 re-test (AUD)','Evidence grade','Cashable factor','Cashable value (AUD)','Cashable, High or Medium grade only (AUD)','Why the factor'])
why={'L3':'Labour time; only overtime or agency avoided becomes cash (ASSUMPTION)','L5':'Labour time (ASSUMPTION)','L8':'Part of the carrying cost is cost of capital, not cash (ASSUMPTION)'}
for i,(k,(nm,v,g,cf)) in enumerate(LEAK.items(),2):
    wp.cell(i,1,k);wp.cell(i,2,nm);wp.cell(i,3,v);wp.cell(i,4,g);inp(wp.cell(i,5,cf))
    wp.cell(i,6,f'=C{i}*E{i}');wp.cell(i,7,f'=IF(OR(D{i}="H",D{i}="M"),F{i},0)');wp.cell(i,8,why.get(k,'Cash cost or margin'))
wp.cell(10,2,'Total').font=B
for c in 'CFG':wp[f'{c}10']=f'=SUM({c}2:{c}9)';wp[f'{c}10'].font=B
wp['B12']='=CHOOSE(Inputs!B14,C10,F10,G10)';wp['A12']='Selected pool (AUD per year)';wp['A12'].font=B
wp['A13']='Share of Phase 02 pool graded Low';wp['B13']='=SUMIF(D2:D9,"L",C2:C9)/C10'
for c,w in zip('ABCDEFGH',[26,45,18,10,12,18,22,60]):wp.column_dimensions[c].width=w
# Options
wo=wb.create_sheet('Options');hdr(wo,1,['ID','Option','Build cost (AUD)','Ongoing cost per year (AUD)','Recovery share: worst','Likely','Best','Depends on ASM-03 (1=yes)','Delivered before 17 Nov freeze (1=yes)','Expected recovery share','ASM-03 factor','Expected full-year recovery (AUD)'])
for i,(o,(nm,c,og,w,l,b,dep,fz)) in enumerate(OPTS.items(),2):
    wo.cell(i,1,o);wo.cell(i,2,nm)
    for j,v in enumerate([c,og,w,l,b,dep,fz],3):inp(wo.cell(i,j,v))
    wo.cell(i,10,f'=E{i}*Inputs!$B$10+F{i}*Inputs!$B$11+G{i}*Inputs!$B$12')
    wo.cell(i,11,f'=IF(H{i}=1,Inputs!$B$15,1)');wo.cell(i,12,f'=Pool!$B$12*J{i}*K{i}')
wo['A8']='Ongoing cost basis: 0% (policy), AUD 15,000 (flows and licences), 15% of build cost for OPT-03 and OPT-04 (licences, support, admin). All assumptions. OPT-02 shares are taken to include the effect of OPT-01 policy work.'
wo.column_dimensions['B'].width=55
for c in 'CDEFGHIJKL':wo.column_dimensions[c].width=15
# CashFlow
wc=wb.create_sheet('CashFlow');wc.column_dimensions['A'].width=34
hdr(wc,1,['Option / line','Year 0','Year 1','Year 2','Year 3','Year 4','Year 5'])
blocks={}
r=2
for i,o in enumerate(OPTS):
    orow=i+2
    wc.cell(r,1,f'{o}  '+OPTS[o][0]).font=B
    wc.cell(r+1,1,'Benefit')
    wc.cell(r+2,1,'Ongoing cost')
    wc.cell(r+3,1,'Net cash flow')
    wc.cell(r+4,1,'Cumulative')
    wc.cell(r+5,1,'Discounted net')
    wc.cell(r+3,2,f'=-Options!C{orow}');wc.cell(r+4,2,f'=B{r+3}');wc.cell(r+5,2,f'=B{r+3}')
    for t in range(1,6):
        col=L(2+t);prev=L(1+t)
        wc[f'{col}{r+1}']=f'=Options!$L${orow}*Inputs!B{4+t}'
        wc[f'{col}{r+2}']=f'=-Options!$D${orow}'
        wc[f'{col}{r+3}']=f'={col}{r+1}+{col}{r+2}'
        wc[f'{col}{r+4}']=f'={prev}{r+4}+{col}{r+3}'
        wc[f'{col}{r+5}']=f'={col}{r+3}/(1+Inputs!$B$2)^{t}'
    blocks[o]=r;r+=7
for c in 'BCDEFG':wc.column_dimensions[c].width=14
# Summary
wsu=wb.create_sheet('Summary');hdr(wsu,1,['ID','Option','Build cost','NPV 3 years','NPV 5 years','Undiscounted net gain 3 years','ROI 3 years (net gain / build cost)','IRR 3 years','Payback year','Break-even expected share (3-yr NPV = 0)','Expected share used'])
for i,o in enumerate(OPTS):
    s=i+2;b=blocks[o];orow=i+2
    wsu.cell(s,1,o);wsu.cell(s,2,OPTS[o][0]);wsu.cell(s,3,f'=Options!C{orow}')
    wsu.cell(s,4,f'=SUM(B{b+5}:E{b+5})'.replace('B','CashFlow!B',1).replace(':E',':CashFlow!E'))
    wsu.cell(s,5,f'=SUM(CashFlow!B{b+5}:G{b+5})')
    wsu.cell(s,4).value=f'=SUM(CashFlow!B{b+5}:E{b+5})'
    wsu.cell(s,6,f'=SUM(CashFlow!B{b+3}:E{b+3})')
    wsu.cell(s,7,f'=IF(C{s}=0,"n/a",F{s}/C{s})')
    wsu.cell(s,8,f'=IF(C{s}=0,"n/a",IFERROR(IRR(CashFlow!B{b+3}:E{b+3}),"n/a"))')
    wsu.cell(s,9,f'=IF(C{s}=0,"n/a",IF(CashFlow!G{b+4}<0,"after year 5",COUNTIF(CashFlow!C{b+4}:G{b+4},"<0")+1))')
    pv='(Inputs!$B$5/(1+Inputs!$B$2)+Inputs!$B$6/(1+Inputs!$B$2)^2+Inputs!$B$7/(1+Inputs!$B$2)^3)'
    ann='(1/(1+Inputs!$B$2)+1/(1+Inputs!$B$2)^2+1/(1+Inputs!$B$2)^3)'
    wsu.cell(s,10,f'=IF(C{s}=0,"n/a",(Options!C{orow}+Options!D{orow}*{ann})/(Pool!$B$12*Options!K{orow}*{pv}))')
    wsu.cell(s,11,f'=Options!J{orow}')
    for c in (3,4,5,6):wsu.cell(s,c).number_format='#,##0;[Red]-#,##0'
    wsu.cell(s,7).number_format='0%';wsu.cell(s,8).number_format='0%';wsu.cell(s,10).number_format='0.0%';wsu.cell(s,11).number_format='0.0%'
wsu['A9']='Sensitivity: 3-year NPV (AUD) by leakage pool basis (closed form, same inputs)';wsu['A9'].font=B
hdr(wsu,10,['ID','Option','Full Phase 02 pool','Cashable pool (base)','Cashable, High or Medium only','If ASM-03 certain to fail','Costs +40%'])
pvf='(Inputs!$B$5/(1+Inputs!$B$2)+Inputs!$B$6/(1+Inputs!$B$2)^2+Inputs!$B$7/(1+Inputs!$B$2)^3)'
anf='(1/(1+Inputs!$B$2)+1/(1+Inputs!$B$2)^2+1/(1+Inputs!$B$2)^3)'
for i,o in enumerate(OPTS):
    s=11+i;orow=i+2
    wsu.cell(s,1,o);wsu.cell(s,2,OPTS[o][0])
    def npvf(pool,k=f'Options!K{orow}',cm='1'):
        return f'=-Options!C{orow}*{cm}+{pool}*Options!J{orow}*{k}*{pvf}-Options!D{orow}*{cm}*{anf}'
    wsu.cell(s,3,npvf('Pool!$C$10'));wsu.cell(s,4,npvf('Pool!$F$10'));wsu.cell(s,5,npvf('Pool!$G$10'))
    wsu.cell(s,6,npvf('Pool!$F$10',k=f'IF(Options!H{orow}=1,Inputs!$B$4,1)'))
    wsu.cell(s,7,npvf('Pool!$F$10',cm='1.4'))
    for c in range(3,8):wsu.cell(s,c).number_format='#,##0;[Red]-#,##0'
wsu['A17']='Check: base column D equals NPV 3 years above when pool basis = 2';wsu['B17']='=IF(Inputs!B14<>2,"n/a",IF(MAX(ABS(D11-D2),ABS(D12-D3),ABS(D13-D4),ABS(D14-D5),ABS(D15-D6))<1,"OK","CHECK"))'
wsu['A19']='Reference: D03.10 decision tree net value (undiscounted, no run cost, full pool): OPT-01 174,897; OPT-02 230,019; OPT-03 110,030; OPT-04 -217,463.'
wsu.column_dimensions['B'].width=55
for c in 'CDEFGHIJK':wsu.column_dimensions[c].width=17
# Scoring
wsc=wb.create_sheet('Scoring');hdr(wsc,1,['Criterion','Weight A (balanced)','Weight B (fit-led)','OPT-00','OPT-01','OPT-02','OPT-03','OPT-04','Basis'])
crit=[('Financial value (3-year NPV rank)',0.25,0.10,[3,5,4,2,1],'Derived from Summary'),
('Can be delivered before the 17 Nov freeze',0.15,0.10,[5,5,5,1,1],'Options sheet'),
('Delivery and adoption risk (5 = low risk)',0.20,0.15,[5,4,3,2,1],'Judgement; D05.09'),
('Fit to root causes RC-01 to RC-06',0.20,0.35,[1,3,4,5,4],'Judgement; D02.17, D03.12'),
('Reversibility and staged commitment',0.10,0.10,[5,5,4,2,1],'Judgement'),
('Scalability and strategic fit',0.10,0.20,[1,2,3,5,4],'Judgement; D01.05')]
for i,(n,a,b,sc,bs) in enumerate(crit,2):
    wsc.cell(i,1,n);inp(wsc.cell(i,2,a));inp(wsc.cell(i,3,b))
    for j,v in enumerate(sc):inp(wsc.cell(i,4+j,v))
    wsc.cell(i,9,bs)
wsc['A8']='Weight check';wsc['B8']='=SUM(B2:B7)';wsc['C8']='=SUM(C2:C7)'
wsc['A9']='Weighted score A (balanced)';wsc['A10']='Rank A';wsc['A11']='Weighted score B (fit-led)';wsc['A12']='Rank B'
for j in range(5):
    c=L(4+j)
    wsc[f'{c}9']=f'=SUMPRODUCT($B$2:$B$7,{c}2:{c}7)';wsc[f'{c}10']=f'=RANK({c}9,$D$9:$H$9)'
    wsc[f'{c}11']=f'=SUMPRODUCT($C$2:$C$7,{c}2:{c}7)';wsc[f'{c}12']=f'=RANK({c}11,$D$11:$H$11)'
    for rr in (9,11):wsc[f'{c}{rr}'].number_format='0.00'
wsc['A14']='Scores are the author\'s judgement on a 1 to 5 scale and are not evidence; the first two criteria are derived from the model. Change a yellow cell to test a different view.'
wsc.column_dimensions['A'].width=46;wsc.column_dimensions['I'].width=30
wb.save(OUT)
