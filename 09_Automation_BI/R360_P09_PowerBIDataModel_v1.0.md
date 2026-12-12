# D09.07 — Power BI Data Model

`R360_P09_PowerBIDataModel_v1.0`
**Date:** 13 November 2026 · **Evidence type:** Design-only; key checks are Actual on synthetic data · **Owner:** Lead BA

> `[Applied knowledge: Ch 45 Power BI Desktop · star schema · datasets and shared datasets · relationships and cardinality · date table]`

---

> A star schema over the FY2026 synthetic data: 7 fact tables and 6 dimensions, 20 relationships, all many-to-one and single direction. It was built in pandas to prove the keys hold; it has **not** been built in Power BI Desktop. Diagram: `R360_P09_PowerBIDataModel_v1.0.svg`.

![Model](R360_P09_PowerBIDataModel_v1.0.svg)

## 1. Scope: two uses of one model

| Use | Source | In scope? |
|---|---|---|
| **Basic KPI view (EP-06, Should)**: weekly indicators from `weekly_indicator` in Dataverse | Dataverse table, written by flow F-14 | Yes, OPT-02 |
| **History and baselines**: the FY2026 facts below, to track the same measures against the Phase 02 baselines | Exports of the old systems (synthetic here) | Analysis only; a full analytics platform is deferred (CR-02, EP-10) |

The model below is the second use. The live model for the pilot would have one fact table (`FactWeeklyIndicator`) plus `DimSite` and `DimDate`; the same measures apply.

## 2. Tables

| Table | Kind | Grain (one row is) | Rows | Columns |
|---|---|---|---|---|
| FactOrders | Fact | A fulfilment order | 180000 | 27 |
| FactReturns | Fact | A return request (site from the order) | 16413 | 17 |
| FactContacts | Fact | A customer contact (site from the linked order when there is one) | 28612 | 11 |
| FactPurchaseRequests | Fact | A purchase request | 1250 | 9 |
| FactStockCounts | Fact | A cycle-count line | 5980 | 8 |
| FactStockSnapshots | Fact | A SKU on a Monday | 252590 | 5 |
| FactWalkinSales | Fact | A store-month of walk-in sales | 142 | 5 |
| DimDate | Dimension (date table) | A day | 399 | 7 |
| DimSite | Dimension | A store or warehouse | 14 | 4 |
| DimCategory | Dimension | A product category (orders carry category, not SKU) | 4 | 1 |
| DimSku | Dimension | A SKU (stock tables only) | 5000 | 3 |
| DimChannel | Dimension | A sales channel | 3 | 1 |
| DimReason | Dimension | A return or contact reason | 10 | 1 |

Fact rows in total: **484,987**. Orders are the largest table (180,000); stock snapshots are the longest (252,590).

## 3. Relationships and the key check

All relationships are many-to-one from fact to dimension, single direction, active. Each one was tested: the "one" side is unique, and no fact row points to a key that is missing.

| Many side | Column | One side | Column | Fact rows | Blank keys | Orphans | One side unique |
|---|---|---|---|---|---|---|---|
| FactOrders | OrderDate | DimDate | Date | 180,000 | 0 | 0 | yes |
| FactOrders | FulfilSite | DimSite | SiteId | 180,000 | 0 | 0 | yes |
| FactOrders | CategoryMain | DimCategory | Category | 180,000 | 0 | 0 | yes |
| FactOrders | Channel | DimChannel | Channel | 180,000 | 0 | 0 | yes |
| FactReturns | RequestDate | DimDate | Date | 16,413 | 0 | 0 | yes |
| FactReturns | FulfilSite | DimSite | SiteId | 16,413 | 0 | 0 | yes |
| FactReturns | Reason | DimReason | Reason | 16,413 | 0 | 0 | yes |
| FactReturns | CategoryMain | DimCategory | Category | 16,413 | 0 | 0 | yes |
| FactContacts | ContactDate | DimDate | Date | 28,612 | 0 | 0 | yes |
| FactContacts | FulfilSite | DimSite | SiteId | 28,612 | 9,000 | 0 | yes |
| FactContacts | Reason | DimReason | Reason | 28,612 | 0 | 0 | yes |
| FactPurchaseRequests | RequestDate | DimDate | Date | 1,250 | 0 | 0 | yes |
| FactStockCounts | CountDate | DimDate | Date | 5,980 | 0 | 0 | yes |
| FactStockCounts | LocationId | DimSite | SiteId | 5,980 | 0 | 0 | yes |
| FactStockCounts | Sku | DimSku | Sku | 5,980 | 0 | 0 | yes |
| FactStockSnapshots | SnapshotDate | DimDate | Date | 252,590 | 0 | 0 | yes |
| FactStockSnapshots | Sku | DimSku | Sku | 252,590 | 0 | 0 | yes |
| FactWalkinSales | StoreId | DimSite | SiteId | 142 | 0 | 0 | yes |
| FactWalkinSales | MonthStart | DimDate | Date | 142 | 0 | 0 | yes |
| DimSku | Category | DimCategory | Category | 5,000 | 0 | 0 | yes |

**All checks pass.**

**Found by the first run:** the first date table ended on 6 July 2026, and 195 returns were requested after that date, so they had no date. The date table now runs from the first to the last date in any fact (to Sunday), which is how a generated date table should be built. The same run showed that **9,000 of 28,612 contacts (31%) have no linked order and so no site**; they show under "(blank)" on site views and are invisible to a store manager under row-level security (D09.12).

## 4. Design choices

- **Star, not snowflake.** Only `DimSku` points to `DimCategory`; that is the one snowflake link because stock tables carry SKU and orders carry category only.
- **Separate facts, shared dimensions.** Orders, returns and contacts do not share a fact table; they meet on `DimDate`, `DimSite`, `DimCategory` and `DimReason`.
- **Date relationships:** each fact uses one active date (order, request, contact, count, snapshot). Order-to-delivery analysis uses `USERELATIONSHIP` on an inactive link added in the build; not created here because no measure needs it yet.
- **Surrogate keys:** natural keys are used because the sources already give stable text keys (`SKU00001`, `STR-01`).
- **Storage mode:** Import for all tables; no DirectQuery (the pilot is hourly at best).
- **Shared dataset:** one published semantic model, with reports built on it, so measures are defined once (D09.09).
- **Hidden columns:** keys and raw timestamps are hidden from report authors; measures are the only way to see totals.

## 5. Size

The row count is above 480,000 with about 20 columns in the widest fact. That is well inside a single dataset limit; **the memory size was not measured** because Power BI Desktop was not available.

## 6. Limits

- No Power BI Desktop; the model was built and key-checked in pandas, not in the product.
- Cardinality and filter direction were checked on one extract; a refreshed extract could break uniqueness (for example an SKU with two categories).
- Customer personal data is not in any table (RULE-18). Order identifiers are.


---
> **Fictional case study.** Retail360 is an invented retailer. All figures are synthetic; meetings, walkthroughs and sign-offs are simulated or role-played. AI use: see README, “How AI was used”.
