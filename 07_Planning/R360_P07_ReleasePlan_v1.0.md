# D07.10 — Release Plan

`R360_P07_ReleasePlan_v1.0`
**Date:** 1 October 2026 · **Evidence type:** Simulated · **Owner:** Lead BA

> `[Applied knowledge: Agile lifecycle · Increments and iterations · Release planning · Go/no-go criteria]`

> Three releases. The pilot increment (I1) holds the 34 stories (133 points) of sprints 1 to 7; the rollout increment (I2) holds the 10 stories (40 points) of sprints 8 to 10. All dates follow D07.04 and the re-baselined gates (CR-06).

## 1. Releases
| Release | Content | Where | From | To |
|---|---|---|---|---|
| R0 OPT-01 | Policy and standards: checklist, owners and deputies, return check rule, training in paid hours, champions | All 12 stores and 2 warehouses (process only, no system) | 21 Sep 2026 | 6 Nov 2026 |
| R1 Pilot | I1: stock record and counts, release and pick, exceptions and notices, approvals, return check, weekly view, roles and audit | WH-01, Marion, Modbury | 15 Mar 2027 (after G6) | 9 Apr 2027, then stays live |
| R2 Rollout | I1 plus I2 (transfers, life-cycle guard, refund limits, exports, count plan) | Wave 1: Adelaide CBD, Mile End, Elizabeth, Noarlunga. Wave 2: WH-02, Melbourne CBD, Dandenong, Box Hill, Footscray. Wave 3: Parramatta, Penrith | 12 Apr 2027 | 28 May 2027 |

I1 is built in non-production through the freeze (17 Nov to 31 Jan). Sprint reviews from sprint 3 are held with head-office users and champions, so the formal UAT in March is the second look, not the first.

## 2. Content by sprint
| Sprint | Dates | Goal | Stories | Points |
|---|---|---|---|---|
| 1 | 16 Nov 2026 to 27 Nov 2026 | Show available stock and waiting orders, accept purchase and return requests, and issue the standard checklist. | US-01, US-09, US-22, US-27, US-38 | 19 |
| 2 | 30 Nov 2026 to 11 Dec 2026 | Release an order against stock, record cycle counts, route requests by value tier and complete the return check. | US-10, US-03, US-23, US-28 | 20 |
| 3 | 14 Dec 2026 to 23 Dec 2026 | Produce pick lists, load the opening balance, change stock only by movements, let approvers decide and publish owners and deputies. | US-11, US-02, US-04, US-24, US-39 | 16 |
| 4 | 4 Jan 2027 to 15 Jan 2027 | Confirm picks or record shortfalls, block refunds before the check, show the first two indicators and order status, name champions and agree relief cover. | US-12, US-29, US-33, US-15, US-43, US-44 | 20 |
| 5 | 18 Jan 2027 to 29 Jan 2027 | Raise exceptions, refresh stock hourly, record dispatch and tell requesters their status. | US-17, US-07, US-13, US-26 | 18 |
| 6 | 1 Feb 2027 to 12 Feb 2027 | Tell the customer once, run the approval clock, assign roles and write audit entries. | US-19, US-25, US-35, US-36 | 20 |
| 7 | 15 Feb 2027 to 26 Feb 2027 | Block closing before notice, show rule messages, record training, finish the weekly view and recount flags. Must increment complete. | US-20, US-37, US-40, US-46, US-05, US-45 | 20 |
| 8 | 1 Mar 2027 to 12 Mar 2027 | Support UAT with head office and champions; build transfers and customer contact links (half capacity). | US-06, US-21 | 8 |
| 9 | 15 Mar 2027 to 26 Mar 2027 | Life-cycle guard, exception options, refund limit and arrival of click and collect. | US-14, US-16, US-18, US-31 | 18 |
| 10 | 29 Mar 2027 to 9 Apr 2027 | Refund proposal, return step times, indicator export, weekly count plan and retiring private sheets. | US-30, US-32, US-34, US-08 | 14 |

(Sprint goals are in D07.11.)

## 3. Entry and exit criteria
| Step | Entry | Exit |
|---|---|---|
| Sprint start | Stories meet the Definition of Ready; capacity set; environment working | Sprint goal met or re-planned |
| G5 build ready (target 26 Feb) | All Must stories done to the Definition of Done; no open Severity 1 or 2 defect; security review scheduled | Steering accepts build |
| UAT (1 to 12 Mar) | G5 passed or a sprint-8 recovery plan approved; UAT users booked and covered (TR-05) | Acceptance criteria passed for every Must story; no Severity 1 or 2 open; sign-off by Product Owner |
| G6 pilot go/no-go (12 Mar) | UAT exit; security sign-off; training records for pilot users (US-40); support roster; rollback ready | Steering approves pilot |
| Wave go/no-go | Previous wave stable for 5 working days; no Severity 1; staff trained; champion named | Product Owner and process owner agree |
| G7 closure (4 Jun) | All waves live; hypercare ended; benefits baseline and handover done | Steering accepts and closes |

**Honest confidence on G5.** On the assumed velocity (triangular 12 to 24, mean 18.7) the Must increment is finished by 26 Feb in 45% of simulated trials, by 12 Mar in 88% and by 26 Mar in 100% (D07.06). G5 is therefore a **target**. G6 on 12 Mar is the date defended, with sprint 8 as the buffer.

## 4. Pilot success measures (review on 28 May)
| Measure | Baseline | Pilot threshold | Source |
|---|---|---|---|
| Count accuracy at pilot sites | 80.3% | 85% or more | DEC-08; BR-01 |
| Return check rate | 68.8% | 90% or more (95% target) | DEC-08; BR-05 |
| Orders released within 4 h | 14.8% | Rising; 60% proposed | DEC-08; BR-02 |
| Mean approval time | 58.8 h | 36 h interim (proposed) | BR-04 |
| Where-is-my-order contacts | 34.4% of 28,612 | Falling (hypothesis) | BR-03 |
| Weekly active users of the new routines | none | 70% by week 12 of pilot | D05.09; KPI-10 |

The week-12 point for sites live from 15 Mar is 7 Jun, after closure. The review on 28 May therefore reports week 11, and the final reading is made under the benefit owners (DEC-09) after closure.

## 5. Rollout waves
| Wave | Start | Sites | Support | Why this order |
|---|---|---|---|---|
| Pilot | 15 Mar | WH-01, Marion, Modbury | Team on site; daily check | WH-01 supplies both stores (DEC-04) |
| 1 | 12 Apr | 4 SA stores (WH-01 supplies them) | Champion plus central team | Same warehouse as the pilot: lowest risk |
| 2 | 3 May | WH-02 and 4 VIC stores | Team on site at WH-02 | WH-02 is worse today (FND-04); second proof (RSK-31) |
| 3 | 17 May | 2 NSW stores | Remote support; hypercare to 28 May | Smallest group; served from WH-02 |

## 6. Freeze, rollback and communication
No store or warehouse change inside 17 Nov to 31 Jan; nothing in this plan goes live before 15 Mar. Rollback: each wave keeps the OPT-01 manual routines for 5 working days after go-live; the shared stock record is switched off by IT if a Severity 1 defect remains open after 2 days. Communication follows D07.02 section 7: briefing two weeks before each wave, one-page guide, champion contact.

## 7. Easter and holidays
Good Friday 26 Mar to Easter Monday 29 Mar fall inside the pilot (RSK-30); the pilot is measured with and without that week. No wave starts in Easter week. Adelaide Cup Day (8 Mar) falls in UAT.

## 8. Increments and iterations
Iteration = sprint. Increment = the working product after each sprint. Release = a group of increments given to users. Only R1 and R2 reach users; sprint increments are shown in reviews.


---
> **Fictional case study.** Retail360 is an invented retailer. All figures are synthetic; meetings, estimates and sign-offs are simulated or role-played. AI use: see README, “How AI was used”.
