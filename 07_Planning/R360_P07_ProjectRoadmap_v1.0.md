# D07.03 — Project Roadmap

`R360_P07_ProjectRoadmap_v1.0`
**Date:** 1 October 2026 · **Evidence type:** Simulated · **Owner:** Lead BA

> `[Applied knowledge: Roadmap · Increments and iterations · Release milestones · Gates]`

> One-page view. Detail is in D07.04 (Gantt) and D07.10 (release plan).

```mermaid
gantt
    dateFormat YYYY-MM-DD
    axisFormat %d %b
    title Retail360 roadmap (re-baselined, CR-06)
    section Plan and OPT-01
    Requirements P06 :done, a1, 2026-09-14, 2026-09-18
    Planning P07 :a2, 2026-09-21, 2026-10-02
    OPT-01 policy, owners, training :a3, 2026-09-21, 2026-11-06
    section Evidence
    IT export spike :b1, 2026-10-12, 2026-10-30
    Measure indicators :b2, 2026-10-19, 2026-11-06
    G4 evidence check :milestone, m1, 2026-11-09, 0d
    section Design
    Design and prototype P08 :c1, 2026-10-06, 2026-11-06
    section Build
    Sprints 1 to 7 (Must) :d1, 2026-11-16, 2027-02-26
    Sprints 8 to 10 (Should) :d2, 2027-03-01, 2027-04-09
    G5 build ready :milestone, m2, 2027-02-26, 0d
    section Constraints
    Peak freeze :crit, e1, 2026-11-17, 2027-01-31
    Team break :e2, 2026-12-24, 2027-01-03
    section Test and go-live
    UAT :f1, 2027-03-01, 2027-03-12
    G6 pilot go-no-go :milestone, m3, 2027-03-12, 0d
    Pilot 3 sites :f2, 2027-03-15, 2027-04-09
    Rollout wave 1 :f3, 2027-04-12, 2027-04-30
    Rollout wave 2 :f4, 2027-05-03, 2027-05-14
    Rollout wave 3 and hypercare :f5, 2027-05-17, 2027-05-28
    Closure :f6, 2027-05-31, 2027-06-04
    G7 closure :milestone, m4, 2027-06-04, 0d
```

## What changed from the charter
| Item | Charter | Now | Why |
|---|---|---|---|
| Build starts | 12 Oct 2026 | 16 Nov 2026 | DEC-08: funds after the evidence check |
| Peak freeze | 17 Nov to 31 Jan | Same | DEC-03 unchanged |
| Pilot | 1 Feb 2027 | 15 Mar 2027 | Build after the check; calendar capacity |
| Rollout | 1 to 26 Mar | 12 Apr to 28 May | Three waves after the pilot |
| Closure | 2 Apr 2027 | 4 Jun 2027 | CR-07 |

## Increments
| Increment | Content | Ready | Used by |
|---|---|---|---|
| I0 OPT-01 | Checklist, owners and deputies, return check rule, training | 6 Nov 2026 | All 14 sites |
| I1 Pilot (Must) | Stock record, counts, release, exceptions, approval, return check, basic indicators, roles and audit | 26 Feb 2027 (G5) | WH-01, Marion, Modbury |
| I2 Rollout (Should, Could) | Transfers, life-cycle guard, refund limits, exports, extras | 9 Apr 2027 | Waves 1 to 3 |

## Reading the roadmap with the other phases
The repository phases follow this schedule: Phase 08 design 6 Oct to 6 Nov; Phase 09 build 16 Nov to 9 Apr (chatbot items are design-only because M-05 is deferred, ISS-13); Phase 10 testing runs inside sprints and as UAT on 1 to 12 Mar; Phase 11 pilot and rollout 15 Mar to 28 May; Phase 12 benefits and closure 31 May to 4 Jun, with the benefits review continuing after closure under the benefit owners (DEC-09).


---
> **Fictional case study.** Retail360 is an invented retailer. All figures are synthetic; meetings, estimates and sign-offs are simulated or role-played. AI use: see README, “How AI was used”.
