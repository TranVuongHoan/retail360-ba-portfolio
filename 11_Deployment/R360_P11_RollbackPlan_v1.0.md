# D11.06 — Rollback Plan

`R360_P11_RollbackPlan_v1.0`
**Date:** 11 December 2026 · **Evidence type:** Design-only (not rehearsed) · **Owner:** PM + IT Manager

> `[Applied knowledge: Ch 29 Rollback planning · Triggers · Decision rights · Recovery time · Data after rollback]`

---

> How to go back safely if the new routines or the shared stock record cause harm, and who decides. The rule from the release plan is: each wave keeps the OPT-01 manual routines for 5 working days after go-live, and the shared record is switched off by IT if a Severity 1 defect is still open after 2 days. This plan makes that usable. Nothing here has been rehearsed.

## 1. Four levels of response
| Level | Meaning | Example | Who decides |
|---|---|---|---|
| 1 Work around | The problem stays; staff use a written workaround | Wrong message text (Severity 3); a view sorted wrongly | Support lead |
| 2 Switch off one function | A flow or screen is turned off and the matching manual routine is used for that process | Notices sent twice (DEF-05); approval clock reminders wrong | Product Owner and IT Manager |
| 3 Roll back a site | The site stops using the app; the shared record is switched off for that site; the OPT-01 manual routines carry on | Stock figures wrong after load; release not working for more than 2 trading hours | Product Owner and IT Manager; Sponsor told |
| 4 Roll back the release | The previous managed solution version is restored in ENV-03, or the whole wave goes back to manual routines | Severity 1 defect open after 2 days; data exposure | Product Owner, IT Manager and Sponsor; Security for exposure |

## 2. Triggers
| Trigger | Severity | Level | Time limit |
|---|---|---|---|
| Stock reconciliation at a site fails and cannot be explained | 1 | 3 | Decide in 1 hour |
| Refund approved before the return check (RULE-08) or approval limit bypassed | 1 | 2, then 3 if not fixed in 4 hours | Decide in 1 hour |
| Customer personal data visible to a wrong role (RULE-18, NFR-06) | 1 | 4 | Switch off at once; Security leads |
| Orders cannot be released for 2 trading hours | 1 | 3 | After 2 hours |
| Audit entries not written for stock, refund or approval changes (RULE-15) | 1 | 2 | Same day |
| A Severity 1 defect is open after 2 working days | 1 | 3 or 4 (release plan rule) | Day 2 |
| Hourly stock import stops for more than 4 trading hours | 2 | 2 | Same day |
| Severity 2 defect open without a workaround after 5 working days | 2 | 2 | Day 5 |
| Staff cannot use the app after training (adoption below 70% at week 4) | — | Review, not rollback | Steering |

## 3. Preconditions (must be true before go-live)
- OPT-01 materials printed and held at each site for 5 working days after go-live: checklist, owner and deputy list, shared-sheet template, return-check form.
- Previous managed solution version kept in the source repository and in ENV-03 history.
- A tested backup of ENV-03 taken at CP4 (D11.05) and daily after.
- A contact tree: Product Owner, IT Manager, Sponsor, Security, partner on-call (D11.07).
- Communication text for "stop using the system" ready (D11.02 section 5).

## 4. Steps: Level 3, roll back a site
| Step | Action | Owner | Target time |
|---|---|---|---|
| 1 | Product Owner and IT Manager decide; log time and reason | Go-live lead | Within 1 hour of the trigger |
| 2 | Message to the site: stop using the app; use the manual routines | Product Owner | 15 minutes later |
| 3 | IT removes the site's users from the app group and pauses the site's flows | IT | Within 2 hours of the decision |
| 4 | Take a full backup and an export of movements, exceptions, approvals and returns since go-live | IT | Same day |
| 5 | Manual routines start for the site; the shared record stays read-only for reference | Site manager, champion | Next trading start at the latest |
| 6 | Open orders at the site are listed from the POS and handled on paper or the shared sheet | Customer Service, WH lead | Same day |
| 7 | Recount of fast-moving SKUs at the site against the last good state | Site | Within 2 trading days |
| 8 | Review: cause, fix, re-entry criteria | Lead BA | Within 3 working days |

## 5. Steps: Level 4, restore the previous version
1. Decide as for Level 3 and tell Steering.
2. Import the previous managed version to ENV-03 (the solution is managed, so data in tables is kept).
3. Check roles, flows and environment variables; run the smoke set.
4. If the problem is in data, do not delete tables: mark affected rows and correct by movements (RULE-11), keeping the audit log (RULE-15).
5. Return to normal use only after the re-entry criteria below.

## 6. What happens to data
- **Movements, approvals, returns and audit entries made during the live period are kept.** Nothing is deleted; deletion would break the audit (RULE-15).
- The shared stock record is **not trusted** after a Level 3 or 4 rollback until a recount shows agreement within tolerance (RULE-12).
- Orders and refunds made in the new system are copied to the POS and finance record by Customer Service from the export (step 4) so nothing is lost or paid twice.

## 7. Re-entry criteria
The cause is found; the fix is tested in ENV-02 (smoke set and the failing case pass); the opening balance is recounted; the Product Owner and IT Manager agree; the Steering Committee is told. For a wave, the pilot rule applies again: 5 stable working days before the next wave.

## 8. Rehearsal
The mock cutover (early March) includes one Level 3 rollback with a timer. Target times above are proposals until measured. A rollback not rehearsed is a plan, not a capability (checklist item R-30).

## 9. Limits
- The manual routines (OPT-01) were role-played in R0; their ability to carry a site for a week is not proved.
- A rollback after many days of live use depends on a recount; the cost of that recount is not estimated.
- Restoring a previous solution version does not undo data changes; correcting data needs movements and approvals.


---
> **Fictional case study.** Retail360 is an invented retailer. All figures are synthetic; meetings, rehearsals, go/no-go decisions and sign-offs are simulated, role-played or not yet held. AI use: see README, “How AI was used”.
