# D09.04 — Approval Workflow

`R360_P09_ApprovalWorkflow_v1.0`
**Date:** 13 November 2026 · **Evidence type:** Design-only; replay is Actual on synthetic data · **Owner:** Lead BA

> `[Applied knowledge: Approval flow · Approval Center · SharePoint list alternative · delegation · audit]`

---

> The purchase approval flow (F-07, F-08, F-09) in one design: three tiers by value, a clock with a reminder at half the limit, and a delegate at expiry. Tier limits and clock limits are rows in the `setting` table, so Finance can change them without a release (NFR-13). Diagram: `R360_P09_ApprovalWorkflow_v1.0.svg`.

![Approval workflow](R360_P09_ApprovalWorkflow_v1.0.svg)

## 1. Rules

| Rule | Design |
|---|---|
| RULE-05 | Under AUD 8,000 Procurement Manager; AUD 8,000 to 25,000 COO; over AUD 25,000 CFO |
| RULE-06 | Limits 8, 24 and 48 working hours (proposed); reminder at half; delegate at expiry |
| RULE-07 | Expedited freight needs a reason code; otherwise returned to the requester |
| RULE-15 | Every submit, reminder, reassignment and decision writes an audit row |
| SR-07, SR-08 | Approvers write only their own approval rows (D08.07); nobody approves a request they raised |

## 2. How people meet it

- **Requester:** the Approvals screen (SCR-05) shows status and next approver; one email per status change (F-09), no amounts in the subject.
- **Approver:** an approval request in email and in the Approvals app (the Approval Center), with approve and reject, and a required reason on reject.
- **Delegate:** named per approver in `setting`; used on expiry and when the approver is marked away.

## 3. Replay on the FY2026 requests

| Tier | Requests | Mean elapsed hours | Over half the limit | Past the limit | Past limit share |
|---|---|---|---|---|---|
| Procurement Manager | 746 | 54.9 | 733 | 711 | 95% |
| COO | 414 | 59.9 | 395 | 345 | 83% |
| CFO | 90 | 86.1 | 80 | 59 | 66% |

Measured in elapsed hours, **1,115 of 1,250 requests (89%)** took longer than the proposed limit, and the mean is 58.8 hours against the KPI-06 target of 8. Two readings are possible: the limits are too tight for how the business works, or they describe the cultural change Retail360 wants. **That is a decision for Steering, not the BA**; elapsed hours also overstate it because nights and weekends count (ISS-08). Until it is decided, the reminder and delegate rules would fire on most requests, which would make them noise.

**Recommendation (to confirm):** pilot with the limits as proposed but start the delegate step only after the clock has been calibrated on four weeks of pilot data; keep reminders on from day one.

## 4. SharePoint list alternative

If the Dataverse licence or capacity is not confirmed (ISS-17, RSK-32), the request list can sit in a SharePoint list with the same columns and the standard Approvals connector. What changes: no relationships or business rules, so the tier and reason-code checks move into the flow; row-level control is coarser (list permissions); no `audit_log` table, so the audit row goes to a second list. What stays: tiers, clock, reminder, delegate. This is a fallback, not the design.

## 5. Limits

- Replay is of elapsed hours and proposed limits; no approver behaviour was observed.
- Delegates are not yet named (RULE-14 owners and deputies are proposed).
- The flow was not run in a tenant.


---
> **Fictional case study.** Retail360 is an invented retailer. All figures are synthetic; meetings, walkthroughs and sign-offs are simulated or role-played. AI use: see README, “How AI was used”.
