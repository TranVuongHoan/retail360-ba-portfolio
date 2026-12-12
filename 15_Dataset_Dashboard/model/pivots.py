import uno, time, subprocess, os, sys
from com.sun.star.beans import PropertyValue
from com.sun.star.table import CellRangeAddress, CellAddress
from com.sun.star.sheet.DataPilotFieldOrientation import ROW, COLUMN, DATA, PAGE
from com.sun.star.sheet.GeneralFunction import SUM, AVERAGE, COUNT
src='/home/claude/retail360/15_Dataset_Dashboard/R360_Analytics_Workbook_v1.0.xlsx'
proc=subprocess.Popen(['soffice','--headless','--invisible','--norestore','--accept=socket,host=localhost,port=2002;urp;'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
ctx=None
for _ in range(60):
    try:
        lc=uno.getComponentContext(); res=lc.ServiceManager.createInstanceWithContext('com.sun.star.bridge.UnoUrlResolver',lc)
        ctx=res.resolve('uno:socket,host=localhost,port=2002;urp;StarOffice.ComponentContext'); break
    except Exception: time.sleep(1)
smgr=ctx.ServiceManager; desktop=smgr.createInstanceWithContext('com.sun.star.frame.Desktop',ctx)
def pv(n,v):
    p=PropertyValue(); p.Name=n; p.Value=v; return p
doc=desktop.loadComponentFromURL('file://'+src,'_blank',0,(pv('Hidden',True),))
sheets=doc.Sheets
def lastcol(sh):
    cur=sh.createCursor(); cur.gotoEndOfUsedArea(False); a=cur.RangeAddress; return a.EndColumn,a.EndRow
def make(pivsheet,datasheet,name,rows,cols,datas,anchor=(0,2),pages=()):
    ds=sheets.getByName(datasheet); ec,er=lastcol(ds); idx=sheets.ElementNames.index(datasheet)
    rg=CellRangeAddress(); rg.Sheet=idx; rg.StartColumn=0; rg.StartRow=0; rg.EndColumn=ec; rg.EndRow=er
    ps=sheets.getByName(pivsheet); idx2=sheets.ElementNames.index(pivsheet)
    dpt=ps.DataPilotTables; d=dpt.createDataPilotDescriptor(); d.SourceRange=rg
    flds=d.DataPilotFields
    for f in rows: flds.getByName(f).Orientation=ROW
    for f in cols: flds.getByName(f).Orientation=COLUMN
    for f in pages: flds.getByName(f).Orientation=PAGE
    for f,fn in datas:
        fl=flds.getByName(f); fl.Orientation=DATA; fl.Function=fn
    a=CellAddress(); a.Sheet=idx2; a.Column=anchor[0]; a.Row=anchor[1]
    dpt.insertNewByName(name,a,d)
    return ps
def title(ps,t):
    ps.getCellByPosition(0,0).String=t
P=[]
p=make('Pivot_Orders','Data_Orders','PT_Orders_Revenue',['month'],['channel'],[('order_value',SUM)],anchor=(0,3)); title(p,'Pivot 1: revenue (AUD) by month and channel. Drag fields to change.')
make('Pivot_Orders','Data_Orders','PT_Orders_Category',['category'],['state'],[('order_value',SUM)],anchor=(8,3))
make('Pivot_Orders','Data_Orders','PT_Orders_Late',['channel'],['category'],[('late',AVERAGE)],anchor=(0,22))
make('Pivot_Orders','Data_Orders','PT_Orders_Error',['fulfil_site'],[],[('error_flag',AVERAGE),('processing_hours',AVERAGE),('order_id',COUNT)],anchor=(8,22))
p=make('Pivot_Returns','Data_Returns','PT_Returns_Reason',['reason'],['handled_by'],[('leaked_amount',SUM)],anchor=(0,3)); title(p,'Pivot: refunds without a valid return (AUD) by reason and handler')
make('Pivot_Returns','Data_Returns','PT_Returns_Check',['handled_by'],[],[('standard_check_done',AVERAGE),('decision_hours',AVERAGE),('return_id',COUNT)],anchor=(8,3))
make('Pivot_Returns','Data_Returns','PT_Returns_Month',['month'],[],[('refund_amount',SUM),('leaked_amount',SUM)],anchor=(0,22))
p=make('Pivot_Service','Data_Service','PT_Service_Reason',['reason'],['channel'],[('first_response_hours',AVERAGE)],anchor=(0,3)); title(p,'Pivot: average first response (hours) by reason and contact channel')
make('Pivot_Service','Data_Service','PT_Service_Csat',['reason'],[],[('csat_positive',AVERAGE),('contact_id',COUNT)],anchor=(8,3))
make('Pivot_Service','Data_Service','PT_Service_Month',['month'],[],[('resolved_hours',AVERAGE),('contact_id',COUNT)],anchor=(0,22))
p=make('Pivot_Requests','Data_Requests','PT_Req_Approver',['approver'],[],[('approval_hours',AVERAGE),('value_aud',SUM),('request_id',COUNT)],anchor=(0,3)); title(p,'Pivot: purchase approvals by approver')
make('Pivot_Requests','Data_Requests','PT_Req_Month',['month'],['expedited_freight'],[('request_id',COUNT)],anchor=(8,3))
doc.calculateAll()
out='/home/claude/retail360/15_Dataset_Dashboard/R360_Analytics_Workbook_v1.0_pv.xlsx'
doc.storeToURL('file://'+out,(pv('FilterName','Calc MS Excel 2007 XML'),))
sh=sheets.getByName('Dashboard'); rg=sh.getCellRangeByName('A1:T100')
doc.CurrentController.select(rg) if False else None
pdf=pv('FilterData',uno.Any('[]com.sun.star.beans.PropertyValue',(pv('Selection',rg),)))
doc.storeToURL('file:///tmp/dash.pdf',(pv('FilterName','calc_pdf_Export'),pdf))
doc.close(True)
try: desktop.terminate()
except Exception: pass
proc.wait(timeout=30)
print('saved')
