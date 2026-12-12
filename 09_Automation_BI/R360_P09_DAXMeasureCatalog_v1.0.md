# D09.09 — DAX Measure Catalog

`R360_P09_DAXMeasureCatalog_v1.0`
**Date:** 13 November 2026 · **Evidence type:** Design-only; values are Actual pandas equivalents on synthetic data · **Owner:** Lead BA

> `[Applied knowledge: Ch 46 DAX measures · aggregation · CALCULATE and filter context · time intelligence · KPI measures]`

---

> 30 measures, each defined once in the shared dataset (D09.07). The DAX was **written but not run**; Power BI Desktop was not available. To test it anyway, each formula was reproduced in pandas, the table and column names were checked against the model, and nine KPI values were reconciled with the Phase 02 baselines. Workbook: `R360_P09_DAXMeasureCatalog_v1.0.xlsx`.

## 1. Catalog

| ID | Measure | KPI | DAX | Value (pandas) |
|---|---|---|---|---|
| M-01 | Orders |  | `COUNTROWS(FactOrders)` | 180,000 |
| M-02 | Order Revenue |  | `SUM(FactOrders[OrderValue])` | AUD 17,998,305 |
| M-03 | Average Order Value |  | `DIVIDE([Order Revenue],[Orders])` | AUD 100 |
| M-04 | Avg Processing Hours | KPI-03 | `AVERAGE(FactOrders[ProcessingHours])` | 29.6 |
| M-05 | Release Within 4h % | KPI-03 | `DIVIDE(CALCULATE(COUNTROWS(FactOrders),FactOrders[ProcessingHours]<=4),COUNTROWS(FactOrders))` | 14.8% |
| M-06 | On-time Delivery % | KPI-04 | `DIVIDE(CALCULATE(COUNTROWS(FactOrders),FactOrders[Late]=0),CALCULATE(COUNTROWS(FactOrders),NOT(ISBLANK(FactOrders[Late]))))` | 75.2% |
| M-07 | Order Error Rate | KPI-05 | `DIVIDE(SUM(FactOrders[ErrorFlag]),[Orders])` | 7.8% |
| M-08 | Stock Issue Rate |  | `DIVIDE(SUM(FactOrders[StockIssue]),[Orders])` | 8.1% |
| M-09 | Cancelled After Payment % |  | `DIVIDE(SUM(FactOrders[CancelledAfterPayment]),[Orders])` | 2.2% |
| M-10 | Returns |  | `COUNTROWS(FactReturns)` | 16,413 |
| M-11 | Return Rate |  | `DIVIDE([Returns],[Orders])` | 9.1% |
| M-12 | Return Check Rate |  | `DIVIDE(SUM(FactReturns[StandardCheckDone]),[Returns])` | 68.8% |
| M-13 | Avg Return Decision Hours | KPI-11 | `AVERAGE(FactReturns[DecisionHours])` | 87.6 |
| M-14 | Refund Value |  | `SUM(FactReturns[RefundAmount])` | AUD 1,267,411 |
| M-15 | Refund Leaked |  | `SUM(FactReturns[LeakedAmount])` | AUD 37,796 |
| M-16 | Contacts |  | `COUNTROWS(FactContacts)` | 28,612 |
| M-17 | Where Is My Order Contacts |  | `CALCULATE([Contacts],FactContacts[Reason]="Where is my order")` | 9,833 |
| M-18 | Avg First Response Hours | KPI-08 | `AVERAGE(FactContacts[FirstResponseHours])` | 10.5 |
| M-19 | CSAT 4-5 % | KPI-07 | `DIVIDE(CALCULATE(COUNTROWS(FactContacts),FactContacts[CsatScore]>=4),CALCULATE(COUNTROWS(FactContacts),NOT(ISBLANK(FactContacts[CsatScore]))))` | 56.3% |
| M-20 | Avg Approval Hours | KPI-06 | `AVERAGE(FactPurchaseRequests[ApprovalHours])` | 58.8 |
| M-21 | Approved Within 8h % | KPI-06 | `DIVIDE(CALCULATE(COUNTROWS(FactPurchaseRequests),FactPurchaseRequests[ApprovalHours]<=8),COUNTROWS(FactPurchaseRequests))` | 2.7% |
| M-22 | Expedited Freight Share |  | `DIVIDE(SUM(FactPurchaseRequests[ExpeditedFreight]),COUNTROWS(FactPurchaseRequests))` | 26.5% |
| M-23 | Count Accuracy | KPI-01 | `DIVIDE(CALCULATE(COUNTROWS(FactStockCounts),FactStockCounts[CountedQty]=FactStockCounts[SystemQty]),COUNTROWS(FactStockCounts))` | 80.3% |
| M-24 | Stockout Rate | KPI-02 | `DIVIDE(SUM(FactStockSnapshots[ZeroSellableQty]),COUNTROWS(FactStockSnapshots))` | 14.4% |
| M-25 | Walk-in Sales |  | `SUM(FactWalkinSales[WalkinSalesAud])` | AUD 6,000,003 |
| M-26 | Orders Prior Week |  | `CALCULATE([Orders],DATEADD(DimDate[Date],-7,DAY))` | 3,019 (week of 9 Mar 2026) |
| M-27 | Orders Week on Week % |  | `VAR cur=[Orders] VAR pw=[Orders Prior Week] RETURN DIVIDE(cur-pw,pw)` | 3.2% (week of 9 Mar 2026) |
| M-28 | Orders FYTD |  | `TOTALYTD([Orders],DimDate[Date],"30/6")` | 130,856 (to 15 Mar 2026) |
| M-29 | Gap to Target KPI-03 (hours) | KPI-03 | `[Avg Processing Hours]-4` | 25.6 |
| M-30 | Weekly Indicator Value (pilot model) | EP-06 | `SUM(FactWeeklyIndicator[Value])` | - |

## 2. Patterns used

- **DIVIDE** for every ratio, so a blank denominator gives blank, not an error.
- **CALCULATE** to change filter context (M-05, M-06, M-17, M-19, M-21, M-23).
- **Counting only measured rows:** on-time and CSAT divide by rows that have a value (M-06, M-19). Dividing on-time orders by all 180,000 orders would give 56% instead of 75.2%.
- **Time intelligence** on the date table: `DATEADD` and `TOTALYTD` (M-26 to M-28). Only one financial year is loaded, so a prior-year measure would be blank; none is defined.
- **Measures, not calculated columns**, so nothing adds to the dataset size.

## 3. Scripted checks

- Brackets balanced, every `Table[Column]` exists in the model, every `[Measure]` reference exists: **0 problems** (M-30 refers to the pilot table `FactWeeklyIndicator`, which the check allows because it is not in this model).
- Reconciliation with Phase 02 (D02.15 baselines):

| ID | Measure | KPI | Phase 02 | Here | Result |
|---|---|---|---|---|---|
| M-04 | Avg Processing Hours | KPI-03 | 29.6 | 29.65 | check OK |
| M-06 | On-time Delivery % | KPI-04 | 0.752 | 0.7517 | check OK |
| M-07 | Order Error Rate | KPI-05 | 0.078 | 0.07795 | check OK |
| M-13 | Avg Return Decision Hours | KPI-11 | 87.6 | 87.58 | check OK |
| M-18 | Avg First Response Hours | KPI-08 | 10.5 | 10.48 | check OK |
| M-19 | CSAT 4-5 % | KPI-07 | 0.563 | 0.5629 | check OK |
| M-20 | Avg Approval Hours | KPI-06 | 58.8 | 58.79 | check OK |
| M-23 | Count Accuracy | KPI-01 | 0.803 | 0.8028 | check OK |
| M-24 | Stockout Rate | KPI-02 | 0.144 | 0.1445 | check OK |

All nine agree to rounding because they come from the same data; this checks the formula logic, not the data.

## 4. Where the baselines and the targets disagree

KPI-03 (processing time), KPI-06 (approval time) and KPI-07 (CSAT) measure worse than the Phase 01 assertion (29.6 against 24 hours, 58.8 against 48, 56.3% against 68%). The report shows both the asserted and the measured baseline and the gap to target (M-29) so the story is not lost.

## 5. Limits

- DAX was not executed. Syntax errors and context mistakes (for example a measure that behaves differently in a visual than the pandas total) are likely to show on first use.
- Values here are totals for the whole year; behaviour with slicers is untested.
- `M-30` is for the pilot model and has no data.


---
> **Fictional case study.** Retail360 is an invented retailer. All figures are synthetic; meetings, walkthroughs and sign-offs are simulated or role-played. AI use: see README, “How AI was used”.
