import openpyxl
from openpyxl.styles import Font,PatternFill,Alignment,Border,Side
from openpyxl.formatting.rule import CellIsRule
from openpyxl.utils import get_column_letter as L
HF=PatternFill('solid',fgColor='1F3864'); thin=Side(style='thin',color='BFBFBF')
def hdr(ws,row=1):
    for c in ws[row]:
        if c.value is not None: c.fill=HF; c.font=Font(bold=True,color='FFFFFF'); c.alignment=Alignment(wrap_text=True,vertical='top')
def sheet(wb,title,header,rows,widths=None,first=False,freeze='A2',filt=True,status_cols=()):
    ws=wb.active if first else wb.create_sheet(title); ws.title=title
    ws.append(header); 
    for r in rows: ws.append(list(r))
    hdr(ws)
    for i,wd in enumerate(widths or [],1): ws.column_dimensions[L(i)].width=wd
    for row in ws.iter_rows(min_row=2):
        for c in row: c.alignment=Alignment(wrap_text=True,vertical='top')
    if freeze: ws.freeze_panes=freeze
    if filt and rows: ws.auto_filter.ref=f'A1:{L(len(header))}{len(rows)+1}'
    for ci in status_cols:
        col=L(ci); rng=f'{col}2:{col}{len(rows)+1}'
        for txt,color in [('Pass','C6EFCE'),('Fail','FFC7CE'),('Blocked','FFEB9C'),('Not run','D9D9D9'),('Error','FFC7CE')]:
            ws.conditional_formatting.add(rng,CellIsRule(operator='equal',formula=[f'"{txt}"'],fill=PatternFill('solid',bgColor=color,fgColor=color)))
    return ws
def about(wb,title,lines,first=True):
    ws=wb.active if first else wb.create_sheet(title); ws.title=title
    for i,l in enumerate(lines,1):
        ws.cell(i,1,l).alignment=Alignment(wrap_text=True,vertical='top')
    ws['A1'].font=Font(bold=True,size=13); ws.column_dimensions['A'].width=130
    return ws
ABOUT_FOOT='Fictional case study. All data is synthetic; meetings, UAT sessions and sign-offs are simulated or role-played. AI use: see README, “How AI was used”.'
