# D12.02 — KPI Evaluation Dashboard (note)

`R360_P12_KPIEvaluationDashboard_v1.0`
**Date:** 11 December 2026 · **Evidence type:** Simulated · **Owner:** Lead BA

> `[Applied knowledge: Ch 3 KPI · Baseline, target and actual · Evaluation bands · Dashboard design]`

---

> The dashboard itself is `R360_P12_KPIEvaluationDashboard_v1.0.html` (open in a browser; no server needed). This note explains it and holds the numbers in text form. **Every value after go-live is simulated.** The measured baselines are real for the synthetic FY2026 data.

## 1. What the dashboard shows

For each of the 13 KPIs in `D01.07`: the measured baseline with its 95% interval and n (D02.18), the target (KPI-04 uses the staged 85% from DEC-06), the simulated range at steady state, the chance the simulation reaches the target, and an input box for the **measured value after go-live**. When a number is typed, the dashboard sets a status using the evaluation bands below. It keeps nothing on a server and stores nothing.

## 2. Numbers

| KPI | Name | Unit | Baseline measured (95% interval) | Target | Simulated steady state: plausible worst / median / plausible best | Chance of reaching target |
|---|---|---|---|---|---|---|
| KPI-01 | Inventory Accuracy | % | 80.3 (79.3 to 81.3) | 98.0 | 82.6 / 84.1 / 86.0 | 0% |
| KPI-02 | Stockout Rate | % | 14.4 (14.3 to 14.6) | 5.0 | 13.2 / 12.4 / 11.4 | 0% |
| KPI-03 | Order Processing Time | hours | 29.6 (29.4 to 30.1) | 4.0 | 25.3 / 23.2 / 21.1 | 0% |
| KPI-04 | On-time Delivery | % | 75.2 (74.9 to 75.4) | 85.0 | 76.8 / 77.7 / 78.5 | 0% |
| KPI-05 | Order Error Rate | % | 7.8 (7.7 to 7.9) | 2.0 | 6.8 / 6.3 / 5.9 | 0% |
| KPI-06 | Purchase Approval Time | hours | 58.8 (55.8 to 61.9) | 8.0 | 50.3 / 46.1 / 41.9 | 0% |
| KPI-07 | Customer Satisfaction | % | 56.3 (55.4 to 57.1) | 90.0 | 61.9 / 64.8 / 67.5 | 0% |
| KPI-08 | Customer First Response Time | hours | 10.5 (10.3 to 10.7) | 2.0 | 9.1 / 8.4 / 7.7 | 0% |
| KPI-11 | Return and Refund Cycle Time | hours | 87.6 (86.5 to 88.8) | 72.0 | 85.0 / 83.7 / 82.4 | 0% |

Four KPIs have no baseline and are not simulated: KPI-09 management reporting time (no data), KPI-10 system adoption (new measure), KPI-12 audit-trail coverage and KPI-13 store process consistency (neither exists today). The first measured value for each becomes its baseline.

## 3. Evaluation bands

| Status | Rule |
|---|---|
| Target met | At or beyond the target |
| Ahead of plan | At or better than the simulated plausible best (90th percentile of improvement) |
| On plan | At or better than the simulated plausible worst (10th percentile of improvement) |
| Behind plan | Better than baseline but short of the simulated plausible worst |
| No improvement | At or worse than baseline |
| Set baseline | KPI has no baseline: first value becomes the baseline |

## 4. What the simulation says, and does not say

- **No KPI is simulated to reach its target.** With a recovery share of 10% to 40% (median 25%), the model closes about a quarter of each gap. The targets (for example 98% inventory accuracy, 4 hours to process an order) are long-term aims, not first-year results. This supports the staged targets of DEC-06 and suggests re-setting the other targets after the first measurements, as `D05.13` already requires.
- **The KPIs move together.** One adoption draw drives all of them (with the stock-record KPIs also scaled by ASM-03). Real KPIs will not move in step.
- **The bands are the useful part.** They turn a long-term target into a first-year yardstick that does not depend on trusting the simulation's median: "On plan" only says the result is inside what the business case already assumed.
- Four of the eight asserted baselines differ from the measured ones by more than 10% (Phase 02): customer satisfaction 56.3% against 68%, order processing 29.6 h against 24 h and purchase approval 58.8 h against 48 h are worse than asserted, so the real gap is larger; first response 10.5 h against 12 h is better than asserted.

![Simulated share of gap closed](figures/R360_P12_KPIGapClosed_v1.0.png)

## 5. How it is used after go-live

1. The Product Owner enters the monthly KPI values from the Power BI report (`D09.10`) once a month.
2. Status changes of two months in a row to "Behind plan" or "No improvement" go to Steering as a risk.
3. At the review dates in `D12.01` section 5, the table is re-run with the measured values and the simulation is retired for any KPI that has two measured months.


---
> **Fictional case study.** Retail360 is an invented retailer. All figures are synthetic. Every result after go-live is a simulated result from stated assumptions, not a business outcome; meetings, reviews and sign-offs are simulated, role-played or not yet held. AI use: see README, “How AI was used”.
