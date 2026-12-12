# D09.11 — Power BI Service Dashboard

`R360_P09_PowerBIServiceDashboard_v1.0`
**Date:** 13 November 2026 · **Evidence type:** Design-only; tiles are Simulated · **Owner:** Lead BA

> `[Applied knowledge: Ch 45 Power BI Service · workspaces and capacities · publish report · dashboard tiles · Q&A · mobile layout · Power BI apps · comments and sharing]`

---

> How the report would be published and shared. Nothing was published: there is no Power BI tenant. `R360_P09_PowerBIServiceDashboard_v1.0.html` mocks up the pinned tiles, a Q&A box and the phone layout from the same figures as the report.

## 1. Workspaces and publishing

| Item | Design |
|---|---|
| Workspaces | `Retail360 DEV` (authors), `Retail360 TEST`, `Retail360 PROD`; a deployment pipeline promotes DEV to TEST to PROD |
| Contents | One shared semantic model (D09.07), the report (D09.10), one dashboard |
| Workspace roles | Admin: Lead BA and IT; Member: BI developer; Contributor: none; Viewer: via the app only |
| Capacity | Not decided. Options are per-user licences or a capacity; the choice depends on the number of viewers and unverified licence terms (ISS-16). The pilot audience is small, so per-user is assumed; a viewer-only audience of about 150 staff points to a capacity at some point. **Not priced here.** |
| Refresh | Daily at 05:30 after F-14 (Monday 05:00) and the nightly export; a failed refresh emails the owner; no refresh during the freeze change window without change request (RULE-19) |
| Gateway | Not needed if the source is Dataverse (cloud); an on-premises data gateway is needed for file sources in a shared folder |

## 2. Dashboard tiles (pinned from the report)

| # | Tile | From | Alert |
|---|---|---|---|
| 1 | Orders | M-01 | none |
| 2 | Avg processing hours | M-04 | above 8 h (data alert to the Operations Manager) |
| 3 | On-time delivery | M-06 | below 70% |
| 4 | Order error rate | M-07 | above 9% |
| 5 | Return check rate | M-12 | below 60% |
| 6 | Count accuracy | M-23 | below 80% |
| 7 | Avg approval hours | M-20 | above 48 h |
| 8 | Stock-out rate | M-24 | above 15% |

Alert thresholds are placeholders set near the Phase 02 baselines so alerts fire when things get worse than today; they are not targets and are not agreed with the owners.

## 3. Mobile layout

The phone layout shows four tiles in one column (orders, processing hours, on-time, error rate) and puts the site slicer at the top. Managers use it on the shop floor; no export on mobile.

## 4. Q&A and sharing

- **Q&A:** featured questions such as "orders by site", "average processing hours by week", "return check rate by channel". Synonyms are added to the model (for example "dispatch" for "release") so staff vocabulary works. The mock-up matches a few keywords only.
- **App:** audience groups map to Entra groups (SR roles). Content is shared by app, not by sharing individual items.
- **Comments:** allowed on the dashboard for managers; comments are not a record of decisions (decisions go to the register).
- **Sharing:** no "share to anyone"; external sharing is off; export to CSV off for the Store viewer role (D09.12).

## 5. Limits

- Not published; capacity, licences, refresh times and data alerts are designs, not tested.
- Tile alert values are placeholders.
- The mock-up is not Power BI and does not show Q&A behaviour.


---
> **Fictional case study.** Retail360 is an invented retailer. All figures are synthetic; meetings, walkthroughs and sign-offs are simulated or role-played. AI use: see README, “How AI was used”.
