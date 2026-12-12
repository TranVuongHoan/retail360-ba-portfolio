# D11.07 — Production Support Plan

`R360_P11_ProductionSupportPlan_v1.0`
**Date:** 11 December 2026 · **Evidence type:** Design-only (response times proposed) · **Owner:** IT Manager + BA

> `[Applied knowledge: Ch 29 Production support · Support tiers · Severity and response · Incident and change control · SLA basics]`

---

> How problems are reported, handled and fixed once Retail360 is live, and who does it. The IT team has five people and the partner contract names roles but not support hours (DEP-03, to be confirmed). Response and fix times are **proposals** for the service levels that the closure phase turns into an SLA (D12.05). Nobody has been rostered yet.

## 1. Support model
| Tier | Who | Handles | Hours (proposed) |
|---|---|---|---|
| L0 Self-help | Manuals and one-page guides (D11.09) | How do I… | Always |
| L1 Floor | Champion and site manager; Customer Service for service-desk calls | First answer, workaround, log the call | Store and warehouse trading hours, 7 days |
| L2 Central | IT administrator and Lead BA | Access, settings, flows, data corrections, defects triage | 07:00 to 19:00 Adelaide time, Monday to Friday; weekend on-call during hypercare |
| L3 Partner | Solution Architect and developers (ST-13 and team) | Fixes to the solution, platform faults | Business hours; on-call during hypercare (to be written into the contract) |
| Vendor | Microsoft support | Platform outages | By support plan |

## 2. Severity and response
Severity scale from the quality plan (D07.16). Targets are proposed.
| Severity | Meaning in production | Respond | Workaround or restore | Fix |
|---|---|---|---|---|
| 1 Critical | Stock, refund or audit data wrong or lost; no workaround; data exposed | 30 minutes | 4 trading hours (rollback decision per D11.06) | 1 working day |
| 2 High | A Must function cannot be used; costly workaround | 2 hours | 1 working day | Before the next release |
| 3 Medium | Works with wrong message or layout | 1 working day | — | Next sprint |
| 4 Low | Cosmetic | 3 working days | — | Backlog |

## 3. Intake and routing
1. Staff call or message the champion; the champion tries the manual (L0/L1).
2. If not solved in 15 minutes, the champion logs a ticket in the IT service queue (tool to be confirmed; a shared mailbox is the minimum) with: site, user, screen, what happened, order or SKU, screenshot.
3. L2 sets the severity and owner; Severity 1 calls the Product Owner and the IT Manager at once.
4. A defect found in live use goes to the defect register (D10.08 format) with a link to the ticket.
5. Customer Service calls about orders (the 34.4% where-is-my-order contacts) stay in the service tool; the app helps them but is not their channel.

## 4. Monitoring
| What | How | Who watches |
|---|---|---|
| Flow failures (F-01 to F-17) | Failure e-mail to the support mailbox; daily check of failed runs | L2 |
| Hourly stock import | Last-success time shown on the stock screen; alert after 2 missed runs | L2 |
| Notices not sent | Weekly count of exceptions without a notice (RULE-04) | L2, Customer Service |
| Capacity and licences | Dataverse capacity, API and flow runs reviewed weekly during hypercare, monthly after (ISS-17) | IT Manager |
| Access | Monthly role review against the role matrix; leaver removal (ISS-16) | IT Manager, People and Culture |
| Adoption and measures | Weekly indicators (D09.10) | Product Owner |

## 5. Change and release control
- Changes go through the managed solution path (D08.03): Dev, Test, Production. No change is made directly in Production.
- Settings that the business may change without a developer (tiers, clocks, tolerances, refund limit) are changed by the administrator and are audited (NFR-13).
- Any change to a rule needs a change request (D06.15) and the Product Owner.
- Emergency fix: IT Manager and Product Owner approve; recorded afterwards.

## 6. Knowledge
A known-issues list is seeded from the open defects in D10.08 (10 open at 11 Dec 2026, of which the build will resolve most), a frequently-asked-questions page built from the first week of calls, and the manuals. Every Severity 1 or 2 ends with a short review.

## 7. Backup and recovery
Platform backups are used as the platform provides them; retention is not confirmed (ISS-17). A restore is a Level 4 action (D11.06). The audit log is kept for the period Legal confirms (ISS-06; 7 years assumed).

## 8. Roster (to be filled)
| Slot | Pilot weeks (15 Mar to 9 Apr) | Waves | Name |
|---|---|---|---|
| L1 champion, WH-01 | 1 per shift | 1 per site | not named (US-43) |
| L1 champion, Marion | 1 | 1 per site | not named |
| L1 champion, Modbury | 1 | 1 per site | not named |
| L2 central, day | 2 people | 1 person | not named |
| L2 weekend on-call | 1 person | — | not named |
| L3 partner on-call | 1 person | 1 person | contract to confirm |
| Incident manager | IT Manager | IT Manager | ST-12 Vikram Desai |


## 9. Risks
| Risk | Response |
|---|---|
| Five IT staff cover three waves and BAU | Waves at least 3 weeks apart for support if needed; Lead BA and partner on L2 |
| Partner support not in the contract | Add on-call during hypercare before G6 (checklist R-28) |
| Champions are pulled back to normal duty | Relief cover (US-44) and released hours (US-43) |
| No tool for tickets | Shared mailbox and a sheet for the pilot; decide a tool by G6 |
| Weekend rota unknown (ISS-03) | Confirm per site before the count |


---
> **Fictional case study.** Retail360 is an invented retailer. All figures are synthetic; meetings, rehearsals, go/no-go decisions and sign-offs are simulated, role-played or not yet held. AI use: see README, “How AI was used”.
