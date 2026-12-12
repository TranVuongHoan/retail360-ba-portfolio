import json
from p11data import *
rd=json.load(open(M11+'/ready_out.json')); re_=json.load(open(M11+'/rehearsal1.json')); o=re_['open']
# ================= D11.05 Cutover plan
t=head('CutoverPlan','Cutover Plan','D11.05','Ch 29 Cutover planning · Runbook · Checkpoints · Point of no return · Freeze','Design-only (times are proposed; not rehearsed)','PM + IT Manager')
t+=f"""> The hour-by-hour runbook for switching the three pilot sites from the old routines to Retail360, from the G6 decision on Friday 12 March to the first trading day on Monday 15 March 2027. Times are Adelaide time (ACDT). **All durations are estimates until the mock cutover (rehearsal 3) has measured them.** The same runbook, shortened, is used at each wave.

## 1. Principles
1. Nothing is deployed to production before G6 approves the pilot (D07.10, RULE-19). The peak freeze ended on 31 January.
2. Go or stop at five **checkpoints**. At each one the go-live lead asks the same question: "Do we continue, hold, or roll back?"
3. Before the **point of no return** (CP4, first live release of an order against the new stock record), going back means switching the shared record off and carrying on with the old routines. After it, use the rollback plan (D11.06).
4. Every load step has a control total (D11.04). A difference other than zero stops the cutover.
5. The stock record starts from a count, not from the old figure (US-02).

## 2. Roles
{tbl(['Role','Person','At cutover'],[('Go-live lead','ST-04 Tom Whitfield','Calls checkpoints; keeps the log'),('Technical lead','ST-12 Vikram Desai (IT Manager)','Deployment, loads, switch-off, smoke checks'),('Business owner','ST-05 Aisha Karim','Decides go, hold or rollback at checkpoints'),('WH-01 lead','ST-08 Craig Mulholland','Opening count at WH-01'),('Store leads','Marion and Modbury store managers (ST-07)','Opening count at the store; champion on site'),('Data lead','Lead BA (ST-06)','Reconciliation; fix lists'),('Security','ST-16 Marcus Oyelaran','Access and exposure checks at CP2 and CP5'),('Customer Service','ST-10 Sophie Kowalski','Open returns and notices; call script')])}

## 3. Runbook
{tbl(['When','Step','Owner','Control or output','Checkpoint'],[
('Wed 10 Mar','Final UAT defects retested; smoke set and regression suite pass in ENV-02 (D10.07); change window announced','Lead BA, IT','Test Register entry','—'),
('Thu 11 Mar','Count sheets printed; count teams briefed; manual routine kit confirmed at all three sites; ENV-03 access list checked against role matrix','WH-01 lead, store leads, IT','Checklist D11.10 items R-07 to R-13','—'),
('Fri 12 Mar 09:00','G6 pilot go/no-go (Steering); decision recorded in D11.11','Sponsor, Steering','Decision record','**CP1 Go to deploy**'),
('Fri 12 Mar 13:00','Import managed solution Retail360Core to ENV-03; run solution checker; set environment variables and connection references','IT','Version number; checker report','—'),
('Fri 12 Mar 15:00','Load carriers, settings, roles and users; load sites and products by dataflow','IT, Lead BA','Row counts: 15 sites; products against the POS export','—'),
('Fri 12 Mar 17:00','Smoke set on ENV-03 with test users (read-only data); personal-data column check','IT, Security','Pass or stop','**CP2 Environment ready**'),
('Sat 13 Mar 06:00','Opening count at WH-01 (all stock locations); count sheets signed; manual stock changes stop at 14:00','WH-01 lead','Signed count sheets','—'),
('Sat 13 Mar after close','Opening count at Marion and Modbury (count team plus champion)','Store leads','Signed count sheets','—'),
('Sun 14 Mar 09:00','Key-in or import of count sheets; reject list worked; recount of rejected lines','Data lead, WH-01 lead','Reject list empty or explained','**CP3 Counts accepted**'),
('Sun 14 Mar 13:00','Load opening stock and movements; reconcile per site (stock level = movements = count sheet)','Data lead, IT','Reconciliation sheet (D11.04) all zero','—'),
('Sun 14 Mar 16:00','Load open orders, open purchase requests and open returns; fix list applied; reconcile counts and value to the POS extract','Data lead, IT','Differences zero','—'),
('Sun 14 Mar 19:00','Final checks: roles per user, flows on, hourly import runs once, weekly indicator dry run; backup of the loaded state','IT, Security','Checks signed','**CP4 Ready to open** (last point before live use)'),
('Mon 15 Mar 06:00','Hypercare team on site at WH-01; final smoke check; first hourly import checked','Lead BA, IT','Log','—'),
('Mon 15 Mar 08:00','Go-live announced; first order released in the new system; supervisor watches the release and short-pick path','WH-01 lead, Lead BA','First release recorded','**CP5 Live and stable at 12:00**'),
('Mon 15 Mar 16:00','First daily check meeting; decision to continue; start of the 5-day fallback window','Go-live lead','Day-1 report','—')])}

**Checkpoint rule.** CP1 to CP4 are held with the go-live lead, technical lead and business owner. CP5 adds the WH-01 lead. A hold means: stop, fix, and decide again within 2 hours; if not fixed by the next checkpoint time, the pilot slips by one day at WH-01 (stores follow) and the sponsor is told.

## 4. If a step runs late
| Late step | Effect | Response |
|---|---|---|
| Count not finished at WH-01 by Saturday 22:00 | Opening balance cannot be accepted | Continue Sunday; if not accepted by Sunday 13:00, hold the pilot by one day |
| Count not finished at a store | That store cannot go live | WH-01 and the other store go live; the late store follows when its count is accepted |
| Reconciliation difference | Data not trustworthy | Stop; find cause; do not load around it |
| Solution import fails | No app | Retry once; use the previous managed version if any; otherwise hold |
| POS export or feed not working | No stock refresh | Do not go live (R-12); manual routines continue |

## 5. Freeze and consistency
- **During the count window** no manual stock change is made at the site; goods received are held and entered after the load.
- **Orders keep arriving** from the POS and web feed. The open-order cut is taken at CP4; orders placed after it are picked up by the live feed from 06:00 on Monday.
- **No other change** to Test or Production in the cutover weekend.

## 6. Waves
For each wave the runbook is the same with these differences: the solution is already in ENV-03 (a new version only if I2 is deployed); sites and products are already loaded; the count is per site; checkpoints CP3 to CP5 apply per site. The pilot upgrade to I2 on 12 April is a new managed version deployed to ENV-03 on Friday 9 April after the smoke set passes.

## 7. Risks to the cutover
| Risk | Response |
|---|---|
| The weekend count has no volunteers (weekend rota unknown, ISS-03) | Name count teams in February; paid overtime decision (ISS-09) |
| The count takes longer than the window | Rehearse count time at WH-01 in February with a sample bin range; scale the team |
| First live day is close to Easter | Go-live 15 March gives 11 days before Good Friday; Easter is a reduced-support period |
| Support staff are on call for the weekend | Roster in D11.07 |
| Deployment needs licences not yet confirmed (ISS-17) | Checklist R-10; no cutover without them |

## 8. What is not yet known
How long each load takes, how long the count takes at WH-01 (16 people), whether the feed provides order lines, and whether the POS can be frozen for an extract at 19:00. The mock cutover (early March) measures these.
"""
w('R360_P11_CutoverPlan_v1.0.md',t)
# ================= D11.06 Rollback
t=head('RollbackPlan','Rollback Plan','D11.06','Ch 29 Rollback planning · Triggers · Decision rights · Recovery time · Data after rollback','Design-only (not rehearsed)','PM + IT Manager')
t+="""> How to go back safely if the new routines or the shared stock record cause harm, and who decides. The rule from the release plan is: each wave keeps the OPT-01 manual routines for 5 working days after go-live, and the shared record is switched off by IT if a Severity 1 defect is still open after 2 days. This plan makes that usable. Nothing here has been rehearsed.

## 1. Four levels of response
| Level | Meaning | Example | Who decides |
|---|---|---|---|
| 1 Work around | The problem stays; staff use a written workaround | Wrong message text (Severity 3); a view sorted wrongly | Support lead |
| 2 Switch off one function | A flow or screen is turned off and the matching manual routine is used for that process | Notices sent twice (DEF-05); approval clock reminders wrong | Product Owner and IT Manager |
| 3 Roll back a site | The site stops using the app; the shared record is switched off for that site; the OPT-01 manual routines carry on | Stock figures wrong after load; release not working for more than 2 trading hours | Product Owner and IT Manager; Sponsor told |
| 4 Roll back the release | The previous managed solution version is restored in ENV-03, or the whole wave goes back to manual routines | Severity 1 defect open after 2 days; data exposure | Product Owner, IT Manager and Sponsor; Security for exposure |

## 2. Triggers
| Trigger | Severity | Level | Time limit |
|---|---|---|---|
| Stock reconciliation at a site fails and cannot be explained | 1 | 3 | Decide in 1 hour |
| Refund approved before the return check (RULE-08) or approval limit bypassed | 1 | 2, then 3 if not fixed in 4 hours | Decide in 1 hour |
| Customer personal data visible to a wrong role (RULE-18, NFR-06) | 1 | 4 | Switch off at once; Security leads |
| Orders cannot be released for 2 trading hours | 1 | 3 | After 2 hours |
| Audit entries not written for stock, refund or approval changes (RULE-15) | 1 | 2 | Same day |
| A Severity 1 defect is open after 2 working days | 1 | 3 or 4 (release plan rule) | Day 2 |
| Hourly stock import stops for more than 4 trading hours | 2 | 2 | Same day |
| Severity 2 defect open without a workaround after 5 working days | 2 | 2 | Day 5 |
| Staff cannot use the app after training (adoption below 70% at week 4) | — | Review, not rollback | Steering |

## 3. Preconditions (must be true before go-live)
- OPT-01 materials printed and held at each site for 5 working days after go-live: checklist, owner and deputy list, shared-sheet template, return-check form.
- Previous managed solution version kept in the source repository and in ENV-03 history.
- A tested backup of ENV-03 taken at CP4 (D11.05) and daily after.
- A contact tree: Product Owner, IT Manager, Sponsor, Security, partner on-call (D11.07).
- Communication text for "stop using the system" ready (D11.02 section 5).

## 4. Steps: Level 3, roll back a site
| Step | Action | Owner | Target time |
|---|---|---|---|
| 1 | Product Owner and IT Manager decide; log time and reason | Go-live lead | Within 1 hour of the trigger |
| 2 | Message to the site: stop using the app; use the manual routines | Product Owner | 15 minutes later |
| 3 | IT removes the site's users from the app group and pauses the site's flows | IT | Within 2 hours of the decision |
| 4 | Take a full backup and an export of movements, exceptions, approvals and returns since go-live | IT | Same day |
| 5 | Manual routines start for the site; the shared record stays read-only for reference | Site manager, champion | Next trading start at the latest |
| 6 | Open orders at the site are listed from the POS and handled on paper or the shared sheet | Customer Service, WH lead | Same day |
| 7 | Recount of fast-moving SKUs at the site against the last good state | Site | Within 2 trading days |
| 8 | Review: cause, fix, re-entry criteria | Lead BA | Within 3 working days |

## 5. Steps: Level 4, restore the previous version
1. Decide as for Level 3 and tell Steering.
2. Import the previous managed version to ENV-03 (the solution is managed, so data in tables is kept).
3. Check roles, flows and environment variables; run the smoke set.
4. If the problem is in data, do not delete tables: mark affected rows and correct by movements (RULE-11), keeping the audit log (RULE-15).
5. Return to normal use only after the re-entry criteria below.

## 6. What happens to data
- **Movements, approvals, returns and audit entries made during the live period are kept.** Nothing is deleted; deletion would break the audit (RULE-15).
- The shared stock record is **not trusted** after a Level 3 or 4 rollback until a recount shows agreement within tolerance (RULE-12).
- Orders and refunds made in the new system are copied to the POS and finance record by Customer Service from the export (step 4) so nothing is lost or paid twice.

## 7. Re-entry criteria
The cause is found; the fix is tested in ENV-02 (smoke set and the failing case pass); the opening balance is recounted; the Product Owner and IT Manager agree; the Steering Committee is told. For a wave, the pilot rule applies again: 5 stable working days before the next wave.

## 8. Rehearsal
The mock cutover (early March) includes one Level 3 rollback with a timer. Target times above are proposals until measured. A rollback not rehearsed is a plan, not a capability (checklist item R-30).

## 9. Limits
- The manual routines (OPT-01) were role-played in R0; their ability to carry a site for a week is not proved.
- A rollback after many days of live use depends on a recount; the cost of that recount is not estimated.
- Restoring a previous solution version does not undo data changes; correcting data needs movements and approvals.
"""
w('R360_P11_RollbackPlan_v1.0.md',t)
# ================= D11.07 Production support plan
t=head('ProductionSupportPlan','Production Support Plan','D11.07','Ch 29 Production support · Support tiers · Severity and response · Incident and change control · SLA basics','Design-only (response times proposed)','IT Manager + BA')
t+="""> How problems are reported, handled and fixed once Retail360 is live, and who does it. The IT team has five people and the partner contract names roles but not support hours (DEP-03, to be confirmed). Response and fix times are **proposals** for the service levels that the closure phase turns into an SLA (D12.05). Nobody has been rostered yet.

## 1. Support model
| Tier | Who | Handles | Hours (proposed) |
|---|---|---|---|
| L0 Self-help | Manuals and one-page guides (D11.09) | How do I… | Always |
| L1 Floor | Champion and site manager; Customer Service for service-desk calls | First answer, workaround, log the call | Store and warehouse trading hours, 7 days |
| L2 Central | IT administrator and Lead BA | Access, settings, flows, data corrections, defects triage | 07:00 to 19:00 Adelaide time, Monday to Friday; weekend on-call during hypercare |
| L3 Partner | Solution Architect and developers (ST-13 and team) | Fixes to the solution, platform faults | Business hours; on-call during hypercare (to be written into the contract) |
| Vendor | Microsoft support | Platform outages | By support plan |

## 2. Severity and response
Severity scale from the quality plan (D07.16). Targets are proposed.
| Severity | Meaning in production | Respond | Workaround or restore | Fix |
|---|---|---|---|---|
| 1 Critical | Stock, refund or audit data wrong or lost; no workaround; data exposed | 30 minutes | 4 trading hours (rollback decision per D11.06) | 1 working day |
| 2 High | A Must function cannot be used; costly workaround | 2 hours | 1 working day | Before the next release |
| 3 Medium | Works with wrong message or layout | 1 working day | — | Next sprint |
| 4 Low | Cosmetic | 3 working days | — | Backlog |

## 3. Intake and routing
1. Staff call or message the champion; the champion tries the manual (L0/L1).
2. If not solved in 15 minutes, the champion logs a ticket in the IT service queue (tool to be confirmed; a shared mailbox is the minimum) with: site, user, screen, what happened, order or SKU, screenshot.
3. L2 sets the severity and owner; Severity 1 calls the Product Owner and the IT Manager at once.
4. A defect found in live use goes to the defect register (D10.08 format) with a link to the ticket.
5. Customer Service calls about orders (the 34.4% where-is-my-order contacts) stay in the service tool; the app helps them but is not their channel.

## 4. Monitoring
| What | How | Who watches |
|---|---|---|
| Flow failures (F-01 to F-17) | Failure e-mail to the support mailbox; daily check of failed runs | L2 |
| Hourly stock import | Last-success time shown on the stock screen; alert after 2 missed runs | L2 |
| Notices not sent | Weekly count of exceptions without a notice (RULE-04) | L2, Customer Service |
| Capacity and licences | Dataverse capacity, API and flow runs reviewed weekly during hypercare, monthly after (ISS-17) | IT Manager |
| Access | Monthly role review against the role matrix; leaver removal (ISS-16) | IT Manager, People and Culture |
| Adoption and measures | Weekly indicators (D09.10) | Product Owner |

## 5. Change and release control
- Changes go through the managed solution path (D08.03): Dev, Test, Production. No change is made directly in Production.
- Settings that the business may change without a developer (tiers, clocks, tolerances, refund limit) are changed by the administrator and are audited (NFR-13).
- Any change to a rule needs a change request (D06.15) and the Product Owner.
- Emergency fix: IT Manager and Product Owner approve; recorded afterwards.

## 6. Knowledge
A known-issues list is seeded from the open defects in D10.08 (10 open at 11 Dec 2026, of which the build will resolve most), a frequently-asked-questions page built from the first week of calls, and the manuals. Every Severity 1 or 2 ends with a short review.

## 7. Backup and recovery
Platform backups are used as the platform provides them; retention is not confirmed (ISS-17). A restore is a Level 4 action (D11.06). The audit log is kept for the period Legal confirms (ISS-06; 7 years assumed).

## 8. Roster (to be filled)
{}
""".format(tbl(['Slot','Pilot weeks (15 Mar to 9 Apr)','Waves','Name'],[('L1 champion, WH-01','1 per shift','1 per site','not named (US-43)'),('L1 champion, Marion','1','1 per site','not named'),('L1 champion, Modbury','1','1 per site','not named'),('L2 central, day','2 people','1 person','not named'),('L2 weekend on-call','1 person','—','not named'),('L3 partner on-call','1 person','1 person','contract to confirm'),('Incident manager','IT Manager','IT Manager','ST-12 Vikram Desai')]))
t+="""
## 9. Risks
| Risk | Response |
|---|---|
| Five IT staff cover three waves and BAU | Waves at least 3 weeks apart for support if needed; Lead BA and partner on L2 |
| Partner support not in the contract | Add on-call during hypercare before G6 (checklist R-28) |
| Champions are pulled back to normal duty | Relief cover (US-44) and released hours (US-43) |
| No tool for tickets | Shared mailbox and a sheet for the pilot; decide a tool by G6 |
| Weekend rota unknown (ISS-03) | Confirm per site before the count |
"""
w('R360_P11_ProductionSupportPlan_v1.0.md',t)
# ================= D11.08 Training plan
H={'Store manager':(4,'Store'),'Store staff':(3,'Store'),'Warehouse staff':(3.5,'WH'),'Customer Service agent':(3,'CS'),'Procurement':(2,'PROC'),'Approver':(1.5,'APP'),'IT administrator':(6,'IT')}
store_avg=102/12
pilot=[('WH-01 (16 people)',16*3.5),('Marion and Modbury (managers 2, staff {:.0f})'.format(2*store_avg-2),2*4+(2*store_avg-2)*3),('Customer Service (14)',14*3),('Procurement (6)',6*2),('Approvers (about 5, to be named)',5*1.5),('IT (5)',5*6)]
def stores(n): return n*4+(n*store_avg-n)*3
W1=stores(4); W2=10*3.5+stores(4); W3=stores(2)
tp=sum(x[1] for x in pilot)
ch_extra=2*(3+3+0)  # champions: 2 extra hours each
t=head('UserTrainingPlan','User Training Plan','D11.08','Ch 29 Training and transition · Training needs · Paid-hours training · Training records · Champions','Design-only (hours proposed; ISS-09 open)')
t+=f"""> Who is trained, in what, for how long, when, and how it is recorded. Training in paid hours is a Must story (US-40) and the largest adoption lever (RSK-01); the hours per user and who covers the shift are still an open question (ISS-09). Hours below are **proposals**. Headcounts come from the organisation structure (180 people; stores 102 of whom 44 casual; WH-01 16; WH-02 10; Customer Service 14; Procurement 6; IT 5); store numbers are the average per store because no site list exists.

## 1. Training needs by role
{tbl(['Role','Learns to…','Stories','Hours (proposed)'],[
('Store manager','Release and check orders at the store; approve small refunds; weekly view; champion duties; count plan','US-01, 09, 22, 27–29, 33, 43','4'),
('Store staff','Look up stock; hold and hand over click-and-collect orders; return request and check','US-01, 14, 27–29','3'),
('Warehouse staff','Pick list; confirm pick or short pick; exception; dispatch; counts','US-10–13, 17, 03','3.5'),
('Customer Service agent','Find order status; exception notice (once); refund limit and supervisor path; call task','US-15, 19, 28–31','3'),
('Procurement','Raise purchase requests; expedite reason; track approval','US-22, 26','2'),
('Approver (Procurement manager, COO tier, CFO)','Approve or reject; clock and delegate','US-23–25','1.5'),
('IT administrator','Settings, roles, flows, monitoring, rollback, backup','US-35, 36','6'),
('Champions (extra)','Coach peers; first-line help; log tickets','US-43','+2 each')])}

## 2. Method
- Short hands-on sessions of 60 to 90 minutes in groups of up to 6, on a practice copy with synthetic data (DS-06, D10.02), run by the Lead BA with the champion.
- Real tasks from the person's own day (a release, a short pick, a return check) rather than screens; one-page guide and the role manual (D11.09) handed out.
- A short check at the end: the person completes three tasks from the acceptance criteria without help. The champion signs the record (US-40).
- Refresher at 2 weeks after go-live in the daily check meetings.

## 3. Schedule
{tbl(['Wave','Training window','Briefing','Go-live'],[('Pilot','Mon 22 Feb to Fri 12 Mar 2027','Mon 1 Mar','Mon 15 Mar'),('Wave 1','Mon 22 Mar to Fri 9 Apr (Easter Fri 26 to Mon 29 Mar excluded)','Tue 30 Mar','Mon 12 Apr'),('Wave 2','Mon 12 Apr to Fri 30 Apr','Mon 19 Apr','Mon 3 May'),('Wave 3','Mon 26 Apr to Fri 14 May','Mon 3 May','Mon 17 May')])}
**Conflict to resolve.** The pilot training window overlaps UAT (1 to 12 March) and both use the Test environment. Options: train on the days UAT does not need ENV-02, or create a separate practice copy (licence and capacity not confirmed, ISS-17). Until decided, the plan assumes a practice copy (RSK-46). If it is not available, training starts after the UAT exit and the pilot start is at risk.

## 4. Training hours (proposed)
{tbl(['Group','Hours'],[(a,f'{b:.1f}') for a,b in pilot]+[('**Pilot total**',f'**{tp:.1f}**')])}
{tbl(['Wave','Hours'],[('Wave 1 (4 stores)',f'{W1:.1f}'),('Wave 2 (WH-02 10 people and 4 stores)',f'{W2:.1f}'),('Wave 3 (2 stores)',f'{W3:.1f}'),('**All waves, with the pilot**',f'**{tp+W1+W2+W3:.1f}**')])}
Hours per person times headcount, before champions' extra time. Customer Service, Procurement, approvers and IT are trained once, at the pilot. The cost is not estimated: it needs the paid hourly rates and the cover cost, which are not in the project record, and the decision on paid hours is open (ISS-09).

## 5. Cover and logistics
- **Relief cover** for Customer Service before training or workshops (US-44, TR-05); store sessions are placed in the quietest trading hours; no sessions in the peak freeze (before 1 February).
- Casual staff (44 of the 90 store staff) are trained in paid hours; their rosters make attendance the main risk. Rosters are confirmed 3 weeks ahead.
- A champion for each site (US-43) is named in January and released for the extra hours.

## 6. Records
One row per person: name, role, site, date, hours, tasks passed, trainer. The pilot list is a gate item for G6 (R-24). Records are kept by the Lead BA and passed to People and Culture at closure.

## 7. Measures
| Measure | Target | When |
|---|---|---|
| Pilot users trained and recorded | 100% before go-live (G6 condition) | 12 Mar |
| Pass rate of the three-task check at first try | 80% or more (proposed) | During sessions |
| Weekly active users of the new routines | 70% by week 12 (D05.09) | Pilot week 11 for review |
| Calls to the champion per user in week 1 | Falling day by day | Daily check |

## 8. Risks
| Risk | Response |
|---|---|
| Training in own time (a recorded complaint: no time to learn in trading hours) | Paid hours; cover; sessions in quiet hours |
| Overlap with UAT and the Test environment | Practice copy or sequence (RSK-46) |
| Manuals written for the mock-up differ from the build | Re-check every step on the build before training (R-27) |
| Champions not named | Named by 15 January; checklist R-25 |
"""
w('R360_P11_UserTrainingPlan_v1.0.md',t)
json.dump(dict(pilot=tp,w1=W1,w2=W2,w3=W3,total=tp+W1+W2+W3),open(M11+'/train_out.json','w'))
print(tp,W1,W2,W3,tp+W1+W2+W3)
