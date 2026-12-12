"""Phase 10 single source: paths, headers, tables, and parsers for the acceptance criteria and the RTM."""
import re, json, openpyxl
R='/home/claude/retail360'; ROOT10=R+'/10_Testing_UAT'; EV=ROOT10+'/evidence'
DATE10='11 December 2026'
FOOT='\n\n---\n> **Fictional case study.** Retail360 is an invented retailer. All figures are synthetic; meetings, walkthroughs, UAT sessions and sign-offs are simulated or role-played. AI use: see README, “How AI was used”.\n'
def head(code,title,deliv,applied,ev,owner='Lead BA'):
    return f"# {deliv} — {title}\n\n`R360_P10_{code}_v1.0`\n**Date:** {DATE10} · **Evidence type:** {ev} · **Owner:** {owner}\n\n> `[Applied knowledge: {applied}]`\n\n---\n\n"
def tbl(h,rows):
    e=lambda x:str(x).replace('|','/').replace('\n',' ')
    return '| '+' | '.join(h)+' |\n|'+'|'.join(['---']*len(h))+'|\n'+'\n'.join('| '+' | '.join(e(c) for c in r)+' |' for r in rows)+'\n'
def w(name,txt):
    open(f'{ROOT10}/{name}','w').write(txt+(FOOT if 'Fictional case study' not in txt else ''));print('wrote',name,len(txt))
def parse_ac():
    out=[]
    for l in open(R+'/06_Requirements/R360_P06_AcceptanceCriteria_v1.0.md'):
        m=re.match(r'\| (AC-\d+\.\d+) \| (US-\d+) \| (.*?) \| (.*?) \| (.*?) \|$',l.strip())
        if m: out.append(dict(ac=m[1],story=m[2],given=m[3],when=m[4],then=m[5]))
    return out
def parse_rtm():
    ws=openpyxl.load_workbook(R+'/06_Requirements/R360_P06_TraceabilityMatrix_Initial_v1.0.xlsx',data_only=True)['RTM']
    rows=[r for r in ws.iter_rows(min_row=2,values_only=True) if r[0]]
    return rows
def story_maps():
    s2fr={};s2ru={};s2pr={}
    for r in parse_rtm():
        for s in re.findall(r'US-\d+',str(r[5])):
            s2fr.setdefault(s,[]).append(r[0]); s2pr.setdefault(s,r[3])
            for ru in re.findall(r'RULE-\d+',str(r[8])): s2ru.setdefault(s,set()).add(ru)
    return s2fr,s2ru,s2pr

def story_epic():
    m={}
    for r in parse_rtm():
        for s in re.findall(r'US-\d+',str(r[5])): m.setdefault(s,r[4])
    return m
SMOKE={'AC-01.1','AC-10.1','AC-10.2','AC-12.2','AC-20.1','AC-29.1','AC-31.1','AC-35.1','I-chain','N-07a'}
