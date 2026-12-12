# D11.11 — Go/No-go Decision Record

`R360_P11_GoNoGoDecisionRecord_v1.0`
**Date:** 11 December 2026 · **Evidence type:** Design-only (assessment as of today; meeting not held) · **Owner:** Lead BA

> `[Applied knowledge: Ch 29 Go/no-go meeting · Gate criteria · Decision record · Conditional go]`

---

> The record for the pilot go/no-go at Gate G6 on **12 March 2027**. The meeting has not been held. Section 1 states where the evidence stands **today** (11 December 2026), as an assessment, not a decision. Sections 4 to 6 are left blank for the meeting. Nobody has voted and nothing has been approved.

## 1. Gate criteria and evidence today
| G6 criterion (D07.10) | Evidence required | Status today | Detail |
|---|---|---|---|
| UAT exit | Every Must story passes; no Severity 1 or 2 open; Product Owner signs (D10.17) | **Not met** | UAT not held; 2 High defects open; 4 of 30 Must stories fully passed on the mock-up (D10.12) |
| Security sign-off | ST-16 review of roles, data and access | **Not met** | Role matrix defects open (DEF-06, 12, 13); no review held |
| Training records for pilot users (US-40) | Records for every pilot user | **Not met** | Training planned 22 Feb to 12 Mar (D11.08); none held |
| Support roster | Named L1 to L3 and hypercare roster | **Not met** | Roles defined, nobody rostered (D11.07, D11.13) |
| Rollback ready | Plan approved and rehearsed | **Not met** | Plan written; not rehearsed (D11.06) |

**0 of 5 criteria met.** The wider readiness checklist (D11.10) has 2 of 38 items met, 17 not met and 19 not started.

## 2. Assessment as of 11 December 2026
If the meeting were held today the evidence would support **No-go**. That is expected: 94 days remain, no build exists, and the evidence list is a plan for what must be shown. It is a statement of distance, not a forecast: the release plan puts the chance that the Must increment is finished by 12 March at about 88% (D07.06).

## 3. Decision options at the meeting
| Option | Meaning | Condition |
|---|---|---|
| Go | Cutover starts at CP1 on 12 March (D11.05) | All five criteria met |
| Conditional go | Go with named conditions, each with an owner and a date before cutover | Only conditions that do not touch stock, refund or data safety; Severity 1 or 2 may not be accepted |
| Hold | Decision postponed up to 5 working days; cutover moves to the following Monday | Fixes in hand; Sponsor informed |
| No-go | Pilot does not start; re-plan with Steering | A criterion unmet with no short fix |

## 4. Meeting details (to be completed)
| Item | Entry |
|---|---|
| Date and time | Fri 12 March 2027, 09:00 (planned) |
| Chair | ST-02 Daniel Nguyen, Sponsor |
| Present | ST-04, ST-05, ST-12, ST-16, ST-08, ST-10 (planned) |
| Evidence pack | D10.12, D10.17, D11.06, D11.07, D11.08, D11.10 |
| Held on |  |
| Attendance |  |


## 5. Decision (to be completed at the meeting)
Tick one: ☐ Go   ☐ Conditional go   ☐ Hold   ☐ No-go

Reasons:

| No | Condition | Owner | Due | Checked by |
|---|---|---|---|---|
|  |  |  |  |  |


## 6. Votes and dissent (to be completed)
| Name | Role | Position | Comment |
|---|---|---|---|
| Daniel Nguyen | Sponsor (ST-02) |  |  |
| Aisha Karim | Product Owner (ST-05) |  |  |
| Vikram Desai | IT Manager (ST-12) |  |  |
| Marcus Oyelaran | Security (ST-16) |  |  |
| Tom Whitfield | Project Manager (ST-04) |  |  |


## 7. Rules for this record
1. A criterion is Met only when its evidence exists; "planned" is not met.
2. A Severity 1 or 2 defect cannot be accepted into the pilot.
3. The decision is recorded within one working day and sent to all people in section 4.
4. Wave decisions (Wave 1 to 3) use the same form with the wave criteria of D11.02 section 2.


---
> **Fictional case study.** Retail360 is an invented retailer. All figures are synthetic; meetings, rehearsals, go/no-go decisions and sign-offs are simulated, role-played or not yet held. AI use: see README, “How AI was used”.
