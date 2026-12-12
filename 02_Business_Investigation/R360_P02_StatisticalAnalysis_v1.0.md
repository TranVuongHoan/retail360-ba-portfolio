# D02.04 — STATISTICAL ANALYSIS REPORT

`R360_P02_StatisticalAnalysis_v1.0` · companion: `R360_P02_KPI-Baseline-Update_v1.0.xlsx`
**Date:** 24 July 2026 · **Evidence type:** Actual analysis of **synthetic** data · **Owner:** Lead BA

> `[Applied knowledge: Ch 2 Data analysis · Ch 4–9 Descriptive statistics, exploratory analysis, hypothesis testing, regression · Ch 30–34 Excel (workbook companion)]`

> **Read this first.** The dataset is invented and has relationships built into it (`D02.02` §5). The calculations are real; what they measure is the generator. The report demonstrates how to test, size and caveat a claim.

---

## 1. Summary

| # | Result | Strength |
|---|---|---|
| 1 | Of eight KPI baselines that could be measured, four match the Phase 01 assertion within 5% and four differ: processing time, purchase approval and satisfaction are **worse** than asserted, first response is better | Measured |
| 2 | Processing time averages **29.6 hours** (assertion 24) but the median is only **17.5 hours**: weekend orders wait about three times as long as weekday orders (56.2 h against 18.4 h) | Large effect |
| 3 | Only **14.8%** of orders are released within the 4-hour target | Measured |
| 4 | On-time delivery is **75.2%** (assertion 76%) and falls to **70.3%** in the peak period | Measured |
| 5 | Late delivery is hard to explain from process variables alone: the logistic model has an AUC of 0.61 and pseudo R² of 0.03. Out-of-region delivery, stock issues, WH-02 and the peak matter most | Modest |
| 6 | If the model's internal drivers were fixed together, late delivery would fall from 24.8% to about 15.5%: **the 95% on-time target is not reachable by fixing internal drivers alone** | Counterfactual, association only |
| 7 | 60.9% of customer contacts concern late, wrong, missing or unavailable orders | Measured, built in |
| 8 | Returns without the standard check leak 6.55% of refunds against 1.39% with it | Large effect |

---

## 2. Method

Six steps (`D02.01` §4). Cleaning rules and reconciliation are in `D02.03`. Confidence intervals: Wilson intervals for proportions, bootstrap (2,000 resamples) for means. With 180,000 orders almost any difference is "significant", so **effect sizes** (Cramér's V, Cohen's d, correlation, odds ratios) are reported with every p-value, and the practical question is always "how big?".

---

## 3. Descriptive statistics and exploration

### 3.1 Volume and service by month

![Monthly orders and on-time delivery](figures/fig1_monthly.png)

| Month | Orders | On-time % | Error % | Mean processing (h) |
|---|---|---|---|---|
| Jul 2025 | 13,782 | 76.9 | 7.0 | 28.1 |
| Aug | 13,908 | 76.4 | 7.4 | 31.7 |
| Sep | 13,303 | 77.5 | 7.1 | 28.5 |
| Oct | 14,749 | 76.6 | 7.3 | 29.2 |
| Nov | 18,658 | 74.2 | 8.5 | 31.6 |
| Dec | 22,591 | 70.1 | 9.2 | 28.0 |
| Jan 2026 | 15,643 | 70.4 | 9.3 | 31.3 |
| Feb | 11,666 | 77.1 | 7.5 | 29.6 |
| Mar | 13,587 | 77.0 | 7.1 | 28.8 |
| Apr | 13,287 | 76.6 | 7.4 | 28.5 |
| May | 13,825 | 76.7 | 7.2 | 31.7 |
| Jun | 15,001 | 76.9 | 7.2 | 28.8 |

*On-time % in the table is computed from all delivered orders placed in the month (month of order). The December low point is 22,591 orders, 1.7 times a typical month.*

December is the busiest month and has the worst service, the freeze period (17 Nov to 31 Jan) covers the three weakest months, and **processing time does not rise in peak**: the delay is built into the release routine, not caused by load.

### 3.2 The processing-time distribution

![Distribution of order processing time](figures/fig2_processing.png)

| Statistic | Hours |
|---|---|
| Mean | 29.6 |
| Median | 17.5 |
| 90th percentile | 66.5 |
| Maximum | 90.5 |
| Released within 4 hours | 14.8% |

The distribution is right-skewed: a mean quoted without the median hides that most orders wait about 18 hours and a long tail waits over two days. Both should be reported.

### 3.3 Other distributions

| Measure | Value |
|---|---|
| Cancelled after payment | 2.17% of orders |
| Stock not found at pick | 8.06% of orders |
| Returns | 16,413 (9.12% of orders); refunds AUD 1,267,411 |
| Customer contacts | 28,612 (78.4 a day); 44.7% rated their experience |
| Purchase requests | 1,250; 26.5% expedited |

---

## 4. KPI re-measurement

| KPI | Asserted | Measured | 95% CI | n | Verdict |
|---|---|---|---|---|---|
| KPI-01 Inventory Accuracy | 82% | **80.3%** | 79.3–81.3 | 5,980 lines | Consistent |
| KPI-02 Stockout Rate | 15% | **14.4%** | 14.3–14.6 | 252,590 SKU-weeks | Consistent |
| KPI-03 Order Processing (mean) | 24 h | **29.6 h** | 29.4–30.1 | 180,000 | **Differs** (+23%) |
| KPI-04 On-time Delivery | 76% | **75.2%** | 74.9–75.4 | 134,168 | Consistent |
| KPI-05 Order Error Rate | 8% | **7.8%** | 7.7–7.9 | 180,000 | Consistent |
| KPI-06 Purchase Approval (mean) | 48 h | **58.8 h** | 55.8–61.9 | 1,239 | **Differs** (+23%) |
| KPI-07 Customer Satisfaction | 68% | **56.3%** | 55.4–57.1 | 12,783 responses | **Differs** (−17%) |
| KPI-08 First Response (mean) | 12 h | **10.5 h** | 10.3–10.7 | 28,612 | **Differs** (−13%) |
| KPI-09 Reporting Time | 3 days | not measurable here | | | Stays asserted |
| KPI-11 Return Cycle (new) | none | **87.6 h** | 86.5–88.8 | 16,351 | New baseline |

Cautions: KPI-07 uses respondents only (44.7% response); KPI-08's mean hides channel differences (email 18.3 h, phone 2.7 h, chat 6.8 h); KPI-06's median is 47.2 h and only 2.7% of requests are approved within the 8-hour target. Narrow intervals reflect large samples, not certainty about the world.

**Stock record.** In the cycle counts the system overstates stock (system quantity above the count) in 12.6% of lines and understates it in 7.2%. Stores are less accurate (77.7%) than warehouses (83.5%). Electronics has the highest stockout rate (17.7%), Accessories the lowest (11.7%), and the stockout rate rises from 13.6% off-peak to 17.0% in peak.

![Weekly stockout rate](figures/fig5_stockout.png)

---

## 5. Hypothesis tests

All tests were written down before running (`D02.01` §5). With these sample sizes p-values are below 0.001 throughout, so **effect size** is what to read.

| ID | Hypothesis | Test | Result | Effect size | Reading |
|---|---|---|---|---|---|
| H1 | Late-delivery rate differs between WH-01 and WH-02 | Chi-square, df 1 | 22.4% vs 26.9% late; χ² = 353.6 | V = 0.05 | Real but small |
| H2 | Weekend-paid orders wait longer for release | Welch t, Mann-Whitney | 56.2 h vs 18.4 h; t = 484 | d = 2.3 | **Very large** |
| H3 | Error rate is higher in peak | Chi-square | 9.35% vs 7.25%; χ² = 213.2 | V = 0.03 | Small |
| H4 | Count accuracy differs between stores and warehouses | Chi-square | 77.7% vs 83.5%; χ² = 31.5 | V = 0.07 | Small to moderate |
| H5 | Slow approval is associated with expedited freight | Mann-Whitney | Median 76.6 h (expedited) vs 39.1 h | r = 0.43 | **Moderate to large** |
| H6 | Returns without the standard check leak more | Chi-square | 6.55% vs 1.39%; χ² = 320.6 | V = 0.14 | **Moderate** |
| H7 | Decision time differs by who handles the return | Kruskal-Wallis | H = 2,168.8 | | Warehouse 136.7 h, Customer Service 90.6 h, Store 63.1 h |
| H8 | Late, wrong or cancelled orders generate more contacts | Chi-square | 30.4% vs 3.7% contacted; χ² = 25,987 | V = 0.38 | **Large** |

Reporting order of size: H2 (d = 2.3) and H8 (V = 0.38) are the large effects, H5 and H6 moderate, H1, H3, H4 small. A reader who saw only "p < 0.001" would treat all eight alike.

---

## 6. Regression: what is associated with late delivery

Logistic regression of late delivery on process and context variables (n = 133,883 delivered orders with complete times). Multicollinearity checked: highest variance inflation factor 1.96 (processing hours with weekend payment).

![Odds ratios](figures/fig4_odds_ratios.png)

| Term | Odds ratio | 95% CI | Reading |
|---|---|---|---|
| Out-of-region delivery ("Other" states) | **2.58** | 2.42–2.75 | Strongest single factor |
| Stock not found at pick | **1.60** | 1.52–1.67 | One in 16 orders affected |
| Peak period | 1.33 | 1.29–1.37 | |
| Fulfilled from WH-02 | 1.30 | 1.26–1.33 | |
| Pick-and-pack hours (per hour) | 1.012 | 1.012–1.013 | About 1.34 per extra 24 hours |
| Release delay (per hour) | 1.009 | 1.008–1.009 | About 1.23 per extra 24 hours |
| Order lines (per line) | 1.04 | 1.02–1.05 | |
| Online home delivery vs store-assisted | 0.94 | 0.91–0.96 | |
| Weekend payment | 0.99 | 0.95–1.02 | Not significant once release delay is in the model |

Fit: pseudo R² = 0.029, AUC = 0.61. **The model explains little.** Process variables raise or lower the odds, but most of the variation in lateness is not captured, which is what a business analyst should say plainly rather than present a regression as an answer.

![Late rate by release-delay band](figures/fig3_late_by_band.png)

| Release delay | Late % | Orders |
|---|---|---|
| 4 hours or less | 17.0 | 19,294 |
| 4–12 hours | 20.8 | 18,780 |
| 12–24 hours | 26.8 | 41,257 |
| 24–48 hours | 27.2 | 15,907 |
| More than 48 hours | 27.6 | 38,645 |

Fast release is associated with 10 points fewer late orders, but the relationship flattens after 12 to 24 hours.

### Counterfactuals (association, not proof)

Predictions from the fitted model with a driver changed. These describe how much of the model's lateness is attributable to each driver; they do not show that changing it would produce this result.

| Counterfactual | Predicted late % |
|---|---|
| As observed | 24.8% |
| Release within 4 hours for every order | 21.0% |
| No stock issues at pick | 24.2% |
| WH-02 performing like WH-01 | 22.3% |
| Pick-and-pack within 8 hours | 21.6% |
| **All four together** | **15.5%** |

Even with all four corrected, about one delivery in six is still late (on-time about 84.5%). The 95% on-time target of KPI-04 would also need carrier performance and the out-of-region promise to change. This is carried into `D02.12` and `D02.18` as a risk to the target.

---

## 7. Why customers contact Customer Service

![Contact reasons](figures/fig6_contact_reasons.png)

| Reason | Share of contacts |
|---|---|
| General enquiry | 35.0% |
| Where is my order | 34.4% |
| Wrong or missing item | 19.3% |
| Stock unavailable after payment | 7.3% |
| Return or refund | 4.0% |

60.9% of contacts fall in the three reasons that fix themselves if the order is right and on time. This supports the hypothesis that BP-08 (overloaded Customer Service) is largely an effect of BP-01 and BP-02. It is **built into the data** (`D02.02` §5), so the real test is Phase 02's other evidence: the interviews, storytelling case and activity sampling.

---

## 8. Limits

| Limit | Effect |
|---|---|
| Synthetic data with designed relationships | Findings confirm the design |
| Observational, not experimental | Associations only; counterfactuals are model-based |
| Mean versus median | KPI-03 and KPI-06 definitions use means; report both |
| Non-response | KPI-07 reflects respondents only |
| Large n | p-values uninformative; use effect sizes |

> **Fictional case study.**
