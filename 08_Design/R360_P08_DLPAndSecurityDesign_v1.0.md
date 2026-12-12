# D08.05 — DLP and Security Design

`R360_P08_DLPAndSecurityDesign_v1.0`
**Date:** 6 November 2026 · **Evidence type:** Design-only · **Owner:** Lead BA

> `[Applied knowledge: Data loss prevention · Connector groups · Privacy and access · Threats and controls]`

> Controls that keep Retail360 data inside approved connectors and keep customer personal data out of the shared record. It is a design for review by Security and Compliance (ST-16) at G4; no policy was created in a tenant.

## 1. Policy design
| Policy | Scope | Business group | Non-business group | Blocked |
|---|---|---|---|---|
| DLP-01 Tenant baseline | All environments except the three below | Microsoft 365 and approved internal connectors | Everything else | Social media, personal email and consumer file storage connectors |
| DLP-02 Retail360 environments | ENV-01, ENV-02, ENV-03 | Dataverse, Office 365 Outlook, SharePoint, Excel Online (Business), Entra ID, Approvals, the named notification custom connector, the POS feed connector (File or SFTP, or the custom API) | None allowed to mix with Business | All other connectors; HTTP with arbitrary URLs unless it is the named custom connector |
| DLP-03 Default environment | Tenant default | Minimum set | — | Premium and custom connectors |

A flow or app cannot use connectors from two groups together, so customer data cannot be passed from Dataverse to a consumer service. The custom connector endpoints are **named and allow-listed**; HTTP to arbitrary hosts is blocked.

## 2. Connector placement
See D08.04 for all 12 interfaces and their class. Open: the notification provider (ISS-15) and the POS feed method (T07). Until chosen, DLP-02 allows Outlook email only for customer notice.

## 3. Data classification
| Class | Examples | Where it may be | Rule |
|---|---|---|---|
| Customer personal | Name, email, phone, address | Web platform only; read at send time by the notice flow | Not stored in Dataverse (RULE-18, NFR-06); not in audit entries (NFR-07) |
| Confidential | Refunds, approvals, supplier email, unit cost | Dataverse, role-limited | Column security on unit cost |
| Internal | Stock, orders without customer, counts, exceptions | Dataverse, apps | Role-based |
| Public | None | — | — |

## 4. Privacy
The design collects the least data: customer personal data stays in the web platform and the notice flow reads the contact method at the moment of sending, then keeps only the notification type, time and order. Whether the web platform exposes contact data to a flow is unconfirmed (ISS-15); the fallback is a call task for a service agent (US-19). Handling follows the Australian Privacy Principles (NFR-06). Retention of audit entries is not set (NFR-07: to be confirmed by Security and Compliance).

## 5. Identity and access
Sign-in through Entra ID with multi-factor authentication through the organisation's conditional access (assumed to exist; IT to confirm). Roles come from Entra groups (D08.07). **Shared tablets** (NFR-09) are a problem: every staff member needs an individual sign-in so audit entries identify a person (US-36), and an individual licence. The design assumes quick sign-in with the authenticator or passkey; a shared device account is not allowed (RSK-34).

## 6. Threats and controls
| ID | Threat | Control | Requirement | Tested? |
|---|---|---|---|---|
| TH-01 | Refund issued before the standard check | Refund guard in F-10 plus app disabling; refund create limited to SR-05, SR-06 | RULE-08, VR-14 | Not yet (P10) |
| TH-02 | Stock altered by overwriting | No user write on stock levels; movement-only; audit | RULE-11, NFR-05 | Matrix check only |
| TH-03 | Approval by the wrong person or after expiry | Approver writes own approval only; clock and delegate | RULE-05, 06 | Not yet |
| TH-04 | Mass export of data | Export only for SR-06, SR-09, SR-10 (US-34); CSV without personal data | NFR-15 | Not yet |
| TH-05 | Leaver keeps access | Entra group sync, quarterly review | NFR-05 | Not yet |
| TH-06 | Audit entries edited | No write or delete for users; append only | NFR-07 | Matrix check only |
| TH-07 | Customer data copied into a sheet | DLP blocks Excel with Dataverse customer data; no such data exists in Dataverse | RULE-18 | Design only |
| TH-08 | Flow service account misuse | No interactive sign-in; secrets in environment; two owners | NFR-05 | Not yet |
| TH-09 | Production change during freeze | Pipeline blocks; admin check | NFR-14, RULE-19 | Not yet |

## 7. Review needed before G4
Security and Compliance (ST-16) review of DLP-01 to DLP-03, classification and the shared-tablet approach. Role-played: a review meeting is **not** recorded here because none was held; it is an action in D08.12.


---
> **Fictional case study.** Retail360 is an invented retailer. All figures are synthetic; meetings, walkthroughs and sign-offs are simulated or role-played. No Microsoft tenant, Power Apps Studio or Dataverse environment was used: designs and prototypes are specifications and HTML mock-ups. AI use: see README, “How AI was used”.