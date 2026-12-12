import json,asyncio,collections
from playwright.async_api import async_playwright
import chat9
ORD=json.load(open('chat_orders.json'))
by={}
for k,v in ORD.items(): by.setdefault(v['status'],[]).append(k)
D=by['DELIVERED'][0];X=by['DISPATCHED'][0];C=by['CANCELLED'][0];RDY=by['READY'][0]
SESS=[ # scripted dialogs: (steps, intended)
 (['where is my order',D,'yes'],'resolved'),(['track my order',X,'yes thanks'],'resolved'),(['has my order shipped',RDY,'yes'],'resolved'),(['when will my parcel arrive',X,'no'],'escalated'),
 (['order status','SO-000000','SO-000001'],'escalated'),(['where is my order','abc','12'],'escalated'),(['check my delivery',D,'yep'],'resolved'),(['my delivery is late',X,'no it is still late'],'escalated'),
 (['you cancelled my order',C],'escalated'),(['item out of stock after i paid',C],'escalated'),
 (['start a return',D,'changed mind'],'escalated'),(['how do i return',RDY,'faulty'],'escalated'),
 (['i got the wrong item',D,'got a blue one not red'],'escalated'),(['part of my order is missing',RDY,'one box missing'],'escalated'),
 (['talk to a person'],'escalated'),(['human please'],'escalated'),
 (['do you sell gift cards','what is the weather today'],'escalated'),(['hi','goodbye'],'resolved'),
 (['where is my order'],'abandoned'),(['i want to return an item'],'abandoned'),
 (['hello','where is my order',C,'yes'],'resolved'),(['do you price match','track my order',D,'yes'],'resolved'),
 (['order status',RDY,'yeah'],'resolved'),(['speak to an agent'],'escalated')]
async def main():
    out={}
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);pg=await b.new_page();errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto('file:///home/claude/retail360/09_Automation_BI/R360_P09_ChatbotPrototype_v1.0.html')
        # intent routing on the held-out set
        rows=[]
        for u,e in chat9.TESTS:
            g=await pg.evaluate('u=>window.routeV1(u)',u);rows.append((u,e,g,g==e))
        out['routing']=rows
        r1=[]
        for u,e in chat9.TESTS:
            g=await pg.evaluate('u=>window.route(u)',u);r1.append((u,e,g,g==e))
        out['routing_v2_on_set1']=r1
        r2=[]
        for u,e in chat9.TESTS2:
            g=await pg.evaluate('u=>window.route(u)',u);r2.append((u,e,g,g==e))
        out['routing_v2_set2']=r2
        r3=[]
        for u,e in chat9.TESTS2:
            g=await pg.evaluate('u=>window.routeV1(u)',u);r3.append((u,e,g,g==e))
        out['routing_v1_set2']=r3
        # scripted sessions
        await pg.evaluate('window.LOG.length=0')
        results=[]
        for steps,intent in SESS:
            await pg.evaluate('window.newSession()')
            n0=await pg.evaluate('window.LOG.length')
            for s in steps: await pg.evaluate('u=>window.sendText(u)',s)
            await pg.evaluate('window.newSession()')  # closes abandoned
            L=await pg.evaluate('window.LOG.slice()')
            last=[x for x in L if x['session']==L[-1]['session']] if L else []
            # outcome of the session just run = last entry
            results.append((steps[0],intent,L[-1]['outcome'] if len(L)>n0 else 'none',L[-1]['topic'] if len(L)>n0 else ''))
        out['sessions']=results;out['log']=await pg.evaluate('window.LOG')
        out['errs']=errs
        await b.close()
    json.dump(out,open('chat_test.json','w'),indent=1)
    rt=out['routing'];print('v1 set1',sum(r[3] for r in rt),len(rt));print('v2 set1',sum(r[3] for r in out['routing_v2_on_set1']));print('v1 set2',sum(r[3] for r in out['routing_v1_set2']),len(out['routing_v1_set2']));print('v2 set2',sum(r[3] for r in out['routing_v2_set2']),len(out['routing_v2_set2']))
    for r in out['routing_v2_set2']:
        if not r[3]:print('MISS2',r)
    print('sessions',sum(1 for r in out['sessions'] if r[1]==r[2]),len(out['sessions']))
    for r in out['sessions']:
        if r[1]!=r[2]:print('DIFF',r)
    print(errs)
asyncio.run(main())
