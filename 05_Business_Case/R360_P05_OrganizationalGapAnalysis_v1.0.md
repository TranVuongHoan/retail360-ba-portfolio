# D05.01 — ORGANIZATIONAL GAP ANALYSIS

`R360_P05_OrganizationalGapAnalysis_v1.0`
**Date:** 4 September 2026 · **Evidence type:** Actual (authored from Phase 01 to 04 evidence; underlying data synthetic or simulated) · **Owner:** Lead BA

> `[Applied knowledge: Ch 15–16 Gap analysis · Current state, desired state, gap, closing actions]`

---

## 1. Purpose

The business case needs one view of **how far the organisation is from where it says it wants to be**, across more than technology. Each gap below states the current state (with the Phase that measured it), the desired state (from the objectives `BO-01` to `BO-06`), the size of the gap and what closes it.

## 2. Gaps by dimension

| ID | Dimension | Current state (evidence) | Desired state | Gap | What closes it | Closing option |
|---|---|---|---|---|---|---|
| OG-01 | **Data** | Stock record is a nightly snapshot; counts accurate 80.3%; system overstates 12.6% of lines (FND, D02.18); no customer table, no order lines (D04.04) | One trusted stock and order record (BO-01) | Large | Single stock record, count discipline, new tables | OPT-01 partial, OPT-02, OPT-03 |
| OG-02 | **Process** | 75.2% on time; mean processing 29.6 h; 14.8% within 4 h; return cycle 87.6 h (D02.18) | Release, pick, return and approve on one standard path (BO-02 to BO-04) | Large | To-Be processes TB-01 to TB-13 (D03.05) | OPT-01 for 8 quick wins; OPT-02 for the rest |
| OG-03 | **Ownership and structure** | Three steps with no accountable owner or two owners (AS-02, AS-08, AS-09); Warehouse Manager would hold four processes (D03.13) | One owner per process and step | Medium | Named owners, deputy, split load (DEC-07 proposed) | OPT-01 |
| OG-04 | **People and skills** | Self-reported digital confidence 3.14 of 5 (ASM-07 unverified); capacity for change 2.30; Customer Service 1.80 (D01.04) | Staff able to take on new tools without loss of service | Medium | Paid-hours training, relief cover, champions | All options; cost sits in backfill |
| OG-05 | **Culture and trust** | Appetite for one standard way 2.57; trust in system data 2.48; 2022 upgrade memory raised by 22 respondents | Stores accept one way; staff trust the numbers | Large | Co-design, visible early wins, data fixed before system launch | OPT-01 first (builds habit) |
| OG-06 | **Technology** | Disconnected tools; hourly stock export unproven (ASM-03, RSK-16) | Shared record, integrated modules | Medium to large | Integration layer; IT proof of ASM-03 | OPT-02, OPT-03 |
| OG-07 | **Performance measurement** | Reports built by hand; 4 asserted baselines changed after measurement; 3 KPIs have no measure (KPI-11 to 13) | Trusted KPIs on time | Medium | KPI dataset and dashboard (M-06) | OPT-02 (basic), OPT-03 |
| OG-08 | **Governance and control** | No role-based access, no audit trail (BP-07); no benefit owner | Traceable changes; named benefit owners | Medium | Roles, audit log (ENT-19 to 22), benefit owners (RSK-19) | OPT-02, OPT-03 |
| OG-09 | **Targets** | Four targets far from baseline (on time 75.2% vs 95%; satisfaction 56.3% vs 90%) | Targets the evidence supports | Medium | Staged targets (DEC-06) | Decision, no cost |

## 3. Reading the gaps

1. **Seven of nine gaps are not technology.** Only OG-01 and OG-06 depend mainly on a system; the rest need ownership, habit, capacity and decisions. A system bought without closing OG-03 to OG-05 would meet the resistance already recorded as RSK-01.
2. **Three gaps can be closed without spend**: OG-03 (owners), OG-09 (targets) and part of OG-02 (eight quick wins, `D03.11`).
3. **Gaps feed forward.** OG-01 and OG-05 are linked: trust in data (2.48) is low because the record is wrong; fixing the record is a precondition for adoption of any system.

## 4. Closing sequence (input to `D05.06`)

| Step | Closes | Timing |
|---|---|---|
| 1 Owners, targets, standards | OG-03, OG-09, OG-02 (part) | Before the 17 Nov freeze |
| 2 Count discipline and stock record clean-up | OG-01, OG-05 | Before the freeze |
| 3 Light automation of release, approval and exception | OG-02, OG-07 (part) | Build in non-production through the freeze, pilot after 1 Feb |
| 4 Integration and audit trail | OG-06, OG-08 | Only if steps 1 to 3 measurably recover value |

## 5. Limits

Current-state figures are from the synthetic dataset or simulated fieldwork; desired states are the charter objectives, themselves flagged for review (OG-09). The gap sizes are qualitative (Small, Medium, Large) and set by the author.

> **Fictional case study.**
