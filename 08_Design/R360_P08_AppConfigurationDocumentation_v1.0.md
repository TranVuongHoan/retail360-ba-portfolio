# D08.11 — App Configuration Documentation

`R360_P08_AppConfigurationDocumentation_v1.0`
**Date:** 6 November 2026 · **Evidence type:** Design-only · **Owner:** Lead BA

> `[Applied knowledge: Business rules · Sitemap · Solution components · App publishing · Environment variables · Settings as data]`

> How the two apps, the tables, the rules and the flows are configured so another maker or administrator can rebuild or change them. It describes a design; nothing was configured in a tenant.

## 1. Settings table (r360_setting)
All values are **proposed** until the named owner confirms (NFR-13).

| Key | Value | Unit | Status | Owner | Rule |
|---|---|---|---|---|---|
| APPROVAL_TIER_1_LIMIT | 8000 | AUD | CONFIRMED (charter) | ST-09 | RULE-05 |
| APPROVAL_TIER_2_LIMIT | 25000 | AUD | CONFIRMED (charter) | ST-02 | RULE-05 |
| CLOCK_PROCUREMENT | 8 | working hours | PROPOSED | ST-09 | RULE-06 |
| CLOCK_COO | 24 | working hours | PROPOSED | ST-02 | RULE-06 |
| CLOCK_CFO | 48 | working hours | PROPOSED | ST-03 | RULE-06 |
| REMINDER_FRACTION | 0.5 | fraction of limit | PROPOSED | ST-05 | RULE-06 |
| AGENT_REFUND_LIMIT | 250 | AUD | PROPOSED (ISS-09) | ST-10 | RULE-10 |
| COUNT_TOLERANCE_PCT | 5 | percent | PROPOSED (ISS-04) | ST-08 | RULE-12 |
| COUNT_TOLERANCE_UNITS | 3 | units | PROPOSED (ISS-04) | ST-08 | RULE-12 |
| RELEASE_TARGET_HOURS | 4 | trading hours | PROPOSED | ST-05 | RULE-02 |
| WEEKEND_RELEASE_HOURS | 12 | hours | PROPOSED (ISS-03) | ST-08 | RULE-02 |
| NOTICE_MINUTES | 15 | minutes | PROPOSED (NFR-16) | ST-05 | FR-21 |

## 2. Environment variables and connection references
| Name | Type | Dev value | Prod value | Used by |
|---|---|---|---|---|
| r360_ev_mailbox | Text | dev-notices mailbox | shared notices mailbox | F-05, F-08, F-09 |
| r360_ev_feed_path | Text | test file folder | POS export folder | F-01, F-03 |
| r360_ev_notice_endpoint | Text | test endpoint | provider endpoint (ISS-15) | F-05 |
| r360_ev_finance_drop | Text | test folder | finance folder | F-15 |
| r360_cr_dataverse | Connection reference | service account | service account | all flows |
| r360_cr_outlook | Connection reference | dev mailbox | shared mailbox | F-05, 08, 09 |

## 3. Dataverse business rules and checks
| ID | Rule | Where enforced | Source | Story |
|---|---|---|---|---|
| BR-DV-01 | Refund cannot be created until the return has standard_check_done | Flow F-10 and app (button disabled) | RULE-08, VR-14 | US-29 |
| BR-DV-02 | Refund not above order value; partial refund needs a reason | Business rule on refund | RULE-09, VR-10 | US-30 |
| BR-DV-03 | Refund above agent limit goes to supervisor | Flow F-10 | RULE-10 | US-31 |
| BR-DV-04 | Exception cannot be resolved before a notification exists | Flow F-06 and business rule on resolved_at | RULE-04 | US-20 |
| BR-DV-05 | Stock on hand never below zero; reserved not above on hand | Flow F-02 | RULE-01, VR-11 | US-04 |
| BR-DV-06 | Movement quantity sign follows type (sale negative, receipt positive) | Business rule on movement | VR-13 | US-04 |
| BR-DV-07 | Order status changes only along the allowed life cycle | Business rule plus F-04 | RULE-22, FR-15 | US-16 |
| BR-DV-08 | Expedited purchase needs a reason code | Business rule on purchase request | RULE-07, VR-16 | US-22 |
| BR-DV-09 | Transfer origin differs from destination | Business rule | VR-20 | US-06 |
| BR-DV-10 | Counted quantity not negative | Column minimum 0 | VR-12 | US-03 |
| BR-DV-11 | Only the warehouse supervisor team may release an order | Flow F-04 checks team membership | FR-12, RULE-02 | US-10 |

## 4. Model-driven app sitemap (Retail360 Operations)
| Area | Group | Item | Table | Roles |
|---|---|---|---|---|
| Stock | Records | Stock levels, Movements, Counts, Transfers | stock_level, stock_movement, stock_count, stock_transfer | SR-04, SR-09, SR-10 |
| Orders | Records | Orders, Shipments | customer_order, shipment | SR-04, SR-05, SR-06 |
| Exceptions | Records | Open exceptions, Notifications | exception_record, notification | SR-04, SR-05, SR-06 |
| Returns | Records | Returns, Refunds | return_request, refund | SR-05, SR-06 |
| Purchasing | Records | Requests, Approvals, Suppliers | purchase_request, approval, supplier | SR-07, SR-08 |
| Insight | Dashboards | Weekly indicators dashboard | weekly_indicator | SR-06, SR-09, SR-11 |
| Admin | Settings | Settings, Audit log, Carriers | setting, audit_log, carrier | SR-10, SR-12 |

Details of views, forms, chart and dashboard are in D08.10.

## 5. Canvas app configuration (Retail360 Floor)
Data sources: Dataverse tables only (stock_level, product, location, customer_order, order_line, stock_movement, exception_record, return_request, refund, purchase_request, approval). Eight screens SCR-01 to SCR-08 (D08.09). Orientation: landscape on tablet, portrait on phone (responsive). Offline mode is **not** designed: a store with no connection cannot use it (stated limit; fallback is the OPT-01 manual routine).

## 6. Publishing and sharing
1. Export the managed solution from ENV-01. 2. Run the solution checker. 3. Import to ENV-02; smoke test. 4. After acceptance, import to ENV-03 only after the wave go/no-go (D07.10). 5. Share each app with the matching Entra group, never with Everyone. 6. Update the training guide before each wave (US-40).

## 7. Traceability: stories to components (excerpt)
| Story | Canvas screen | Model-driven | Flow |
|---|---|---|---|
| US-01 | SCR-01 Stock lookup | Stock levels view | F-02 |
| US-09, 10, 11 | SCR-02 Orders waiting, SCR-03 Pick list | Orders view | F-03, F-04 |
| US-12, 17 | SCR-03, SCR-04 Exception | Open exceptions view | F-05 |
| US-23, 24, 25 | SCR-05 Approvals | Approvals view | F-07, F-08 |
| US-27, 28, 29 | SCR-06 Return check | Returns, Refunds | F-10 |
| US-33, 46 | SCR-07 Indicators (read only) | Weekly dashboard | F-14 |
| US-35, 36, 37 | SCR-08 Settings (admin read) | Audit log, Settings | F-12, F-16 |

## 8. Maintenance
The administrator can change tiers, clocks, tolerances and the refund limit in the setting table without a developer (NFR-13). A change is itself audited (platform auditing on r360_setting). Adding a status or a column goes through the release path in D08.03.


---
> **Fictional case study.** Retail360 is an invented retailer. All figures are synthetic; meetings, walkthroughs and sign-offs are simulated or role-played. No Microsoft tenant, Power Apps Studio or Dataverse environment was used: designs and prototypes are specifications and HTML mock-ups. AI use: see README, “How AI was used”.