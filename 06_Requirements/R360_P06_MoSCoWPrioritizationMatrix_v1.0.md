# D06.07 — MoSCoW Prioritization Matrix

`R360_P06_MoSCoWPrioritizationMatrix_v1.0`
**Date:** 16 September 2026 · **Evidence type:** Simulated · **Owner:** Lead BA

> `[Applied knowledge: MoSCoW · Prioritisation criteria · Capacity check]`

## 1. Criteria (written before ranking)
| Class | Test | Example from this project |
|---|---|---|
| Must | Without it the DEC-08 evidence-check conditions or a charter control cannot be met, and there is no workable manual route | FR-32: refund blocked until the standard check is done (RULE-08) |
| Should | Important to a business objective, but a manual workaround exists for the pilot | FR-34: refunds above the agent limit go to a supervisor; a manual sign-off can cover it |
| Could | Useful, cheap, no objective depends on it | FR-08: weekly count plan |
| Won't (this release) | Not committed under DEC-08; recorded for OPT-03 | FR-43, FR-44: customer record and chatbot |

## 2. Result by requirement type
| Type | Must | Should | Could | Won't |
|---|---|---|---|---|
| Business requirements | 10 | 1 | 0 | 1 |
| Functional | 28 | 12 | 2 | 4 |
| Transition | 5 | 1 | 0 | 0 |
| Non-functional | 11 | 4 | 1 | 0 |
| User stories (count) | 31 | 12 | 1 | 2 |
| User story points | 126 | 44 | 3 | 26 |

## 3. Full matrix
Every FR, TR and NFR with its class and reason is in D06.06 (filter by Priority). The reasons for the classes that were argued are below.

| Item | Class | Reason |
|---|---|---|
| FR-02 hourly refresh | Must | ASM-03 / DEC-08 condition: IT proves the export; fallback twice daily keeps the item deliverable |
| FR-03 cycle count | Must | Count accuracy above 85% is a DEC-08 condition; counts are the only way to measure it |
| FR-16 dispatch record | Must | On-time delivery (KPI-04) needs a dispatch time; UC-06 was already Must |
| FR-24 submit request | Must | UC-12 was Should; the approval clock starts at submission, so BR-04 cannot be measured without it |
| FR-30 record return | Must | UC-09 was Should; the return check rate needs every return recorded |
| FR-36 six-indicator view | Must | The evidence check needs the D05.09 indicators (count accuracy, return check, release within 4 h, adoption) plus approval time and contacts; export (FR-37) is Should |
| FR-15 life-cycle guard | Should | RULE-22 can be enforced by process in the pilot and by the database later |
| FR-35 return step times | Should | Return cycle (KPI-11) is not one of the five evidence-check indicators |
| FR-38 owner beside indicator | Could | Owners are in D03.13; display only |
| FR-41 assign roles | Should | FR-39 role limits are Must; a manual role set-up by IT works at pilot size |

## 4. D04.13 use case drafts against this matrix
D04.13 gave draft classes marked "drafts for Phase 06". Four were changed; the rest stand.
| Use case | Draft (D04.13) | Final (D06.07) | Reason | Change |
|---|---|---|---|---|
| UC-07 Cycle count | Should | Must (FR-03) | DEC-08 condition: count accuracy above 85% | CR-03 |
| UC-09 Request return | Should | Must (FR-30) | Return check rate cannot be measured without recorded returns | CR-03 |
| UC-12 Submit purchase request | Should | Must (FR-24) | The approval clock starts at submission | CR-03 |
| UC-14 View KPI dashboard | Should | Must (FR-36, reduced to six indicators) | The evidence check needs the indicators | CR-03 |
| UC-15 Manage users and roles | Could | Should (FR-41) | Role limits need an administrator route | CR-03 |
| UC-01..06, 10, 11, 13, 16 | Must | Must (UC-06 FR-16 raised to Must after review) | Consistent | — |
| UC-08 Transfer stock | Should | Should (FR-07) | Consistent | — |

## 5. Capacity check
- Story points excluding Won't: **173**. Must **126** (72%), Should **44**, Could **3**.
- The usual guide is that Must should not exceed about 60% of effort. Here it is **72%**, so the guide is **not met**. This is flagged as RSK-21 rather than hidden.
- At the assumed velocity of 20 points per sprint (ISS-07), Must alone needs about 6.3 sprints and all live items 8.7. The plan in D06.10 takes 9 sprints because of dependencies.
- Why Must is high: DEC-08 already narrowed the scope to five functions (stock record, release, exceptions, approvals, return check), and the DEC-08 conditions and the charter controls (audit trail, approval tiers) are not optional.
- **Demotion candidates** if velocity measured after sprint 2 is below the assumption (Product Owner decides, not me):
| Story | Title | Points | Effect of demotion |
|---|---|---|---|
| US-37 | Entry-rule messages | 5 | Controls are partly in the database (VR rules) without a screen message; staff see a plain error |
| US-15 | Service view of order status | 3 | Agents can ask the warehouse by phone as today; but it feeds BR-03 |
| US-46 | Second half of the weekly view | 3 | Return check, approval time, contacts and adoption can be pulled by hand from the audit data at first |

Demoting all three would release 11 points and bring Must to 66%. It would not reach 60%; the honest reading is that the scope or funding must also be reviewed at the next gate if velocity is low. Whether AUD 120,000 can buy this scope is **untested**: no estimate exists until Phase 08.


---
> **Fictional case study.** Retail360 is an invented retailer. All figures are synthetic; interviews, workshops and sign-offs are simulated or role-played. AI use: see README, “How AI was used”.
