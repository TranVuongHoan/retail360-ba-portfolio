# D08.10 — Model-driven App Prototype

`R360_P08_ModelDrivenAppPrototype_v1.0`
**Date:** 6 November 2026 · **Evidence type:** Simulated · **Owner:** Lead BA

> `[Applied knowledge: Ch 42 Model-driven app · App designer · Sitemap · Forms and views · Charts and dashboards · Metadata-driven architecture]`

> **What this is.** An HTML mock-up (`R360_P08_ModelDrivenAppPrototype_v1.0.html`) of the **Retail360 Operations** app: a sitemap, sortable and searchable views, an order form and an exception form with a business-rule banner, and a dashboard with two charts. It is not a model-driven app built in the app designer. Data is synthetic.

## 1. Why a model-driven app
Supervisors, Customer Service managers, the product owner and IT work with lists and records, not single fast tasks. A model-driven app is generated from table metadata (D08.06): a new column appears on a form without redrawing a screen. The same security roles (D08.07) decide which areas appear.

## 2. App design
| Element | Design |
|---|---|
| App | Retail360 Operations; one app, areas by role |
| Sitemap | Stock · Orders · Exceptions · Returns · Purchasing · Insight · Admin (D08.11 section 4) |
| Views (system) | Active orders; Orders waiting for release (status PAID, oldest first); Open exceptions (status OPEN, not told first); Returns awaiting check; Approvals due soon; Stock below zero available |
| Forms | Order (General, Lines, Exceptions tabs, with a header showing status and age); Exception (General, Timeline); Return (check items, refund panel); Purchase request (value, tier, expedited reason) |
| Business rules on forms | BR-DV-04 locks Resolved until notified; BR-DV-08 requires reason on expedited purchase; BR-DV-02 limits refund amount |
| Charts | Open exceptions by type (bar); orders waiting by age band (bar) |
| Dashboard | Weekly dashboard: the two charts and a list of the weekly indicators from r360_weekly_indicator |
| Quick create | Exception, Stock count (for supervisors) |
| Export | Export to Excel limited to SR-06, SR-09, SR-10 (US-34) |

## 3. Role views in the mock-up
Switch role at the top: SR-04 (warehouse supervisor) sees stock, orders, exceptions and the dashboard; SR-05 (agent) sees orders, exceptions, returns and refunds; SR-10 (IT) also sees settings and the audit log. Areas outside a role are greyed.

## 4. Checked in a browser
Open exception form shows BR-DV-04 banner when the customer has not been told; the exception view filters by typing; role switching greys the audit area for SR-05. No page errors. This checks the mock-up, not the platform.

## 5. Limits
Charts in a real app use Dataverse aggregation and refresh on load; the weekly indicators need flow F-14 first. Power BI (Phase 09) is for deeper reporting. Views over 50,000 stock rows need a filtered system view (sprint 1 spike).


---
> **Fictional case study.** Retail360 is an invented retailer. All figures are synthetic; meetings, walkthroughs and sign-offs are simulated or role-played. No Microsoft tenant, Power Apps Studio or Dataverse environment was used: designs and prototypes are specifications and HTML mock-ups. AI use: see README, “How AI was used”.