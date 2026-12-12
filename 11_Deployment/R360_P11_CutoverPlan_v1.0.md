# D11.05 — Cutover Plan

`R360_P11_CutoverPlan_v1.0`
**Date:** 11 December 2026 · **Evidence type:** Design-only (times are proposed; not rehearsed) · **Owner:** PM + IT Manager

> `[Applied knowledge: Ch 29 Cutover planning · Runbook · Checkpoints · Point of no return · Freeze]`

---

> The hour-by-hour runbook for switching the three pilot sites from the old routines to Retail360, from the G6 decision on Friday 12 March to the first trading day on Monday 15 March 2027. Times are Adelaide time (ACDT). **All durations are estimates until the mock cutover (rehearsal 3) has measured them.** The same runbook, shortened, is used at each wave.

## 1. Principles
1. Nothing is deployed to production before G6 approves the pilot (D07.10, RULE-19). The peak freeze ended on 31 January.
2. Go or stop at five **checkpoints**. At each one the go-live lead asks the same question: "Do we continue, hold, or roll back?"
3. Before the **point of no return** (CP4, first live release of an order against the new stock record), going back means switching the shared record off and carrying on with the old routines. After it, use the rollback plan (D11.06).
4. Every load step has a control total (D11.04). A difference other than zero stops the cutover.
5. The stock record starts from a count, not from the old figure (US-02).

## 2. Roles
| Role | Person | At cutover |
|---|---|---|
| Go-live lead | ST-04 Tom Whitfield | Calls checkpoints; keeps the log |
| Technical lead | ST-12 Vikram Desai (IT Manager) | Deployment, loads, switch-off, smoke checks |
| Business owner | ST-05 Aisha Karim | Decides go, hold or rollback at checkpoints |
| WH-01 lead | ST-08 Craig Mulholland | Opening count at WH-01 |
| Store leads | Marion and Modbury store managers (ST-07) | Opening count at the store; champion on site |
| Data lead | Lead BA (ST-06) | Reconciliation; fix lists |
| Security | ST-16 Marcus Oyelaran | Access and exposure checks at CP2 and CP5 |
| Customer Service | ST-10 Sophie Kowalski | Open returns and notices; call script |


## 3. Runbook
| When | Step | Owner | Control or output | Checkpoint |
|---|---|---|---|---|
| Wed 10 Mar | Final UAT defects retested; smoke set and regression suite pass in ENV-02 (D10.07); change window announced | Lead BA, IT | Test Register entry | — |
| Thu 11 Mar | Count sheets printed; count teams briefed; manual routine kit confirmed at all three sites; ENV-03 access list checked against role matrix | WH-01 lead, store leads, IT | Checklist D11.10 items R-07 to R-13 | — |
| Fri 12 Mar 09:00 | G6 pilot go/no-go (Steering); decision recorded in D11.11 | Sponsor, Steering | Decision record | **CP1 Go to deploy** |
| Fri 12 Mar 13:00 | Import managed solution Retail360Core to ENV-03; run solution checker; set environment variables and connection references | IT | Version number; checker report | — |
| Fri 12 Mar 15:00 | Load carriers, settings, roles and users; load sites and products by dataflow | IT, Lead BA | Row counts: 15 sites; products against the POS export | — |
| Fri 12 Mar 17:00 | Smoke set on ENV-03 with test users (read-only data); personal-data column check | IT, Security | Pass or stop | **CP2 Environment ready** |
| Sat 13 Mar 06:00 | Opening count at WH-01 (all stock locations); count sheets signed; manual stock changes stop at 14:00 | WH-01 lead | Signed count sheets | — |
| Sat 13 Mar after close | Opening count at Marion and Modbury (count team plus champion) | Store leads | Signed count sheets | — |
| Sun 14 Mar 09:00 | Key-in or import of count sheets; reject list worked; recount of rejected lines | Data lead, WH-01 lead | Reject list empty or explained | **CP3 Counts accepted** |
| Sun 14 Mar 13:00 | Load opening stock and movements; reconcile per site (stock level = movements = count sheet) | Data lead, IT | Reconciliation sheet (D11.04) all zero | — |
| Sun 14 Mar 16:00 | Load open orders, open purchase requests and open returns; fix list applied; reconcile counts and value to the POS extract | Data lead, IT | Differences zero | — |
| Sun 14 Mar 19:00 | Final checks: roles per user, flows on, hourly import runs once, weekly indicator dry run; backup of the loaded state | IT, Security | Checks signed | **CP4 Ready to open** (last point before live use) |
| Mon 15 Mar 06:00 | Hypercare team on site at WH-01; final smoke check; first hourly import checked | Lead BA, IT | Log | — |
| Mon 15 Mar 08:00 | Go-live announced; first order released in the new system; supervisor watches the release and short-pick path | WH-01 lead, Lead BA | First release recorded | **CP5 Live and stable at 12:00** |
| Mon 15 Mar 16:00 | First daily check meeting; decision to continue; start of the 5-day fallback window | Go-live lead | Day-1 report | — |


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


---
> **Fictional case study.** Retail360 is an invented retailer. All figures are synthetic; meetings, rehearsals, go/no-go decisions and sign-offs are simulated, role-played or not yet held. AI use: see README, “How AI was used”.
