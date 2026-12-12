"""Phase 05 single source of inputs. All figures fictional; estimates are assumptions unless graded otherwise."""
LEAK = {  # Phase 02 re-test (D02.18 s4), grade, labour-time share flag, cashable factor (ASSUMPTION)
 'L1':('Cancelled orders (overselling)',142243,'M',1.0),
 'L2':('Order errors: re-pick, re-ship',134698,'M',1.0),
 'L3':('Manual re-keying and reconciliation',152555,'L',0.5),
 'L4':('Expedited freight (slow approval)',48495,'M',1.0),
 'L5':('Manual management packs',47856,'L',0.5),
 'L6':('Returns leakage',20011,'M',1.0),
 'L7':('Customer service overtime and agency',46000,'H',1.0),
 'L8':('Carrying cost of excess safety stock',44540,'L',0.6),
}
RATE=0.10; RAMP=[0.5,1,1,1,1]
P_ASM03=0.7; M_ASM03=0.6
PROB=(0.25,0.5,0.25)  # worst, likely, best
OPTS = {  # id: (name, build cost, ongoing per year, worst, likely, best, depends on ASM-03, before freeze)
 'OPT-00':('Do nothing',0,0,0,0,0,0,1),
 'OPT-01':('Policy and standards only (IMP-01 to IMP-08)',20000,0,0.05,0.12,0.20,0,1),
 'OPT-02':('Light automation on existing systems (flows, shared stock sheet)',120000,15000,0.10,0.25,0.40,1,1),
 'OPT-03':('Integrated modules M-01 to M-08 as scoped',450000,67500,0.15,0.40,0.65,1,0),
 'OPT-04':('Buy a packaged order and warehouse system',900000,135000,0.20,0.50,0.75,1,0),
}
INV=dict(days26=86.3524,days24=78.1516,cogs26=14_160_000)
def pools():
    full=sum(v[1] for v in LEAK.values())
    cash=sum(v[1]*v[3] for v in LEAK.values())
    hm=sum(v[1]*v[3] for v in LEAK.values() if v[2] in 'HM')
    return full,cash,hm
def exp_share(o): return sum(p*s for p,s in zip(PROB,OPTS[o][3:6]))
def factor(o): return (P_ASM03+(1-P_ASM03)*M_ASM03) if OPTS[o][6] else 1.0
def npv(o,pool,years=3,r=RATE,cost_mult=1.0):
    n,c,og,*_=OPTS[o]
    ben=pool*exp_share(o)*factor(o)
    v=-c*cost_mult
    for t in range(1,years+1): v+=(ben*RAMP[t-1]-og)/(1+r)**t
    return v
if __name__=='__main__':
    f,c,h=pools();print(f,round(c),round(h))
    for o in OPTS:
        print(o,[round(npv(o,p)) for p in (f,c,h)],'5y',round(npv(o,c,5)),'share',exp_share(o),factor(o))
    print('excess inv',(INV['days26']-INV['days24'])*INV['cogs26']/365)
