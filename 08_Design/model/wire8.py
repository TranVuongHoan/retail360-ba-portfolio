from p8data import *
W,H=800,520
def esc(s):return s.replace('&','&amp;').replace('<','&lt;')
class Svg:
    def __init__(s,title,sub):
        s.o=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="Arial,sans-serif" font-size="13">',f'<rect width="{W}" height="{H}" fill="#ffffff" stroke="#999"/>',f'<rect width="{W}" height="44" fill="#1F3864"/>',f'<text x="14" y="28" fill="#fff" font-size="16" font-weight="bold">{esc(title)}</text>',f'<text x="{W-14}" y="28" fill="#cfd8ea" text-anchor="end" font-size="11">{esc(sub)}</text>']
    def box(s,x,y,w,h,t='',fill='#f1f3f8',bold=False,anchor='start',col='#222'):
        s.o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" stroke="#8a94a8" rx="4"/>')
        if t:
            tx=x+8 if anchor=='start' else x+w/2
            s.o.append(f'<text x="{tx}" y="{y+h/2+4}" text-anchor="{anchor}" fill="{col}" {"font-weight=\"bold\"" if bold else ""}>{esc(t)}</text>')
    def btn(s,x,y,w,t,primary=True,dis=False):
        s.box(x,y,w,30,t,fill=('#9aa5ba' if dis else ('#1F3864' if primary else '#fff')),anchor='middle',col=('#fff' if primary or dis else '#1F3864'),bold=True)
    def text(s,x,y,t,size=13,col='#222',bold=False):s.o.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{col}" {"font-weight=\"bold\"" if bold else ""}>{esc(t)}</text>')
    def table(s,x,y,cols,rows,widths,rh=28):
        cx=x
        for c,wd in zip(cols,widths):s.box(cx,y,wd,rh,c,fill='#dfe5f2',bold=True);cx+=wd
        for i,r in enumerate(rows):
            cx=x
            for c,wd in zip(r,widths):s.box(cx,y+rh*(i+1),wd,rh,c,fill='#fff');cx+=wd
    def note(s,t):
        s.o.append(f'<rect x="10" y="{H-34}" width="{W-20}" height="26" fill="#fff7e0" stroke="#e6cf8a"/>');s.text(18,H-16,t,11,'#6b5100')
    def nav(s,items,on):
        x=10
        for i,t in enumerate(items):
            w=len(t)*7+20;s.box(x,54,w,28,t,fill='#1F3864' if i==on else '#fff',anchor='middle',col='#fff' if i==on else '#1F3864');x+=w+4
    def save(s,name):
        open(f'{ROOT8}/wireframes/{name}.svg','w').write('\n'.join(s.o+['</svg>']))
NAV=['Stock','Orders','Pick','Exceptions','Approvals','Returns','Indicators','Settings']
SCR=[]
def mk(code,name,title,stories,on,build,note):
    s=Svg(f'{code} {title}',stories);s.nav(NAV,on);build(s);s.note(note);fn=f'{code}_{name}';s.save(fn);SCR.append((code,title,stories,fn+'.svg',note))
def b1(s):
    s.box(10,96,520,34,'Search SKU or product',fill='#fff');s.btn(540,98,100,'Search');
    s.table(10,142,['Site','SKU','Product','On hand','Reserved','Available'],[('Marion (my site)','SKU-1001','USB-C charger 65 W','3','1','2'),('WH-01','SKU-1001','USB-C charger 65 W','40','6','34'),('Modbury','SKU-1001','USB-C charger 65 W','0','0','0')],[150,100,200,90,90,100])
    s.text(10,300,'Available = on hand minus reserved. All sites are visible; only your own site can be changed.',12,'#555')
mk('SCR-01','Stock','Stock lookup','US-01 · FR-06 · NFR-01',0,b1,'Target: result within 3 s for 95% of lookups (NFR-01). Search only, 1 action after opening.')
def b2(s):
    s.table(10,96,['Order','Waiting (h)','Lines','Action'],[('SO-100233','41  (red)','SKU-1007 x2','[ Release ]'),('SO-100231','19  (red)','SKU-1001 x2, SKU-1004 x1','[ Release ]'),('SO-100232','3','SKU-1010 x1','[ Release ]')],[140,120,320,130])
    s.box(10,300,780,60,'Message area: "Cannot release SO-100233: only 0 of SKU-1007 available, 2 needed" (RULE-01)',fill='#fde8e8')
mk('SCR-02','Orders','Paid orders waiting for release','US-09, 10 · RULE-01, 02',1,b2,'Oldest first; colour by age (over 4 h amber, over 12 h red). Release button shown to warehouse supervisors only.')
def b3(s):
    s.text(10,110,'SO-100228',15,bold=True)
    s.table(10,120,['Line','Qty','Pick'],[('SKU-1001 USB-C charger','1',''),('SKU-1010 Wireless mouse','1','')],[400,80,200])
    s.btn(500,150,90,'Picked');s.btn(600,150,80,'Short',False);s.btn(500,178,90,'Picked');s.btn(600,178,80,'Short',False)
    s.text(10,260,'Short: ask for the quantity found, then raise an exception automatically (RULE-03).',12,'#555')
mk('SCR-03','Pick','Pick list','US-11, 12, 17 · NFR-08',2,b3,'Confirm a line in 2 actions after the pick list is open (NFR-08: 3 or fewer).')
def b4(s):
    s.table(10,96,['Exception','Order','Type','Resolution','Told?','Action'],[('EX-0001','SO-100225','STOCK_SHORT','[ Choose v ]','No','[Tell customer] [Close]')],[100,100,120,160,60,240])
    s.box(10,170,780,44,'Close is greyed out until the customer has been told once and a resolution is chosen (RULE-04).',fill='#e8eefb')
    s.text(10,250,'Resolutions: partial shipment · substitute item · wait for stock · cancel line and refund',12,'#555')
mk('SCR-04','Exceptions','Exceptions','US-18, 19, 20 · RULE-03, 04',3,b4,'Notice goes out within 15 minutes (NFR-16); if no contact method exists a call task is created for Customer Service.')
def b5(s):
    s.table(10,96,['Request','Value (AUD)','Tier','Time left (h)','Note','Action'],[('PR-0413 (expedited)','14,800','COO','20','[ note ]','[Approve] [Reject]'),('PR-0414','31,000','CFO','44','[ note ]','[Approve] [Reject]')],[160,100,80,110,110,220])
    s.text(10,200,'Shows only requests in your tier or delegated to you. Reminder at half the time limit; at expiry the delegate gets it.',12,'#555')
mk('SCR-05','Approvals','Approvals','US-23, 24, 25 · RULE-05, 06',4,b5,'Tier limits and clocks are settings, not code (NFR-13).')
def b6(s):
    s.text(10,110,'RT-000871 · order SO-100190 · refund AUD 180',14,bold=True)
    for i,t in enumerate(['[ ] Item returned and matches','[ ] Within the return window','[ ] Proof of purchase seen','[ ] Condition recorded']):s.text(20,140+i*26,t)
    s.btn(10,250,160,'Complete check',False);s.btn(190,250,160,'Refund',True,True)
    s.text(370,270,'Refund stays grey until the check is complete (RULE-08).',12,'#555')
    s.text(10,320,'Above AUD 250 (proposed) the button reads "Send to supervisor" (RULE-10).',12,'#555')
mk('SCR-06','Returns','Return check and refund','US-27, 28, 29, 31 · RULE-08, 09, 10',5,b6,'Check is 4 items; the whole task takes 7 actions on the prototype (D08.12), above the 3-action target for the pick task.')
def b7(s):
    s.table(10,96,['Indicator','Baseline','This week','Threshold'],[('Count accuracy','80.3%','(value)','85% or more'),('Return check rate','68.8%','(value)','90% or more'),('Released within 4 h','14.8%','(value)','Rising'),('Mean approval time','58.8 h','(value)','36 h proposed'),('Weekly active users','none','(value)','70% by week 12')],[260,140,140,200])
    s.text(10,300,'Read only. Filled weekly by flow F-14 (Monday 05:00). "(value)" is a placeholder.',12,'#555')
mk('SCR-07','Indicators','Weekly indicators','US-33, 46',6,b7,'Layout only: no results are shown because none exist.')
def b8(s):
    s.table(10,96,['Setting','Value','Status'],[('AGENT_REFUND_LIMIT','250','PROPOSED'),('COUNT_TOLERANCE_PCT','5','PROPOSED'),('CLOCK_COO','24 h','PROPOSED')],[300,180,200])
    s.text(10,220,'Audit entries (SR-09, SR-10, SR-12 only)',14,bold=True)
    s.table(10,230,['Time','User','Action','Table','Key'],[('09:14','SR-04','UPDATE','customer_order','SO-100231')],[100,100,120,180,180])
mk('SCR-08','Settings','Settings and audit','NFR-07, NFR-13',7,b8,'Read-only in the floor app; edits are made in the operations app by IT administrators.')
for t in SCR:pass
import json;json.dump(SCR,open('screens.json','w'))
print(len(SCR))
