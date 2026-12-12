# D12.03 — Post-implementation Review

`R360_P12_PostImplementationReview_v1.0`
**Date:** 11 December 2026 · **Evidence type:** Simulated · **Owner:** Lead BA

> `[Applied knowledge: Ch 20, 24, 26 Post-implementation review · Adoption · Customer satisfaction · Quality management system review]`

---

> **Read this first.** A post-implementation review (PIR) judges a solution **after it has been used**. Retail360 has not been built, so this PIR cannot be done yet. This document does three things that are possible now: (1) it sets the **review design** (when, what, how, against which thresholds) so the real review is mechanical; (2) it carries out the one review that has data, the **quality management system review** (section 5, Actual, from the registers); (3) it states, for each objective, what the simulation expects, clearly marked simulated. Section 7 is the blank record for the real review. **Nothing here is a business outcome.**

## 1. Review points

| Review | When | Scope | Status |
|---|---|---|---|
| PIR-0 Design-stage review | 11 Dec 2026 | Whether the project record supports a go-live: this document, sections 5 and 6 | Done (this document) |
| PIR-1 Hypercare exit | Fri 28 May to Fri 4 Jun 2027 (G7) | Stability, adoption, defects, support load; leading indicators only | Not held |
| PIR-2 Benefits and adoption | Mon 9 Aug 2027 (12 weeks after Wave 3, proposed) | Full KPI set against the bands in `D12.02`; adoption; satisfaction | Not held |
| PIR-3 Annual | Mid 2028 | Cash recovered per leakage line against `D12.01` | Not held |

## 2. Objectives: what must be shown, what the simulation expects

Simulated column: baseline → plausible worst / median / plausible best at steady state (`D12.02`); units as in the KPI catalogue.

| Objective | Meaning | KPIs | Baseline (measured) → simulated | Evidence to collect | Status |
|---|---|---|---|---|---|
| BO-01 | Stock records trustworthy in every channel | KPI-01, KPI-02 | KPI-01: 80.3 → 82.6 / 84.1 / 86.0; KPI-02: 14.4 → 13.2 / 12.4 / 11.4 | Count accuracy at pilot sites and weekly stockout rate from the shared stock record | Not measured |
| BO-02 | Fulfil orders faster and right first time | KPI-03, KPI-04, KPI-05 | KPI-03: 29.6 → 25.3 / 23.2 / 21.1; KPI-04: 75.2 → 76.8 / 77.7 / 78.5; KPI-05: 7.8 → 6.8 / 6.3 / 5.9 | Order timestamps (payment, release, dispatch), carrier delivery data, error flags | Not measured |
| BO-03 | Replenish before stock runs out | KPI-06 | KPI-06: 58.8 → 50.3 / 46.1 / 41.9 | Purchase request timestamps in the approval flow (F-xx) | Not measured |
| BO-04 | One consistent customer experience | KPI-07, KPI-08, KPI-11 | KPI-07: 56.3 → 61.9 / 64.8 / 67.5; KPI-08: 10.5 → 9.1 / 8.4 / 7.7; KPI-11: 87.6 → 85.0 / 83.7 / 82.4 | Post-contact survey, mailbox timestamps, return decision timestamps and standard check flag | Not measured |
| BO-05 | Managers get trusted numbers quickly; changes traceable | KPI-09, KPI-12 | KPI-09: no baseline; KPI-12: no baseline | Report refresh log; audit table coverage report | Not measured |
| BO-06 | One way of working that sticks | KPI-10, KPI-13 | KPI-10: no baseline; KPI-13: no baseline | Usage logs per role; store checklist results | Not measured |

## 3. System adoption (BO-06, KPI-10)

**Definition (`D01.07`):** Share of in-scope users who complete their role-defined core tasks in the new system each week.

**How the PIR measures it.** Per role, the share of in-scope people who complete that role's core task in Retail360 (not by the manual fallback) in a given week. Core tasks are the stories each role was trained on in `D11.08`.

| Role | In-scope people | Core task counted as "active" | Source |
|---|---|---|---|
| Store manager | 12 | One order check or approval, plus the weekly view | Audit table (user ID) |
| Store staff | 90 plus 44 casual | One stock lookup or return request in the week | Audit table, stock query log |
| Warehouse staff | 26 (WH-01 16, WH-02 10) | One pick confirmation | Pick table |
| Customer Service | 14 | One exception notice or refund decision | Audit table |
| Procurement and approvers | 6 plus approvers | One request raised or decided | Approval flow log |
| IT | 5 | Not counted (administrators) | n/a |

**Thresholds (proposed).** KPI-10 target 90%. At PIR-1 the lead indicators are: training record complete (US-40) for 100% of staff who go live; at least 80% of in-scope users active in week 4 after their wave; manual fallback routines switched off at every site after the 5 working days of `D11.06`. Below 70% in week 4 at any site: site-level retraining and a champion check, and the wave rule of `D11.02` (previous wave stable) is not met for the next wave.

**Status today:** training records 0 of 180; users active 0 of 180. The casual staff (44) are the main risk to the measure because their hours vary (RSK-01).

## 4. Customer satisfaction (BO-04, KPI-07)

**Baseline (measured, `D02.18`):** 56.3% of survey responses rated 4 or 5 (n = 12,783; interval 55.4% to 57.1%). Management asserted 68%. The survey is sent after a Customer Service contact, so it measures satisfaction with service contacts, not with the store or product. The response rate in the data is 44.7% (12,783 responses to 28,612 contacts).

**Can the pilot show a change? No, and this is the useful finding.** The FY2026 data gives the number of survey responses that can be tied to the pilot sites (orders fulfilled from WH-01 or placed at the two pilot stores): about 3,625 a year, about 280 in four weeks. A before-and-after comparison needs about 1,520 responses per group to detect a 5-point rise from 56.3% (two-sided 5%, power 80%), and about 370 per group to detect a 10-point rise. About 32% of responses (those with no linked order, ISS-22) cannot be assigned to a site at all.

| Question | Answer |
|---|---|
| Responses at the pilot sites in the 4-week pilot | about 280 |
| Needed to detect +10 points | about 370 per group: about 5 weeks of pilot-site responses, so just beyond the pilot |
| Needed to detect +5 points | about 1,520 per group: about 22 weeks of pilot-site responses |
| Conclusion | The pilot can show a large change only. Judge satisfaction at PIR-2 with all sites live, comparing with the same months of FY2026 and, until Wave 3, with sites not yet live. |

**Design for PIR-2.** Compare the share rated 4 or 5 per site, per month, against its own FY2026 baseline; use sites not yet live in the same month as the comparison group (difference in differences) and report the interval, not just the point. Add the first-response time (KPI-08) and return cycle (KPI-11), which do not depend on the survey. Keep the survey wording and timing unchanged.

## 5. Quality management system review (Actual, from the registers)

This review judges how the project's own quality system worked (`D07.16`, `D07.17`), using the registers as they stand on 11 December 2026.

| Measure | Value |
|---|---|
| Deliverables in the quality register | 162 of 162 complete |
| Non-conformances (NCR) logged | 34; open 6 (NCR-19, NCR-29, NCR-30, NCR-31, NCR-32, NCR-33) |
| Of which Critical or High | 10 (1 Critical, 9 High) |
| Quality events (checks and reviews) | 11 |
| Tests recorded | 38, all Pass or Done |
| Phase 10 defects | 17 (2 High, 9 Medium, 6 Low); 10 open |

**What caused the non-conformances.** Each of the 34 was assigned to one cause group by the author from its recorded cause:

| Cause group | Count | Share |
|---|---|---|
| Typed or recalled, not linked to the source | 10 | 29% |
| Text, criteria and design written at different times | 6 | 18% |
| Plan or date logic not checked against a constraint | 4 | 12% |
| Built from a list or template, not from how the work happens | 8 | 24% |
| Calculation, check or test too narrow | 6 | 18% |

**Where the defects came from (Phase 10):** mock-up 8, design 4, requirement (2), data and migration 2, documentation 1. The two High defects are both design: a missing approver role (DEF-06) and over-wide write access (DEF-12). Faults put in at design and requirement stage (6 of 17) are the costly kind in a real project.

**Findings.**
1. The system worked as a net, not as a prevention: almost every NCR was found by a check that compares one thing with another (source comparison, recalculation, cross-reference), not by reading. The largest group (10 of 34) is numbers or IDs typed from memory instead of linked to the source. The action "quote from the source file only" was recorded but the same cause came back in Phases 06, 08 and 10, so the preventive action was not strong enough.
2. Five NCRs have no recorded phase ("Not recorded"): the register was started in Phase 07, after the first documents. Phase and cause must be recorded at the time.
3. All 34 were found by the author's own checks. No independent review was made, so the register shows what one person's checks can find, not the real error rate.
4. Six NCRs are open; four of them (NCR-29 to NCR-32) are Phase 10 findings waiting for decisions outside the Lead BA (COO approver, resolution list, clock boundary).

**Verdict (Actual, QMS only):** the QMS is **fit for a case study, not yet proven for a real delivery**: it detects, it records, and it corrects, but it relies on one author and has no independent check.

## 6. Design-stage findings that bear on the real PIR

| Finding | Why it matters later | Source |
|---|---|---|
| No KPI is simulated to reach its target; about a quarter of each gap closes | First-year review must use bands, not targets | `D12.02` |
| 4 of 8 asserted baselines differ from measured by more than 10% | Reporting "improvement" against the asserted figure would be wrong | `D02.18` |
| Four KPIs have no baseline | KPI-09, 10, 12, 13 need their first measurement at go-live | `D12.02` |
| Pilot cannot judge satisfaction | Do not report a satisfaction result from the pilot | section 4 |
| 0 of 5 G6 conditions are met today | The pilot date (15 Mar 2027) depends on the open items | `D11.11` |

## 7. Record of the real review (blank)

| Item | Entry |
|---|---|
| Review point (PIR-1, 2, 3) | |
| Date held | |
| Attendees | |
| Evidence used (file, date) | |
| Objectives met, partly, not | |
| Adoption result by role | |
| Satisfaction result with interval | |
| Lessons added to `D12.07` | |
| Actions raised (to `D12.06`) | |
| Chair | **NOT SIGNED** |


---
> **Fictional case study.** Retail360 is an invented retailer. All figures are synthetic. Every result after go-live is a simulated result from stated assumptions, not a business outcome; meetings, reviews and sign-offs are simulated, role-played or not yet held. AI use: see README, “How AI was used”.
