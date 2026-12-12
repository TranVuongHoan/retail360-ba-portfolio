import json
from p12data import *
Q=json.load(open(M12+'/qms_out.json')); C=json.load(open(M12+'/ci_out.json'))
# ---- D12.04 Maintenance plan ----
cls=[['DEF-06','No approver for the COO tier','Corrective','Missing function, found by test'],
['DEF-09','Clock boundary: criterion and rule differ','Corrective','Rule and criterion disagree'],
['DEF-10','546 orders with category Unknown','Corrective','Data fault against RULE-16'],
['DEF-11','1,141 orders without delivery time','Corrective','Data fault'],
['DEF-12','Wide write on order status','Corrective','Security fault; also Preventive in later reviews'],
['DEF-13','Too many roles can create purchase requests','Corrective','Access fault'],
['DEF-14','Three screens overflow a phone','Corrective','Fails NFR-09 (Must)'],
['DEF-15','Contrast and unlabelled controls','Perfective','NFR-10 is Could: an improvement'],
['DEF-16','Settings screen omits clock limits','Corrective','Missing field'],
['DEF-17','Connector IDs wrong in specifications','Corrective','Documentation fault']]
t=head('MaintenancePlan','Maintenance Plan','D12.04','Ch 24, 26 ISO/IEC 14764 maintenance types · Corrective, perfective, adaptive, preventive · Release and change control · Maintainability','Actual','IT Manager + Lead BA')
t+=f"""> How Retail360 is kept working and improved once it is live, and how every change is classified, approved and tested. This is a **plan for a system that does not exist yet**; nothing is running and nobody has been named for the roles in section 4. The classification of today's open items (section 3) is real: it uses the defect register.

## 1. The four types of maintenance (ISO/IEC 14764)

| Type | Meaning | Retail360 example | Default route |
|---|---|---|---|
| **Corrective** | Fix a fault found after delivery | A refund can be sent to the supervisor twice (DEF-08 type) | By severity, `D11.07` |
| **Preventive** | Find and fix a latent fault before it shows | Quarterly access review (NFR-05); yearly restore test (NFR-04) | Scheduled routine |
| **Adaptive** | Keep the system working when the environment changes | Microsoft release wave changes a feature; the POS export interface changes (ASM-03) | Scheduled release; test first |
| **Perfective** | Improve what the system does or how well | A deferred story (chatbot, single customer record); accessibility; tuning a limit | Backlog, `D12.06` |

The standard also treats an **emergency** change as a kind of corrective maintenance done outside the normal cycle. Retail360 keeps that route (section 5) and records it afterwards.

## 2. How a change is classified and approved

| Question | If yes |
|---|---|
| Does the system now do something that the requirement or rule says it should not? | Corrective |
| Is the fault not yet seen in production but known from a test, a review or a pattern? | Preventive |
| Is the change forced by something outside Retail360 (platform release, interface, law, licence)? | Adaptive |
| Does it add or improve something that works as specified? | Perfective: needs a change request (`D06.15`) and the Product Owner |

Approval: corrective by the IT Manager (Severity 1 and 2 also the Product Owner); preventive routines are pre-approved; adaptive by the IT Manager and Product Owner; perfective by the Product Owner, and by Steering above AUD 8,000 (the approval tiers already in `D06.05`). Every change updates the traceability matrix (`D12.08`) and, where the user sees it, the manual (`D11.09`).

## 3. What is already in the queue (Actual)

Open defects at 11 December 2026 (`D10.08`), classified by what the work is:

""" + tbl(['Defect','Title','Type','Why'],cls)+f"""
Corrective {sum(1 for c in cls if c[2]=='Corrective')}, perfective {sum(1 for c in cls if c[2]=='Perfective')}. The full improvement backlog (`D12.06`) holds {C['n']} items: corrective {C['types']['Corrective']}, preventive {C['types']['Preventive']}, adaptive {C['types']['Adaptive']}, perfective {C['types']['Perfective']}; {C['before']} of them must be settled before the pilot on 15 March 2027, and {C['dec']} wait for a decision by someone other than the Lead BA.

## 4. Roles after closure

| Role | Who (proposed) | Does |
|---|---|---|
| Service owner | ST-12 IT Manager | Owns the service, release and the SLA (`D12.05`) |
| Product Owner | ST-05 Aisha Karim | Sets priority; approves perfective change and rule changes |
| Maintenance analyst | **Not named** (CI-038) | Triage, change requests, traceability, manuals, backlog refinement |
| Administrator | IT administrator (L2) | Settings, roles, monitoring; routine preventive tasks |
| Solution partner | ST-13 and team (L3) | Fixes and builds under contract (DEP-17) |
| Benefit owners | As in `D12.01` | Read the KPI pack; raise change requests when a measure stalls |

The Lead BA role is project-based and ends at closure. Without a named maintenance analyst the traceability matrix and the manuals go stale, and every change falls on five IT staff. This is the largest gap in the plan (RSK-51).

## 5. Release and environment control

- **Path:** Dev, Test, Production through managed solutions (`D08.03`). No change is made directly in Production.
- **Cadence (proposed):** one scheduled release a month for corrective and perfective changes after hypercare; adaptive changes tested in Test in the month the platform release plan is published; Severity 1 and 2 fixes released when ready.
- **Before every release:** regression suite re-run in the tenant (CI-033, from `D10.07`), the change checked against the traceability matrix, the release note written in plain words for the champions.
- **Emergency change:** IT Manager and Product Owner approve; recorded within one working day with the reason; reviewed at the next service review.
- **Freeze:** NFR-14 names one freeze (17 Nov 2026 to 31 Jan 2027). The business is a retailer, so peak trading recurs every year; a standing rule is needed (CI-032, DEC-16 proposed): no production change in the agreed peak weeks except an approved emergency change.

## 6. Preventive routines

| Routine | How often | Who | Source |
|---|---|---|---|
| Check of failed flow runs and the hourly stock import | Daily | L2 | `D11.07` |
| Data-quality report: rule failures to data stewards | Weekly | Data steward (to be named) | NFR-11 |
| Return check compliance and notice-sent counts | Weekly | Customer Service Manager | RULE-04, RULE-10 |
| Capacity and licence review | Weekly in hypercare, then monthly | IT Manager | ISS-17 |
| Leaver check against the role matrix | Monthly | IT Manager, People and Culture | ISS-16 |
| Access review by role owners | Quarterly | IT Manager, Security | NFR-05 |
| Regression run in the tenant | Before each release | Maintenance analyst | `D10.07` |
| Restore test from backup | Yearly | IT Manager | NFR-04 |
| Platform release-plan review | Twice a year | IT Manager, partner | Adaptive |
| Manual and traceability matrix review | Quarterly | Maintenance analyst | `D12.08` |

## 7. How maintenance is measured

| Measure | Definition | Why |
|---|---|---|
| Time to respond and to restore by severity | As in the SLA | Shows whether support works |
| Changes by ISO 14764 type | Count and share per month | A high corrective share signals quality problems; a high perfective share signals adoption |
| Defect escape | Defects found in production against defects found in test | Tests whether UAT and regression are good enough (17 defects found before build in Phase 10 is the starting point) |
| Backlog age | Median age of open items by type | Shows neglect |
| Planned against unplanned work | Share of IT hours | Maintenance load on a five-person team |

## 8. Cost and capacity

The business case allows AUD 15,000 a year for running costs of the light-automation option (`D05.07`). That figure has to pay for licences, support from the partner and maintenance. Licences are unpriced (ISS-17, ISS-21) and the partner contract names no support hours (DEP-03, DEP-17), so **there is no proven maintenance budget** (RSK-50, CI-039). No hours or dollars are stated here because none exist in the project record.

## 9. Risks and open items

| Item | Type | Owner |
|---|---|---|
| RSK-50 Maintenance and run costs exceed the AUD 15,000 a year in the business case | Risk | ST-03 CFO delegate, ST-12 |
| RSK-51 No named maintenance analyst after closure; knowledge sits with one BA and the partner | Risk | ST-02 |
| DEC-16 (proposed) Yearly peak-trading change freeze | Decision | ST-02, ST-12 |
| ISS-28 Maintenance budget and capacity are not set | Issue | ST-03 |
"""
w('R360_P12_MaintenancePlan_v1.0.md',t)
# ---- D12.05 SLA ----
t=head('ServiceLevelAgreement','Service Level Agreement (SLA)','D12.05','Ch 29 Service level agreement · Availability, response and resolution targets · Service review · Escalation','Actual','IT Manager + Lead BA')
t+="""> The service that IT provides to the business for Retail360 once it is live: what is covered, when, how well, how it is measured and what happens when it is missed. It turns the requirement targets (`D06.04`) and the proposed support targets (`D11.07`) into one agreement. **This is a draft for agreement. It has not been agreed or signed**; hours, the ticket tool and partner on-call are still open (ISS-27, DEP-17).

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
"""
w('R360_P12_ServiceLevelAgreement_v1.0.md',t)
