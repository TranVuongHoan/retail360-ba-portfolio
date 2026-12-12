# D02.13 — WORKSHOP: AGENDA, MINUTES AND ACTION ITEMS

`R360_P02_WorkshopMinutes_v1.0`
**Date:** Wed 12 August 2026, 09:00–12:00, Adelaide HQ + video · **Evidence type:** SIMULATED (role-played workshop; all contributions invented) · **Owner:** Lead BA

> `[Applied knowledge: Ch 4–9 Facilitated workshop · Root-cause techniques · Prioritisation · Minutes and actions]`

---

## 1. Purpose and attendees

Share the evidence so far, test it with the people who run the work, agree root causes and rank them. **Not** a solution-design workshop.

| Role | Person (role-played) |
|---|---|
| Sponsor and chair of decisions | Daniel Nguyen, COO (ST-02) |
| Operations | Craig Mulholland, Hamza Qureshi, Sophie Kowalski |
| Product | Aisha Karim |
| Stores | Lena Papadopoulos, by video from her office (ASM-08: store management time only; no store-floor staff in count week) |
| IT | Vikram Desai |
| Finance | Delegate of Priya Raman, CFO (ST-03), who sent apologies |
| Facilitator and scribe | Lead BA, assisted by Project Manager (Tom Whitfield, ST-04) |

## 2. Agenda (as run)

| Time | Item | Output |
|---|---|---|
| 09:00 | Purpose, ground rules, what is evidence and what is simulated | Shared basis |
| 09:10 | Findings in 15 minutes (KPI re-baseline, hypotheses, leakage retest) | Questions |
| 09:30 | Table challenge: "What does the data not show?" | Gap list |
| 09:55 | Break | |
| 10:05 | Fishbone on late and wrong orders (small groups) | Candidate causes |
| 10:35 | Five Whys on the three largest effects | Root causes RC-01 to RC-06 |
| 11:05 | Dot-vote to rank root causes by size and fixability | Ranking |
| 11:30 | Hand-offs and owners; open issues | Actions |
| 11:50 | Close | |

## 3. Discussion and decisions

| # | Topic | What was said (invented) | Outcome |
|---|---|---|---|
| 1 | KPI-04 target | Craig: "We will not reach 95% by fixing our own steps." CFO delegate asks how firm that is | Noted; target to be re-set in `D02.18` for sponsor decision |
| 2 | Leakage total | CFO delegate: "Treat 636k as a range." Daniel Nguyen agrees; low-grade lines to be re-tested before any business case | Agreed that `D01.03` is now a hypothesis set |
| 3 | Stock record | Strong agreement; Lena adds that returns not scanned back in is a behaviour issue | Added as H-09 for Phase 03 |
| 4 | Weekend release | Craig and Daniel Nguyen agree it is a decision, not a system limit | Raised as quick-fix candidate for Phase 07 pilot |
| 5 | Approvals | Hamza disputes that the CFO step is the main delay: many requests wait on information, not on the approver | Open: test in Phase 03 |
| 6 | Returns | Lena: stores will help write the standard | Accepted as co-design commitment (BO-06) |
| 7 | Ownership | No-one owned "where is this order" end to end | Matches RASCI broken steps: AS-02 stock check (no owner), AS-08 accept a return (two owners), AS-09 refund decision (no owner) |
| 8 | Timing | No go-live in November to January | Already covered by DEC-03 (freeze 17 Nov to 31 Jan); Daniel Nguyen confirms it is hard |

### Root-cause vote (each attendee 5 dots; invented)

| Root cause | Dots | Rank |
|---|---|---|
| RC-01 Stock record is a nightly snapshot and not trusted | 14 | 1 |
| RC-02 Orders released by hand in two daily batches | 11 | 2 |
| RC-03 No single owner of the order-to-resolution flow | 9 | 3 |
| RC-04 Approval limits set by value without a fast lane | 6 | 4 |
| RC-05 Returns rules differ by unit and are not embedded | 4 | 5 |
| RC-06 WH-02 under-resourced against volume | 1 | 6 |

## 4. Action items

| # | Action | Owner | Due |
|---|---|---|---|
| A-01 | Add weekend and peak release to Phase 07 pilot candidates | Lead BA, Craig | 21 Aug |
| A-02 | Re-test low-grade leakage lines L3, L5, L8 | Business Analyst | 28 Aug |
| A-03 | Investigate approval waits caused by missing information | Hamza, Lead BA | 4 Sep |
| A-04 | Confirm hourly POS export feasibility with vendor | Vikram | 28 Aug |
| A-05 | Draft the standard returns steps with two store managers | Sophie, Lena | Phase 03 |
| A-06 | Update risk register with RSK-12 to RSK-14 | Project Manager | 14 Aug |
| A-07 | Send minutes within 48 hours | Lead BA | 14 Aug |

## 5. Open issues

1. Is 95% on-time still the right target? (sponsor)
2. Who is the named process owner for order-to-resolution? (feeds `D03`)
3. Does DEC-03 (freeze 17 Nov to 31 Jan) also cover Customer Service systems changes? (Daniel Nguyen: yes, hard)

> **Fictional case study.**
