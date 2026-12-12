import json,asyncio,sys
from playwright.async_api import async_playwright
RD=json.load(open('report_data.json'))
async def main():
    res=[];errs=[]
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);pg=await b.new_page()
        pg.on('pageerror',lambda e:errs.append(str(e)));pg.on('console',lambda m:errs.append(m.text) if m.type=='error' else None)
        await pg.goto('file:///home/claude/retail360/09_Automation_BI/R360_P09_PowerBIReport_v1.0.html')
        t=await pg.inner_text('#page');res.append(('overview shows 180,000 orders','180,000' in t))
        await pg.select_option('#site','STR-01');t=await pg.inner_text('#page');res.append(('slicer STR-01 shows its order count',f"{RD['DATA']['STR-01']['orders']:,}" in t))
        for i,name in enumerate(['Overview','Orders','Returns and service','Approvals and stock','Key influencers']):
            await pg.click(f'nav button[data-i="{i}"]');t=await pg.inner_text('#page');res.append((f'page {name} renders',len(t)>40))
        await pg.click('nav button[data-i="1"]');n=await pg.locator('#page svg').count();res.append(('orders page has 2 charts',n==2))
        await pg.click('nav button[data-i="4"]');t=await pg.inner_text('#page');res.append(('key influencers lists stock issue first','Stock issue at pick' in t))
        await pg.screenshot(path='/tmp/report.png');await b.close()
    res.append(('no page or console errors',not errs))
    json.dump({'res':res,'errs':errs},open('report_test.json','w'))
    for r in res:print(r)
asyncio.run(main())
