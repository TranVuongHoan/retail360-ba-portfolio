"""Phase 11 helpers."""
import json, openpyxl
R='/home/claude/retail360'; ROOT11=R+'/11_Deployment'; M11=ROOT11+'/model'
DATE11='11 December 2026'
FOOT='\n\n---\n> **Fictional case study.** Retail360 is an invented retailer. All figures are synthetic; meetings, rehearsals, go/no-go decisions and sign-offs are simulated, role-played or not yet held. AI use: see README, “How AI was used”.\n'
def head(code,title,deliv,applied,ev,owner='Lead BA'):
    return f"# {deliv} — {title}\n\n`R360_P11_{code}_v1.0`\n**Date:** {DATE11} · **Evidence type:** {ev} · **Owner:** {owner}\n\n> `[Applied knowledge: {applied}]`\n\n---\n\n"
def tbl(h,rows):
    e=lambda x:str(x).replace('|','/').replace('\n',' ')
    return '| '+' | '.join(h)+' |\n|'+'|'.join(['---']*len(h))+'|\n'+'\n'.join('| '+' | '.join(e(c) for c in r)+' |' for r in rows)+'\n'
def w(name,txt):
    open(f'{ROOT11}/{name}','w').write(txt+(FOOT if 'Fictional case study' not in txt else ''));print('wrote',name,len(txt))
def S10():
    return json.load(open(M11+'/p10_facts.json'))
