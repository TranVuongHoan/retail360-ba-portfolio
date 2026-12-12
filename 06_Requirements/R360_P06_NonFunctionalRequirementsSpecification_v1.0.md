# D06.04 — Non-functional Requirements Specification

`R360_P06_NonFunctionalRequirementsSpecification_v1.0`
**Date:** 16 September 2026 · **Evidence type:** Simulated · **Owner:** Lead BA

> `[Applied knowledge: Non-functional requirements · Quality attributes · Measurable criteria]`

> Figures marked *proposed* have no supporting measurement in the case evidence; they are starting points for the Solution Architect (ST-13) and IT Manager (ST-12) to confirm.

| ID | Category | Requirement | Measure | Priority | Source | Verification |
|---|---|---|---|---|---|---|
| NFR-01 | Performance | A stock lookup returns quickly at peak. | 95% of lookups return within 3 seconds with 50 concurrent users (proposed) | Must | FR-06 | Test |
| NFR-02 | Availability | The system is available during trading hours. | 99.0% per month during trading hours, planned maintenance excluded (proposed) | Must | BR-02 | Test |
| NFR-03 | Data freshness | The shared stock record is current. | Hourly refresh completes within 10 minutes; fallback twice daily | Must | FR-02, ASM-03 | Test |
| NFR-04 | Recovery | Data can be restored after a failure. | Restore point at most 24 hours old; service restored within 4 hours (proposed) | Must | BR-11 | Test |
| NFR-05 | Security | Access is by role, with least privilege. | No user can change stock, refunds or approvals without the matching role; access reviewed quarterly | Must | FR-39; ENT-19 | Test |
| NFR-06 | Privacy | Personal data is protected. | Customer personal data limited to named fields, encrypted in transit and at rest, handled to the Australian Privacy Principles, none in shared sheets (RULE-18) | Must | D04.10; RULE-18 | Inspection |
| NFR-07 | Auditability | Audit entries cannot be altered by users. | Audit table is append-only for all roles; entries hold user and record IDs, not customer names or contact details; retention period to be confirmed with Legal (7 years assumed) | Must | FR-40 | Test |
| NFR-08 | Usability | Core tasks are quick to do on the shop or warehouse floor. | A picker confirms a line in 3 actions or fewer; a new user completes the core task after 2 hours of training (paid) | Should | FR-14; ASM-02 | Test |
| NFR-09 | Compatibility | The system works on the devices staff use. | Works on shared tablets, phones and desktop browsers (latest two versions) | Must | POPIT | Test |
| NFR-10 | Accessibility | Screens can be used by staff with different needs. | Staff screens meet WCAG 2.1 AA where practicable | Could | D05.08 | Inspection |
| NFR-11 | Data quality | Rule failures are visible. | Validation rules enforced at entry; weekly report of failures to data stewards | Must | BR-09; D04.11 | Test |
| NFR-12 | Capacity | The solution handles growth. | Handles 2 times FY2026 volume (180,000 orders, 5,000 SKUs) within three years without redesign (proposed) | Should | D01.03 | Analysis |
| NFR-13 | Maintainability | Rules and routes can be changed without a developer. | Approval tiers, clock limits and tolerances are settings changed by a trained administrator | Should | RULE-05, 06, 12 | Demonstration |
| NFR-14 | Release control | Production changes respect the freeze. | No production change 17 Nov 2026 to 31 Jan 2027 except an approved emergency change | Must | RULE-19 | Inspection |
| NFR-15 | Interoperability | Data can leave and enter in standard form. | Exports in CSV; interfaces INT-08 to INT-13 documented | Should | D04.12 | Inspection |
| NFR-16 | Notification speed | Customers are told promptly. | Notice sent within 15 minutes of an exception being raised | Must | FR-21 | Test |

## Notes
1. NFR-06 and NFR-07 pull in different directions (privacy against a long audit trail). The resolution is that audit entries carry IDs, not customer contact details (conflict C5 in D06.17).
2. NFR-14 is a release rule. It is checked by inspection of change records, not by testing.
3. Capacity (NFR-12) is an analysis item: it is checked against D01.03 volumes, not load-tested in this case study.


---
> **Fictional case study.** Retail360 is an invented retailer. All figures are synthetic; interviews, workshops and sign-offs are simulated or role-played. AI use: see README, “How AI was used”.
