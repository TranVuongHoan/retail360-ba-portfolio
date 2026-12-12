# D07.15 — Scrum Ceremony Records

`R360_P07_ScrumCeremonyRecords_v1.0`
**Date:** 1 October 2026 · **Evidence type:** Simulated · **Owner:** Lead BA

> `[Applied knowledge: Ch 25 Scrum ceremonies · Backlog refinement · PO–BA collaboration · Sprint goal · Retrospective]`

> **Honest status.** No sprint has run (sprint 1 starts 16 Nov 2026). This file holds the ceremony calendar, two **simulated** refinement sessions held in the planning phase, the agenda prepared for sprint 1, templates for review and retrospective, and a **simulated** retrospective of Phases 06 and 07. Attendees and discussion are role-played.

## 1. Ceremony calendar
| Ceremony | When | Length | Who | Purpose |
|---|---|---|---|---|
| Backlog refinement | Two sessions a week, sprints 1 to 3 planned two sprints ahead | 60 min | PO, BA, developers, tester | Get stories to the Definition of Ready |
| Sprint planning | Day 1 of each sprint (Mon, 9:00) | 2 h | Whole team | Agree sprint goal and pull stories to capacity |
| Daily scrum | Every working day, 9:15 | 15 min | Delivery team | Plan the day, raise impediments |
| Sprint review | Last Friday, 14:00 | 60 min | Team, PO, champions, head-office users | Inspect the increment; accept or reject stories |
| Retrospective | Last Friday, 15:30 | 60 min | Delivery team | Improve how we work |
| PCG | Weekly, Tuesday | 30 min | PM, BA, PO, IT, ST-08 | RAID, changes, gates |

Sprint 3 (14 to 23 Dec) holds review and retrospective on Wed 23 Dec because the team break starts on 24 Dec.

## 2. Refinement session 1 (simulated), 25 Sep 2026
**Attendees (role-played):** Aisha Karim (PO), Lead BA, Vikram Desai (IT), Craig Mulholland (ST-08). **Stories:** US-01, US-09, US-10, US-22, US-27, US-38.

| Story | Discussion | Outcome | Action |
|---|---|---|---|
| US-01 | Which sites may see each other's stock? | All sites may see all sites for read; only own site may change | Lead BA writes the rule into RULE-01 note |
| US-09 | Per site or all sites? | Per site by default | None |
| US-10 | Who releases at weekends? | No rota exists at WH-01 and the stores (ISS-03) | Craig Mulholland to bring a draft rota by 9 Oct |
| US-22 | Reason codes for expedited freight | Procurement to list codes | Hamza Qureshi (ST-09) by 9 Oct |
| US-27 | Return window | Not in the evidence; policy needed | Sophie Kowalski (ST-10): policy by 16 Oct |
| US-38 | Who owns the checklist? | Process owners per D03.13 | Done in OPT-01 (K-01) |

**DoR result:** US-01, US-09, US-38 ready; US-10 waits for ISS-03; US-22 and US-27 wait for answers but have a fallback.

## 3. Refinement session 2 (simulated), 29 Sep 2026
**Attendees:** PO, Lead BA, Solution Architect (Ingrid Larsen). **Stories:** US-03, US-23, US-28, US-33.

| Story | Discussion | Outcome | Action |
|---|---|---|---|
| US-03 | Count tolerance and who counts | Tolerance stays a setting; count by site staff (ISS-04) | ST-08 to confirm 5% or 3 units by 23 Oct |
| US-23 | Tier routing and delegates | Delegates from D03.13 | None |
| US-28 | Accepted proofs | Photo or receipt or order record; list to be confirmed | ST-10 by 16 Oct |
| US-33 | Source of indicators | Audit and stock data; split into two stories (LOG-07) | None |

## 4. Sprint 1 planning (prepared, not held)
Date 16 Nov 2026, 9:00. Capacity 20 points, 10 working days, 5 stories planned (19 points): US-01, US-09, US-22, US-27, US-38. Proposed sprint goal: *Show available stock and waiting orders, accept purchase and return requests, and issue the standard checklist.* Entry checks: environment working (RSK-28), ISS-03 and ISS-05 questions answered or fallback agreed, partner team present. Decisions to record: the final goal, the stories pulled, the capacity used and any risks raised.

## 5. Templates
**Sprint review record:** sprint, date, goal met (yes or no), stories accepted (ID, who accepted), stories rejected and why, feedback, backlog changes, next sprint focus.

**Retrospective record:** what went well, what to improve, actions (owner, date), carried-over actions checked. Format rotates between start-stop-continue and four Ls.

## 6. Retrospective of Phases 06 and 07 (simulated, author only)
| Went well | To improve | Action |
|---|---|---|
| Scripted checks caught form errors early (traceability, dangling links) | A funding conflict (build start vs DEC-08) was found only at the end of Phase 06 | Check every date against the decision record before it is written (owner: Lead BA) |
| Splitting a too-large story made the plan clearer | Point estimates and velocity are assumptions | Re-estimate with the real team in sprint 1 refinement; measure velocity after sprint 2 |
| Open issues listed with owners | Eight values still unconfirmed | Close ISS-03 to ISS-10 by their dates (D07.08) |

## 7. Product Owner and BA working agreement
BA drafts and refines stories two sprints ahead; PO orders the backlog and accepts. For stories under 5 points the BA may accept on the PO's behalf only if the acceptance criteria were agreed and the PO is unavailable for two days (RSK-26). Changes to a Must story's meaning go through a change request. Both attend review and retrospective. The BA brings the open-issue list to every refinement session.

## 8. Backlog refinement rules
Keep two sprints of Ready stories. A story is not pulled without a pass on the Definition of Ready (D06.12). Estimates use planning poker (D07.12) with reference story US-24. The sprint goal is written as one sentence about value, not a list of stories.


---
> **Fictional case study.** Retail360 is an invented retailer. All figures are synthetic; meetings, estimates and sign-offs are simulated or role-played. AI use: see README, “How AI was used”.
