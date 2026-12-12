import json, openpyxl, collections
from openpyxl.styles import Font, PatternFill, Alignment
from p12data import *
S=json.load(open(M12+'/sim_out.json')); K={k['id']:k for k in S['kpis']}
src=openpyxl.load_workbook(R+'/10_Testing_UAT/R360_P10_TraceabilityMatrix_Updated_v1.0.xlsx',data_only=True)['RTM']
hdr=[c.value for c in src[1]]
rtm=[dict(zip(hdr,r)) for r in src.iter_rows(min_row=2,values_only=True) if r[0]]
cat={r[0]:r for r in openpyxl.load_workbook(R+'/06_Requirements/R360_P06_RequirementsCatalog_v1.0.xlsx',data_only=True)['Catalog'].iter_rows(min_row=2,values_only=True) if r[0]}
chain=[r for r in openpyxl.load_workbook(R+'/01_Strategic_Analysis/R360_P01_CSF-KPI-Framework_v1.0.xlsx',data_only=True)['Chain'].iter_rows(min_row=2,values_only=True) if r[0]]
bp_text={}; bp_kpi=collections.defaultdict(list); bp_bo={}
for r in chain:
    bp_text[r[0]]=r[1]; bp_bo[r[0]]=r[2]
    if r[4] not in bp_kpi[r[0]]: bp_kpi[r[0]].append(r[4])
kcat={r[0]:r for r in openpyxl.load_workbook(R+'/01_Strategic_Analysis/R360_P01_CSF-KPI-Framework_v1.0.xlsx',data_only=True)['KPI-Catalogue'].iter_rows(min_row=2,values_only=True) if r[0]}
bo_kpi=collections.defaultdict(list)
for k,r in kcat.items(): bo_kpi[r[11]].append(k)
print({b:v for b,v in bo_kpi.items()})
# BR -> BP, BO
br={}
for k,r in cat.items():
    if k.startswith('BR-'):
        parts=[x.strip() for x in str(r[3]).split(';')]
        br[k]=dict(bp=[p for p in parts if p.startswith('BP-')],bo=[p for p in parts if p.startswith('BO-')],text=r[2],other=[p for p in parts if not p.startswith(('BP-','BO-'))])
print(br['BR-11'],br['BR-12'])
NFR2={'NFR-01':'SL-02','NFR-02':'SL-01','NFR-03':'SL-03','NFR-04':'SL-05','NFR-05':'CI-002, CI-033 (quarterly access review)','NFR-13':'SL-10','NFR-14':'DEC-16, CI-032','NFR-16':'SL-04','NFR-11':'D12.04 weekly data-quality report','NFR-07':'CI-021 (audit-trail report)'}
rows=[]; gaps=[]
for r in rtm:
    rid=r['Requirement']; c=cat[rid]; b=r['Business req.']
    brid=b if b in br else None
    if brid is None and b in cat and cat[b][3] and str(cat[b][3]).startswith('BR-'): brid=str(cat[b][3]).split(';')[0]
    if brid is None and b in cat:   # follow FR -> BR
        brid=cat[b][3].split(';')[0].strip() if cat[b][3] and cat[b][3].split(';')[0].strip() in br else None
    bps=', '.join(br[brid]['bp']) if brid else '—'; bos=', '.join(br[brid]['bo']) if brid else '—'
    kp=[]
    if brid:
        for o in br[brid]['bo']: kp+=bo_kpi.get(o,[])
    kps=', '.join(sorted(set(kp))) if kp else '—'
    if not brid: gaps.append((rid,f"Business requirement column holds '{b}', which is not a business requirement; the trace to a business problem stops here"))
    if brid=='BR-11': gaps.append((rid,'Constraint (BR-11, staged funding and freeze): traces to objective BO-05, not to a business problem'))
    # final status
    pr=r['Priority']; ex=r['Cases executed'] or 0; ds=r['Cases designed'] or 0; od=r['Open defects']
    if pr=="Won't": st='Deferred (Won\'t)'
    elif ds==0: st='No case designed'
    elif ex==0: st='Designed, not run'
    elif r['Result run 2']=='Pass' and not od: st='Run on mock-up: pass'
    elif r['Result run 2']=='Pass' and od: st='Run on mock-up: pass, defect open'
    elif r['Result run 2']=='Blocked': st='Run on mock-up: blocked'
    else: st='Run on mock-up: fail'
    op=NFR2.get(rid,'—')
    if rid.startswith('TR-'): op='D11.08 training plan; D12.03 adoption'
    rows.append([rid,r['Type'],pr,c[2][:110],c[6],bps,bos,brid or b,kps,r['Epic'],r['Stories'],r['Acceptance criteria'],r['Rules'],r['Design element'] if not str(r['Design element']).startswith('Pending') else 'Pending: no screen or flow cites this',r['Test case'] if r['Test case'] else '—',ds,ex,r['Result run 2'],od or '—',op,st])
# BP to outcome
H=['Requirement','Type','Priority','Statement (short)','Release','Business problem','Business objective','Business requirement','KPIs the objective is measured by','Epic','Stories','Acceptance criteria','Rules','Design element','Test cases','Cases designed','Cases executed','Result (run 2)','Open defects','Operation (SLA, maintenance, training)','Final status (11 Dec 2026)']
wb=openpyxl.Workbook(); ws=wb.active; ws.title='About'
for t in ['D12.08 Final Requirements Traceability Matrix (R360_P12_FinalRTM_v1.0)','Evidence type: Actual (built from D06.16, D10.13, the requirements catalogue and the KPI framework; coverage cells are live formulas).','Date: 11 December 2026. Owner: Lead BA. Baseline for maintenance: the maintenance analyst keeps it up to date (D12.04).','Chain traced: business problem (BP) to business objective (BO) to KPI, and to business requirement (BR) to requirement (FR, TR, NFR) to story and acceptance criterion to design element to test case to result to operation (SLA, training, maintenance).','"Result" is the result on the Phase 08 mock-up, rule functions and data in Phase 10, not on a built system. "Run on mock-up: pass" does not mean the requirement works in Power Platform.','The KPI evaluation of each problem (baseline, simulated range) is in the sheet Problem-to-outcome; those post-go-live values are simulated (D12.02), not measured.','Fictional case study. Retail360 is an invented retailer. No sign-off is claimed.']: ws.append([t])
ws.column_dimensions['A'].width=150
sh=wb.create_sheet('RTM'); sh.append(H)
for r in rows: sh.append(r)
nR=len(rows)+1
hf=PatternFill('solid',fgColor='1F4E79')
for c in sh[1]: c.font=Font(bold=True,color='FFFFFF'); c.fill=hf; c.alignment=Alignment(wrap_text=True,vertical='top')
for col,wd in zip('ABCDEFGHIJKLMNOPQRSTU',[9,6,8,46,10,12,10,10,22,8,16,18,14,22,26,9,9,10,14,28,26]): sh.column_dimensions[col].width=wd
for row in sh.iter_rows(min_row=2):
    for c in row: c.alignment=Alignment(wrap_text=True,vertical='top')
sh.freeze_panes='B2'; sh.auto_filter.ref=f'A1:U{nR}'
# Problem-to-outcome
po=wb.create_sheet('Problem-to-outcome')
po.append(['Business problem','Problem','Business objective','KPIs','Requirements traced','Must','Cases designed','Cases executed','Run on mock-up: pass','Open defects','Primary KPI','Baseline measured','Simulated steady state (median)','Target','Status after go-live','Scope note'])
primary={'BP-01':'KPI-01','BP-02':'KPI-03','BP-03':'KPI-06','BP-04':'KPI-07','BP-05':'KPI-11','BP-06':'KPI-09','BP-07':'KPI-12','BP-08':'KPI-08','BP-09':'KPI-13','BP-10':'KPI-10'}
order=['BP-%02d'%i for i in range(1,11)]
for i,bp in enumerate(order,2):
    pk=primary[bp]; k=K.get(pk)
    po.append([bp,bp_text[bp],bp_bo[bp],', '.join(bp_kpi[bp]),
      f'=COUNTIF(RTM!F2:F{nR},"*"&A{i}&"*")',
      f'=COUNTIFS(RTM!F2:F{nR},"*"&A{i}&"*",RTM!C2:C{nR},"Must")',
      f'=SUMIF(RTM!F2:F{nR},"*"&A{i}&"*",RTM!P2:P{nR})',
      f'=SUMIF(RTM!F2:F{nR},"*"&A{i}&"*",RTM!Q2:Q{nR})',
      f'=COUNTIFS(RTM!F2:F{nR},"*"&A{i}&"*",RTM!U2:U{nR},"Run on mock-up: pass")',
      f'=COUNTIFS(RTM!F2:F{nR},"*"&A{i}&"*",RTM!S2:S{nR},"<>—")',
      pk, (f"{k['base']:.1f} {k['unit']}" if k else 'No baseline'),(f"{k['p50']:.1f} (simulated)" if k else 'Not simulated'),(f"{k['target']:.1f}" if k else (str(kcat[pk][7]))),'Not measured',{'BP-04':'Deferred: BR-12 is Won\'t (FR-43, FR-44); the funded route does not address this problem','BP-09':'Partly: one requirement (TR-03, store checklist), still to be defined','BP-10':'Addressed by training and champions (TR-01 to TR-05); adoption is not measurable until go-live'}.get(bp,'In funded scope')])
for c in po[1]: c.font=Font(bold=True,color='FFFFFF'); c.fill=hf; c.alignment=Alignment(wrap_text=True,vertical='top')
for col,wd in zip('ABCDEFGHIJKLMNOP',[9,48,10,24,11,7,9,9,11,9,9,16,18,9,16,48]): po.column_dimensions[col].width=wd
for row in po.iter_rows(min_row=2):
    for c in row: c.alignment=Alignment(wrap_text=True,vertical='top')
po.append([]); po.append(['A requirement is counted under each business problem its business requirement addresses, so one requirement can appear under two problems; the rows do not add up to the 68 requirements. Open defects counts requirements that have at least one open defect.'])
# Coverage
cv=wb.create_sheet('Coverage')
cv.append(['Check','Result','Note'])
def add(l,f,n=''): cv.append([l,f,n])
add('Requirements traced (FR, TR, NFR)',f'=COUNTA(RTM!A2:A{nR})','68 in D06.16 and D10.13')
add('With a business problem',f'=COUNTIF(RTM!F2:F{nR},"BP-*")','Not counted: 3 requirements under BR-11 (a constraint) and 3 that trace to INT-10, M-06 or RSK-10 (see Trace-breaks)')
add('With a KPI',f'=COUNTIF(RTM!I2:I{nR},"KPI-*")','')
add('With a story and acceptance criterion',f'=COUNTIF(RTM!K2:K{nR},"US-*")','')
add('With a design element',f'=COUNTIF(RTM!N2:N{nR},"<>Pending: no screen or flow cites this")','Derived from screen and flow headers (D10.13)')
add('With at least one test case designed',f'=COUNTIF(RTM!P2:P{nR},">0")','')
add('With at least one case executed',f'=COUNTIF(RTM!Q2:Q{nR},">0")','On the mock-up, rule functions and data only')
add('Run on mock-up: pass',f'=COUNTIF(RTM!U2:U{nR},"Run on mock-up: pass")','')
add('Run on mock-up: pass, defect open',f'=COUNTIF(RTM!U2:U{nR},"Run on mock-up: pass, defect open")','')
add('Run on mock-up: fail',f'=COUNTIF(RTM!U2:U{nR},"Run on mock-up: fail")','')
add('Run on mock-up: blocked',f'=COUNTIF(RTM!U2:U{nR},"Run on mock-up: blocked")','')
add('Designed, not run',f'=COUNTIF(RTM!U2:U{nR},"Designed, not run")','No tenant, or needs real users')
add('Deferred (Won\'t)',f'=COUNTIF(RTM!U2:U{nR},"Deferred (Won\'t)")','')
add('No case designed',f'=COUNTIF(RTM!U2:U{nR},"No case designed")','Could items without a case (D10.12)')
add('Check: status groups add up to requirements','=IF(SUM(B9:B15)=B2,"check OK","MISMATCH")','')
add('Must requirements',f'=COUNTIF(RTM!C2:C{nR},"Must")','')
add('Must requirements run on mock-up: pass (no open defect)',f'=COUNTIFS(RTM!C2:C{nR},"Must",RTM!U2:U{nR},"Run on mock-up: pass")','Not a measure of the built product')
add('Business problems with a KPI','=COUNTIF(\'Problem-to-outcome\'!D2:D11,"KPI-*")','All ten')
add('Business problems with a requirement',"=COUNTIF('Problem-to-outcome'!E2:E11,\">0\")",'')
for c in cv[1]: c.font=Font(bold=True)
cv.column_dimensions['A'].width=58; cv.column_dimensions['B'].width=14; cv.column_dimensions['C'].width=90
# Gaps
gp=wb.create_sheet('Trace-breaks'); gp.append(['Item','Break in the chain'])
for g in gaps: gp.append(list(g))
for r in rows:
    if r[13].startswith('Pending'): gp.append([r[0],'No design element cites this requirement (D10.13): design not yet traced'])
    if r[20] in ('Designed, not run',): gp.append([r[0],'Case designed, not yet run: needs a tenant or real users'])
    if r[20]=="No case designed" : gp.append([r[0],'No case designed (Could item)'])
gp.column_dimensions['A'].width=12; gp.column_dimensions['B'].width=120
for c in gp[1]: c.font=Font(bold=True)
wb.save(ROOT12+'/R360_P12_FinalRTM_v1.0.xlsx')
json.dump(dict(rows=len(rows),gaps=len(gaps),status=collections.Counter(r[20] for r in rows)),open(M12+'/rtm_out.json','w'))
print(len(rows),gaps,collections.Counter(r[20] for r in rows))
