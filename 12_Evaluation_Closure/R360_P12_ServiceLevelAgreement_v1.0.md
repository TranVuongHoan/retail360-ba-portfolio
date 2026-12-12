# D12.05 — Service Level Agreement (SLA)

`R360_P12_ServiceLevelAgreement_v1.0`
**Date:** 11 December 2026 · **Evidence type:** Actual · **Owner:** IT Manager + Lead BA

> `[Applied knowledge: Ch 29 Service level agreement · Availability, response and resolution targets · Service review · Escalation]`

---

> The service that IT provides to the business for Retail360 once it is live: what is covered, when, how well, how it is measured and what happens when it is missed. It turns the requirement targets (`D06.04`) and the proposed support targets (`D11.07`) into one agreement. **This is a draft for agreement. It has not been agreed or signed**; hours, the ticket tool and partner on-call are still open (ISS-27, DEP-17).

## 1. Parties

| Role | Name |
|---|---|
| Service provider | IT (ST-12 Vikram Desai, IT Manager), with the solution partner for third-line support |
| Customer | The business: Retail Operations (ST-08 Craig Mulholland for the warehouses, ST-07 store managers), Customer Service (ST-10 Sophie Kowalski), Procurement (ST-09), Finance (ST-03) |
| Service owner for the business | ST-05 Aisha Karim, Product Owner |
| Sponsor | ST-02 Daniel Nguyen |

## 2. Services covered

| Service | Includes |
|---|---|
| Retail360 apps | Store, warehouse, Customer Service and approver screens (canvas and model-driven) |
| Workflow | The 17 flows (F-01 to F-17): shared stock refresh, order release, exceptions, notices, approvals, returns |
| Data | The Dataverse tables, the shared stock record, the audit table |
| Reporting | The Power BI report and its refresh |
| Access | Roles, new starter and leaver changes |
| Support | Help desk, incident and change handling |

Not covered: the legacy POS and web platform themselves (their owners), staff devices and network, the platform provider's own outages (reported, not counted), and the chatbot and single customer record (deferred, `D12.06`).

## 3. Service hours

| Item | Hours (proposed) |
|---|---|
| Service available | Trading hours of each store and warehouse, 7 days (site lists to be confirmed by the managers) |
| Support desk (L2) | 07:00 to 19:00 Adelaide time, Monday to Friday; hypercare weekend on-call per `D11.13` |
| Third line (partner) | Business hours; on-call in hypercare only if written into the contract (DEP-17) |
| Planned maintenance | Outside trading hours, announced 2 working days ahead; not in a peak freeze |

## 4. Service levels

| ID | Measure | Target | Source | How measured |
|---|---|---|---|---|
| SL-01 | Availability in trading hours, per month | 99.0%, planned maintenance excluded | NFR-02 (proposed) | Synthetic check or flow heartbeat plus incident log (no tool chosen yet) |
| SL-02 | Stock lookup speed | 95% of lookups within 3 seconds at 50 concurrent users | NFR-01 (proposed) | Load test before pilot; app analytics after |
| SL-03 | Stock refresh | Hourly refresh completes within 10 minutes; fallback twice daily | NFR-03 | Last-success time on the stock screen; flow run history |
| SL-04 | Notice to customer after an exception | Within 15 minutes | NFR-16 | Exception and notice timestamps |
| SL-05 | Recovery point and time | Restore point at most 24 hours old; service restored within 4 hours | NFR-04 (proposed) | Yearly restore test |
| SL-06 | Severity 1 respond / restore / fix | 30 minutes / 4 trading hours / 1 working day | `D11.07` | Ticket times |
| SL-07 | Severity 2 respond / restore / fix | 2 hours / 1 working day / next release | `D11.07` | Ticket times |
| SL-08 | Severity 3 and 4 respond | 1 and 3 working days | `D11.07` | Ticket times |
| SL-09 | Access request (new starter, leaver, role change) | 1 working day; leaver within 1 working day of notice | Proposed | Ticket times |
| SL-10 | Settings change (clock limit, tier, tolerance) | 2 working days after approval | NFR-13, proposed | Change log |
| SL-11 | Report data refresh | By 06:00 each day; weekly pack by Monday 08:00 | `D09.10` | Refresh log |

**What 99.0% means (illustration only).** If a store trades 12 hours a day, 30 days a month, that is 360 trading hours; 99.0% allows 3.6 hours of unavailability in the month. Trading hours are not in the project record, so this is arithmetic, not a site figure.

Severity definitions are those of the quality plan (`D07.16`): 1 Critical (stock, refund or audit data wrong or lost, no workaround, or data exposed), 2 High (a Must function cannot be used), 3 Medium, 4 Low.

## 5. Responsibilities of the customer

- Name a champion per site and release the person for first-line help (US-43).
- Log every call with site, user, screen, what happened and an order or SKU.
- Give 2 working days' notice of events that change load (promotions, store openings).
- Keep staff records current so leavers and starters reach IT.
- Do not use a manual workaround after the rollback window except as agreed.

## 6. Reporting and review

| Item | Frequency | Content |
|---|---|---|
| Service report | Monthly | SL-01 to SL-11 results, incidents by severity, changes by type (`D12.04`), top five causes |
| Service review | Quarterly | Performance, trends, backlog (`D12.06`), risks, whether targets still fit |
| SLA review | Yearly, and at any change of scope | Targets, hours, parties |

## 7. When a target is missed

There are no service credits: provider and customer are one company. A missed target in two consecutive months, or any Severity 1 miss, starts a **service improvement plan**: cause, action, owner, date, reviewed at the next service review. Escalation: L1 champion, L2 administrator, IT Manager, Product Owner, Sponsor.

## 8. Exclusions

Outages caused by the platform provider are reported and followed up with the provider but do not count against SL-01; loss of power or network at a site; changes made outside the managed path; misuse; and data supplied wrongly by the POS or web feed (counted as a data incident, not an availability one).

## 9. What is missing before this can be agreed

| Gap | Effect | Ref |
|---|---|---|
| No ticket tool or monitoring chosen | SL-01 to SL-09 cannot be measured | ISS-27 |
| Partner support hours and on-call not in the contract | SL-06 and SL-07 cannot be promised | DEP-17 |
| Trading hours per site not listed | SL-01 cannot be turned into minutes | New: ISS-29 |
| Targets are proposals; no load test or restore test has been run | SL-02 and SL-05 are untested | NFR-01, NFR-04 |
| No agreement on who pays for support beyond AUD 15,000 a year | The SLA may promise more than the budget buys | RSK-50 |

## 10. Agreement (blank)

| Role | Name | Decision | Date | Signature |
|---|---|---|---|---|
| Service provider (IT Manager) | | | | **NOT SIGNED** |
| Customer (Product Owner) | | | | **NOT SIGNED** |
| Sponsor | | | | **NOT SIGNED** |


---
> **Fictional case study.** Retail360 is an invented retailer. All figures are synthetic. Every result after go-live is a simulated result from stated assumptions, not a business outcome; meetings, reviews and sign-offs are simulated, role-played or not yet held. AI use: see README, “How AI was used”.
