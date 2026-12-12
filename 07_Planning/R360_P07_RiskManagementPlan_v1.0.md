# D07.06 — Risk Management Plan

`R360_P07_RiskManagementPlan_v1.0`
**Date:** 1 October 2026 · **Evidence type:** Simulated · **Owner:** Lead BA

> `[Applied knowledge: Ch 21 ISO 31000 principles · Risk identification techniques · Ch 22 Qualitative and quantitative analysis]`

## 1. Principles (ISO 31000) applied
| Principle | How it shows up here |
|---|---|
| Integrated | Risk is a standing item in the weekly Project Control Group and every gate pack |
| Structured and comprehensive | One register (D07.07), one scale, one owner per risk |
| Customised | Scales use the project: cash cover of 20.3 days and AUD 450,000 envelope |
| Inclusive | Owners are the stakeholders who can act (ST-xx), not only the PM |
| Dynamic | Reviewed weekly; re-scored after each sprint review and at each gate |
| Best available information | Scores cite evidence or are marked as judgement; Monte Carlo used where inputs exist |
| Human and cultural factors | Adoption and capacity risks are scored with the D7 culture measures |
| Continual improvement | Retrospective actions feed the register |

## 2. Risk appetite
The business has 20.3 days of cash cover. **Low appetite** for any risk that could add cost beyond the contingency or touch customer data. **Medium appetite** for delay that stays inside the extended window. Any risk scored High after treatment goes to Steering.

## 3. Scales
**Likelihood:** 1 rare (below 10%), 2 unlikely (10 to 30%), 3 possible (30 to 50%), 4 likely (50 to 80%), 5 almost certain (above 80%) over the project. **Impact:** 1 negligible, 2 minor (under 5 working days or AUD 5,000), 3 moderate (under 15 working days or AUD 20,000), 4 major (gate date or stage budget changes, or a Steering decision), 5 severe (project stops, or a customer data breach). Score = likelihood × impact. **High 15 or more, Medium 9 to 14, Low 8 or less** (same as D05.10).

## 4. Process
| Step | What | Who | Output |
|---|---|---|---|
| Identify | Three techniques below | Everyone; BA facilitates | Candidate risks |
| Analyse | Score likelihood and impact; add schedule Monte Carlo where inputs exist | BA with owner | Inherent score |
| Evaluate | Compare with appetite and thresholds | PM | Priority list |
| Treat | Choose avoid, reduce, share/transfer or retain (D07.09) | Owner | Response and trigger |
| Monitor | Weekly review; triggers; re-score | PM | Updated register |
| Communicate | Weekly status; Steering pack; heat map | PM | Reports |

## 5. Identification techniques used
| Technique | How it was applied | Risks found |
|---|---|---|
| Objective-based | Asked of each objective BO-01 to BO-06 and of the funding and window: what could stop us reaching it? | RSK-22, 25, 28 |
| Scenario-based | Three scenarios walked through: evidence check fails; Easter during the pilot; a developer leaves in sprint 3 | RSK-22, 24, 30 |
| Common risk checking | Checked categories: scope, schedule, resource, technology, data, people, funding, requirements, benefits against a standard list | RSK-23, 26, 27, 29, 31 |

## 6. Quantitative analysis
Phase 05 ran a Monte Carlo of option value (D05.10). Phase 07 adds one for schedule: velocity per full sprint is drawn from a triangular distribution 12 / 20 / 24 points (an **assumption**; no team history), 10,000 trials, seed 370, capacity scaled by working days.

| Result | Value |
|---|---|
| Mean velocity | 18.7 |
| Probability Must (126 points) is done by the end of sprint 7 (G5, 26 Feb) | 45% |
| Probability Must is done by the end of sprint 8 (G6, 12 Mar) | 88% |
| Probability Must is done by the end of sprint 9 (26 Mar) | 100% |
| Probability all 44 planned stories (173 points) are done by sprint 10 (9 Apr) | 20% |

Read this as: on an unproven velocity, G5 on 26 Feb is a **target, not a likely date**. Sprint 8 is the buffer and G6 on 12 Mar is the date to defend. The script is `model/mc_schedule.py`.

## 7. Roles
Sponsor owns appetite; PM owns the process and register; each risk has one owner; BA keeps the analysis; Security reviews data and access risks.

## 8. Triggers and thresholds
A risk moves to Steering when its residual score is 15 or more, when it has been High for two reviews, or when its response needs a budget above AUD 20,000.

## 9. Review
Weekly (PCG), after every sprint review, at every gate. The register is closed at G7.


---
> **Fictional case study.** Retail360 is an invented retailer. All figures are synthetic; meetings, estimates and sign-offs are simulated or role-played. AI use: see README, “How AI was used”.
