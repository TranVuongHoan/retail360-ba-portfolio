# D05.06 — SOLUTION OPTIONS EVALUATION

`R360_P05_SolutionOptionsEvaluation_v1.0`
**Date:** 8 September 2026 · **Evidence type:** Actual calculation on ASSUMED inputs for the scores derived from the model; judgement for the others · **Owner:** Lead BA

> `[Applied knowledge: Ch 15–16 Options analysis · Weighted criteria · Do-nothing baseline · Staged commitment]`

Calculations live in `R360_P05_CostBenefit_v1.0.xlsx` (sheet Scoring). Financial detail is in `D05.07`.

---

## 1. Options

| ID | Option | What it is | Modules (D01.10) | Build cost (AUD) | Before 17 Nov freeze? |
|---|---|---|---|---|---|
| OPT-00 | Do nothing | Keep today's way; leakage continues | none | 0 | n/a |
| OPT-01 | Policy and standards only | Owners, counts routine, release rule, return check, approval clock and delegate (IMP-01 to IMP-08, D03.11) | M-08 in part | 20,000 | Yes |
| OPT-02 | Light automation on existing systems | OPT-01 plus flows, a shared stock sheet with variance flags, exception notices, approval reminders (Power Platform style) | M-01 to M-04 in light form, M-06 basic | 120,000 | Build yes; pilot after 1 Feb |
| OPT-03 | Integrated modules as scoped | Modules M-01 to M-08 as in the preliminary scope | M-01 to M-08 | 450,000 | No |
| OPT-04 | Packaged order and warehouse system | Buy a product, configure | most | 900,000 | No |

OPT-02 includes OPT-01 (its recovery share is taken to cover the policy effect). OPT-01 and OPT-02 are therefore a **sequence**, not alternatives.

## 2. Constraints that every option must meet

| Constraint | Source | Effect |
|---|---|---|
| Budget envelope AUD 450,000, staged; Stage 2 funds AUD 230,000 at Gate G2 | D01.09 | OPT-04 exceeds the envelope by AUD 450,000 |
| Cash cover 20.3 days; cash AUD 1.31 m | D01.03 | A AUD 450,000 spend equals 34.4% of cash |
| No operational change 17 Nov 2026 to 31 Jan 2027 | DEC-03 | Rules out go-live of OPT-03 and OPT-04 until February at the earliest |
| Staff capacity for change 2.30 | D01.04 | Large changes carry high adoption risk |

## 3. Criteria and weights

| Criterion | Weight A balanced | Weight B fit-led | Source of score |
|---|---|---|---|
| Financial value (3-year NPV rank) | 25% | 10% | D05.07 |
| Can be delivered before the freeze | 15% | 10% | Options table |
| Delivery and adoption risk | 20% | 15% | D05.09, D05.02, D05.03 |
| Fit to root causes RC-01 to RC-06 | 20% | 35% | D02.17, D03.12 |
| Reversibility and staged commitment | 10% | 10% | Judgement |
| Scalability and strategic fit | 10% | 20% | Judgement |

## 4. Scores (1 to 5) and result

| Criterion | OPT-00 | OPT-01 | OPT-02 | OPT-03 | OPT-04 |
|---|---|---|---|---|---|
| Financial value | 3 | 5 | 4 | 2 | 1 |
| Before freeze | 5 | 5 | 5 | 1 | 1 |
| Delivery and adoption risk (5 = low) | 5 | 4 | 3 | 2 | 1 |
| Fit to root causes | 1 | 3 | 4 | 5 | 4 |
| Reversibility | 5 | 5 | 4 | 2 | 1 |
| Scalability and fit | 1 | 2 | 3 | 5 | 4 |
| **Weighted score A (balanced)** | 3.30 | **4.10** | 3.85 | 2.75 | 1.90 |
| Rank A | 3 | **1** | 2 | 4 | 5 |
| **Weighted score B (fit-led)** | 2.60 | 3.55 | **3.75** | 3.55 | 2.65 |
| Rank B | 5 | 2 | **1** | 2 | 4 |

## 5. How robust is the ranking?

| Question | Answer |
|---|---|
| Does the order of OPT-01 and OPT-02 depend on weights? | Yes: they swap places when fit to root causes and strategic fit carry more weight |
| Does OPT-03 ever rank first? | No. Even on weight B it only ties OPT-01 for second |
| Does OPT-04 ever beat OPT-02? | No |
| Does do-nothing rank above OPT-03 on balanced weights? | Yes (3.30 vs 2.75); with money tight, the scoped platform scores below doing nothing on the model |
| What is stable? | OPT-01 and OPT-02 are top two on both weight sets; OPT-03 and OPT-04 are never ahead of them |

## 6. Recommendation (as input to D05.11 and D05.13)

**A staged route: OPT-01 now, OPT-02 at a gate, OPT-03 only on evidence and rescoped.**

1. Start OPT-01 immediately; it is cheap (AUD 20,000), reversible, delivers before the freeze and tests the adoption assumption the larger options depend on.
2. Approve OPT-02 build (AUD 120,000) subject to an evidence gate after about 8 to 12 weeks: IT proves the hourly stock export (ASM-03), and a measurable gain is seen in at least two of stock accuracy, release delay and return check rate.
3. Do not commit the AUD 450,000 scoped platform now. Revisit after OPT-02 with measured recovery, and rescope to the modules that carry value (M-01 to M-04) rather than all eight. This rescoped case is not costed here; it is a Phase 08 decision with a new estimate.

## 7. Limits

Scores other than "Financial value" and "Before freeze" are judgement. Recovery shares behind the financial score are assumptions (D05.07). Options were not tested with real vendors.

> **Fictional case study.**
