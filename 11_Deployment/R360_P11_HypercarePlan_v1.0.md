# D11.13 — Hypercare Plan

`R360_P11_HypercarePlan_v1.0`
**Date:** 11 December 2026 · **Evidence type:** Design-only (not rostered) · **Owner:** Lead BA

> `[Applied knowledge: Ch 29 Hypercare · Early-life support · Exit criteria · Handover to operations]`

---

> The extra support in the first weeks after each go-live: who is watching, what is checked every day, when it ends and what happens at the end. The Gantt shows hypercare 22 March to 2 April and the release plan keeps it to 28 May for Wave 3. The periods below are **proposals** that make those dates usable. Nobody has been rostered.

## 1. Periods
| Wave | Go-live | Minimum period | Planned end | Note |
|---|---|---|---|---|
| Pilot | Mon 15 Mar | 15 working days | Fri 9 Apr (end of R1 window) | Easter Fri 26 to Mon 29 Mar inside; on-call IT only |
| Wave 1 | Mon 12 Apr | 10 working days | Fri 23 Apr | Same warehouse as the pilot |
| Wave 2 | Mon 3 May | 10 working days | Fri 14 May | Team on site at WH-02 |
| Wave 3 | Mon 17 May | 10 working days | Fri 28 May | Remote support; G7 4 Jun |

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
| Measure | Frequency | Source |
|---|---|---|
| Open defects by severity | Daily | Defect register |
| Support tickets and calls per user | Daily | Ticket log |
| Flow failures and import delay | Daily | Monitoring |
| Stock reconciliation at the site | Weekly | Count sheets |
| Count accuracy, return check rate, release within 4 h | Weekly | Weekly view (D09.10) |
| Notices sent once per exception | Weekly | Exception report |
| Adoption (weekly active users) | Weekly | Usage insights |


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


---
> **Fictional case study.** Retail360 is an invented retailer. All figures are synthetic; meetings, rehearsals, go/no-go decisions and sign-offs are simulated, role-played or not yet held. AI use: see README, “How AI was used”.
