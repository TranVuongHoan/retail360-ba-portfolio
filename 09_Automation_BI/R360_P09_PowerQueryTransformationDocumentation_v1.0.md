# D09.08 — Power Query Transformation Documentation

`R360_P09_PowerQueryTransformationDocumentation_v1.0`
**Date:** 13 November 2026 · **Evidence type:** Design-only; step results are Actual (pandas equivalent) · **Owner:** Lead BA

> `[Applied knowledge: Ch 46 Power Query Editor · Applied Steps · data transformation · Transpose, Fill and Unpivot · M language]`

---

> What Power Query would do to each source and why. The steps are the Phase 02 cleaning rules (C-01 to C-12) written as Power Query steps, so the cleaning is repeatable at every refresh instead of done once in Python. M code for two queries is in `powerquery/R360_P09_Queries_v1.0.m` (design only; not run in Power BI). The steps were **reproduced in pandas from the raw files** and the results compared with the cleaned files.

## 1. Applied steps

| Query | Applied step | Rule | Rows touched |
|---|---|---|---|
| FactOrders | Remove duplicates on order_id | C-01 | 180,720 to 180,000 |
| FactOrders | Replace values in Channel (7 variants to 3 labels) | C-02 | 3,619 rows |
| FactOrders | Replace State (Vic, N.S.W) | C-03 | 988 rows |
| FactOrders | Conditional column: absolute value of negative OrderValue | C-04 | 81 rows |
| FactOrders | Conditional column: zero OrderValue replaced by category median (Group By, Merge) | C-05 | 79 rows |
| FactOrders | Replace null category with "Unknown" | C-06 | 546 rows |
| FactOrders | Conditional column: dispatch before release becomes null | C-07 | 359 rows |
| FactReturns | Remove duplicates on ReturnId | C-09 | 16,511 to 16,413 |
| FactReturns | Decision before request becomes null | C-10 | 62 rows |
| FactStockCounts | Filter rows: CountedQty at least 0 | C-11 | 6,000 to 5,980 |
| FactPurchaseRequests | No row removed; null ApprovedTs rows stay and are excluded from the average by AVERAGE | C-12 | 11 rows |

## 2. Reproduction check

| Check | Expected (D02.03) | Reproduced from raw | Result |
|---|---|---|---|
| Order rows after duplicates removed | 180,000 | 180,000 | check OK |
| Order value after steps (AUD) | 17,998,305 | 17,998,305 | check OK |
| Return rows | 16,413 | 16,413 | check OK |
| Stock count rows | 5,980 | 5,980 | check OK |

The order-value total matches to the nearest dollar, so the median imputation (C-05) and sign change (C-04) behave as in the cleaning script.

## 3. Transpose, Fill Down and Unpivot

Finance supplies walk-in sales as a wide pack: months across the page, the quarter name only above the first month of each quarter. That cannot feed a star schema. The query: **Transpose** so months run down; **Fill Down** the quarter label; transpose back and promote headers; **Unpivot Other Columns** to one row per store and month. A test file `samples/finance_pack_walkin_wide.csv` (built from the 142 store-months, with 12 month columns) was put through the same steps in pandas: **142 rows out, 142 in the original long table, identical values, total AUD 6,000,003.** That is check OK.

## 4. Practices

- **Query folding:** these sources are files, so folding does not apply; for Dataverse, filters and renames before other steps keep folding (verify with View Native Query).
- **Parameters:** `Param_DataFolder` and, for Dataverse, the environment URL; no secrets in queries.
- **Order of steps:** types first, then removal of rows, then calculated columns; one step per change, named for what it does.
- **Data privacy levels:** each source set to Organizational; the model never combines customer data (RULE-18).
- **Errors:** a step that produces error cells fails the refresh in TEST; errors are not replaced by blanks silently.

## 5. Limits

- The M text is a design sketch: only two queries are written, the rest follow the table above. It was not parsed by Power Query.
- The reproduction is in pandas, so it proves the rules, not the M syntax.
- Raw files are synthetic; a real extract will have problems nobody has seen yet.


---
> **Fictional case study.** Retail360 is an invented retailer. All figures are synthetic; meetings, walkthroughs and sign-offs are simulated or role-played. AI use: see README, “How AI was used”.
