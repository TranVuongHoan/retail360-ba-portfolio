# D07.05 — SDLC and Delivery Approach Assessment

`R360_P07_SDLCDeliveryApproachAssessment_v1.0`
**Date:** 1 October 2026 · **Evidence type:** Simulated · **Owner:** Lead BA

> `[Applied knowledge: Ch 23 SDLC · Waterfall · V-model · Iterative/Spiral · Agile · Hybrid · JAD/RAD/EUD · Ch 24 Agile Manifesto · XP, FDD, DSDM]`

> The scores are my judgement, made after DEC-01 (hybrid) was already chosen at initiation. That is a risk of confirmation bias, so the assessment is tested with two opposite weight sets. The workbook is `R360_P07_SDLCAssessment_v1.0.xlsx`.

## 1. Criteria and weights
| Criterion | Weight % | Why it matters here |
|---|---|---|
| Requirements stability | 15 | Rules and thresholds are still proposals; stories will be refined |
| Fixed budget and staged funds | 10 | Gates tied to money (DEC-02, DEC-08) |
| User involvement and adoption | 15 | RSK-01 is the top risk; co-design needed |
| Early evidence and risk containment | 15 | Evidence check at 9 Nov; pilot before rollout |
| Freeze and peak trading limits | 10 | No live change 17 Nov to 31 Jan |
| Team size and low-code skills | 10 | Four partner staff, Power Platform style |
| Control and documentation needs | 10 | Audit trail, privacy, gates, finance oversight |
| Time to first working increment | 15 | Cash cover is 20.3 days; early value matters |

## 2. Approaches compared
| Approach | Idea | Fits this project when | Weak here because |
|---|---|---|---|
| Waterfall | Phases in sequence, sign-off at each | Requirements fixed, heavy control | Rules still change; value arrives at the end |
| V-model | Each build phase paired with a test phase | Safety or audit-critical systems | Same as waterfall; little early evidence |
| Iterative / Spiral | Repeat cycles with risk review | Large uncertain builds | Heavy for a four-person team |
| Scrum | Two-week sprints, roles, ceremonies, backlog | Changing needs, frequent feedback | Weak on gates, funding control and audit |
| Kanban | Continuous flow with WIP limits | Support and small changes | No time-box; poor fit for staged funding |
| XP | Pairing, test-first, small releases | Engineering-heavy builds | Low-code context; skills not present |
| FDD | Feature-driven, model-first | Large teams on big models | Overhead beyond the project size |
| DSDM | Time-boxed, MoSCoW, business-led governance | Fixed time and cost, flexible scope | Close to the chosen hybrid; heavier process |
| RAD / JAD / end-user computing | Workshops and fast prototypes; users build | Small tools for one team | Weak control and audit; we need access and audit trail |
| Hybrid | Gates and funding in plan-driven form; Scrum sprints for build | Fixed money and window, evolving detail | Needs two kinds of discipline |

## 3. Result
| Rank | Approach | Weighted score (of 5) | Equal weights | Control-heavy | Agile-heavy |
|---|---|---|---|---|---|
| 1 | Hybrid: gated plan, Scrum build | 4.7 | 4.62 | 4.4 | 4.9 |
| 2 | DSDM | 4.2 | 4.12 | 4.05 | 4.4 |
| 3 | Scrum (agile) | 4.05 | 3.88 | 3.15 | 4.6 |
| 4 | Iterative / Spiral | 3.45 | 3.38 | 3.15 | 3.6 |
| 5 | Kanban | 3.45 | 3.38 | 2.85 | 3.75 |
| 6 | XP | 3.45 | 3.25 | 2.75 | 4.0 |
| 7 | RAD / JAD / end-user computing | 3.4 | 3.25 | 2.55 | 3.95 |
| 8 | FDD | 3.15 | 3.12 | 3.05 | 3.25 |
| 9 | V-model | 2.7 | 2.88 | 3.5 | 2.1 |
| 10 | Waterfall | 2.55 | 2.75 | 3.45 | 1.95 |

The hybrid is first on the base weights. Under control-heavy weights the first place is **Hybrid: gated plan, Scrum build**; under agile-heavy weights it is **Hybrid: gated plan, Scrum build**. The hybrid stays first on all three sets, but the margin narrows when control is weighted heavily.

## 4. Decision (confirms DEC-01)
The hybrid stands: charter gates and staged funds stay (plan-driven); build is Scrum in two-week sprints; support and OPT-01 follow-up use a Kanban board (D07.14). DSDM ideas are borrowed: MoSCoW priority and a fixed time-box with variable scope. XP, FDD and RAD/JAD/EUD are not used.

## 5. Agile Manifesto in practice
| Manifesto value | What we do |
|---|---|
| Individuals and interactions over processes and tools | Champions and process owners are part of refinement and reviews |
| Working software over comprehensive documentation | Documentation is light after the baseline; each sprint gives a working increment |
| Customer collaboration over contract negotiation | Product Owner and head-office users accept stories; partner contract is paid by the Definition of Done |
| Responding to change over following a plan | Sprints re-order the backlog; scope can move, dates and money cannot without a change request |

## 6. Agile lifecycle used
Envisioning (P01 to P05) → roadmap and release planning (P07) → sprint cycles with planning, daily scrum, review and retrospective (D07.15) → release to pilot and rollout (P11) → benefits review (P12). Increments are listed in D07.03 and D07.10.

## 7. Limits
Scores are not data. No team has worked together yet. The assessment would change if the partner is unfamiliar with Scrum, in which case more coaching time (not budgeted) is needed.


---
> **Fictional case study.** Retail360 is an invented retailer. All figures are synthetic; meetings, estimates and sign-offs are simulated or role-played. AI use: see README, “How AI was used”.
