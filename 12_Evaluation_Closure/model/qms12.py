import openpyxl, json, collections
R='/home/claude/retail360/'
q=openpyxl.load_workbook(R+'07_Planning/R360_P07_QualityRegisters_v1.0.xlsx',data_only=True)
nc=[r for r in q['Non-Conformance'].iter_rows(min_row=2,values_only=True) if r[0]]
CAT={'A':'Typed or recalled, not linked to the source','B':'Text, criteria and design written at different times','C':'Plan or date logic not checked against a constraint','D':'Built from a list or template, not from how the work happens','E':'Calculation, check or test too narrow'}
M={}
for k in ['01','03','04','07','12','17','22','24','28','29']: M['NCR-'+k]='A'
for k in ['06','09','19','26','30','31']: M['NCR-'+k]='B'
for k in ['10','15','18','34']: M['NCR-'+k]='C'
for k in ['08','13','14','20','21','25','32','33']: M['NCR-'+k]='D'
for k in ['02','05','11','16','23','27']: M['NCR-'+k]='E'
assert len(M)==34 and set(M)=={r[0] for r in nc}
cnt=collections.Counter(M.values())
fb=collections.Counter(r[4] for r in nc)
sev=collections.Counter(r[5].split()[0] for r in nc)
phase=collections.Counter(r[1] for r in nc)
opn=[r[0] for r in nc if str(r[9]).startswith('Open')]
d=openpyxl.load_workbook(R+'10_Testing_UAT/R360_P10_DefectRegister_v1.0.xlsx',data_only=True)['Defects']
dr=[r for r in d.iter_rows(min_row=2,values_only=True) if r[0]]
org=collections.Counter(r[4] for r in dr)
sv=collections.Counter(r[2] for r in dr)
opend=[r[0] for r in dr if str(r[3]).startswith('Open')]
out=dict(ncr=len(nc),cat={k:dict(name=CAT[k],n=cnt[k]) for k in CAT},found_by=dict(fb),sev=dict(sev),phase=dict(phase),open_ncr=opn,defects=len(dr),origin=dict(org),defsev=dict(sv),open_def=opend,map=M,
 docs=sum(1 for r in q['Document Register'].iter_rows(min_row=2,values_only=True) if r[0]),tests=sum(1 for r in q['Test Register'].iter_rows(min_row=2,values_only=True) if r[0] and str(r[0]).startswith('TC-')),qe=sum(1 for r in q['Quality Events'].iter_rows(min_row=2,values_only=True) if r[0] and str(r[0]).startswith('QE-')))
json.dump(out,open('qms_out.json','w'),indent=1); print(json.dumps({k:v for k,v in out.items() if k!='map'},indent=1))
