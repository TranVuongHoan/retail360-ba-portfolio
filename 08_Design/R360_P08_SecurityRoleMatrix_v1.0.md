# D08.07 — Security Role Matrix

`R360_P08_SecurityRoleMatrix_v1.0`
**Date:** 6 November 2026 · **Evidence type:** Design-only · **Owner:** Lead BA

> `[Applied knowledge: Security roles · Business units · Sharing and permissions · Least privilege]`

> Twelve security roles (11 from D02.14 plus a security reviewer) and one flow service account, with Create, Read, Write and Delete scope for each of 21 tables. The workbook `R360_P08_SecurityRoleMatrix_v1.0.xlsx` holds the full matrix and ten rule checks. Scopes are **proposals** traced to stories; none was confirmed by an owner (ISS-16).

## 1. Principles
1. **Least privilege** (NFR-05): nobody can change stock, refunds or approvals without the matching role.
2. **See wide, write narrow:** stock levels are readable across sites (US-01) but a store changes only its own records (business unit scope).
3. **Append only:** stock movements and audit entries cannot be edited or deleted by any user (RULE-11, NFR-07). A correction is a new movement.
4. **No delete for users:** only the platform administrator, outside the app, can delete rows.
5. **Service account:** flows change stock levels, notifications, indicators and audit; no person signs in with it.

## 2. Roles
| Role | Name | From | Users | Stories |
|---|---|---|---|---|
| SR-01 | Store associate | ROL-01 | 85 | US-01, 03, 17, 22, 27 |
| SR-02 | Store manager | ROL-02 | 12 | US-01, 06, 22, 38, 43 |
| SR-03 | Warehouse picker/packer | ROL-03 | 22 | US-11, 12, 17 |
| SR-04 | Warehouse supervisor | ROL-04 | 4 | US-02, 04, 10, 13, 18, 20 |
| SR-05 | Customer Service agent | ROL-05 | 12 | US-15, 21, 27, 28, 29 |
| SR-06 | Customer Service manager | ROL-06 | 1 | US-31, 33 |
| SR-07 | Procurement officer/manager | ROL-07 | 3 | US-23, 24 |
| SR-08 | Finance approver | ROL-08 | 2 | US-24, 31 |
| SR-09 | Product owner | ROL-09 | 1 | US-33, 46, 16 |
| SR-10 | IT administrator | ROL-10 | 4 | US-07, 35, 36 |
| SR-11 | Executive viewer | ROL-11 | 5 | US-33 |
| SR-12 | Security and compliance reviewer | ST-16 (added) | n/a | US-36 |
| SR-13 | Flow service account | Application user | 1 | Flows F-01 to F-17 |

A customer (ROL-12) is an external role with no sign-in in this phase (D02.14).

## 3. Business units and teams
One business unit per store (12) and per warehouse (2), plus a head-office unit. Orders, counts, movements and exceptions are owned by the site that created them. Process owner teams (D03.13) get shared access at their site; a deputy is a team member (US-39). Temporary sharing for relief cover (US-44) is logged.

## 4. Key access rules (excerpt)
| Table | Role | Access | Why |
|---|---|---|---|
| r360_stock_level | SR-01 | C - · R O · W - · D - | Read organisation-wide; no write (F-02 updates it) |
| r360_stock_movement | SR-03 | C B · R B · W - · D - | Own site only, append only |
| r360_customer_order | SR-04 | C - · R B · W B · D - | Release changes status at own site |
| r360_refund | SR-05 | C O · R O · W - · D - | Create allowed only after the check (F-10) |
| r360_refund | SR-06 | C O · R O · W - · D - | Supervisor: above the agent limit |
| r360_approval | SR-07 | C - · R O · W U · D - | Decides own approvals only |
| r360_audit_log | SR-10 | C - · R O · W - · D - | Read only |
| r360_setting | SR-10 | C O · R O · W O · D - | Maintains tiers and tolerances |

## 5. Automatic checks (workbook Summary sheet)
No user can write or delete audit entries or stock movements; no user can write stock levels or delete any row; refunds can be created only by SR-05 and SR-06; approvals can be written only by SR-07 and SR-08, own records only; every role except the executive viewer reads stock across sites; no role has organisation-wide write on customer orders. All ten checks pass in the workbook; they test the matrix, not a live tenant.

## 6. Actions that table privileges cannot express
A table privilege says who may write a row, not which change. A store associate may write an order at their own site (to mark a click and collect order collected, US-14) but must not **release** it. Release is therefore an action: flow F-04 checks that the caller is a member of the warehouse supervisor team (SR-04) and refuses otherwise (FR-12, business rule BR-DV-11). The prototype enforces release for SR-04 only; the test run found that a pure table-privilege rule let SR-01 release orders (NCR in D07.17 style, found in D08.12).

## 7. Joiners, movers, leavers
Entra groups map to roles (INT-13, F-16). A leaver loses the role the same day (HR notice) and sign-in is removed centrally. Access is reviewed each quarter (NFR-05). **Open:** HR trigger for leavers is not defined (ISS-16).

## 8. Limits
The matrix covers table privileges. Column-level security (hiding unit cost from stores) and Dataverse sharing privileges are not designed; unit cost is hidden from SR-01 to SR-03 by a column security profile (to be built and tested). Not tested in a tenant.


---
> **Fictional case study.** Retail360 is an invented retailer. All figures are synthetic; meetings, walkthroughs and sign-offs are simulated or role-played. No Microsoft tenant, Power Apps Studio or Dataverse environment was used: designs and prototypes are specifications and HTML mock-ups. AI use: see README, “How AI was used”.