import json, random
from p11data import *
re_=json.load(open(M11+'/rehearsal1.json')); mp=json.load(open(M11+'/map_out.json')); rd=json.load(open(M11+'/ready_out.json'))
o=re_['open']; od=re_['orders']
# ================= D11.01 strategy assessment
crit=[('Risk to trading (peak, orders, refunds)',25),('Ability to go back (rollback)',20),('One stock record, no split data',15),('Load on training and support',15),('Time to first benefit',10),('Cost and effort',10),('Fit with constraints (freeze, window to 4 Jun, two warehouses)',5)]
opts={'Big bang (all 14 sites on one date)':[1,1,4,1,5,4,1],
'Phased: pilot, then three waves, manual routines kept 5 working days (planned)':[4,4,4,4,3,3,5],
'Parallel (old and new side by side at every site)':[5,5,1,2,2,1,3],
'Ramped (a few functions or users at every site, growing)':[3,3,2,3,3,3,3]}
W=[w for _,w in crit]
def score(wts,v): return sum(a*b for a,b in zip(wts,v))/sum(wts)
base={k:round(score(W,v),2) for k,v in opts.items()}
random.seed(11); names=list(opts); win={k:0 for k in names}; N=5000
for _ in range(N):
    wts=[w*random.uniform(0.5,1.5) for w in W]
    sc={k:score(wts,v) for k,v in opts.items()}
    win[max(sc,key=sc.get)]+=1
best=max(base,key=base.get)
t=head('DeploymentStrategyAssessment','Deployment Strategy Assessment','D11.01','Ch 29 Deployment strategies · Big bang · Phased · Parallel · Ramped · Rollout risk','Design-only (scores are judgement)')
t+=f"""> Which way should Retail360 go live? Four approaches are compared on seven weighted criteria. The release plan already chose a pilot followed by waves (D07.10); this document tests that choice and says what would change it. The scores are the author's judgement from the evidence in earlier phases; the weights are tested by changing them at random.

## 1. The options
| Option | What it means here |
|---|---|
| Big bang | All 12 stores and 2 warehouses switch to the shared stock record and the new routines on one date |
| Phased | A pilot at WH-01, Marion and Modbury, then three waves by warehouse group (planned, D07.10) |
| Parallel | The old routines and the new system both run at every site for a period and are compared |
| Ramped | Every site starts with a few functions (for example stock lookup) and more are added over weeks |

## 2. Why the choice is not obvious
- The problem being solved is that stock, order and customer information sit in several tools that disagree. A parallel run keeps two records that will disagree by design, so it tests the new system but recreates the old problem for the length of the run.
- The window is tight (to 4 June 2027, CR-07), a freeze blocks change until 31 January, and Easter (26–29 March) falls inside the pilot.
- The two warehouses are not equal: WH-02 is worse today (FND-04), and WH-01 supplies the six South Australian stores, so a site cannot be moved without its supplier or its customers.
- Capacity for change is low (2.30, RSK-01) and the first release is the first time staff meet the system; a failure at all 14 sites at once would be hard to support (5 IT staff).

## 3. Criteria and weights
{tbl(['Criterion','Weight'],[(a,b) for a,b in crit])}
Weights add to {sum(W)}. Scores run from 1 (poor) to 5 (good).

## 4. Scores
{tbl(['Option']+[c for c,_ in crit]+['Weighted score (out of 5)'],[[k]+v+[f'{base[k]:.2f}'] for k,v in opts.items()])}

**Reading it.** The planned approach scores highest ({base[best]:.2f}); big bang and parallel each win on one or two criteria (speed, rollback) but lose on the rest.

## 5. How firm is that?
The weights were changed at random 5,000 times, each weight by up to 50% either way, and the winner was counted:

{tbl(['Option','Times first','Share'],[[k,win[k],f'{100*win[k]/N:.0f}%'] for k in names])}

The phased option is first in {100*win[best]/N:.0f}% of the draws, so the ranking does not depend on exact weights within that range. The weak point is the **scores**, not the weights: they are judgement, and a different author could score parallel running or ramping higher on rollback. The ranking would change only if speed to benefit were weighted far above risk and rollback; the evidence in this project (low change capacity, five IT staff, a freeze, two unequal warehouses) does not support that.

## 6. Recommendation and what is kept from the other options
1. **Phased with a pilot** (as in D07.10): pilot 15 March; Wave 1 on 12 April; Wave 2 on 3 May; Wave 3 on 17 May.
2. **A short parallel period inside each wave:** the OPT-01 manual routines stay available for 5 working days after go-live (D07.10 section 6). This takes the rollback benefit of parallel running without keeping two records for long.
3. **A ramp inside the release:** I1 (stock, release, exceptions, approvals, return check) goes first; I2 (transfers, life-cycle guard, refund limits, exports) follows from 12 April, so users learn in two steps.
4. **Waves follow the supply chain:** WH-01 with its stores first, WH-02 with its stores next, NSW last (served from WH-02).

## 7. What would change the recommendation
| Trigger | Change |
|---|---|
| Pilot shows a Severity 1 defect still open after 2 days | Roll back (D11.06); do not start Wave 1 |
| Support cannot be rostered for two waves at once | Space waves by 3 weeks instead of 2 (cost: the window to 4 June gets tighter) |
| Pilot results are clean and G6 conditions are met early | Wave 1 and Wave 2 could be brought closer; not proposed now because the 5-day stability rule and Easter fix the order |
| Licences or capacity not confirmed (ISS-17) | Pilot only; no wave starts until confirmed |

## 8. Limits
Scores are judgement, not measurements. No site has run the new routines in production, and OPT-01 ran as a role-played release (R0), so the readiness of stores for a wave is unproven. Nothing in this document was tested on a system.
"""
w('R360_P11_DeploymentStrategyAssessment_v1.0.md',t)
# ================= D11.02 go-live plan
t=head('GoLivePlan','Go-live Plan','D11.02','Ch 29 Go-live planning · Phased deployment · Parallel running · Wave go/no-go · Communication','Design-only','PM + BA')
t+=f"""> The plan for putting Retail360 into use: what goes live where and when, what must be true first, who does what in the first week, and how each wave is judged. Dates follow the re-baselined gates (G5 26 Feb, G6 12 Mar, G7 4 Jun 2027). No wave has started; every condition below is a plan.

## 1. Releases and waves
{tbl(['Release or wave','Date','Sites','Content','Why this order'],[
('R1 Pilot','Mon 15 Mar 2027 (after G6 on Fri 12 Mar)','WH-01, Marion (STR-02), Modbury (STR-03)','I1: stock record and counts, release and pick, exceptions and notices, approvals, return check, weekly view, roles and audit','WH-01 supplies both stores (DEC-04)'),
('Pilot upgrade','Mon 12 Apr 2027','Same three sites','I2: transfers, life-cycle guard, refund limits, exports, count plan','Users learn in two steps'),
('R2 Wave 1','Mon 12 Apr 2027','Adelaide CBD, Mile End, Elizabeth, Noarlunga','I1 plus I2','Same warehouse as the pilot: lowest risk'),
('R2 Wave 2','Mon 3 May 2027','WH-02, Melbourne CBD, Dandenong, Box Hill, Footscray','I1 plus I2','WH-02 is worse today (FND-04); second proof (RSK-31)'),
('R2 Wave 3','Mon 17 May 2027','Parramatta, Penrith','I1 plus I2','Smallest group; served from WH-02; remote support'),
('G7 closure','Fri 4 Jun 2027','All','Hypercare ended; handover','')])}
All three sites in the pilot and every later site have already run the OPT-01 policy routines (R0, 21 Sep to 6 Nov 2026), so go-live changes the tool, not the rules (role-played; no live records were kept).

## 2. Entry conditions per wave
| Condition | Pilot | Wave 1 | Wave 2 | Wave 3 |
|---|---|---|---|---|
| G6 approved by Steering | Yes (12 Mar) | Done | Done | Done |
| Previous wave stable for 5 working days, no Severity 1 | n/a | Yes | Yes | Yes |
| Staff trained and recorded (US-40) | Yes | Yes | Yes | Yes |
| Champion named (US-43) and relief cover (US-44) | Yes | Yes | Yes | Yes |
| Opening count done and reconciled (D11.03) | Yes | Yes | Yes | Yes |
| Support and hypercare roster staffed (D11.07, D11.13) | Yes | Yes | Yes | Yes |
| Rollback ready and the manual routines on hand (D11.06) | Yes | Yes | Yes | Yes |
| Briefing two weeks before (D07.02 section 7) | 1 Mar | 30 Mar (29 Mar is Easter Monday) | 19 Apr | 3 May |
| Not in Easter week | Pilot spans Easter | 12 Apr is clear | Yes | Yes |

The wave go/no-go is decided by the Product Owner and the process owner; the pilot go/no-go is G6 by Steering (D11.11).

## 3. First week of the pilot
{tbl(['Day','What happens','Who'],[
('Mon 15 Mar','06:00 hypercare team at WH-01; 07:00 final smoke check; 08:00 go-live announced; first releases watched; 16:00 daily check meeting','Lead BA, IT, WH-01 supervisor, two champions'),
('Tue 16 Mar','Daily check; first stock reconciliation against counts for fast-moving SKUs; defects triaged twice a day','Lead BA, IT'),
('Wed 17 Mar','Daily check; first weekly indicator run (flow F-14); review of exceptions raised','Lead BA, Product Owner'),
('Thu 18 Mar','Daily check; Customer Service review of notices sent and calls received','Customer Service manager'),
('Fri 19 Mar','Week-1 review: measures, defects, support calls; decide whether the daily check continues','Product Owner, IT Manager'),
('Fri 26 Mar to Mon 29 Mar','Easter: reduced trading; on-call IT only; no change deployed','IT')])}

## 4. Fallback: manual routines in parallel for 5 working days
For 5 working days after each go-live the OPT-01 checklist, the owner and deputy list and the shared sheet routine stay in use as the fallback. The shared stock record is switched off by IT if a Severity 1 defect is still open after 2 days (D07.10). A site does not run two stock records: the manual routine is the way back, not a second record.

## 5. Communication
{tbl(['When','What','From','To'],[
('2 weeks before each go-live','Briefing: what changes, when, who to call; one-page guide','Lead BA and the site manager','All staff of the wave'),
('Go-live eve','Reminder: cutover times, who is on site, what not to do','Product Owner','Wave staff, Customer Service'),
('Each day of hypercare','Short note: open issues, workarounds','Lead BA','Champions, managers'),
('End of week 1 and week 2','Results: measures against the pilot thresholds','Project Manager','Steering and benefit owners'),
('Rollback','Immediate message: stop using the system, use the manual routines','Product Owner and IT Manager','All staff of the wave')])}

## 6. Success measures (review on 28 May)
{tbl(['Measure','Baseline','Pilot threshold'],[('Count accuracy at pilot sites','80.3%','85% or more'),('Return check rate','68.8%','90% or more (95% target)'),('Orders released within 4 h','14.8%','Rising; 60% proposed'),('Mean approval time','58.8 h','36 h interim (proposed)'),('Where-is-my-order contacts','34.4% of 28,612','Falling (hypothesis)'),('Weekly active users of the new routines','none','70% by week 12 of the pilot')])}
The week-12 point for sites live from 15 March is 7 June, after closure; the review on 28 May reports week 11.

## 7. Roles on go-live day
{tbl(['Role','Person','Duty'],[('Go-live lead','ST-04 Tom Whitfield, Project Manager','Runs the day; calls the checkpoints'),('Business owner','ST-05 Aisha Karim, Product Owner','Decides go, hold or rollback with the IT Manager'),('Technical lead','ST-12 Vikram Desai, IT Manager','Deployment, data load, switch-off'),('Warehouse lead','ST-08 Craig Mulholland','WH-01 floor, opening count'),('Customer Service','ST-10 Sophie Kowalski','Notices and calls'),('Security','ST-16 Marcus Oyelaran','Access and data exposure checks'),('Support and training','Lead BA (ST-06) and champions','Floor support, manuals, daily note')])}

## 8. Open items that block this plan
Readiness today: {rd['Met']} of {rd['items']} checklist items are met and {rd['Not met']+rd['Not started']} are not (D11.10). The largest are the build itself, the legacy data decision (ISS-25), the COO approver (ISS-23), the weekend rota (ISS-03) and the paid-hours decision for training (ISS-09).
"""
w('R360_P11_GoLivePlan_v1.0.md',t)
# ================= D11.03 data migration plan
t=head('DataMigrationPlan','Data Migration Plan','D11.03','Ch 29 Data migration · Data mapping · Reconciliation · Rehearsal · Data quality rules','Actual (rehearsal 1) with Design-only plan')
t+=f"""> What data goes into the new stock record, from where, in what order, and how we will know it arrived correctly. Rehearsal 1 was run today on the FY2026 synthetic files; its results are in section 6 and in D11.04. A real load needs a build, a real opening count and the POS feed.

## 1. Principle
The shared stock record starts from a **physical count**, not from the old system's quantity (US-02). Open work (orders, purchase requests, returns) is carried over so that nothing in flight is lost. **History is not loaded** into the operational tables: the capacity estimate (5.67 GB over three years against a 2 GB quota, ISS-17, RSK-32) does not allow it, and reporting already holds history in the Power BI model (D09.07). This is decision DEC-15, proposed.

## 2. Scope
{tbl(['Data','Source','Target (D08.06)','Load','In scope'],[
('Sites (12 stores, 2 warehouses, online)','Location list','r360_location','Once, before the pilot','Yes: {} rows'.format(15)),
('Products (SKUs)','POS product master export (INT-08)','r360_product','Once, then hourly with the export (US-07)','Yes: {:,} SKUs in the files'.format(re_['prod']['source'])),
('Opening stock by site','Physical count (US-02)','r360_stock_level and r360_stock_movement','Per site on its go-live, after the count','Yes'),
('Open orders, plus closed orders that open work refers to','POS and web feed (INT-08)','r360_customer_order, r360_order_line','At cutover, then live feed','Yes: {:,} open and {} referenced in the rehearsal'.format(od['open'],re_['ret']['open_order_exists'])),
('Open purchase requests','Procurement sheets and e-mail','r360_purchase_request, r360_approval','At cutover','Yes: {} in the rehearsal'.format(re_['pr']['open'])),
('Open returns','Customer Service log','r360_return_request','At cutover','Yes: {} in the rehearsal'.format(re_['ret']['open'])),
('Carriers, settings, roles','Administrator','r360_carrier, r360_setting, security roles','By hand with a checklist','Yes'),
('Order, return and request history','Clean files, POS','Power BI model only','Not loaded to Dataverse','No (DEC-15)'),
('Customer personal data','Web platform','—','Not copied (RULE-18, NFR-06)','No'),
('Chatbot data','—','—','—','No (deferred, CR-02)')])}

## 3. Approach
1. **Load in dependency order:** sites, products, carriers and settings, users and roles, opening stock, open orders, open requests, open returns.
2. **Use dataflows** (Power Query) for sites, products and orders, and a one-off dataflow for the opening balance (D08.06 import plan). Every load writes a reject list.
3. **Opening stock writes a movement for each row** (type ADJUSTMENT, reason OPENING), so that the sum of movements equals the stock level from day one (RULE-11, RULE-15).
4. **Per-site loading:** each site is loaded when it goes live. Product and site tables are loaded once at the pilot.
5. **Freeze at the source** during the count window: no manual stock changes after the count closes; sales keep flowing from the POS and the feed picks them up after the load.

## 4. Data quality rules applied at load
{tbl(['Rule','Check','Action on failure'],[
('VR-11, RULE-11','Quantity is a whole number, not blank or negative','Reject to list; recount the line'),
('Master match','SKU and site exist in the product and site tables','Reject to list; add to master or correct'),
('Unique key','One opening line per site and SKU','Keep the latest, report the rest'),
('VR-05, RULE-16','Order has a known category','Fix list to Customer Service before load'),
('VR-07, RULE-17','Delivered orders have a delivery time (open orders are not delivered)','Fix list'),
('VR-04, VR-15','Order and request values positive','Reject to list'),
('RULE-18','No personal data columns','Stop the load'),
('Foreign keys','A return points to an order that is in Dataverse','Load the order or hold the return')])}

## 5. Reconciliation
Control totals are taken from the source and the target and compared before the load is accepted (workbook D11.04):
- Row counts per entity: source = rejected + loaded.
- Opening stock: sum of quantity and sum of movements per site, and the counted figure signed by the site (stock level = movements = count sheet).
- Open orders: count and value against the POS extract at the cut time.
- A difference other than zero, or any unexplained reject, stops the cutover (D11.05).

## 6. Rehearsal 1 (11 December 2026, on the FY2026 synthetic files)
{tbl(['Entity','Source rows','Rejected','Loaded','Result'],[
('Sites',15,0,15,'Agrees'),('Products',f"{re_['prod']['source']:,}",0,f"{re_['prod']['loaded']:,}",'Agrees; one category and class per SKU'),
('Opening stock lines (latest per site and SKU)',f"{o['candidate']:,}",o['rejected'],f"{o['loaded']:,}",f"Agrees; {o['superseded']} older lines superseded; quantity {o['qty']:,}; {o['zero_qty']} zero-quantity lines"),
('Opening movements',f"{o['loaded']:,}",0,f"{o['loaded']:,}",'Sum of movements equals stock level at all 14 sites'),
('Open orders at 30 Jun 2026',f"{od['open']:,}",0,f"{od['open']:,}",f"AUD {od['value_open']:,.0f}; {od['open_unknown_cat']} have category Unknown and would fail VR-05 (fix list)"),
('Closed orders referred to by open returns',re_['ret']['open_order_exists'],0,re_['ret']['open_order_exists'],'Must be loaded so that the link holds'),('Open purchase requests',re_['pr']['open'],0,re_['pr']['open'],'Agrees'),('Open returns',re_['ret']['open'],0,re_['ret']['open'],'Loads only with the orders above')])}

The control totals agree because, in the rehearsal, the opening quantity is copied into each movement; that check has real value only at the real load, where movements are written by the loader. The tests that told us something were the reject-path test and the mapping check.

**Reject-path test.** Five faults (a blank quantity, a negative quantity, an unknown SKU, an unknown site and a duplicate line) were placed in a copy of 201 opening lines: {re_['inject']['rejected']} of {re_['inject']['placed']} were rejected and {re_['inject']['kept']} were loaded.

**What rehearsal 1 found.**
- {mp['req_gaps']} required columns in Dataverse have **no source in the files**: product name, the four order-line fields (line number, SKU, quantity, unit price) and the urgent flag on purchase requests. The files give only a count of lines per order. These come from the POS and web feed (INT-08) and must be proved in rehearsal 2. Without order lines the reserved quantity cannot be set, so Wave 1 cannot be released against stock correctly until the feed is proved.
- The history has {od['hist_unknown_cat']} orders with category Unknown and {od['hist_no_delivery']:,} without a delivery time (ISS-25). Because history is not loaded, only {od['open_unknown_cat']} open orders are affected in this rehearsal; this is the reason for DEC-15.
- **None of the {re_['ret']['open']} open returns refers to an open order**: all {re_['ret']['open']} refer to older orders. Because history is not loaded (DEC-15), those {re_['ret']['open_order_exists']} orders must be loaded with the returns, or the return cannot point to its order (the same applies to open exceptions). The rule is therefore: load open orders and every order that open work refers to.
- The requester on a purchase request is a unit name, not a person; open requests need a named requester to route approvals.
- The opening count file covers {o['loaded']:,} site and SKU lines, about 8% of the possible 70,000 combinations (5,000 SKUs at 14 sites). A real opening count must cover every SKU that is on the shelf.

**What rehearsal 1 does not show.** It was run in Python on files, not in Dataverse with a dataflow; load times, API limits, lookups and security were not tested. The count figures are an existing count file standing in for a physical count.

## 7. Plan for rehearsals
{tbl(['Rehearsal','When','Where','Content','Exit'],[
('1','11 Dec 2026','Files, Python','Mapping, rules, control totals','Done; gaps in D11.04'),
('2','Feb 2027','ENV-02 (DEP-15)','Real dataflows, POS feed sample, all roles, DS-06','No gap in required columns; all control totals agree'),
('3 Mock cutover','Early Mar 2027','ENV-02 reset','Timed run of the cutover script (D11.05) including a rollback','Duration known; no difference at reconciliation')])}

## 8. Decisions and owners
{tbl(['Item','Owner','Needed by'],[
('DEC-15 (proposed): no history in Dataverse; open work and opening balance only','ST-02 Sponsor, ST-12 IT Manager','Before rehearsal 2'),
('Who runs the opening count at each site, and when (US-02 open question)','ST-08 Craig Mulholland; site managers','Feb 2027'),
('Where order lines and product names come from (INT-08 sample)','ST-12 IT Manager','Before rehearsal 2'),
('Named requester for open purchase requests','Procurement manager','Before cutover'),
('Fix list for orders with Unknown category','Customer Service manager','Before cutover')])}

## 9. Risks
| Risk | Response |
|---|---|
| Count not finished in the window | WH-01 first; stores may start one day later; see D11.05 |
| Stock moves between the count and the load | Freeze manual changes; load deltas from the feed |
| Order lines missing | Feed sample proved in rehearsal 2; no pilot without it |
| Capacity above the quota | History stays out; check usage after each wave |
| Personal data copied by mistake | RULE-18 check stops the load |
"""
w('R360_P11_DataMigrationPlan_v1.0.md',t)
json.dump(dict(base=base,win={k:win[k] for k in win},N=N),open(M11+'/strategy_out.json','w'))
print(base,win)
