# D01.03 — FINANCIAL ANALYSIS REPORT

`R360_P01_FinancialAnalysis_v1.0` · companion workbook: `R360_P01_FinancialAnalysis_v1.0.xlsx`
**Date:** 10 July 2026 · **Evidence type:** Actual analysis of fictional ledger data · **Owner:** Lead BA, reviewed with ST-03

> `[Applied knowledge: Ch 2 Financial analysis · Ch 30–34 Excel formulas, references, Excel Tables and PivotTables (used in the workbook)]`

---

## 1. Why a BA reads the accounts first

Financial analysis answers three questions that every later deliverable depends on: **where does Retail360 earn, where is value leaking, and can it afford AUD 450,000?** The analyst does not need to be an accountant. The analyst needs to find the place where the numbers stop behaving as scale should make them behave.

How to read this report: every figure below is a live formula in the workbook. Change an input on the `Inputs` sheet and everything recalculates. FY2024 and FY2025 are audited; **FY2026 is unaudited management accounts** and audit is due in September 2026.

---

## 2. Three-year performance

| Measure (AUD) | FY2024 | FY2025 | FY2026 | Change over two years |
|---|---|---|---|---|
| Revenue | 19,900,000 | 21,900,000 | 24,000,000 | **+20.6%** |
| Gross profit | 8,457,500 | 9,154,200 | 9,840,000 | +16.3% |
| Gross margin | 42.5% | 41.8% | 41.0% | −1.5 pts |
| Payroll | 4,780,000 | 5,420,000 | 6,080,000 | **+27.2%** |
| All other operating costs | 2,695,000 | 2,988,000 | 3,280,000 | +21.7% |
| Total operating expenses | 7,475,000 | 8,408,000 | 9,360,000 | +25.2% |
| **Operating profit** | **982,500** | **746,200** | **480,000** | **−51.1%** |
| Interest | 40,000 | 52,000 | 60,000 | +50.0% |
| **Net profit before tax** | **942,500** | **694,200** | **420,000** | **−55.4%** |
| Net profit after tax (30% tax) | 659,750 | 485,940 | 294,000 | −55.4% |
| **Net profit before tax margin** | **4.7%** | **3.2%** | **1.8%** | **−3.0 pts** |

> **Key finding.** Revenue rose by a fifth and profit fell by more than half. Of the 3.0-point fall in net profit margin, about half (1.5 points) is gross margin and about half (1.4 points) is operating costs rising faster than sales; interest adds the remainder. Retail360 is growing its way into a thinner business.

---

## 3. Unit economics: where scale stops working

| Measure | FY2024 | FY2025 | FY2026 | Change |
|---|---|---|---|---|
| Revenue per head (AUD) | 134,459 | 133,537 | 133,333 | −0.8% |
| Revenue per full-time equivalent (AUD) | 199,000 | 197,297 | 198,347 | −0.3% |
| Payroll cost per FTE (AUD) | 47,800 | 48,829 | 50,248 | +5.1% |
| Payroll as % of revenue | 24.0% | 24.8% | 25.3% | +1.3 pts |
| Revenue per store (AUD) | 1,990,000 | 1,990,909 | 2,000,000 | +0.5% |
| Head office headcount | 26 | 31 | 38 | **+46.2%** |
| Head office share of headcount | 17.6% | 18.9% | 21.1% | +3.5 pts |
| Fulfilment orders | 140,000 | 160,000 | 180,000 | +28.6% |
| Fulfilment orders as % of revenue | 67.5% | 71.6% | 75.0% | +7.5 pts |
| Walk-in sales (AUD) | 6,460,000 | 6,220,000 | 6,000,000 | −7.1% |

> **Key finding.** Revenue per FTE has not moved in two years: **growth has been bought one head at a time.** Head office grew 46.2% against revenue growth of 20.6%. At the same time customers are moving from walk-in sales to orders that must be picked and delivered, which is exactly the work Retail360's tools handle worst.

---

## 4. The inventory paradox

| Measure | FY2024 | FY2025 | FY2026 | Change |
|---|---|---|---|---|
| Closing inventory at cost (AUD) | 2,450,000 | 2,900,000 | 3,350,000 | +36.7% |
| Inventory days | 78.2 | 83.0 | 86.4 | **+8.2 days** |
| Inventory turnover (times a year) | 4.67 | 4.40 | 4.23 | −0.44 |

Management reports a **stockout rate of 15%** (asserted, `KPI-02`) while the balance sheet shows **stock growing faster than sales** (36.7% against 20.6%). Both cannot be explained by demand. The plausible explanation is that people add safety stock because they do not trust the stock figure, and that the stock is in the wrong places or not recorded where the website can see it.

> **Hypothesis H-01 (to test in Phase 02).** Retail360 is overstocked and out of stock at the same time because stock records are unreliable. If true, fixing the record releases cash as well as sales: returning to FY2024 inventory days would free about **AUD 318,000** of cash. This is a hypothesis, not a benefit.

---

## 5. Value leakage: where money is lost

Every line is a hypothesis built from a management estimate, a system extract or a ledger item, and is graded **H** (ledger or invoice), **M** (system extract or sample) or **L** (management estimate only). None is a finding until Phase 02 tests it.

| ID | Problem | Leakage line | Calculation | Grade | Annual value (AUD) |
|---|---|---|---|---|---|
| L1 | BP-01 | Orders cancelled after payment because stock was not there | 180,000 × 1.4% × (AUD 41.00 margin + AUD 8 voucher + 10 min at AUD 34/h) | M | 137,760 |
| L2 | BP-02 | Orders shipped with an error | 180,000 × 8.0% × AUD 9.60 | M | 138,240 |
| L3 | BP-02 | Manual re-keying and reconciliation | 180,000 × 1.5 min ÷ 60 × AUD 38/h | L | 171,000 |
| L4 | BP-03 | Expedited freight because approval is slow | 1,250 requests × 30% × AUD 180 | M | 67,500 |
| L5 | BP-06 | Management packs assembled by hand | (12 stores × 1.0 h + 4 h) × 48 weeks × AUD 46 + 12 packs × 18 h × AUD 58 | L | 47,856 |
| L6 | BP-05 | Returns handled without a consistent check | 180,000 × 9.5% × 3.5% × AUD 100 | L | 59,850 |
| L7 | BP-08 | Customer service overtime and agency cover | 520 h × AUD 52.50 + AUD 18,700 | H | 46,000 |
| L8 | BP-01 | Carrying cost of extra safety stock | 8.2 extra inventory days × daily COGS × 14% | L | 44,540 |
| | | **Total quantified hypothesis** | | | **712,746** |

| Reading the total | Value |
|---|---|
| Multiple of FY2026 operating profit (AUD 480,000) | 1.48× |
| Multiple of the project budget envelope (AUD 450,000) | 1.58× |
| Share of the total graded H or M | 54.7% |
| Share graded L (management estimate only) | 45.3% |

**Not quantified, because there is no defensible basis yet:** customer record fragmentation (`BP-04`), security and audit exposure (`BP-07`), uneven store practice (`BP-09`), adoption risk (`BP-10`), and repeat sales lost through low satisfaction.

> **BA caution.** This is **not** the business case. A total of AUD 712,746 is a hypothesis of what is at stake, not a promise of what will be saved. Nearly half is graded L. Not all of any line can be recovered, and some of it is time rather than cash. Phase 05 separates cash from released time before any benefit is claimed.

---

## 6. Liquidity and funding: can Retail360 afford this?

| Measure | FY2024 | FY2025 | FY2026 | Reading |
|---|---|---|---|---|
| Cash (AUD) | 1,620,000 | 1,480,000 | 1,310,000 | Falling every year |
| Cash cover (days of total costs) | 31.3 | 25.5 | **20.3** | Down by about a third |
| Current ratio | 1.69 | 1.53 | **1.38** | Above the 1.20 internal floor, but falling |
| Total borrowings (AUD) | 900,000 | 1,060,000 | 1,220,000 | |
| Debt to equity | 0.32 | 0.35 | **0.39** | Bank covenant is 0.60 |
| Undrawn facility headroom (AUD) | 1,100,000 | 940,000 | 780,000 | |

| The AUD 450,000 envelope compared with | Share |
|---|---|
| FY2026 cash | 34.4% |
| FY2026 operating profit | 93.8% |
| FY2026 net profit after tax | 153.1% |

> **Financial conclusion.** Retail360 **can** fund the project, but not comfortably: the envelope is about a third of its cash and larger than a year's profit after tax. If operating profit keeps falling at the FY2025 to FY2026 rate (−35.7%), it would be about AUD 309,000 in FY2027. The CFO's scepticism (`ST-03`) is rational. The project therefore needs a staged release of funds, which `D01.09` proposes.

---

## 7. Competitive benchmark (illustrative)

Peer values are **constructed illustrative ranges** for a fictional market and carry no evidential weight. They are used to frame questions, never to set targets.

| Measure (FY2026) | Retail360 | Peer A: national chain | Peer B: regional omnichannel | Peer C: online only |
|---|---|---|---|---|
| Gross margin | 41.0% | 39.5% | 42.8% | 36.0% |
| Payroll as % of revenue | 25.3% | 21.0% | 23.5% | 12.5% |
| Inventory days | 86 | 61 | 70 | 45 |
| Net profit before tax margin | 1.8% | 5.2% | 4.1% | 3.0% |
| Order error rate (asserted for Retail360) | 8.0% | 2.5% | 3.1% | 1.8% |
| On-time delivery (asserted for Retail360) | 76% | 94% | 91% | 96% |
| Customer satisfaction (asserted for Retail360) | 68% | 86% | 82% | 88% |

**Reading.** Retail360's gross margin is mid-range, so the gap to the peers is **not in pricing**. It is in labour per dollar, stock held and service delivered. That points the investigation at operations rather than at the product range.

---

## 8. Conclusions and hand-off to Phase 02

| # | Conclusion | Carried into |
|---|---|---|
| 1 | The problem is operational cost and stock, not pricing | `D01.06` Problem Statement |
| 2 | Revenue per FTE is flat while head office grew 46.2%: scale is not producing economies | `D02.04` Statistical Analysis; `D03` process work |
| 3 | Inventory is rising while stockouts persist (H-01) | `D02.02` dataset design; `D02.18` findings |
| 4 | AUD 712,746 of quantified value leakage, 45.3% of it graded L | Every L line is retested in Phase 02 |
| 5 | The AUD 450,000 envelope is about one third of cash: staged funding is needed | `D01.09` Charter, `D05.07` Cost-Benefit |
| 6 | Cash cover and headroom fall every year: **doing nothing is not free** | `D05.06` Solution Options (Option A) |

> **Fictional case study.** All figures are invented and internally consistent. Peer values are illustrative only.
