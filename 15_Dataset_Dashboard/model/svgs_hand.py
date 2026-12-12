# Hand-built explanatory models (inline SVG). Fonts via CSS.
F="font-family:Inter,Segoe UI,Arial,sans-serif"
def box(x,y,w,h,t,fill='#DDEBF7',stroke='#2E75B6',tc='#1F2937',fs=13,sub=None,bold=False):
    lines=t.split('\n'); n=len(lines)+(1 if sub else 0); y0=y+h/2-(n-1)*8+4
    s=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{fill}" stroke="{stroke}" stroke-width="1.6"/>'
    for i,l in enumerate(lines): s+=f'<text x="{x+w/2}" y="{y0+i*16}" text-anchor="middle" font-size="{fs}" fill="{tc}" style="{F};font-weight:{700 if bold else 500}">{l}</text>'
    if sub: s+=f'<text x="{x+w/2}" y="{y0+len(lines)*16}" text-anchor="middle" font-size="{fs-2}" fill="#5B6B7F" style="{F}">{sub}</text>'
    return s
def arrow(x1,y1,x2,y2,c='#5B6B7F'):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="2" marker-end="url(#ah)"/>'
DEFS='<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="#5B6B7F"/></marker></defs>'
def wrap(w,h,body): return f'<svg viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg" style="width:100%;height:auto">{DEFS}{body}</svg>'
def txt(x,y,t,fs=12,c='#374151',anchor='middle',bold=False): return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{fs}" fill="{c}" style="{F};font-weight:{700 if bold else 400}">{t}</text>'

def thread():
    cols=[('1 Problem','BP-05\nReturns are\ninconsistent','#FDE9E7','#C00000'),('2 Objective','BO-04\nOne standard\nreturns process','#FFF2CC','#BF9000'),('3 Measure','KPI-11 return\ncycle time;\nreturn check rate','#FFF2CC','#BF9000'),('4 Requirement','RULE-08 /\nFR-32 refund\nblocked until\ncheck is done','#DDEBF7','#2E75B6'),('5 Test','Cases for FR-32\nrun on the mock-up\nand on real rows','#E2F0D9','#548235'),('6 Evidence','5,128 of 16,413\nrefunds (31%) had\nno standard check','#E2F0D9','#548235')]
    b='';w=170;g=22
    for i,(h,t,f,s) in enumerate(cols):
        x=10+i*(w+g); b+=txt(x+w/2,22,h,13,'#1F4E79',bold=True)+box(x,34,w,100,t,f,s,fs=12.5)
        if i<5: b+=arrow(x+w+2,84,x+w+g-2,84)
    b+=txt(580,168,'One thread, followed all the way from a business problem to a measured fact (example: returns)',12,'#5B6B7F')
    return wrap(1180,180,b)
def moscow():
    # requirement counts from D06.07: Must/Should/Could/Won't
    rows=[('Business (12)',10,1,0,1),('Functional (46)',28,12,2,4),('Transition (6)',5,1,0,0),('Non-functional (16)',11,4,1,0)]
    col={'M':'#2E75B6','S':'#70AD47','C':'#FFC000','W':'#A6A6A6'}
    b=txt(20,20,'Requirements by priority (D06.07)',13,'#1F4E79','start',True);y=40
    for n,m,s,c,w in rows:
        tot=m+s+c+w; scale=520/46; x=170
        b+=txt(160,y+17,n,12,'#374151','end')
        for k,v in zip('MSCW',(m,s,c,w)):
            if v: b+=f'<rect x="{x}" y="{y}" width="{v*scale}" height="26" fill="{col[k]}"/>'+(txt(x+v*scale/2,y+17,str(v),11,'#fff',bold=True) if v*scale>16 else ''); x+=v*scale
        y+=38
    lx=170
    for k,l in zip('MSCW',('Must','Should','Could',"Won't this release")): b+=f'<rect x="{lx}" y="{y+6}" width="14" height="14" fill="{col[k]}"/>'+txt(lx+20,y+18,l,12,'#374151','start'); lx+=130
    b+=txt(20,y+52,'Must is 72% of story points (126 of 173) against a 60% guide: flagged as risk RSK-21, not hidden.',12,'#C00000','start')
    return wrap(760,y+70,b)
def funnel():
    items=[('146 cases designed',146,'#9DC3E6'),('81 run on mock-up, rule functions and data',81,'#2E75B6'),('63 passed',63,'#70AD47'),('18 failed (17 defects logged)',18,'#C00000')]
    b=txt(20,20,'What the testing phase actually did',13,'#1F4E79','start',True);y=36
    for t,v,c in items:
        w=v/146*560; b+=f'<rect x="20" y="{y}" width="{w}" height="30" rx="5" fill="{c}"/>'+txt(30+w,y+20,t,12.5,'#1F2937','start') if v<60 else f'<rect x="20" y="{y}" width="{w}" height="30" rx="5" fill="{c}"/>'+txt(30,y+20,t,12.5,'#fff','start',True); y+=40
    b+=box(20,y+6,180,44,'5 blocked',fill='#FFF2CC',stroke='#BF9000')+box(210,y+6,180,44,'60 not run',fill='#F3F4F6',stroke='#9CA3AF')+box(400,y+6,180,44,'UAT not held',fill='#FDE9E7',stroke='#C00000')
    b+=txt(20,y+74,'"Not run" is not a pass. 10 of the 17 defects are still open (2 High, 9 Medium and 6 Low in total).',12,'#5B6B7F','start')
    return wrap(700,y+90,b)
def waves():
    ev=[('G6 go/no-go','12 Mar',0.0,'#C00000',64,118),('Pilot: WH-01,\nMarion, Modbury','15 Mar',0.05,'#2E75B6',44,150),('Wave 1','12 Apr',0.27,'#2E75B6',64,118),('Wave 2','3 May',0.52,'#2E75B6',64,118),('Wave 3','17 May',0.72,'#2E75B6',64,118),('Hypercare ends','28 May',0.86,'#548235',64,118),('G7 closure','4 Jun',1.0,'#C00000',64,118)]
    b='<line x1="40" y1="90" x2="840" y2="90" stroke="#9CA3AF" stroke-width="4"/>'
    for t,d,p,c,dy,ty in ev:
        x=40+800*p; b+=f'<circle cx="{x}" cy="90" r="9" fill="{c}"/>'+txt(x,dy,d,13,c,bold=True)
        if ty>118: b+=f'<line x1="{x}" y1="100" x2="{x}" y2="{ty-14}" stroke="#9CA3AF" stroke-dasharray="3 3"/>'
        for i,l in enumerate(t.split('\n')): b+=txt(x,ty+i*15,l,12,'#374151',anchor='start' if p<0.01 else 'middle')
    b+=txt(440,200,'2027. Every date is a plan. Today the readiness checklist shows 2 of 38 items met and 0 of 5 G6 conditions met.',12,'#C00000')
    return wrap(880,215,b)
def kpi_bars():
    return ''

def asis_tobe():
    rows=[('1  Show stock','Stock shown from a nightly file','Stock reserved at the moment of payment'),
          ('2  Release the order','Paid orders exported to a CSV twice a day, weekdays only; re-keyed into a pick sheet','Orders released automatically to the pick queue, every day of the week'),
          ('3  Stock short?','Email the other warehouse to ask for a transfer','A transfer task is created with a visible status'),
          ('4  Picking problem','Pickers search nearby bays or substitute; handwritten slip if partial','Exception is raised and visible to everyone who needs it'),
          ('5  Tell the customer','Customer receives the order, or finds a gap','Customer is notified of the expected date')]
    b=txt(180,22,'Step in the journey',12,'#5B6B7F',bold=True)+txt(520,22,'AS-IS (today)',14,'#C00000',bold=True)+txt(930,22,'TO-BE (after the change)',14,'#548235',bold=True)
    y=36
    for s,a,t in rows:
        b+=box(10,y,170,64,s,'#F3F6FA','#9CA3AF',fs=13,bold=True)
        b+=box(210,y,620-210+10,64,'\n'.join(wrap_t(a,46)),'#FDE9E7','#C00000',fs=12.5)
        b+=arrow(640,y+32,690,y+32,'#548235')
        b+=box(700,y,300,64,'\n'.join(wrap_t(t,36)),'#E2F0D9','#548235',fs=12.5)
        y+=78
    b+=txt(505,y+16,'Red = manual step where orders wait or go wrong. Green = the change, each one tied to a root cause.',12,'#5B6B7F')
    return wrap(1010,y+30,b)
def wrap_t(t,n):
    out=[];cur=''
    for w in t.split():
        if len(cur)+len(w)+1>n and cur: out.append(cur);cur=w
        else: cur=(cur+' '+w).strip()
    out.append(cur); return out
