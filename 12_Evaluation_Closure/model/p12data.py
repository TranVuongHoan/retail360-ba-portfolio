"""Phase 12 helpers."""
import json, openpyxl
R='/home/claude/retail360'; ROOT12=R+'/12_Evaluation_Closure'; M12=ROOT12+'/model'; FIG=ROOT12+'/figures'
DATE12='11 December 2026'
FOOT='\n\n---\n> **Fictional case study.** Retail360 is an invented retailer. All figures are synthetic. Every result after go-live is a simulated result from stated assumptions, not a business outcome; meetings, reviews and sign-offs are simulated, role-played or not yet held. AI use: see README, “How AI was used”.\n'
def head(code,title,deliv,applied,ev,owner='Lead BA'):
    return f"# {deliv} — {title}\n\n`R360_P12_{code}_v1.0`\n**Date:** {DATE12} · **Evidence type:** {ev} · **Owner:** {owner}\n\n> `[Applied knowledge: {applied}]`\n\n---\n\n"
def tbl(h,rows):
    e=lambda x:str(x).replace('|','/').replace('\n',' ')
    return '| '+' | '.join(h)+' |\n|'+'|'.join(['---']*len(h))+'|\n'+'\n'.join('| '+' | '.join(e(c) for c in r)+' |' for r in rows)+'\n'
def w(name,txt,root=None):
    root=root or ROOT12
    open(f'{root}/{name}','w').write(txt+(FOOT if 'Fictional case study' not in txt else ''));print('wrote',name,len(txt))
