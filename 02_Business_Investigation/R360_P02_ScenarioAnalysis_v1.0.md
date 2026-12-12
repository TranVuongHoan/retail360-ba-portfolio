# D02.12 — SCENARIO ANALYSIS REPORT

`R360_P02_ScenarioAnalysis_v1.0` · data: `data/results_scenario.json`, `data/scenario_model.py`
**Date:** 7 August 2026 · **Evidence type:** Actual analysis of synthetic data; scenario assumptions are Design-only · **Owner:** Lead BA

> `[Applied knowledge: Ch 4–9 Scenario analysis · Sensitivity · Counterfactual reasoning · Risk]`

---

## 1. Purpose

Show the Steering Committee what range of outcomes is plausible, which drivers matter most, and which assumptions could change the decision. Scenarios are **not forecasts**. They are three coherent stories, each tied to stated assumptions.

## 2. Anchor facts from the data (`D02.04`)

| Measure | Value |
|---|---|
| On-time delivery (KPI-04) | 75.2% (late 24.8%) |
| Late if release within 4 hours for all orders | 21.0% |
| Late if no stock issue at pick | 24.2% |
| Late if WH-02 performed like WH-01 | 22.3% |
| Late if pick-and-pack within 8 hours | 21.6% |
| Late if all four corrected | **15.5%** (on-time about 84.5%) |
| Leakage re-tested (annual) | **AUD 636,398** (Phase 01 estimate 712,746) |

These come from a regression with AUC 0.61. Counterfactuals are **associations**, not guaranteed effects.

## 3. The three scenarios

| | Worst | Likely | Best |
|---|---|---|---|
| Story | Integration slips, adoption weak, 2022-type loss of trust | Staged delivery, ASM-03 largely holds, partial adoption | Hourly stock export works, co-designed process, strong adoption |
| Drivers corrected (share of the four) | 25% | 60% | 90% |
| Predicted on-time (linear share of the 75.2% → 84.5% gap) | about 77.5% | about 81% | about 84% |
| Leakage recovered | 15% of AUD 636,398 ≈ 95,000 | 40% ≈ 255,000 | 65% ≈ 414,000 |
| Share of recovery with H/M grade (61.5%) | | | |
| Delivery | Slips two quarters | Per plan | On plan |
| Adoption | Below 50% in stores | About 70% | Above 85% |

Recovery shares are **assumptions** (Design-only), applied to a leakage total that is itself 38.5% low-grade. The "high-grade only" recovery, using 61.5% of the total, is shown below.

| Scenario | Recovery on whole total | Recovery on H/M-graded part only |
|---|---|---|
| Worst | ≈ AUD 95,000 | ≈ AUD 59,000 |
| Likely | ≈ AUD 255,000 | ≈ AUD 157,000 |
| Best | ≈ AUD 414,000 | ≈ AUD 255,000 |

## 4. What the scenarios say about the target

| Question | Answer |
|---|---|
| Can the project reach 95% on-time by fixing internal drivers? | **No.** Even the best scenario reaches about 84 to 85%. |
| What else would be needed? | Carrier performance, out-of-region promise (OR 2.58) and inventory positioning |
| Implication | Propose a staged target (see `D02.18`): 85% by Phase end, with 90% as a stretch needing carrier and promise changes |

## 5. Sensitivity (one-at-a-time, likely scenario)

| Assumption | Change | Effect |
|---|---|---|
| Release within 4 hours achieved | 100% → 50% of orders | About 1.9 of the 3.8 points not gained |
| WH-02 matches WH-01 | Not achieved | Up to 2.5 points not gained (24.8% → 22.3% in the model) |
| Hourly stock export fails (ASM-03) | Stock-issue fix not delivered | About 0.6 points not gained on lateness, but returns cancel and error leakage largely **not** recovered |
| Adoption in stores | 70% → 50% | Recovery of L5, L6 and L3 falls by about a third |
| Loaded labour rate | ±10% | L3 ±AUD 15,000 |

The largest single uncertainty is **adoption**, not technology: it moves more of the recovery than any model input.

## 6. Decision triggers

| Trigger | Action |
|---|---|
| Hourly export proves unworkable in the Phase 06 proof | Re-baseline scope; consider event-based updates; escalate `ASM-03` to DEC |
| Store adoption below 50% at pilot | Pause rollout; extend co-design (BO-06) |
| Late rate not below 22% by 3 months after pilot | Review carrier and promise settings |

## 7. Limits

Scenario on-time figures interpolate linearly between the observed and all-four-corrected model values, which is a simplification; recovery shares are assumptions; the model has low explanatory power; leakage figures are graded hypotheses; no scenario covers a market downturn or a change in carrier contract.

> **Fictional case study.**
