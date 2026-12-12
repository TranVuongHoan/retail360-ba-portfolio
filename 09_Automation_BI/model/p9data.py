"""Phase 09 single source: loads the Phase 02 clean synthetic data and replays Phase 08 flow rules on it."""
import pandas as pd, numpy as np, json, os
D='/home/claude/retail360/02_Business_Investigation/data/'
ROOT9='/home/claude/retail360/09_Automation_BI'
DATE9='13 November 2026'
FOOT='\n\n---\n> **Fictional case study.** Retail360 is an invented retailer. All figures are synthetic; meetings, walkthroughs and sign-offs are simulated or role-played. AI use: see README, “How AI was used”.\n'
def load(t,dates=()):
    df=pd.read_csv(D+f'clean_{t}.csv.gz')
    for c in dates: df[c]=pd.to_datetime(df[c])
    return df
def head(code,title,deliv,applied,ev):
    return f"# {deliv} — {title}\n\n`R360_P09_{code}_v1.0`\n**Date:** {DATE9} · **Evidence type:** {ev} · **Owner:** Lead BA\n\n> `[Applied knowledge: {applied}]`\n\n---\n\n"
def tbl(h,rows):
    e=lambda x:str(x).replace('|','/').replace('\n',' ')
    return '| '+' | '.join(h)+' |\n|'+'|'.join(['---']*len(h))+'|\n'+'\n'.join('| '+' | '.join(e(c) for c in r)+' |' for r in rows)+'\n'
def w(name,txt):
    open(f'{ROOT9}/{name}','w').write(txt+(FOOT if 'Fictional case study' not in txt else ''));print('wrote',name,len(txt))
