import sys,json,subprocess,random,csv,io;sys.path.insert(0,'.')
from p9data import *
random.seed(9)
# ---------- D09.05 desktop flow: synthetic POS export + stand-in parser
skus=[f'SKU{n:05d}' for n in range(1,201)];sites=['STR-01','STR-02','STR-03','STR-04']
lines=[]
for i in range(500):
    lines.append([f'2026-11-02 {9+i//60:02d}:{i%60:02d}',random.choice(sites),random.choice(skus),random.randint(1,4),round(random.uniform(5,400),2)])
bad=[]
lines[7][2]='SKU99999';bad.append('unknown SKU')
lines[40][3]='two';bad.append('quantity not a number')
lines[88][1]='STR-77';bad.append('unknown site')
lines[120][3]=-1;bad.append('negative quantity')
lines.insert(250,['time','site','sku','qty','amount']);bad.append('repeated header row')
buf=io.StringIO();wr=csv.writer(buf);wr.writerow(['time','site','sku','qty','amount']);wr.writerows(lines);open(f'{ROOT9}/samples/pos_export_sample.csv','w').write(buf.getvalue())
def standin(path):
    ok,rej=[],[]
    for i,row in enumerate(csv.DictReader(open(path)),2):
        why=None
        if row['sku']=='sku':why='repeated header row'
        elif row['sku'] not in skus:why='unknown SKU'
        elif row['site'] not in sites+[f'STR-{n:02d}' for n in range(5,13)]:why='unknown site'
        else:
            try:
                q=int(row['qty']); why='negative quantity' if q<0 else None
            except: why='quantity not a number'
        (rej.append((i,why)) if why else ok.append(row))
    return ok,rej
ok,rej=standin(f'{ROOT9}/samples/pos_export_sample.csv')
assert len(rej)==5 and len(ok)==496 and sorted(w for _,w in rej)==sorted(bad),(len(ok),rej)
md=head('DesktopFlowPrototype','Desktop Flow Prototype','D09.05','Ch 43 Desktop flow (Power Automate Desktop) · attended and unattended runs · UI automation · file handling','Design-only; the parser stand-in run is Actual on a synthetic file')
md+=f"""> A desktop flow is only needed if the POS can neither drop a file nor offer an API (INT-02; T07 export proof). This prototype designs that fallback and checks the part that can be checked without the POS: reading and validating an export file. The prototype did **not** drive any POS screen.

## 1. When it applies

| Situation (found by T07) | Route |
|---|---|
| POS drops a CSV on a schedule | F-01 reads the file; **no desktop flow** |
| POS has a reports API | F-01 calls it through a connector; **no desktop flow** |
| POS only exports from its screen | Desktop flow below, run unattended on one workstation |
| None of these | Stock levels fall back to a twice-daily manual import (CR-04); this is the fallback and the expected result of RSK-16 |

## 2. Desktop flow design `R360-DF-01 PosHourlyExport`

| # | Action (Power Automate Desktop) | Detail |
|---|---|---|
| 1 | Run application | Open the POS back-office client on the service workstation |
| 2 | Wait for window | Window title contains "Back Office"; time out after 60 s |
| 3 | Sign in | Read the credential from the credential store (never in the flow or the repository); the service account has report rights only |
| 4 | Click menu | Reports, then Sales by line |
| 5 | Set filters | From: last run mark; to: now; all sites |
| 6 | Click Export, CSV | Save as `pos_YYYYMMDDHH.csv` in the drop folder |
| 7 | Wait for file | Up to 120 s; check size above 1 KB |
| 8 | Close application | Always, also on failure |
| 9 | Return output | File name and row count to the calling cloud flow |

**Error handling:** each UI step has a timeout and a screenshot on failure (stored without customer data on screen); three failed runs in a row stop the schedule and notify the Warehouse Manager. A POS update that changes labels breaks selectors; the workstation is excluded from automatic POS updates until the flow is re-tested.

**Run mode and licence:** unattended runs need a machine to be signed in and an unattended licence (unverified, ISS-16). One workstation, one flow at a time. It must not run during a POS maintenance window.

## 3. What was checked: the file reader

The sample file `samples/pos_export_sample.csv` is invented: 500 sale lines, four sites, 200 SKUs, plus six defects placed on purpose. A short Python stand-in (`model/build9c.py`) applies the validation F-01 would apply.

"""+tbl(['Check','Result'],[('Rows in the file (excluding the header)',501),('Accepted',len(ok)),('Rejected',len(rej)),('Rejects by reason',', '.join(f'{w} ({n})' for w,n in sorted({w:[x for _,x in rej].count(w) for _,w in rej}.items()))),('All six placed defects found, no false rejects','check OK')])+"""
The test shows the validation rules are specific enough to be coded. It says nothing about speed, the real file layout, or screen automation.

## 4. Limits

- The real POS and its export are unknown (ISS-10 and T07 are open); column names are invented.
- Selectors, timings and the licence are untested. A desktop flow is the most fragile kind of automation; the design prefers a file drop or an API.
- No time saving is claimed.
"""
w('R360_P09_DesktopFlowPrototype_v1.0.md',md)
# ---------- D09.06 business process flow
o=load('orders',['payment_ts','release_ts','dispatch_ts','delivered_ts','ready_for_collect_ts','order_ts'])
st={}
st['pay_rel']=o.processing_hours.mean()
st['rel_disp']=((o.dispatch_ts-o.release_ts).dt.total_seconds()/3600).mean()
home=o[o.channel!='Click and collect']
st['disp_deliv']=((home.delivered_ts-home.dispatch_ts).dt.total_seconds()/3600).mean()
st['disp_ready']=((o.ready_for_collect_ts-o.dispatch_ts).dt.total_seconds()/3600).mean()
cc=o[o.channel=='Click and collect']
st['rel_ready_cc']=((cc.ready_for_collect_ts-cc.release_ts).dt.total_seconds()/3600).mean()
st['n_cc']=len(cc);st['n_home']=len(home);st['neg_disp']=int((o.dispatch_ts<o.release_ts).sum());st['no_deliv_ts']=int(home.delivered_ts.isna().sum())
json.dump(st,open('bpf_stats.json','w'),default=float)
mmd='''stateDiagram-v2
 [*] --> PLACED
 PLACED --> PAID: payment confirmed
 PAID --> RELEASED: stock available (RULE-01), supervisor releases
 PAID --> CANCELLED: cancelled
 RELEASED --> PICKED: all lines picked
 RELEASED --> Exception: short pick (RULE-03)
 PICKED --> DISPATCHED: home delivery or store-assisted
 PICKED --> READY: click and collect
 Exception --> RELEASED: stock found or substitute agreed
 Exception --> CANCELLED: customer notified (RULE-04)
 DISPATCHED --> DELIVERED: delivery time recorded (RULE-17)
 READY --> DELIVERED: collected
 DELIVERED --> [*]
 CANCELLED --> [*]
'''
open('bpf.mmd','w').write(mmd)
print('mmdc',subprocess.run(['/tmp/mm/node_modules/.bin/mmdc','-p','/tmp/mm/pp.json','-i','bpf.mmd','-o',f'{ROOT9}/R360_P09_BusinessProcessFlow_v1.0.svg'],capture_output=True).returncode)
md=head('BusinessProcessFlow','Business Process Flow','D09.06','Ch 44 Business Process Flow · BPF designer · stages and steps · conditions and branching · validate, save, activate · BPF security','Design-only; stage timings are Actual on synthetic data')
md+=f"""> The order process flow shows people which stage an order is in and what must be true to move on. It is a guide on the order form in the model-driven app (D08.10), not a second set of rules: the rules stay in the tables (RULE-22) and in flows F-04, F-05 and F-06. Diagram: `R360_P09_BusinessProcessFlow_v1.0.svg`.

![Order status moves](R360_P09_BusinessProcessFlow_v1.0.svg)

## 1. Stages, steps and conditions

| Stage | Required steps (cannot move on until set) | Moves to | Condition |
|---|---|---|---|
| 1 Paid | Payment time; known category (RULE-16) | Release | Payment confirmed |
| 2 Release | Available stock for every line (RULE-01); released by the supervisor team (BR-DV-11) | Pick | Release time written; a weekend order is released by the on-duty supervisor within 12 hours (RULE-02) |
| 3 Pick | All lines picked or an exception raised (RULE-03) | Hand over | If a line is short: branch to Exception |
| 3a Exception | Reason; customer notified once (RULE-04); resolution chosen | Release or Cancelled | Close is blocked until a notification row exists (F-06) |
| 4 Hand over | Channel decides: **home or store-assisted** dispatch time and carrier; **click and collect** ready time | Close | Branch on channel |
| 5 Close | Delivery time for home delivery (RULE-17) or collection | Delivered | Delivered needs a time |

**Branching:** the stage after Pick depends on the channel (a condition on `channel`); the Exception stage is a side branch that returns to Release or ends in Cancelled. A BPF cannot loop forever: after three returns to Release the form asks the supervisor to review.

## 2. Stage clocks as measured (FY2026, synthetic)

"""+tbl(['Stage gap','Mean hours','Orders','Comment'],[('Paid to release',f"{st['pay_rel']:.1f}",'180,000','Target 4 hours (KPI-03); pulled up by weekends'),('Release to dispatch',f"{st['rel_disp']:.1f}",f"{int((o.dispatch_ts.notna()&o.release_ts.notna()).sum()):,}",'All channels with both times recorded'),('Dispatch to delivered (home and store-assisted)',f"{st['disp_deliv']:.1f}",f"{st['n_home']-st['no_deliv_ts']:,}",f"{st['no_deliv_ts']:,} home or store-assisted orders have no delivery time in the data"),('Release to ready (click and collect)',f"{st['rel_ready_cc']:.1f}",f"{st['n_cc']:,}",'Stage 4 for collect orders')])+f"""
The clocks let the BPF show an amber banner when a stage runs past its target. Targets other than the 4-hour release are not agreed; the amber thresholds are left empty in the design until Operations sets them. The cleaned data has {st['neg_disp']} orders with dispatch before release (D02.03 set those dispatch times to missing); the BPF would refuse that move (RULE-22).

## 3. Security

- The BPF respects table privileges (D08.07): a user who cannot write the order cannot advance the stage; the executive viewer sees no BPF.
- The Release stage action is shown only to SR-04; others see it read-only.
- A BPF instance row is a normal table row; it holds no customer data.

## 4. Build notes

Validate (each stage has one step with a required field, no stage unreachable), save, then activate in DEV; export in the managed solution with the order form. Conditions are written in the designer (no code). A BPF adds one row per order, so it adds to capacity (ISS-17); the BPF is the first thing to drop if capacity is short, because the status column already shows the stage.

## 5. Limits

- Not built in a BPF designer; Phase 08's order form is an HTML mock-up.
- Weekend and holiday logic is in the flows, not the BPF.
- Stage timings are of synthetic data and describe the old way of working.
"""
w('R360_P09_BusinessProcessFlow_v1.0.md',md)
