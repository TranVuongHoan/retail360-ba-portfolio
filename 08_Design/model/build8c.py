from p8data import *
import openpyxl,json
from openpyxl.styles import Font,PatternFill,Alignment
HF=PatternFill('solid',fgColor='1F3864')
def hdr(ws,r=1):
    for c in ws[r]:c.fill=HF;c.font=Font(bold=True,color='FFFFFF');c.alignment=Alignment(wrap_text=True,vertical='top')
def wrap(ws):
    for row in ws.iter_rows(min_row=2):
        for c in row:c.alignment=Alignment(wrap_text=True,vertical='top')
def widths(ws,L):
    for i,wd in enumerate(L):ws.column_dimensions[openpyxl.utils.get_column_letter(i+1)].width=wd
# ===== D08.04 connectors + licence + capacity
wb=openpyxl.Workbook();sm=wb.active;sm.title='Summary'
cn=wb.create_sheet('Connectors')
cn.append(['ID','Connector or interface','Used for','Interface (D04)','Direction','Stories / requirements','Class (to verify in tenant)','DLP group (D08.05)','In OPT-02 scope?','Status of evidence','Note'])
hdr(cn)
C=[('CN-01','Microsoft Dataverse','Shared record, all app and flow data','—','Both','All; NFR-05, 07','Standard connector; Dataverse use needs a premium licence for app users','Business','Yes','Design-only','Core store of record'),
('CN-02','Office 365 Outlook','Approval reminders, internal notices, fallback customer email','INT-12','Out','US-19, 25, 26; NFR-16','Standard','Business','Yes','Design-only','A shared mailbox is used as sender, not a personal one'),
('CN-03','Notification provider (SMS and email), not yet chosen','Customer notice within 15 minutes','INT-12','Out','US-19; NFR-16; RULE-18','Custom connector or HTTP: premium','Business (custom, named)','Yes','Open (ISS-15)','No provider chosen; Outlook email is the fallback'),
('CN-04','POS and web order feed (file drop or API)','Orders, sales and hourly stock','INT-08','In','US-07, 09; NFR-03; ASM-03','File drop via SharePoint or SFTP: standard. API: custom connector, premium','Business','Yes','Unproven (RSK-16, ISS-10)','IT spike T07 decides file or API; fallback twice daily (CR-04)'),
('CN-05','Availability back to web and POS','Stock availability published to the web store','INT-09','Out','FR-02 (outbound part)','Custom connector, premium','Business','No (deferred)','Design-only','Needs the web platform to accept it; not in OPT-02 pilot'),
('CN-06','Carrier API','Dispatch and tracking','INT-10','Both','US-13','Custom connector, premium','Business','No (manual tracking number in pilot)','Design-only','US-13 records carrier and number by hand'),
('CN-07','Finance export (file)','Refunds and approvals to finance, nightly','INT-11','Out','FR (finance reporting)','SharePoint or SFTP file drop: standard','Business','Yes (simple CSV)','Design-only','NFR-15 CSV export'),
('CN-08','Microsoft Entra ID (identity)','Sign-in, groups to security roles','INT-13','In','US-35; NFR-05','Native (no connector licence)','Business','Yes','Design-only','Groups map to SR-01 to SR-12'),
('CN-09','SharePoint','File drop, training records, checklists','—','Both','US-38, 40','Standard','Business','Yes','Design-only','Not used for stock data'),
('CN-10','Excel Online (Business)','One-off import of private stock sheets','—','In','US-02, 45','Standard','Business','Yes (transitional)','Design-only','Retired after go-live (US-45)'),
('CN-11','Power BI','Weekly view of indicators','—','Out','US-33, 46, 34','Separate licence (Pro or capacity): not costed','Business','Phase 09','Design-only','Model-driven chart used first (D08.10)'),
('CN-12','Approvals (Power Automate)','Optional approval cards','—','Both','US-23, 24','Standard','Business','Maybe','Design-only','Own table and flow used instead so the clock and audit are in one place')]
for c in C:cn.append(list(c))
widths(cn,[7,34,36,10,9,22,40,18,18,22,46]);wrap(cn);cn.freeze_panes='C2'
nC=cn.max_row
# licence
lc=wb.create_sheet('Licence estimate')
lc.append(['Item','Value','Source or assumption']);hdr(lc)
rows=[('Power Apps Premium list price, AUD per user per month (excl GST), paid yearly',29.90,'Microsoft AU pricing page, read on 11 Dec 2026 (real-world date, later than the case-study date of this document). A list-price rise from 1 Jan 2027 is announced in USD, so the figure will move. Not a quote.'),
('Months paid in the plan window',12,'Assumption: annual billing for the whole year'),
('Named users (all D02.14 internal roles, excluding executive viewers)',f'={sum(r[2] for r in ROLES)}-5','D02.14 role counts: 151 less 5 executive viewers'),
('Share of users licensed in year one (pilot 3 sites, then waves)',0.6,'Assumption: staggered rollout means about 60% of user-months in the first year; owner: CFO to confirm'),
('Licence cost if all users paid for 12 months (AUD)','=B4*B2*B3','List price, no discount'),
('Licence cost with staggered rollout (AUD)','=B6*B5','Assumption-based'),
('Licence budget line in the charter (AUD)',70000,'Charter budget (D01.09): licences 70k'),
('Headroom against the line (AUD)','=B8-B7','Positive means within budget'),
('Power Automate per-user or per-flow licences','not costed','Scheduled flows run by the service account may need their own licence. Price not retrieved (ISS-17)'),
('Power BI licences','not costed','Phase 09'),
('Check: staggered estimate within the line','=IF(B9>=0,"check OK","Over the line")','')]
for r in rows:lc.append(list(r))
for i in (2,3,4,5,6,7,8,9):lc.cell(i,2).number_format='#,##0.00' if i==2 else '#,##0'
lc.cell(5,2).number_format='0%'
widths(lc,[70,16,90]);wrap(lc)
# capacity
cp=wb.create_sheet('Capacity estimate')
cp.append(['Table group','Rows per year','Bytes per row (assumed)','MB per year','Basis']);hdr(cp)
CAP=[('customer_order',180000,1200,'FY2026 orders (D01.03); row size assumed'),('order_line','=B2*B14',600,'Lines per order assumption below'),('stock_movement','=B3*1.5',450,'Assumption: 1.5 movements per line (sale, pick, adjustments)'),('stock_level',50000,300,'5,000 SKUs x 14 sites with some zeros (NFR-12 scale)'),('stock_count',60000,300,'Assumption: weekly counts of a sample'),('exception_record',20000,500,'Assumption'),('return_request',10000,400,'Assumption'),('audit_log','=B4*2+B3*0.5',500,'Assumption: audit on stock, refund and approval changes')]
for g,r,b,basis in CAP:
    i=cp.max_row+1;cp.append([g,r,b,f'=B{i}*C{i}/1048576',basis])
cp.append(['Total per year (MB)',None,None,f'=SUM(D2:D{cp.max_row})',''])
cp.append(['Total per year (GB)',None,None,f'=D{cp.max_row}/1024',''])
cp.append(['Three-year total (GB)',None,None,f'=D{cp.max_row}*3',''])
cp.append(['Overhead for indexes and system columns',None,None,1.5,'Assumption multiplier'])
cp.append(['Lines per order (assumption)',2.0,None,None,'The synthetic dataset has no order lines (D04), so this is a guess'])
cp.append(['Three-year total with overhead (GB)',None,None,f'=D{cp.max_row-2}*D{cp.max_row-1}',''])
cp.append(['Included Dataverse entitlement quoted on AU page (GB)',2,None,None,'Microsoft AU pricing page: a 2 GB database entitlement is listed; other regional pages list 250 MB. Which applies to this tenant is unconfirmed (ISS-17).'])
cp.append(['Check: three-year need above the quoted entitlement?',None,None,f'=IF(D{cp.max_row-1}>B{cp.max_row},"Above: plan extra capacity or archive","Within")',''])
widths(cp,[44,16,22,14,90]);wrap(cp)
sm.append(['Measure','Value']);hdr(sm)
sm.append(['Connectors and interfaces listed',f'=COUNTA(Connectors!A2:A{nC})'])
sm.append(['In OPT-02 scope (Yes)',f'=COUNTIF(Connectors!I2:I{nC},"Yes*")'])
sm.append(['Premium or custom (licence impact)',f'=COUNTIF(Connectors!G2:G{nC},"*premium*")+COUNTIF(Connectors!G2:G{nC},"*Custom*")-COUNTIFS(Connectors!G2:G{nC},"*premium*",Connectors!G2:G{nC},"*Custom*")'])
sm.append(['Open or unproven evidence',f'=COUNTIF(Connectors!J2:J{nC},"Open*")+COUNTIF(Connectors!J2:J{nC},"Unproven*")'])
sm.append(['All connectors placed in a DLP group',f'=IF(COUNTBLANK(Connectors!H2:H{nC})=0,"check OK","MISSING")'])
sm.append(['Licence estimate, staggered (AUD)',"='Licence estimate'!B7"])
sm.append(['Three-year Dataverse need with overhead (GB, assumed)',f"='Capacity estimate'!D{cp.max_row-2}"])
sm.append([]);sm.append(['Honest limits: connector classes follow Microsoft documentation as understood in 2026 and must be checked in the tenant. Volumes and row sizes are assumptions. Prices are list prices from one page and are not a quote. No Power Platform environment was used.'])
widths(sm,[60,24]);wrap(sm)
wb.save(f'{ROOT8}/R360_P08_IntegrationConnectorInventory_v1.0.xlsx')
