"""Solution demo video: stills of the real mock-ups plus number cards, captions burned in, no voice-over."""
import json, subprocess, os
from PIL import Image, ImageDraw, ImageFont
from p12data import *
S=json.load(open(M12+'/sim_out.json')); P=json.load(open(R+'/11_Deployment/model/p10_facts.json')); M=S['money']
W,H=1920,1080; BLUE=(31,78,121); LIGHT=(233,239,245); INK=(29,39,51); AMB=(255,243,205); RED=(163,38,38)
FD='/usr/share/fonts/opentype/inter/'
def F(sz,b='Regular'): return ImageFont.truetype(FD+f'Inter-{b}.otf',sz)
OUT='/tmp/vid/scenes'; os.makedirs(OUT,exist_ok=True)
def wrap(d,text,font,maxw):
    lines=[];cur=''
    for w_ in text.split():
        t=(cur+' '+w_).strip()
        if d.textlength(t,font=font)<=maxw: cur=t
        else: lines.append(cur);cur=w_
    lines.append(cur);return lines
def base(title,sub=None,tag='SIMULATED OR DESIGN-ONLY: FICTIONAL CASE STUDY'):
    im=Image.new('RGB',(W,H),(246,248,250)); d=ImageDraw.Draw(im)
    d.rectangle([0,0,W,120],fill=BLUE); d.text((70,28),title,font=F(52,'Bold'),fill='white')
    d.rectangle([0,H-64,W,H],fill=LIGHT); d.text((70,H-50),tag+'   ·   Retail360 is an invented retailer; all data is synthetic',font=F(24),fill=(70,85,100))
    return im,d
def caption(d,text,y=H-170):
    d.rectangle([0,y-8,W,y+84],fill=(255,255,255)); 
    f=F(34,'SemiBold'); lines=wrap(d,text,f,W-140)
    for i,l in enumerate(lines[:2]): d.text((70,y+i*44),l,font=f,fill=INK)
def tiles(d,items,y=260,h=300):
    n=len(items); gap=36; w_=(W-140-gap*(n-1))//n
    for i,(big,small,col) in enumerate(items):
        x=70+i*(w_+gap); d.rounded_rectangle([x,y,x+w_,y+h],radius=18,fill='white',outline=(213,221,229),width=3)
        d.text((x+30,y+40),big,font=F(84,'Bold'),fill=col); 
        yy=y+160
        for l in wrap(d,small,F(30),w_-60): d.text((x+30,yy),l,font=F(30),fill=(70,85,100)); yy+=40
def shot(path,title,cap,crop=None):
    im,d=base(title); s=Image.open(path).convert('RGB')
    if crop: s=s.crop(crop)
    mw,mh=1760,720; r=min(mw/s.width,mh/s.height); s=s.resize((int(s.width*r),int(s.height*r)),Image.LANCZOS)
    x=(W-s.width)//2; y=145
    d.rectangle([x-4,y-4,x+s.width+4,y+s.height+4],outline=(180,190,200),width=3); im.paste(s,(x,y)); caption(d,cap); return im
scenes=[]
# 1 title
im=Image.new('RGB',(W,H),BLUE); d=ImageDraw.Draw(im)
d.text((120,330),'Retail360',font=F(150,'Bold'),fill='white'); d.text((124,520),'An end-to-end business analyst case study',font=F(58),fill=(220,232,244))
d.text((124,640),'From a measured business problem to a simulated benefit review, in 12 phases and 174 deliverables',font=F(34),fill=(190,208,226))
d.rounded_rectangle([120,800,1560,880],radius=14,fill=AMB); d.text((148,818),'Fictional retailer · synthetic data · nothing built or signed · all results after go-live are simulated',font=F(28,'SemiBold'),fill=INK)
scenes.append((im,9,'Title'))
# 2 problem
im,d=base('The problem, measured on FY2026 data (180,000 orders)')
tiles(d,[('80.3%','of counted stock lines match the system (target 98%)',RED),('29.6 h','from payment to order release (target 4 h)',RED),('58.8 h','to approve a purchase request (target 8 h)',RED),('56.3%','of survey replies rated 4 or 5 (target 90%)',RED)])
caption(d,'Four of the eight asserted baselines differed from the measured ones by more than 10%, so the real gap was larger than management believed.'); scenes.append((im,10,'Problem'))
# 3 chain
im,d=base('One chain from problem to test')
steps=[('10','business problems'),('6','objectives'),('13','KPIs'),('12','business requirements'),('68','requirements'),('46','user stories'),('146','test cases')]
w_=(W-140-30*6)//7
for i,(n,l) in enumerate(steps):
    x=70+i*(w_+30); d.rounded_rectangle([x,300,x+w_,560],radius=16,fill='white',outline=BLUE,width=4)
    d.text((x+w_//2-d.textlength(n,font=F(76,'Bold'))/2,340),n,font=F(76,'Bold'),fill=BLUE)
    for j,t in enumerate(wrap(d,l,F(28),w_-24)): d.text((x+w_//2-d.textlength(t,font=F(28))/2,460+j*36),t,font=F(28),fill=INK)
    if i<6: d.text((x+w_+3,410),'›',font=F(54,'Bold'),fill=BLUE)
caption(d,'62 of 68 requirements trace back to a business problem and 65 to a KPI. One problem, scattered customer data, was deliberately left out of scope (Final RTM).'); scenes.append((im,10,'Chain'))
# 4-7 mock-ups
scenes.append((shot('/tmp/vid/canvas.png','Design: store and warehouse app (mock-up)','Stock lookup across sites: what is on hand, reserved and available, with the user\'s own site marked (US-01). An HTML mock-up, not a built Power App.',crop=(0,0,1440,700)),9,'Canvas'))
scenes.append((shot('/tmp/vid/model.png','Design: operations app (mock-up)','Order release: paid orders waiting, with hours waiting, so the supervisor can release the oldest first (US-09).',crop=(0,0,1440,420)),9,'Model'))
scenes.append((shot('/tmp/vid/auto2.png','Automation: replay on real FY2026 rows','Each step runs the rule functions on real rows: stock check, exception notice within 15 minutes, approval clock, refund limit. A scripted replay, not a live flow.',crop=(0,0,1000,810)),10,'Automation'))
scenes.append((shot('/tmp/vid/pbi.png','Reporting: operations report (mock-up)','KPI cards computed from the synthetic data with the same logic as the DAX measure catalogue; not a Power BI file.',crop=(0,0,1440,600)),9,'Report'))
# 8 testing
im,d=base('Testing the mock-up, honestly')
tiles(d,[(str(P.get('cases',146)),'test cases designed',BLUE),('81','run: 63 passed, 18 failed',BLUE),('60','not run (no tenant)',RED),('17','defects found; 2 High open',RED)],y=240)
caption(d,'Results are for the mock-up, rule functions and files, not for a built product. User acceptance testing (1 to 12 March 2027) has not been held; the sign-off form is blank.'); scenes.append((im,10,'Testing'))
# 9 deployment
im,d=base('Go-live plan: a pilot, then three waves')
ev=[('Fri 12 Mar 2027','G6 go/no-go'),('Mon 15 Mar','Pilot: WH-01, Marion, Modbury'),('Mon 12 Apr','Wave 1: four stores'),('Mon 3 May','Wave 2: Melbourne'),('Mon 17 May','Wave 3: Sydney'),('Fri 4 Jun','G7 review')]
d.line([260,420,W-260,420],fill=BLUE,width=8); wv=(W-520)//5
for i,(a,b) in enumerate(ev):
    x=260+i*wv; d.ellipse([x-18,402,x+18,438],fill=BLUE if i not in(0,5) else RED)
    d.text((x-d.textlength(a,font=F(30,'Bold'))/2,330),a,font=F(30,'Bold'),fill=INK)
    for j,t in enumerate(wrap(d,b,F(28),wv-30)): d.text((x-d.textlength(t,font=F(28))/2,470+j*36),t,font=F(28),fill=(70,85,100))
d.rounded_rectangle([70,650,W-70,800],radius=16,fill=AMB); d.text((110,672),'Readiness today: 2 of 38 checklist items met; 0 of 5 conditions for the go decision met.',font=F(38,'SemiBold'),fill=INK)
d.text((110,730),'A migration rehearsal on FY2026 files found six required columns with no source.',font=F(34),fill=INK)
caption(d,'Phased deployment beat big bang, parallel and ramped approaches in every one of 5,000 random re-weightings; the scores themselves are judgement.'); scenes.append((im,10,'Deployment'))
# 10 simulated benefits
im,d=base('Simulated benefit: staged route over three years',tag='SIMULATED RESULT: NOT A BUSINESS OUTCOME  ·  Retail360 is an invented retailer')
g=Image.open(FIG+'/R360_P12_CumulativeCash_v1.0.png').convert('RGB'); r=min(980/g.width,720/g.height); g=g.resize((int(g.width*r),int(g.height*r)),Image.LANCZOS); im.paste(g,(70,150))
y=170
for big,txt in [(f"{M['p_pos']*100:.0f}%",'simulated chance the 3-year net present value is above zero'),(f"{M['breakeven_share']*100:.1f}%",'of the cash leakage must be recovered to break even'),('0 of 9','KPIs simulated to reach their target in the first steady year')]:
    d.text((1120,y),big,font=F(80,'Bold'),fill=BLUE); 
    for j,t in enumerate(wrap(d,txt,F(30),700)): d.text((1120,y+100+j*38),t,font=F(30),fill=(70,85,100))
    y+=250
caption(d,'20,000 random draws from the business-case assumptions. About a quarter of each gap closes, so the evaluation bands, not the targets, judge the first year.'); scenes.append((im,10,'Benefits'))
# 11 kpi dashboard
scenes.append((shot('/tmp/vid/kpi.png','KPI evaluation dashboard (simulated until measured)','Type a measured value after go-live and the dashboard sets a status: target met, ahead of plan, on plan, behind plan or no improvement.',crop=(0,100,1440,640)),9,'KPI'))
# 12 limits
im,d=base('What this case study is, and is not')
rows=[('Is','A complete, traceable BA record: investigation, requirements, design, tests, deployment plan, benefits method.'),('Is','Measured baselines and a rehearsed data load on synthetic FY2026 files.'),('Is not','A built system: no Power Platform tenant, 60 test cases not run.'),('Is not','Real approvals: decisions are role-played, sign-off forms are blank.'),('Is not','A business result: every figure after go-live is simulated.')]
y=190
for k,t in rows:
    col=BLUE if k=='Is' else RED; d.rounded_rectangle([70,y,260,y+80],radius=14,fill=col); d.text((100,y+18),k,font=F(40,'Bold'),fill='white')
    for j,l in enumerate(wrap(d,t,F(36),W-380)): d.text((300,y+(8 if len(wrap(d,t,F(36),W-380))>1 else 20)+j*44),l,font=F(36),fill=INK)
    y+=150
scenes.append((im,11,'Limits'))
# 13 end
im=Image.new('RGB',(W,H),BLUE); d=ImageDraw.Draw(im)
d.text((120,380),'Retail360',font=F(120,'Bold'),fill='white'); d.text((124,540),'12 phases · 174 deliverables · 49 syllabus chapters',font=F(50),fill=(220,232,244))
d.text((124,630),'Fictional case study. AI use: see README, “How AI was used”. Simulated results are labelled as such.',font=F(34),fill=(190,208,226)); scenes.append((im,6,'End'))
# ---- render ----
FADE=0.8; FPS=25; clips=[]
for i,(im,dur,name) in enumerate(scenes):
    p=f'{OUT}/s{i:02d}.png'; im.save(p)
    c=f'{OUT}/c{i:02d}.mp4'
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',p,'-vf',f"zoompan=z='min(1+0.00035*on,1.05)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={int((dur+FADE)*FPS)}:s=1280x720:fps={FPS}",'-c:v','libx264','-preset','veryfast','-crf','27','-pix_fmt','yuv420p',c],check=True)
    clips.append((c,dur))
inp=[];
for c,_ in clips: inp+=['-i',c]
fc='';last='[0:v]';off=0;n=len(clips)
for i in range(1,n):
    off+=clips[i-1][1]
    out=f'[v{i}]' if i<n-1 else '[vout]'
    fc+=f"{last}[{i}:v]xfade=transition=fade:duration={FADE}:offset={off:.2f}{out};"; last=out
    # offset accounts for previous overlaps via durations that already include padded FADE
fc=fc.rstrip(';')
dest=ROOT12+'/R360_P12_SolutionDemoVideo_v1.0.mp4'
subprocess.run(['ffmpeg','-y','-loglevel','error']+inp+['-filter_complex',fc,'-map','[vout]','-c:v','libx264','-preset','veryfast','-crf','27','-pix_fmt','yuv420p','-movflags','+faststart',dest],check=True)
tot=sum(d_ for _,d_ in clips)
NARR={'Title':'This is Retail360, an end-to-end business analyst case study for an invented Australian retailer. Everything you will see is synthetic, and results after go-live are simulated.',
'Problem':'The project starts with measurement. On a year of order data, only eighty percent of counted stock lines match the system, an order takes almost thirty hours to release, a purchase approval takes nearly sixty, and satisfaction is fifty-six percent.',
'Chain':'Every item is linked: ten business problems, six objectives, thirteen indicators, twelve business requirements, sixty-eight requirements, forty-six stories and one hundred and forty-six test cases. The final matrix shows where the chain is complete and where it breaks.',
'Canvas':'Here is the store and warehouse app mock-up. A staff member searches a product and sees stock at every site, with their own site marked.',
'Model':'In the operations app, a supervisor sees paid orders and how long each has waited, so the oldest are released first.',
'Automation':'This replay runs the automation rules on real rows from the data: the stock check, the customer notice, the approval clock and the refund limit. It is a replay, not a live flow.',
'Report':'The operations report mock-up computes the key indicators from the synthetic data with the same logic as the measure catalogue.',
'Testing':'Testing was done on the mock-up and the files, because no tenant exists. Of one hundred and forty-six cases, eighty-one were run and seventeen defects were found, two of them high. Sixty cases still need a real build.',
'Deployment':'The plan is a pilot on the fifteenth of March, then three waves. Today, two of thirty-eight readiness items are met and none of the five conditions for a go decision. A rehearsal of the data load already found six missing sources.',
'Benefits':'Benefits are simulated from the business case. About two in three runs recover the investment in three years, and the staged route needs roughly nineteen percent of the leakage recovered to break even. No indicator reaches its target in the first year.',
'KPI':'The dashboard turns that into a first-year yardstick: type the measured value after go-live and it says whether the result is on plan, ahead, behind or showing no improvement.',
'Limits':'To be clear about the limits: this is a complete and traceable record, with measured baselines and a rehearsed data load. It is not a built system, it has no real approvals, and every result after go-live is simulated.',
'End':'Retail360: twelve phases, one hundred and seventy-four deliverables. A fictional case study.'}
t0=0.0; rows=[]
for i,(n,dur) in enumerate([(n,d_) for (_,d_,n) in scenes]):
    start=t0; t0+=dur-FADE if i<len(scenes)-1 else dur
    rows.append([f'{int(start//60)}:{int(start%60):02d}',n,dur,NARR[n],len(NARR[n].split())])
sc=head('SolutionDemoVideoScript','Solution Demo Video: script and notes','D12.12','Ch 49 Integrated Power Platform solution demo · Storytelling for a non-technical audience · Evidence-labelled demonstration','Simulated','Lead BA')
sc+=f"""> The video is `R360_P12_SolutionDemoVideo_v1.0.mp4` ({t0:.0f} seconds, 1280 by 720, no sound). It shows **real stills of the Phase 08 and 09 mock-ups, the replay and the Phase 12 dashboard**, with number cards drawn from the project registers. It is **not a recording of a live system**, because none exists, and every scene carries a banner saying so. The narration below is written for a voice-over (about 2.3 words a second); no audio was recorded in this session.

## 1. Scenes and narration

"""+tbl(['Start','Scene','Seconds','Narration (for voice-over)','Words'],rows)+f"""
## 2. Source of every scene

| Scene | Source |
|---|---|
| Problem | Phase 02 measured baselines (`D02.18`) |
| Chain | Final traceability matrix (`D12.08`) |
| Canvas, model-driven | `D08.09`, `D08.10` HTML mock-ups |
| Automation | `D09.17` replay |
| Report | `D09.10` HTML report |
| Testing | Phase 10 results (`D10.12`) |
| Deployment | `D11.02`, `D11.10`, `D11.04` |
| Benefits, KPI | `D12.01`, `D12.02` (simulated) |

## 3. Notes for recording the voice

- Read at an even pace; the narration was sized to the scene length with a margin of a second or two.
- Keep the words "simulated", "mock-up" and "replay": they are the honest part.
- Subtitles are already burned in as captions; a voice-over adds the story, not new facts.
- The video stays about two minutes so that a hiring manager can watch it before the portfolio page.
"""
w('R360_P12_SolutionDemoVideoScript_v1.0.md',sc)
print('scenes',len(scenes),'total approx',tot)
json.dump([(n,d_) for (_,d_,n) in scenes],open(M12+'/video_scenes.json','w'))
