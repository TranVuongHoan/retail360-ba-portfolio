# D11.08 — User Training Plan

`R360_P11_UserTrainingPlan_v1.0`
**Date:** 11 December 2026 · **Evidence type:** Design-only (hours proposed; ISS-09 open) · **Owner:** Lead BA

> `[Applied knowledge: Ch 29 Training and transition · Training needs · Paid-hours training · Training records · Champions]`

---

> Who is trained, in what, for how long, when, and how it is recorded. Training in paid hours is a Must story (US-40) and the largest adoption lever (RSK-01); the hours per user and who covers the shift are still an open question (ISS-09). Hours below are **proposals**. Headcounts come from the organisation structure (180 people; stores 102 of whom 44 casual; WH-01 16; WH-02 10; Customer Service 14; Procurement 6; IT 5); store numbers are the average per store because no site list exists.

## 1. Training needs by role
| Role | Learns to… | Stories | Hours (proposed) |
|---|---|---|---|
| Store manager | Release and check orders at the store; approve small refunds; weekly view; champion duties; count plan | US-01, 09, 22, 27–29, 33, 43 | 4 |
| Store staff | Look up stock; hold and hand over click-and-collect orders; return request and check | US-01, 14, 27–29 | 3 |
| Warehouse staff | Pick list; confirm pick or short pick; exception; dispatch; counts | US-10–13, 17, 03 | 3.5 |
| Customer Service agent | Find order status; exception notice (once); refund limit and supervisor path; call task | US-15, 19, 28–31 | 3 |
| Procurement | Raise purchase requests; expedite reason; track approval | US-22, 26 | 2 |
| Approver (Procurement manager, COO tier, CFO) | Approve or reject; clock and delegate | US-23–25 | 1.5 |
| IT administrator | Settings, roles, flows, monitoring, rollback, backup | US-35, 36 | 6 |
| Champions (extra) | Coach peers; first-line help; log tickets | US-43 | +2 each |


## 2. Method
- Short hands-on sessions of 60 to 90 minutes in groups of up to 6, on a practice copy with synthetic data (DS-06, D10.02), run by the Lead BA with the champion.
- Real tasks from the person's own day (a release, a short pick, a return check) rather than screens; one-page guide and the role manual (D11.09) handed out.
- A short check at the end: the person completes three tasks from the acceptance criteria without help. The champion signs the record (US-40).
- Refresher at 2 weeks after go-live in the daily check meetings.

## 3. Schedule
| Wave | Training window | Briefing | Go-live |
|---|---|---|---|
| Pilot | Mon 22 Feb to Fri 12 Mar 2027 | Mon 1 Mar | Mon 15 Mar |
| Wave 1 | Mon 22 Mar to Fri 9 Apr (Easter Fri 26 to Mon 29 Mar excluded) | Tue 30 Mar | Mon 12 Apr |
| Wave 2 | Mon 12 Apr to Fri 30 Apr | Mon 19 Apr | Mon 3 May |
| Wave 3 | Mon 26 Apr to Fri 14 May | Mon 3 May | Mon 17 May |

**Conflict to resolve.** The pilot training window overlaps UAT (1 to 12 March) and both use the Test environment. Options: train on the days UAT does not need ENV-02, or create a separate practice copy (licence and capacity not confirmed, ISS-17). Until decided, the plan assumes a practice copy (RSK-46). If it is not available, training starts after the UAT exit and the pilot start is at risk.

## 4. Training hours (proposed)
| Group | Hours |
|---|---|
| WH-01 (16 people) | 56.0 |
| Marion and Modbury (managers 2, staff 15) | 53.0 |
| Customer Service (14) | 42.0 |
| Procurement (6) | 12.0 |
| Approvers (about 5, to be named) | 7.5 |
| IT (5) | 30.0 |
| **Pilot total** | **200.5** |

| Wave | Hours |
|---|---|
| Wave 1 (4 stores) | 106.0 |
| Wave 2 (WH-02 10 people and 4 stores) | 141.0 |
| Wave 3 (2 stores) | 53.0 |
| **All waves, with the pilot** | **500.5** |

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


---
> **Fictional case study.** Retail360 is an invented retailer. All figures are synthetic; meetings, rehearsals, go/no-go decisions and sign-offs are simulated, role-played or not yet held. AI use: see README, “How AI was used”.
