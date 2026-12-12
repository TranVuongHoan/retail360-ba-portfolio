# D09.10 — Power BI Report

`R360_P09_PowerBIReport_v1.0`
**Date:** 13 November 2026 · **Evidence type:** Simulated (HTML mock-up) with Actual figures · **Owner:** Lead BA

> `[Applied knowledge: Ch 45 Power BI Desktop · Line and clustered column chart · Key Influencers · slicers · report pages]`

---

> **This is not a .pbix file.** Power BI Desktop was not available, so the report is an interactive HTML mock-up (`R360_P09_PowerBIReport_v1.0.html`) that shows what the pages would hold. Every figure comes from the FY2026 synthetic data using the same logic as the DAX catalog (D09.09). A real `.pbix` must be built from D09.07 to D09.09 when Power BI Desktop is available.

## 1. Pages

| Page | What it answers | Visuals | Measures |
|---|---|---|---|
| Overview | Where are we against the baseline and target? | 8 KPI cards with asserted baseline and target | M-01, M-02, M-04 to M-07, M-12, M-23 |
| Orders | How many orders and how fast are they released? | Column chart (orders per week), line chart (processing hours per week) | M-01, M-04 |
| Returns and service | Are returns checked and are customers served? | 6 cards | M-11 to M-13, M-16, M-18, M-19 |
| Approvals and stock | How long do approvals take; how often is stock out? | 5 cards; chain-wide except count accuracy | M-20 to M-24 |
| Key influencers | What goes with late delivery? | Ranked table (simple comparison) | M-06 |

A **site slicer** filters the site pages. In Power BI this would be a `DimSite` slicer; row-level security (D09.12) limits what each person can choose. Approvals and stock-out rate do not change with the site because the data has no site on those tables (D09.07).

## 2. Headline reading (all sites, FY2026)

- Orders **180,000**; average processing **29.6 h** against a 4 h target; only **14.8%** are released within 4 h.
- On-time delivery **75.2%** (target 95%); order error rate **7.8%** (target 2%).
- Return check rate **68.8%** (target 100%); count accuracy **80.3%** (target 98%); average approval **58.8 h** (target 8 h); stock-out rate **14.4%**.
- These are the Phase 02 baselines, not results of the new system. **No indicator shown here has been improved by anything built.**

## 3. Key influencers (simple version)

For delivered orders (134,168; 24.8% late), the factors with the highest late rate compared with the rest:

| Factor | Orders | Late rate | Late rate otherwise | Times more likely |
|---|---|---|---|---|
| Stock issue at pick: yes | 8,633 | 39.6% | 23.8% | 1.66x |
| Delivery state: Other | 4,587 | 39.5% | 24.3% | 1.62x |
| Peak period: yes | 34,622 | 29.7% | 23.1% | 1.28x |
| Promo week: yes | 9,242 | 30.4% | 24.4% | 1.24x |
| Fulfilment site: WH-02 | 72,544 | 26.9% | 22.4% | 1.20x |
| Manual verification: yes | 33,371 | 28.1% | 23.7% | 1.18x |
| Paid at weekend: yes | 40,089 | 27.4% | 23.7% | 1.15x |
| Delivery state: VIC | 43,274 | 27.1% | 23.7% | 1.14x |

This is a one-factor-at-a-time comparison. Factors overlap (peak, promo weeks and stock issues occur together), so the ratios cannot be added, and none of this shows cause. The Power BI Key influencers visual uses a statistical model and may rank them differently.

## 4. Design rules applied

- One message per page, KPI cards first, baseline and target on each card; red only where the target is missed.
- Percentages to one decimal, hours to one decimal, currency in whole dollars.
- No customer data on any page; order identifiers are not shown.
- Colour is never the only signal: each card states the target in text.

## 5. Tests of the mock-up

Playwright in Google Chrome:

| Check | Result |
|---|---|
| overview shows 180,000 orders | Pass |
| slicer STR-01 shows its order count | Pass |
| page Overview renders | Pass |
| page Orders renders | Pass |
| page Returns and service renders | Pass |
| page Approvals and stock renders | Pass |
| page Key influencers renders | Pass |
| orders page has 2 charts | Pass |
| key influencers lists stock issue first | Pass |
| no page or console errors | Pass |

These show the mock-up behaves; they say nothing about Power BI.

## 6. Limits

- Not a .pbix; no refresh, no real slicer interactions, no mobile layout test, no accessibility check with a screen reader.
- Charts are plain lines and bars drawn in code; the 'line and clustered column' combination is two stacked charts, not one dual-axis visual.
- Year-on-year comparison is impossible: one financial year only.


---
> **Fictional case study.** Retail360 is an invented retailer. All figures are synthetic; meetings, walkthroughs and sign-offs are simulated or role-played. AI use: see README, “How AI was used”.
