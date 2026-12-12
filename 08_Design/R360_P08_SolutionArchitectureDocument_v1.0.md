# D08.01 — Solution Architecture Document

`R360_P08_SolutionArchitectureDocument_v1.0`
**Date:** 6 November 2026 · **Evidence type:** Design-only · **Owner:** Lead BA

> `[Applied knowledge: Ch 39 Power Platform · Analyse–Act–Automate · Metadata-driven architecture · Architecture decisions · Technical consultation]`

> The target architecture for the staged route (DEC-08): OPT-01 policy and standards now, OPT-02 light automation after the evidence check (about 9 Nov). The design is a **proposal for Gate G4** (9 Nov 2026) and has not been tested in a tenant. `[Decision DEC-13 proposed, not yet taken.]`

## 1. Scope and fit
In scope: stock record and counts, order release and pick, exceptions and notices, purchase approvals, return check and refund guard, weekly indicators, roles and audit (EP-01 to EP-08; 44 stories, 173 points, D07.11). Out of scope: single customer record and chatbot (EP-09, CR-02), carrier API and availability feed to the web store (D08.04 CN-05, CN-06), Power BI (Phase 09).

## 2. Architecture
![Architecture](R360_P08_SolutionArchitecture_v1.0.svg)

(Drawn in Mermaid; Visio is not used.)

| Layer | Component | Role | Users |
|---|---|---|---|
| Experience | Canvas app **Retail360 Floor** | Fast task screens on shared tablets and phones: stock lookup, release, pick, exception, return check, approval | SR-01 to SR-05, SR-07, SR-08 |
| Experience | Model-driven app **Retail360 Operations** | Lists, forms, views, charts and admin on Dataverse tables, built from the table metadata | SR-04, SR-06, SR-09, SR-10, SR-12 |
| Logic | 17 flows (section 5) | Automation, notices, clocks, audit, indicators | Service account SR-13 |
| Logic | Dataverse business rules, Power Fx checks | Field and screen rules (section 6, D08.11) | — |
| Data | Dataverse, 21 tables | One shared record (D08.06) | — |
| Integration | POS and web feed, notice provider, finance file, Entra ID | D08.04 | — |

**Metadata-driven architecture.** In a model-driven app the screens are generated from the table definitions: add a column to a table and it can appear on a form and view without code. This is why the operations app is built from the schema (D08.06) and not drawn screen by screen. The canvas app is the opposite: each screen is composed by hand, so it is limited to the tasks that need speed on the floor.

**Analyse – Act – Automate.** *Analyse*: weekly indicator table and charts, Power BI in Phase 09 (US-33, 46). *Act*: the two apps. *Automate*: the flows. All three read one data store.

## 3. Architecture decisions
| ID | Decision | Options considered | Why | Cost or risk | Status |
|---|---|---|---|---|---|
| ADR-01 | Use Dataverse as the shared record | SharePoint lists; Excel on a share; Azure SQL; Dataverse | 22 related tables, row security by site, append-only audit, relationships and business rules (NFR-05, 07); lists and sheets cannot enforce them | Premium licences; capacity above the quoted entitlement (D08.04); a skilled maker needed | Proposed |
| ADR-02 | Canvas app for floor tasks and model-driven app for back office | One app of one type | Floor staff need 3 actions or fewer (NFR-08); supervisors need lists and forms quickly | Two apps to maintain; one licence per user covers both | Proposed |
| ADR-03 | Own approval table and flows | Power Automate Approvals connector | Clock, escalation, delegate and audit sit in one place and tiers are settings (RULE-05, 06, NFR-13) | More build than the connector | Proposed |
| ADR-04 | No customer personal data in Dataverse | Standard Contact table; custom customer table | RULE-18, NFR-06, CR-02; reduces breach impact and licence scope | Notice flow must read contact at send time; provider unknown (ISS-15) | Proposed |
| ADR-05 | Custom audit table written by flows, plus platform auditing for configuration | Platform auditing only | Entries need before and after values and no customer names; platform audit logs are not editable and cover config | Doubles audit volume (capacity) | Proposed |
| ADR-06 | One flow at a time per site for stock updates | Plug-in; unlimited parallel flows | Parallel updates can lose changes (RSK-33); a flow queue is simple | Slower at peak; a plug-in would be faster but is code to maintain | Proposed |
| ADR-07 | Hourly feed by file drop first, API second | API only | T07 spike decides; file drop uses standard connectors (CN-04) | If neither works, twice daily (CR-04) | Open until T07 |

## 4. Non-functional requirements mapped
| NFR | Design response | Open point |
|---|---|---|
| NFR-01 lookup within 3 s for 95% at 50 users | Indexed alternate key on stock; load only the selected site and SKU; no full-table filtering in the app | Not measured; delegation limits not tested (RSK-35) |
| NFR-02 99.0% availability | Platform service level; no separate hosting | Service level not verified |
| NFR-03 refresh within 10 min | F-01 reads one file or a delta | Unproven (T07) |
| NFR-04 restore point under 24 h | System backups plus a manual backup before releases | Backup retention not verified |
| NFR-05 least privilege | D08.07 matrix | Not confirmed by owners (ISS-16) |
| NFR-06 privacy | ADR-04; D08.05 | Contact access (ISS-15) |
| NFR-07 audit append only | audit_log with no user write; F-12 | Retention not set |
| NFR-08 3 actions or fewer | Measured on the prototype (D08.12) | Real app may differ |
| NFR-09 devices | Canvas app for tablet and phone; model-driven app in a browser | Shared sign-in (RSK-34) |
| NFR-10 accessibility | Labels, contrast and tab order on every screen | Checked on mock only |
| NFR-11 rule failures visible | Business rules plus F-14 count of rejections | — |
| NFR-12 two times volume | Capacity estimate D08.04 | Above entitlement (ISS-17) |
| NFR-13 settings not code | setting table | Values unconfirmed (ISS-03 to 10) |
| NFR-14 freeze | D08.03 release path | — |
| NFR-15 CSV export | F-15; model-driven export for SR-06, 09, 10 | — |
| NFR-16 notice within 15 min | F-05 triggered by event | Provider unknown (ISS-15) |

## 5. Flows
| Flow | Name | Trigger | Stories | Sprint | What it does | Note |
|---|---|---|---|---|---|---|
| F-01 | Hourly stock load | Schedule, hourly | US-07 | S5 | Read the POS export, update stock levels from sales (writes movements of type SALE); fall back to twice daily (CR-04) | Depends on T07 spike; run time under 10 minutes (NFR-03) |
| F-02 | Apply stock movement | When a movement row is created | US-04, US-03, US-06 | S2/3/8 | Update stock_level on hand and reserved; refuse a result below zero (VR-11) | Run one at a time per site (concurrency control) to avoid lost updates (RSK-33) |
| F-03 | Order feed import | Schedule, every 15 minutes | US-09 | S1 | Create or update customer_order and order_line from the web and POS feed (INT-08); no customer details copied (RULE-18) | Feed format unconfirmed (ISS-10) |
| F-04 | Release order | When supervisor presses Release in the app | US-10 | S2 | Check available stock for each line (RULE-01), reserve it, set RELEASED, write audit | Weekend release by on-duty supervisor (RULE-02) |
| F-05 | Customer notice for exception | When an exception row is created or its resolution is chosen | US-19 | S6 | Send one notice by the chosen channel within 15 minutes (NFR-16); create a call task if no contact method; write notification row | Provider not chosen (ISS-15) |
| F-06 | Exception close guard | Before an exception is resolved | US-20 | S7 | Block resolve until a notification row exists (RULE-04) | Also a Dataverse business rule where possible |
| F-07 | Approval routing | When a purchase request is submitted | US-23 | S2 | Choose the tier from value (RULE-05) and create the approval row with a due time | Tier limits read from setting table (NFR-13) |
| F-08 | Approval clock and reminder | Schedule, every 30 minutes in working hours | US-25 | S6 | Send a reminder at half the limit; at expiry reassign to the named delegate (RULE-06) | Working-hours calendar unconfirmed (ISS-08) |
| F-09 | Requester status notice | When a request status changes | US-26 | S5 | Email the requester | Should, sprint 5 |
| F-10 | Return check and refund guard | Before a refund row is created | US-28, US-29, US-31 | S2/4/9 | Refuse refund until standard_check_done (RULE-08); refund above agent limit goes to the supervisor (RULE-10); refund not above order value (RULE-09) | Refund limit AUD 250 is proposed (ISS-09) |
| F-11 | Return step stamps | When a return changes status | US-32 | S10 | Write a return_step row per step | Should |
| F-12 | Audit writer | When stock movement, refund or approval rows change | US-36 | S6 | Append an audit_log row with user, time, before and after (RULE-15); no customer names in the entry (NFR-07) | Volume drives capacity (ISS-17) |
| F-13 | Count variance flag | When a count is saved | US-05, US-03 | S2/7 | Compare counted and system quantity; flag above 5% or 3 units, whichever larger (RULE-12) and notify the Warehouse Manager | Should for the notice, Must for the variance |
| F-14 | Weekly indicators | Schedule, Monday 05:00 | US-33, US-46 | S4/7 | Calculate count accuracy, release within 4 h, return check rate, approval time, where-is-my-order contacts and weekly active users into weekly_indicator | Contacts count needs the service tool export (ISS-18) |
| F-15 | Finance export | Schedule, nightly | US-34 | S10 | Write a CSV of refunds and approvals to the finance drop (INT-11) | Should |
| F-16 | User and role sync | When an Entra group changes | US-35 | S6 | Assign the matching security role; remove it when a person leaves (INT-13) | Joiner, mover, leaver |
| F-17 | Weekly count plan | Schedule, Friday 14:00 | US-08 | S10 | Propose next week's count list per site by ABC class and last count date, outside peak trading (RULE-13) | Could, sprint 10 |

The audit writer (F-12) arrives in sprint 6, after stock movements start (sprints 2 to 5). Data created in Test before sprint 6 has no audit entries; this is acceptable for build and review but means the audit rule cannot be tested before sprint 6 (noted for D10).

## 6. Rules that become code or configuration
See D08.11 section 3 for the eleven Dataverse business rules and which are enforced in the database, the app or a flow.

## 7. Risks and issues from this design
| ID | Item | Effect | Owner | Response |
|---|---|---|---|---|
| RSK-32 | Dataverse capacity and licence facts unverified (three-year need about 5.7 GB assumed against 2 GB quoted) | Extra cost or archive work | ST-12 / ST-03 | Confirm entitlement; archive rule; Phase 08 check with licensing partner |
| RSK-33 | Concurrent flows lose stock updates | Wrong stock, the main problem being solved | Solution Architect | ADR-06; test with parallel loads in Test |
| RSK-34 | Shared tablets and per-user sign-in and licence | Weak audit or higher cost | ST-12 | Individual quick sign-in; no shared account |
| RSK-35 | Design not proven in Power Apps (delegation, speed, mobile) | NFR-01 missed late | Lead BA / partner | Sprint 1 spike on stock lookup with 50,000 rows |
| ISS-15 | Notification provider and contact access not decided | US-19 may fall back to call task | ST-05 / ST-12 | Decide before sprint 6 |
| ISS-16 | Security scopes unconfirmed | Rework | ST-16 / ST-02 | Review at G4 |
| ISS-17 | Licence, capacity, backup facts unverified | Budget or NFR-04 breach | ST-03 / ST-12 | Licensing partner answer before G4 |
| ISS-18 | Weekly count of where-is-my-order contacts needs the service tool export | FR-36 indicator incomplete | ST-10 | Confirm export |

## 8. Honest limits
This is a design on paper plus an HTML mock-up. There was no tenant, no Power Apps Studio session and no Copilot use. The architecture was checked for internal consistency (every story has a screen or flow; every table has a role) and not for performance. Licence prices come from one Microsoft page (11 Dec 2026) and are list prices.


---
> **Fictional case study.** Retail360 is an invented retailer. All figures are synthetic; meetings, walkthroughs and sign-offs are simulated or role-played. No Microsoft tenant, Power Apps Studio or Dataverse environment was used: designs and prototypes are specifications and HTML mock-ups. AI use: see README, “How AI was used”.