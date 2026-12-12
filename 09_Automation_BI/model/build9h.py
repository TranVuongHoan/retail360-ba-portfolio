import sys,json;sys.path.insert(0,'.')
from p9data import *
X=json.load(open('rls9.json'));V=X['V']
cols=['FactOrders','FactReturns','FactContacts','FactStockCounts','FactWalkinSales','FactPurchaseRequests','FactStockSnapshots']
md=head('RowLevelSecurityConfiguration','Row-level Security Configuration','D09.12','Ch 47 Row-level security · static and dynamic roles · Power BI administration · self-service BI governance · sensitivity labels','Design-only; role views tested in pandas (Actual)')
md+=f"""> Who sees which rows of the shared semantic model. Five role types, written as DAX filters on `DimSite` and `FactPurchaseRequests`. They were **tested by reproducing each filter in pandas**, not in Power BI (no tenant). Role names follow the D08.07 security roles.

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

A site filter on `DimSite` flows only to tables joined to `DimSite`. `FactPurchaseRequests` has no site, so **a store manager would see all {X['leak'][0]:,} purchase requests (AUD {X['leak'][1]:,.0f} in value) with approvers and approval times**. That was found while writing the roles; it is why the extra filter exists. `FactStockSnapshots` has no site either and stays chain-wide by decision: it holds stock-out flags by SKU and Monday, nothing about people or money.

## 3. Rows each role sees (tested)

"""+tbl(['Role view']+cols,[[r]+[f'{V[r][c]:,}' for c in cols] for r in V])+"""
"""+tbl(['Check','Result'],[(a,'check OK' if b else 'CHECK') for a,b in X['checks']])+f"""
The state roles plus the warehouse role partition orders and returns exactly (no overlap, none lost). **Contacts without a linked order have no site, so only Executive and Finance see them**; site managers see {V['Store manager STR-01']['FactContacts']:,} (STR-01) and so on. That is a data gap, not a feature: about a third of contacts are invisible to the people who serve those customers (ISS-18).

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
"""
w('R360_P09_RowLevelSecurityConfiguration_v1.0.md',md)
