# D05.13 — BUSINESS CASE DECISION RECORD

`R360_P05_BusinessCaseDecisionRecord_v1.0`
**Date:** 11 September 2026 · **Evidence type:** Simulated (role-played Steering decision) · **Owner:** Lead BA · **Gate:** G2 (re-baselined from 28 Aug to 11 Sep 2026)

> `[Applied knowledge: Ch 15 Business case decision · Decision log · Conditions and follow-up]`

> **Role-play notice.** The decision below is the recommendation in `D05.11` recorded as if the Steering Committee accepted it, so the case study can continue. No real committee decided. A different decision would change Phases 06 onward.

---

## 1. Decision summary

| Item | Record |
|---|---|
| Decision | **DEC-08 (proposed, role-played approved): adopt the staged route** — OPT-01 now; OPT-02 build subject to an evidence check; do not commit OPT-03 or OPT-04 |
| Funds | **Release AUD 20,000 now**; AUD 120,000 only after the evidence check; AUD 90,000 of Stage 2 held; Stage 3 and contingency unchanged and not released |
| Cumulative committed | Stage 1 AUD 60,000 (spent) + AUD 140,000 = AUD 200,000 of the AUD 450,000 envelope; remaining AUD 250,000 not committed |
| Basis | D05.11; 3-year NPV of staged route AUD 54,467; OPT-03 −AUD 247,031 |
| Voting members | COO (chair), CEO, CFO, Product Owner (role-played) |
| Conditions | Section 3 |

## 2. Decisions taken at this gate

| ID | Decision | Status | Owner |
|---|---|---|---|
| DEC-06 | Re-set four KPI targets in stages: on-time delivery to about 85% internal ceiling first, with 95% kept as a long-term aim; processing time, approval time and satisfaction targets re-set after the first measurements | Proposed in D02.18, **confirmed role-played** | ST-02 |
| DEC-07 | Name process owners per D03.13; split the Warehouse Manager's four processes; deputies named | Proposed in D03.13, **confirmed role-played** | ST-02 |
| DEC-08 | Staged route and fund release as in section 1 | **New, role-played approved** | ST-02 |
| DEC-09 | A named benefit owner for each leakage line and a monthly measure from the KPI dataset | **New, role-played approved** | ST-05 with ST-03 |
| DEC-10 | Hurdle rate 10% used until the CFO sets another; the NPV conclusions are re-run if it changes | **New, role-played approved** | ST-03 |

(DEC-03, the 17 Nov to 31 Jan freeze, is unchanged.)

## 3. Conditions and evidence check (about 9 Nov 2026)

Release of the AUD 120,000 requires **all** of:

| # | Condition | Baseline | Trigger |
|---|---|---|---|
| 1 | IT has proved the hourly stock export from the POS (ASM-03), or a twice-daily fallback with a re-costed scope | unproven | proven or fallback agreed |
| 2 | Count accuracy at pilot sites | 80.3% | above 85% |
| 3 | Return standard check rate | 68.8% | above 90% |
| 4 | Orders released within 4 h | 14.8% | rising month on month |
| 5 | Process owners and deputies named; benefit owners named | none | complete |

If two or more fail, no further funds are released and the case is re-planned.

## 4. Options considered and not chosen

| Option | Reason |
|---|---|
| OPT-00 Do nothing | Leakage continues; lower score than the staged route |
| OPT-01 only | Highest NPV but does not reach the structural causes; kept as the fallback if OPT-02 evidence fails |
| OPT-03 Scoped platform | Negative NPV on all views; after the freeze; adoption risk (RSK-01) |
| OPT-04 Packaged system | Exceeds the envelope; negative in every case |

## 5. Assumptions the decision rests on (for later review)

| Assumption | Where | Review |
|---|---|---|
| Recovery shares by option | D05.07 | Replace with measured values after OPT-01 |
| Cashable factors (0.5, 0.5, 0.6) | D05.07 | CFO and benefit owners |
| Run cost of OPT-02 AUD 15,000 a year | D05.07 | IT, before build |
| Existing licences sufficient | D05.11 | IT, before build |
| ASM-03 hourly export works (70%) | D05.07 | Evidence check |
| Hurdle rate 10% | D05.07 | CFO |

## 6. Consequences for later phases

| Phase | Effect |
|---|---|
| 06 Requirements | Prioritise the OPT-01 and OPT-02 scope first: stock record, release, exceptions, approvals, return check; other modules recorded but deferred |
| 07 Planning | Plan OPT-01 start about 14 Sep; build in non-production through the freeze; pilot after 1 Feb |
| 08 Solution design | Prototype the light automation (flows, shared stock record); re-cost M-01 to M-04 as a possible later step |
| 09 Workflow and BI | Basic KPI view; chatbot (M-05) deferred unless recovery justifies it |
| 12 Benefits | Benefit owners and measures as in DEC-09 |

## 7. Corrections made in this phase

| Item | Correction |
|---|---|
| D02.18 line labels | L5 and L8 now match D01.03 (management packs; carrying cost of excess stock); values unchanged |
| D03.10 decision tree | Left as authored; D05.07 supersedes for the decision with run costs, discounting and a cashable adjustment (section 9 of D05.07) |
| Gate G2 | Moved from 28 Aug to 11 Sep; Gate G3 (18 Sep) unchanged |

## 8. Sign-off (role-played)

| Role | Name | Decision | Date |
|---|---|---|---|
| COO and Sponsor | Daniel Nguyen | Approved staged route | 11 Sep 2026 |
| CEO | Rebecca Holloway | Approved | 11 Sep 2026 |
| CFO | Priya Raman | Approved staged funds; asked for the hurdle-rate and cash-flow review | 11 Sep 2026 |
| Product Owner | Aisha Karim | Approved; named benefit owner coordinator | 11 Sep 2026 |

> **Fictional case study.**
