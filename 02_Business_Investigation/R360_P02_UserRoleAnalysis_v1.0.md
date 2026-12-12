# D02.14 — USER ROLE ANALYSIS

`R360_P02_UserRoleAnalysis_v1.0`
**Date:** 13 August 2026 · **Evidence type:** Actual (analysis document built on simulated inputs) · **Owner:** Lead BA

> `[Applied knowledge: Ch 4–9 User role analysis · Role vs persona · Access and responsibility]`

---

## 1. Purpose

Identify who will use the future system, what each role must be able to do, and what they must **not** be able to do. This is the bridge from stakeholders (who care) to requirements (what the system does). A role is a set of responsibilities; one person may hold several, and one role may be held by many people.

## 2. Roles

| ID | Role | Headcount (indicative) | Main activities | Key pain today | Source |
|---|---|---|---|---|---|
| ROL-01 | Store associate | 85 | Check stock, take orders, process returns | Cannot trust the stock figure | FG-01, survey S1 |
| ROL-02 | Store manager | 12 | Oversee stock accuracy, approve local exceptions | No visibility of other stores | INT 1.5 |
| ROL-03 | Warehouse picker/packer | 22 | Pick, pack, label | Searches for stock | `D02.05` |
| ROL-04 | Warehouse supervisor | 4 | Release orders, manage exceptions, transfers | Manual release; email transfers | PA-1 |
| ROL-05 | Customer Service agent | 12 | Answer, look up, chase, process returns | Three systems for one answer | PA-2 |
| ROL-06 | Customer Service manager | 1 | Monitor contacts, set returns rules | Cannot see why orders are stuck | INT 1.3 |
| ROL-07 | Procurement officer/manager | 3 | Raise and approve purchases | Approval by email | INT 1.2 |
| ROL-08 | Finance approver (CFO/COO) | 2 | Approve high-value purchases and refunds | Limited visibility | RASCI |
| ROL-09 | Product owner (Omnichannel) | 1 | Own site and its stock promise | Nightly file | INT 1.4 |
| ROL-10 | IT administrator | 4 | Integrations, access, support | Spreadsheet sprawl | INT 1.6 |
| ROL-11 | Executive viewer | 5 | Review KPIs | Manual monthly reports | `D01.01` |
| ROL-12 | Customer (external) | n/a | Order, track, return | Not told of delays | `D02.09` |

## 3. Permissions sketch (to be formalised in Phase 04)

R = read, C = create, U = update, A = approve, – = none.

| Capability | 01 | 02 | 03 | 04 | 05 | 06 | 07 | 08 | 09 | 10 | 11 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| View stock across sites | R | R | R | R | R | R | R | – | R | R | R |
| Update stock at location | – | U | U | U | – | – | – | – | – | – | – |
| Release orders | – | – | – | C | – | – | – | – | – | – | – |
| Order status and history | – | R | – | R | R | R | – | – | R | R | R |
| Process return | C | A | – | – | C | A | – | – | – | – | – |
| Raise purchase request | – | C | – | – | – | – | C | – | – | – | – |
| Approve purchase | – | – | – | – | – | – | A | A | – | – | – |
| Configure returns rules | – | – | – | – | – | U | – | – | – | – | – |
| Manage users and integrations | – | – | – | – | – | – | – | – | – | U | – |
| View KPI dashboards | – | R | – | R | R | R | R | R | R | R | R |

Separation of duties: the person who raises a purchase request cannot approve it; the agent who processes a return above their limit cannot approve it.

## 4. Role-based observations feeding requirements

1. Stores see the least consistent processes (survey S8: 1.95) and the strongest local workarounds; ROL-02 must be able to **see** stock across sites before ROL-01 is asked to use it.
2. ROL-03 and ROL-04 are the main creators of stock truth; a data-entry burden here is the biggest design risk.
3. ROL-05 needs one order view; a monitoring-style dashboard for ROL-06 must be designed with the monitoring concern (survey S12, 56.3%) in mind.
4. ROL-12 (customer) is a role with needs, not a system user in this phase; notifications are a requirement area (STO-02).

## 5. Open points

Headcounts are indicative; ROL-11 includes board reporting not yet scoped; whether store associates need an individual login or a shared device account is a design and security decision for Phase 04 and `D07`.

> **Fictional case study.**
