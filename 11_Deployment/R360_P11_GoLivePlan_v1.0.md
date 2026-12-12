# D11.02 — Go-live Plan

`R360_P11_GoLivePlan_v1.0`
**Date:** 11 December 2026 · **Evidence type:** Design-only · **Owner:** PM + BA

> `[Applied knowledge: Ch 29 Go-live planning · Phased deployment · Parallel running · Wave go/no-go · Communication]`

---

> The plan for putting Retail360 into use: what goes live where and when, what must be true first, who does what in the first week, and how each wave is judged. Dates follow the re-baselined gates (G5 26 Feb, G6 12 Mar, G7 4 Jun 2027). No wave has started; every condition below is a plan.

## 1. Releases and waves
| Release or wave | Date | Sites | Content | Why this order |
|---|---|---|---|---|
| R1 Pilot | Mon 15 Mar 2027 (after G6 on Fri 12 Mar) | WH-01, Marion (STR-02), Modbury (STR-03) | I1: stock record and counts, release and pick, exceptions and notices, approvals, return check, weekly view, roles and audit | WH-01 supplies both stores (DEC-04) |
| Pilot upgrade | Mon 12 Apr 2027 | Same three sites | I2: transfers, life-cycle guard, refund limits, exports, count plan | Users learn in two steps |
| R2 Wave 1 | Mon 12 Apr 2027 | Adelaide CBD, Mile End, Elizabeth, Noarlunga | I1 plus I2 | Same warehouse as the pilot: lowest risk |
| R2 Wave 2 | Mon 3 May 2027 | WH-02, Melbourne CBD, Dandenong, Box Hill, Footscray | I1 plus I2 | WH-02 is worse today (FND-04); second proof (RSK-31) |
| R2 Wave 3 | Mon 17 May 2027 | Parramatta, Penrith | I1 plus I2 | Smallest group; served from WH-02; remote support |
| G7 closure | Fri 4 Jun 2027 | All | Hypercare ended; handover |  |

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
| Day | What happens | Who |
|---|---|---|
| Mon 15 Mar | 06:00 hypercare team at WH-01; 07:00 final smoke check; 08:00 go-live announced; first releases watched; 16:00 daily check meeting | Lead BA, IT, WH-01 supervisor, two champions |
| Tue 16 Mar | Daily check; first stock reconciliation against counts for fast-moving SKUs; defects triaged twice a day | Lead BA, IT |
| Wed 17 Mar | Daily check; first weekly indicator run (flow F-14); review of exceptions raised | Lead BA, Product Owner |
| Thu 18 Mar | Daily check; Customer Service review of notices sent and calls received | Customer Service manager |
| Fri 19 Mar | Week-1 review: measures, defects, support calls; decide whether the daily check continues | Product Owner, IT Manager |
| Fri 26 Mar to Mon 29 Mar | Easter: reduced trading; on-call IT only; no change deployed | IT |


## 4. Fallback: manual routines in parallel for 5 working days
For 5 working days after each go-live the OPT-01 checklist, the owner and deputy list and the shared sheet routine stay in use as the fallback. The shared stock record is switched off by IT if a Severity 1 defect is still open after 2 days (D07.10). A site does not run two stock records: the manual routine is the way back, not a second record.

## 5. Communication
| When | What | From | To |
|---|---|---|---|
| 2 weeks before each go-live | Briefing: what changes, when, who to call; one-page guide | Lead BA and the site manager | All staff of the wave |
| Go-live eve | Reminder: cutover times, who is on site, what not to do | Product Owner | Wave staff, Customer Service |
| Each day of hypercare | Short note: open issues, workarounds | Lead BA | Champions, managers |
| End of week 1 and week 2 | Results: measures against the pilot thresholds | Project Manager | Steering and benefit owners |
| Rollback | Immediate message: stop using the system, use the manual routines | Product Owner and IT Manager | All staff of the wave |


## 6. Success measures (review on 28 May)
| Measure | Baseline | Pilot threshold |
|---|---|---|
| Count accuracy at pilot sites | 80.3% | 85% or more |
| Return check rate | 68.8% | 90% or more (95% target) |
| Orders released within 4 h | 14.8% | Rising; 60% proposed |
| Mean approval time | 58.8 h | 36 h interim (proposed) |
| Where-is-my-order contacts | 34.4% of 28,612 | Falling (hypothesis) |
| Weekly active users of the new routines | none | 70% by week 12 of the pilot |

The week-12 point for sites live from 15 March is 7 June, after closure; the review on 28 May reports week 11.

## 7. Roles on go-live day
| Role | Person | Duty |
|---|---|---|
| Go-live lead | ST-04 Tom Whitfield, Project Manager | Runs the day; calls the checkpoints |
| Business owner | ST-05 Aisha Karim, Product Owner | Decides go, hold or rollback with the IT Manager |
| Technical lead | ST-12 Vikram Desai, IT Manager | Deployment, data load, switch-off |
| Warehouse lead | ST-08 Craig Mulholland | WH-01 floor, opening count |
| Customer Service | ST-10 Sophie Kowalski | Notices and calls |
| Security | ST-16 Marcus Oyelaran | Access and data exposure checks |
| Support and training | Lead BA (ST-06) and champions | Floor support, manuals, daily note |


## 8. Open items that block this plan
Readiness today: 2 of 38 checklist items are met and 36 are not (D11.10). The largest are the build itself, the legacy data decision (ISS-25), the COO approver (ISS-23), the weekend rota (ISS-03) and the paid-hours decision for training (ISS-09).


---
> **Fictional case study.** Retail360 is an invented retailer. All figures are synthetic; meetings, rehearsals, go/no-go decisions and sign-offs are simulated, role-played or not yet held. AI use: see README, “How AI was used”.
