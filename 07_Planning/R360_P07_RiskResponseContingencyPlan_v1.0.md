# D07.09 — Risk Response and Contingency Plan

`R360_P07_RiskResponseContingencyPlan_v1.0`
**Date:** 1 October 2026 · **Evidence type:** Simulated · **Owner:** Lead BA

> `[Applied knowledge: Ch 22 Risk avoidance · reduction · sharing/transfer · retention · Contingency reserve]`

> Covers all risks with an inherent score of 12 or more (the register D07.07 holds the rest). Strategy names: **Avoid** (remove the cause), **Reduce** (lower likelihood or impact), **Share or transfer** (contract, insurance, partner), **Retain** (accept and watch).

## 1. Response by risk
| ID | Risk | Score | Strategy | Response | Trigger | Owner | Residual |
|---|---|---|---|---|---|---|---|
| RSK-01 | Staff do not adopt: low change capacity (D7 2.30), 2022 memory | 20 | Reduce | Co-design, paid-hours training, champions per store; policy first (OPT-01) to build habit | Weekly active use under 50% in week 4 of pilot | ST-02 Daniel Nguyen | 12 |
| RSK-02 | Stock data too dirty to migrate | 16 | Reduce | Profile (D04.04, D04.11) and cleanse before any pilot; opening count | Opening count differs from system by more than 20% at a pilot site | ST-08 Craig Mulholland | 9 |
| RSK-04 | Cost overrun against thin cash (20.3 days of cover) | 15 | Reduce | Staged funding; stage release tied to measured recovery | Spend forecast above AUD 140,000 for the route | ST-03 Priya Raman | 8 |
| RSK-05 | Scope creep from store requests | 12 | Reduce | Change rule; Product Owner prioritises | Review at the weekly PCG | ST-05 Aisha Karim | 9 |
| RSK-06 | Legacy POS offers no usable interface | 12 | Reduce | IT spike; batch fallback | Review at the weekly PCG | ST-12 Vikram Desai | 9 |
| RSK-09 | Benefits not realised because baselines were wrong | 12 | Reduce | Re-measure (done in Phase 02); no benefit from asserted figures | Review at the weekly PCG | ST-03 Priya Raman | 8 |
| RSK-10 | Customer Service has no capacity to take part | 12 | Reduce | Relief cover before workshops and UAT | Review at the weekly PCG | ST-10 Sophie Kowalski | 9 |
| RSK-11 | Key-person dependency on Warehouse Manager and IT Manager | 12 | Reduce | Deputies named | Review at the weekly PCG | ST-02 Daniel Nguyen | 9 |
| RSK-14 | Customer Service cannot spare time for fieldwork | 12 | Reduce | Short sessions; cover | Review at the weekly PCG | ST-10 Sophie Kowalski | 9 |
| RSK-15 | 95% on-time target unreachable by internal fixes (about 84.5%) | 15 | Reduce | Stage the target (DEC-06 proposed) | Review at the weekly PCG | ST-02 Daniel Nguyen | 6 |
| RSK-16 | Hourly stock export unproven (ASM-03) | 12 | Reduce | IT proof before OPT-02 build; fallback: twice-daily export | Review at the weekly PCG | ST-12 Vikram Desai | 6 |
| RSK-18 | Business case rests on Low-graded and labour-time leakage (38.5% of pool Low) | 16 | Reduce | Cashable adjustment; gate on measured recovery; do not fund on L-graded lines alone | Review at the weekly PCG | ST-03 Priya Raman | 9 |
| RSK-19 | No agreed owner or method for measuring benefits | 12 | Reduce | Name benefit owners; monthly measure from KPI dataset | Review at the weekly PCG | ST-05 Aisha Karim | 6 |
| RSK-20 | Policy-only changes (OPT-01) lapse without system enforcement | 12 | Reduce | Weekly check by site; owner per process (D03.13) | Review at the weekly PCG | ST-08 Craig Mulholland | 9 |
| RSK-21 | Must scope is larger than the funded team can deliver at the assumed velocity (ISS-07) | 12 | Reduce | Measure velocity after sprint 2; Product Owner reviews demotion candidates (D06.07); weekly burn-up | Velocity after sprint 2 is below 16 | ST-05 Aisha Karim | 9 |
| RSK-22 | The evidence check fails or slips, so the AUD 120,000 is never released and nothing is built | 12 | Avoid | Measure indicators weekly from 19 Oct (T08); agree a partial-pass rule before 9 Nov; fall back to OPT-01 only | Any indicator below 70% of its threshold on 26 Oct | ST-02 Daniel Nguyen | 8 |
| RSK-23 | Christmas break and public holidays cut capacity; velocity is unproven | 12 | Reduce | Calendar-based capacity (D07.13); re-forecast after each sprint; Should stories absorb shortfall | Sprint completes under 80% of capacity twice | ST-04 Tom Whitfield | 9 |
| RSK-25 | Rollout and closure slip beyond the extended window of 4 Jun 2027 | 12 | Reduce | Wave plan with go/no-go per wave; Should stories can be dropped; contingency trigger at 10 working days late | Wave slips more than 10 working days | ST-02 Daniel Nguyen | 8 |
| RSK-26 | Product Owner (40% available) cannot refine and accept 46 stories on time | 12 | Reduce | Two refinement sessions a week for 2 sprints ahead; BA acts as proxy for acceptance below 5 points; deputy PO named | More than 5 stories wait for acceptance | ST-05 Aisha Karim | 9 |
| RSK-27 | UAT users are not available in March (post-peak returns, stocktakes) | 12 | Reduce | UAT slots booked in October; relief cover (TR-05); head office users first | UAT slots under 70% booked by 15 Jan | ST-07 store managers | 8 |
| RSK-28 | Non-production environments, licences or POS export access not ready at sprint 1 | 12 | Avoid | Environment checklist closed in the week 9 to 13 Nov; IT spike (T07) before the gate | Environment checklist not closed by 9 Nov | ST-12 Vikram Desai | 8 |
| RSK-29 | Unconfirmed rule values (ISS-03 to ISS-10) change after build starts and cause rework | 12 | Reduce | Close issues before the story enters a sprint (Definition of Ready); settings, not code (NFR-13) | A rule value changes after its story has started | Lead BA | 6 |
| RSK-30 | Easter trading (26 to 29 Mar) and school holidays distort the pilot data and staff cover | 12 | Retain | Pilot measured with and without the Easter week; extra cover at pilot sites; no wave start in Easter week | Easter week pilot data differs by over 20% from the other weeks | ST-07 store managers | 6 |

## 2. Contingency plans for the largest threats
| Scenario | Plan | Decision by | Effect |
|---|---|---|---|
| Evidence check fails (RSK-22) | Stay on OPT-01 only: no build funds released; run the OPT-01 routines to closure; report measured gains; Steering decides whether to re-test in 8 weeks | Steering, 9 Nov | Saves AUD 120,000; the staged NPV does not apply |
| Evidence check partly passes | Partial-pass rule agreed in advance: release the AUD 120,000 only if the export is proven and two of three business indicators pass; otherwise a smaller release for the stock record only (OPT-02 light) at Steering's choice | Steering, 9 Nov | Smaller scope; needs a cost view (ISS-11) |
| Velocity low (RSK-21, 23) | Demote the three candidates in D06.07 (11 points); then drop Could items; Must done by sprint 8 has probability 88%, by sprint 9 100% | Product Owner (stories); Sponsor (up to 15 working days) | G6 moves from 12 Mar to at most 26 Mar |
| Partner developer leaves (RSK-24) | Named backup; pair work; 2-week handover clause | PM | One sprint at 70% capacity |
| UAT users not available (RSK-27) | Head office users test first; two store champions per site; shift UAT to a smaller script | PM | UAT scope trimmed, not skipped |
| Pilot hit by Easter (RSK-30) | Measure the weeks separately; extend the pilot by one week if two or more weeks are distorted | PM | Wave 1 may start 19 Apr |
| Security finding at G6 | Hold go-live; fix in the next sprint; re-review | Security, Steering | Go-live delay up to one sprint |

## 3. Reserves
| Reserve | Size | Rule |
|---|---|---|
| Cost contingency (charter) | AUD 40,000, held by Sponsor and CFO jointly | Up to 20,000 by Sponsor with CFO informed; above by Steering |
| Schedule buffer | Sprint 8 (half capacity) and the 14-day gap before the 26 Mar sprint end | Used for Must overrun first |
| Scope buffer | Should and Could stories (47 points) | Dropped in order: Could, then Should with Product Owner approval |
| Window buffer | None after 4 Jun | Any further slip is a Steering decision and needs funds |

## 4. Honest limits
- The 40,000 contingency is the charter's and is not sized to these risks. The window extension (about AUD 14,000, assumption, ISS-11) would use most of the Sponsor's 20,000 authority on its own.
- Only 20% of trials finish all 44 stories by sprint 10 (9 Apr). The Should and Could items are the release valve and will probably slip into rollout or be dropped.
- Responses depend on people named in the register who have not accepted them (role-played).


---
> **Fictional case study.** Retail360 is an invented retailer. All figures are synthetic; meetings, estimates and sign-offs are simulated or role-played. AI use: see README, “How AI was used”.
