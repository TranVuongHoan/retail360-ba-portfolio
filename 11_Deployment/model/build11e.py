import json
from p11data import *
rd=json.load(open(M11+'/ready_out.json')); tr=json.load(open(M11+'/train_out.json'))
# ================= D11.09 manuals
t=head('UserManuals','User Manuals','D11.09','Ch 29 User documentation · Role-based guides · Quick reference · Job aids','Design-only (draft against the mock-up)')
t+="""> Short guides for each role, written the way the work is done. **Draft status:** they are based on the acceptance criteria (D06.09), the rules (D06.07) and the Canvas mock-up (D08.09), which is the only version of the screens that exists. Every step must be re-checked on the built app before training (checklist R-27). Settings that are still proposed are marked (proposed). Keep each guide to one page when printed.

## How to read the guides
Screens are named as in the design: SCR-01 Stock lookup, SCR-02 Orders waiting, SCR-03 Pick list, SCR-04 Exceptions, SCR-05 Approvals, SCR-06 Return check, SCR-07 Indicators (read only), SCR-08 Settings (administrators). You see only the screens your role is allowed to use.

## Guide 1. Store staff
**Look up stock (SCR-01)**
1. Type the product name or SKU and press **Search**.
2. Read **available** stock for your site and for other sites. Available = on hand minus reserved (RULE-01).
3. Promise a customer only what is available. If the product is not stocked at your site, the screen says so.

**Click and collect (store)**
1. When the order is ready, mark it ready so the customer is told.
2. When the customer collects, record the collection.

**Start a return**
1. Open the order and record the return request (reason, item). Do not refund anything yet.
2. Go to Guide 4 for the check.

## Guide 2. Warehouse (picker, supervisor, dispatcher)
**See what is waiting (SCR-02)**
1. Orders paid and waiting are listed oldest first, with how long each has waited.
2. A paid order is released within 4 trading hours, or 12 hours if paid at the weekend (RULE-02; proposed).

**Release an order (supervisor)**
1. Select the order and press **Release**. The stock is reserved for it.
2. If there is not enough available stock the app says "Cannot release" and why (RULE-01). Raise an exception (below) instead of releasing part of the order.

**Pick (SCR-03)**
1. Open your site's pick list; collect all lines in one walk.
2. For each line press **Picked** when you have it, or **Short** if you cannot find enough.
3. A short pick records an exception straight away; do not write it on a slip (RULE-03).

**Exceptions (SCR-04, supervisor)**
1. Open the exception and choose how to resolve it from the list agreed with the Product Owner (alternate site, transfer from another site, partial shipment or refund; the final list is still to be confirmed).
2. Press **Tell customer**. The customer is told once (RULE-04). Pressing it twice does not send two notices.
3. Press **Close** only after the customer has been told; the app refuses otherwise ("Cannot close: customer has not been told").

**Dispatch.** Record the carrier and tracking number so customers can be given tracking.

**Counts.** Record a cycle count. If the count differs from the system by more than 5% or 3 units, whichever is larger, recount before any adjustment (RULE-12; proposed). Change stock only through a movement with a reason (RULE-11).

## Guide 3. Customer Service
1. Find the order; read its status and age so you can answer without phoning the warehouse.
2. If the order has an exception, read what the customer was already told before you reply.
3. Do not tell the customer anything the app has not recorded; the notice is sent once by the system.
4. Where a call is needed (the customer cannot be reached by message), the app creates a call task; record the outcome.

## Guide 4. Returns and refunds (service agent and supervisor)
**Return check (SCR-06)**
1. Tick all four items of the standard check: condition, proof, order match and reason.
2. Press **Complete check**. Until all four are ticked the app says "The standard check is not complete" and blocks the refund (RULE-08).
3. The app proposes the refund amount. A refund cannot be more than the order value; a partial refund needs a reason (RULE-09).
4. If the refund is above AUD 250 (proposed), the button becomes **Send to supervisor** (RULE-10). The supervisor sees it and decides.

## Guide 5. Approvers (purchase requests)
1. Requests arrive by value: under AUD 8,000 the Procurement Manager; AUD 8,000 to 25,000 the COO tier; over AUD 25,000 the CFO (RULE-05). The approver for the middle tier is still to be named (ISS-23).
2. Open **Approvals (SCR-05)**; read the value, reason and whether expedited freight is asked for (a reason code is required, RULE-07).
3. Press **Approve** or **Reject**. A rejection needs a note so the requester knows why.
4. If you do not decide within your limit (Procurement 8 h, COO 24 h, CFO 48 h, working hours; proposed) a reminder goes at half the limit and then the request goes to your named delegate (RULE-06).

## Guide 6. Store managers
1. Use the weekly view (SCR-07) to see count accuracy, release delay and return check rate. It is read only.
2. Check that every process has an owner and a deputy (RULE-14) and use the standard checklist (US-38).
3. Support your champion: release them for questions and coaching (US-43).
4. Plan counts weekly and not in peak trading (RULE-13).

## Guide 7. Administrators (IT)
1. Assign roles by job, never "Everyone" (US-35, D08.07). Remove leavers' access the same day (ISS-16).
2. Settings (SCR-08): tiers, clocks, tolerances and the refund limit can be changed without a developer; every change is audited (NFR-13). Do not change a limit without a change request (D06.15).
3. Watch failed flow runs and the hourly import every day in hypercare (D11.07).

## Quick reference
{}
## What to do when something looks wrong
1. Do not work around a rule by changing stock by hand or typing over a figure (RULE-11).
2. Ask your champion (L1). If not fixed in 15 minutes, they log a ticket (D11.07).
3. If a refund, stock figure or approval looks wrong, stop and tell your supervisor first: it may be a Severity 1.
4. Use the manual routines until told otherwise during the 5 working days after go-live (D11.06).

## Maintenance
Guides are versioned with the solution: a change to a screen, rule or limit changes the matching guide in the same release. The Lead BA owns them until closure; the Product Owner then owns them.
""".format(tbl(['Rule','In plain words'],[('RULE-01','Release only if available stock covers the line'),('RULE-03','A short pick raises an exception first'),('RULE-04','Tell the customer once before closing an exception'),('RULE-08','No refund before the return check is complete'),('RULE-10','Refunds over AUD 250 (proposed) go to a supervisor'),('RULE-11','Stock changes only by a movement with a reason'),('RULE-12','Recount if the difference is over 5% or 3 units (proposed)'),('RULE-18','Never put customer personal data in a shared sheet')]))
w('R360_P11_UserManuals_v1.0.md',t)
# ================= D11.11 Go/No-go record
t=head('GoNoGoDecisionRecord','Go/No-go Decision Record','D11.11','Ch 29 Go/no-go meeting · Gate criteria · Decision record · Conditional go','Design-only (assessment as of today; meeting not held)')
t+=f"""> The record for the pilot go/no-go at Gate G6 on **12 March 2027**. The meeting has not been held. Section 1 states where the evidence stands **today** (11 December 2026), as an assessment, not a decision. Sections 4 to 6 are left blank for the meeting. Nobody has voted and nothing has been approved.

## 1. Gate criteria and evidence today
{tbl(['G6 criterion (D07.10)','Evidence required','Status today','Detail'],[
('UAT exit','Every Must story passes; no Severity 1 or 2 open; Product Owner signs (D10.17)','**Not met**','UAT not held; 2 High defects open; 4 of 30 Must stories fully passed on the mock-up (D10.12)'),
('Security sign-off','ST-16 review of roles, data and access','**Not met**','Role matrix defects open (DEF-06, 12, 13); no review held'),
('Training records for pilot users (US-40)','Records for every pilot user','**Not met**','Training planned 22 Feb to 12 Mar (D11.08); none held'),
('Support roster','Named L1 to L3 and hypercare roster','**Not met**','Roles defined, nobody rostered (D11.07, D11.13)'),
('Rollback ready','Plan approved and rehearsed','**Not met**','Plan written; not rehearsed (D11.06)')])}
**0 of 5 criteria met.** The wider readiness checklist (D11.10) has {rd['Met']} of {rd['items']} items met, {rd['Not met']} not met and {rd['Not started']} not started.

## 2. Assessment as of 11 December 2026
If the meeting were held today the evidence would support **No-go**. That is expected: 94 days remain, no build exists, and the evidence list is a plan for what must be shown. It is a statement of distance, not a forecast: the release plan puts the chance that the Must increment is finished by 12 March at about 88% (D07.06).

## 3. Decision options at the meeting
| Option | Meaning | Condition |
|---|---|---|
| Go | Cutover starts at CP1 on 12 March (D11.05) | All five criteria met |
| Conditional go | Go with named conditions, each with an owner and a date before cutover | Only conditions that do not touch stock, refund or data safety; Severity 1 or 2 may not be accepted |
| Hold | Decision postponed up to 5 working days; cutover moves to the following Monday | Fixes in hand; Sponsor informed |
| No-go | Pilot does not start; re-plan with Steering | A criterion unmet with no short fix |

## 4. Meeting details (to be completed)
{tbl(['Item','Entry'],[('Date and time','Fri 12 March 2027, 09:00 (planned)'),('Chair','ST-02 Daniel Nguyen, Sponsor'),('Present','ST-04, ST-05, ST-12, ST-16, ST-08, ST-10 (planned)'),('Evidence pack','D10.12, D10.17, D11.06, D11.07, D11.08, D11.10'),('Held on',''),('Attendance','')])}

## 5. Decision (to be completed at the meeting)
Tick one: ☐ Go   ☐ Conditional go   ☐ Hold   ☐ No-go

Reasons:

{tbl(['No','Condition','Owner','Due','Checked by'],[('','','','','')])}

## 6. Votes and dissent (to be completed)
{tbl(['Name','Role','Position','Comment'],[('Daniel Nguyen','Sponsor (ST-02)','',''),('Aisha Karim','Product Owner (ST-05)','',''),('Vikram Desai','IT Manager (ST-12)','',''),('Marcus Oyelaran','Security (ST-16)','',''),('Tom Whitfield','Project Manager (ST-04)','','')])}

## 7. Rules for this record
1. A criterion is Met only when its evidence exists; "planned" is not met.
2. A Severity 1 or 2 defect cannot be accepted into the pilot.
3. The decision is recorded within one working day and sent to all people in section 4.
4. Wave decisions (Wave 1 to 3) use the same form with the wave criteria of D11.02 section 2.
"""
w('R360_P11_GoNoGoDecisionRecord_v1.0.md',t)
# ================= D11.12 Go-live sign-off
t=head('GoLiveSignOff','Go-live Sign-off','D11.12','Ch 29 Go-live sign-off · Acceptance of production readiness · Handover to operations','Design-only (form; not signed)')
t+=f"""> **This sign-off is not signed and cannot be yet.** It follows the go decision (D11.11), which has not been made, and confirms that the pilot has gone live and is stable enough to hand to operations. Earlier phases role-played stakeholder sign-offs; here that would add no information, because the evidence it rests on does not exist. Nobody has been marked as having signed.

## 1. What is being signed
| Item | Value |
|---|---|
| Release | R1 Pilot (I1) |
| Sites | WH-01, Marion, Modbury |
| Go-live date | Planned Monday 15 March 2027 |
| Decision reference | D11.11 (G6) |
| Solution version in production | ______ |

## 2. Confirmations (tick each only when true, with the evidence)
{tbl(['Confirmation','Evidence','Done'],[
('Cutover completed; all reconciliation differences zero','D11.04 cutover sheet','☐'),
('No Severity 1 open; any Severity 2 has a workaround','Defect register at the date','☐'),
('Support roster working; first week calls handled','D11.07 log; D11.13 daily notes','☐'),
('Pilot users trained and recorded','D11.08 records','☐'),
('Rollback not triggered, or triggered and recovered','D11.06 log','☐'),
('Manual fallback window (5 working days) ended without return to manual routines','Daily notes','☐'),
('Measures reading started (count accuracy, return check rate, release within 4 h)','Weekly view','☐'),
('Handover of the daily check to the operations owners','D11.13','☐')])}

## 3. Conditions and open items accepted
{tbl(['Item','Severity','Owner','Due'],[('','','','')])}

## 4. Signatures
{tbl(['Role','Name','Signature','Date'],[('Product Owner (business acceptance)','Aisha Karim, ST-05','',''),('IT Manager (technical acceptance, support ready)','Vikram Desai, ST-12','',''),('Security','Marcus Oyelaran, ST-16','',''),('Process owner, WH-01','Craig Mulholland, ST-08','',''),('Store managers, Marion and Modbury','to be named','',''),('Sponsor (acknowledges)','Daniel Nguyen, ST-02','',''),('Prepared by','Lead BA, ST-06','','')])}
**Status: NOT SIGNED.**

## 5. Rules
1. Signed after the first full week of live use (about Friday 19 March), not on the go-live day.
2. One sign-off per wave; the form is reused for Waves 1 to 3.
3. A signature means the evidence in section 2 has been read.
4. Hypercare continues after sign-off until its exit criteria are met (D11.13).
"""
w('R360_P11_GoLiveSignOff_v1.0.md',t)
# ================= D11.13 Hypercare plan
t=head('HypercarePlan','Hypercare Plan','D11.13','Ch 29 Hypercare · Early-life support · Exit criteria · Handover to operations','Design-only (not rostered)')
t+="""> The extra support in the first weeks after each go-live: who is watching, what is checked every day, when it ends and what happens at the end. The Gantt shows hypercare 22 March to 2 April and the release plan keeps it to 28 May for Wave 3. The periods below are **proposals** that make those dates usable. Nobody has been rostered.

## 1. Periods
{}
Hypercare for a wave ends when the exit criteria (section 5) are met, not before the minimum period.

## 2. Team
| Role | Pilot | Waves |
|---|---|---|
| Hypercare lead | Lead BA | Lead BA |
| Floor support on site | Lead BA and one champion at WH-01 on go-live day; champions at stores | Champion plus central team (Wave 1); team on site at WH-02 (Wave 2); remote (Wave 3) |
| Technical | IT administrator on duty; partner on call | Same |
| Business decision | Product Owner reachable all day | Same |
| Customer Service | A named agent for the daily check | Same |

## 3. Daily routine (first 10 working days)
| Time | Activity | Owner |
|---|---|---|
| 07:00 | Check last night: failed flow runs, hourly import, backups, notices queue | IT administrator |
| 07:30 | Smoke check of the key paths: stock lookup, release, short pick, notice, approval | Lead BA |
| During the day | Floor support; calls logged with a ticket; Severity 1 or 2 escalated at once (D11.07) | Champions, Lead BA |
| 16:00 | Daily check meeting (15 minutes): open issues, workarounds, decisions, rollback triggers (D11.06 section 2) | Hypercare lead |
| 16:30 | Daily note to champions and managers | Lead BA |
| Friday | Weekly review of measures and defect list; decide whether to continue, reduce or end | Product Owner, IT Manager |

## 4. What is measured
{}

## 5. Exit criteria
Hypercare for a site or wave ends when **all** hold:
1. At least 10 working days since go-live (pilot 15 working days because of Easter).
2. No Severity 1 open, and no Severity 2 open without a workaround, for 5 consecutive working days.
3. Reconciliation of stock at the site within tolerance on the weekly count (RULE-12).
4. Calls per user per day falling and below the level agreed in the first week.
5. Pilot users trained and recorded; champion in place.
6. Support has moved to the normal model (D11.07) with named people.
7. The Product Owner accepts (this forms part of D11.12).

## 6. Wave rule
The next wave starts only if the previous wave has been stable for 5 working days with no Severity 1 (D07.10). Hypercare of two waves can overlap, but the same people cannot cover both on one day; the roster must show this.

## 7. Handover to operations
At exit: known issues list, FAQ, manuals, monitoring list and the roster pass to the IT Manager and the Product Owner; benefit owners (DEC-09) take the monthly measures; final reading of the pilot measures is made under them after closure because week 12 falls on 7 June (D07.10).

## 8. Risks
| Risk | Response |
|---|---|
| The same few people cover support and training for the next wave | Do not start a wave without a separate roster; delay by one week if needed |
| Easter reduces cover in the pilot | On-call IT only; no change deployed; extended period |
| Staff stop reporting small problems | Daily note asks for one thing that was annoying; champions collect |
| Hypercare ends and calls rise | Review at 4 weeks; use the weekly indicators |
""".format(tbl(['Wave','Go-live','Minimum period','Planned end','Note'],[('Pilot','Mon 15 Mar','15 working days','Fri 9 Apr (end of R1 window)','Easter Fri 26 to Mon 29 Mar inside; on-call IT only'),('Wave 1','Mon 12 Apr','10 working days','Fri 23 Apr','Same warehouse as the pilot'),('Wave 2','Mon 3 May','10 working days','Fri 14 May','Team on site at WH-02'),('Wave 3','Mon 17 May','10 working days','Fri 28 May','Remote support; G7 4 Jun')]),
 tbl(['Measure','Frequency','Source'],[('Open defects by severity','Daily','Defect register'),('Support tickets and calls per user','Daily','Ticket log'),('Flow failures and import delay','Daily','Monitoring'),('Stock reconciliation at the site','Weekly','Count sheets'),('Count accuracy, return check rate, release within 4 h','Weekly','Weekly view (D09.10)'),('Notices sent once per exception','Weekly','Exception report'),('Adoption (weekly active users)','Weekly','Usage insights')]))
w('R360_P11_HypercarePlan_v1.0.md',t)
