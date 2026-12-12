# D09.12 — Row-level Security Configuration

`R360_P09_RowLevelSecurityConfiguration_v1.0`
**Date:** 13 November 2026 · **Evidence type:** Design-only; role views tested in pandas (Actual) · **Owner:** Lead BA

> `[Applied knowledge: Ch 47 Row-level security · static and dynamic roles · Power BI administration · self-service BI governance · sensitivity labels]`

---

> Who sees which rows of the shared semantic model. Five role types, written as DAX filters on `DimSite` and `FactPurchaseRequests`. They were **tested by reproducing each filter in pandas**, not in Power BI (no tenant). Role names follow the D08.07 security roles.

## 1. Roles and filters

| RLS role | For (D08.07) | Filter on `DimSite` | Filter on `FactPurchaseRequests` |
|---|---|---|---|
| Executive | SR-11 and Steering viewers | none | none |
| Finance | Finance staff | none | none |
| Warehouse manager | Warehouse managers | `DimSite[SiteType]="Warehouse"` | `FactPurchaseRequests[RequestedBy]="Warehouse"` |
| State manager | Regional or state managers | `DimSite[SiteState]=LOOKUPVALUE(UserState[State],UserState[Email],USERPRINCIPALNAME())` | `FALSE()` |
| Store manager | Store managers | `DimSite[SiteId] IN CALCULATETABLE(VALUES(UserSite[SiteId]),UserSite[Email]=USERPRINCIPALNAME())` | `FALSE()` |

**Dynamic, not static.** One role per type, with the people mapped in two small tables (`UserSite`, `UserState`) kept in step with the Entra groups (flow F-16). A static role per store would mean 12 roles to edit on every change.

## 2. Why `FactPurchaseRequests` needs its own filter

A site filter on `DimSite` flows only to tables joined to `DimSite`. `FactPurchaseRequests` has no site, so **a store manager would see all 1,250 purchase requests (AUD 12,086,447 in value) with approvers and approval times**. That was found while writing the roles; it is why the extra filter exists. `FactStockSnapshots` has no site either and stays chain-wide by decision: it holds stock-out flags by SKU and Monday, nothing about people or money.

## 3. Rows each role sees (tested)

| Role view | FactOrders | FactReturns | FactContacts | FactStockCounts | FactWalkinSales | FactPurchaseRequests | FactStockSnapshots |
|---|---|---|---|---|---|---|---|
| Executive | 180,000 | 16,413 | 28,612 | 5,980 | 142 | 1,250 | 252,590 |
| Finance | 180,000 | 16,413 | 28,612 | 5,980 | 142 | 1,250 | 252,590 |
| Warehouse manager | 157,138 | 14,427 | 18,153 | 2,675 | 0 | 586 | 252,590 |
| State manager NSW | 3,620 | 331 | 227 | 558 | 22 | 0 | 252,590 |
| State manager SA | 11,631 | 1,001 | 760 | 1,663 | 72 | 0 | 252,590 |
| State manager VIC | 7,611 | 654 | 472 | 1,084 | 48 | 0 | 252,590 |
| Store manager STR-01 | 2,352 | 197 | 151 | 271 | 12 | 0 | 252,590 |
| Store manager STR-07 | 2,404 | 218 | 165 | 276 | 12 | 0 | 252,590 |

| Check | Result |
|---|---|
| State roles plus warehouse partition orders | check OK |
| State roles plus warehouse partition returns | check OK |
| Contacts: site roles see only linked-site contacts | check OK |
| Store manager STR-01 sees only STR-01 orders | check OK |
| Store and state roles see no purchase requests | check OK |
| Executive and Finance see every row | check OK |
| Warehouse manager sees only warehouse purchase requests | check OK |

The state roles plus the warehouse role partition orders and returns exactly (no overlap, none lost). **Contacts without a linked order have no site, so only Executive and Finance see them**; site managers see 151 (STR-01) and so on. That is a data gap, not a feature: about a third of contacts are invisible to the people who serve those customers (ISS-18).

## 4. What row-level security does not do

- It does not hide **columns**. A store manager who can see their returns can see refund amounts. Hiding columns needs object-level security or a separate model.
- It does not stop **export** or **analyze in Excel** by itself; the tenant setting and the workspace role decide that. Viewers get no export from the app.
- **Workspace members** (Admin, Member, Contributor) see all rows because RLS applies to Viewers only. Authors are therefore few and named.
- Testing: in Power BI Desktop "View as" per role and with `USERPRINCIPALNAME` for a named user; this must be done again on the real model.

## 5. Administration and self-service governance

| Topic | Design |
|---|---|
| Tenant settings | Export to CSV and Excel off for viewers; publish to web off; external sharing off; sensitivity labels required |
| Sensitivity label | "Internal" for the model; refunds and approvals are labelled "Confidential" if the label exists (unconfirmed) |
| Endorsement | The shared dataset is certified by the BI owner (Lead BA until a named owner exists, RULE-14); personal reports are not |
| Self-service | Staff may build reports on the certified dataset only; no personal copies of source data |
| Monitoring | Weekly review of the usage and activity log by the BI owner; leavers lose access through F-16 the same day |
| Change | Model changes follow the change process (D06.13) and RULE-19 during the freeze |

## 6. Limits

- The filters are written and their effect was reproduced; the DAX itself was not run.
- Users, groups and the `UserSite` mapping are not defined.
- Tenant settings above are intentions; the actual tenant is unknown.
- Whether a person with two roles sees the union of both (Power BI behaviour) is accepted; no person is meant to hold both.


---
> **Fictional case study.** Retail360 is an invented retailer. All figures are synthetic; meetings, walkthroughs and sign-offs are simulated or role-played. AI use: see README, “How AI was used”.
