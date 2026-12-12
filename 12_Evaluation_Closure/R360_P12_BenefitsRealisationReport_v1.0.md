# D12.01 — Benefits Realisation Report

`R360_P12_BenefitsRealisationReport_v1.0`
**Date:** 11 December 2026 · **Evidence type:** Simulated · **Owner:** Lead BA

> `[Applied knowledge: Ch 3, 15 Benefits realisation · Benefit owners · Simulated outcomes · ROI after the fact]`

---

> **Read this first.** Retail360 has not been built or switched on, so **no benefit has been realised and none is measured here**. Every "after" figure in this report is a simulated result: a draw from the assumptions in the business case (`D05.07`, `D05.10`), repeated 20,000 times. It is not a business outcome, a forecast or a promise. What this report really delivers is (1) the chain that links each benefit to an owner and a measure, (2) a view of what the funded route could plausibly deliver, and (3) a measurement plan for when the real numbers exist.

## 1. What was funded and what it was meant to recover

The Steering decision (role-played, `D05.13`, DEC-08) was the staged route: OPT-01 (policy and standards, AUD 20,000) now, then OPT-02 (light automation, AUD 120,000) after an evidence check; AUD 200,000 committed of the AUD 450,000 envelope. The case rests on a pool of cash leakage of AUD 518,376 a year (cashable basis, `D05.07`), taken from AUD 636,398 measured in Phase 02, graded for evidence strength. DEC-09 requires a named owner and a monthly measure for each line.

## 2. The benefit chain: line, owner, measure

Years 2 onward, once all sites are live. Values are AUD a year. The last-but-one column is the simulated range 10th / 50th / 90th percentile of what the line could recover under OPT-02 (share of leakage recovered 10% / 25% / 40%, the same triangle as the business case; the two stock-related lines are also scaled by the chance that the hourly stock export works, ASM-03).

| Line | Leakage | Phase 02 value | Evidence grade | Cashable pool | Simulated recovery a year | Benefit owner | KPIs that show it |
|---|---|---|---|---|---|---|---|
| L1 | Cancelled orders (overselling) | 142,243 | M | 142,243 | 18,423 / 30,739 / 45,432 | ST-08 Craig Mulholland (proposed) | KPI-01, KPI-02 |
| L2 | Order errors: re-pick, re-ship | 134,698 | M | 134,698 | 22,479 / 33,791 / 44,762 | ST-08 Craig Mulholland (proposed) | KPI-05 |
| L3 | Manual re-keying and reconciliation | 152,555 | L | 76,278 | 12,729 / 19,135 / 25,348 | ST-08 Craig Mulholland (proposed) | KPI-03, KPI-05 |
| L4 | Expedited freight (slow approval) | 48,495 | M | 48,495 | 8,093 / 12,166 / 16,116 | ST-09 Procurement Manager (proposed) | KPI-06 |
| L5 | Manual management packs | 47,856 | L | 23,928 | 3,993 / 6,003 / 7,952 | ST-03 CFO delegate (proposed) | KPI-09 |
| L6 | Returns leakage | 20,011 | M | 20,011 | 3,339 / 5,020 / 6,650 | ST-10 Sophie Kowalski (proposed) | KPI-11 |
| L7 | Customer service overtime and agency | 46,000 | H | 46,000 | 7,677 / 11,540 / 15,287 | ST-10 Sophie Kowalski (proposed) | KPI-08 |
| L8 | Carrying cost of excess safety stock | 44,540 | L | 26,724 | 3,461 / 5,775 / 8,536 | ST-09 Procurement Manager (proposed) | KPI-01, KPI-02 |

Notes. Percentiles do not add up across lines, so the total of the medians is not the median of the total. The owners are proposals: `D05.13` asks for named owners but does not name them. Lines graded L (L3, L5, L8) are 38% of the Phase 02 pool and rest on assumptions, not measurement.

## 3. Simulated money result (staged route, 3 years, 10% discount rate)

| Measure | Value |
|---|---|
| Check: base case in this model | NPV AUD 54,467, equal to `D05.13` (AUD 54,467) |
| Simulated mean 3-year NPV | AUD 35,732 |
| 10th, 50th, 90th percentile | AUD -53,163 / 31,497 / 133,905 |
| Chance the 3-year NPV is above zero | 64% |
| Simulated Year 2 benefit (10th / 50th / 90th) | AUD 61,083 / 102,740 / 153,130 |
| Share of leakage that must be recovered for NPV = 0 | 19.1% at the base pool; 20.8% at the simulated pool mean |

![Cumulative net cash, simulated](figures/R360_P12_CumulativeCash_v1.0.png)

![Break-even recovery share, simulated](figures/R360_P12_BreakEven_v1.0.png)

**Reading.** The case is positive more often than not, but not safely: about one run in three loses money over three years. The pivot is recovery share. At the likely value (25%) the route returns AUD 71,851 (median, undiscounted, cumulative after 3 years); at 17% it almost never pays back. This matches the Phase 05 drivers: recovery share (adoption) is what moves the result, not the pool size.

## 4. Benefits that are not money

These are in the business case as real objectives but have no dollar value here, because none was claimed in earlier phases.

| Benefit | Where it comes from | Measure | Status |
|---|---|---|---|
| Audit trail on stock, price and refund changes | BR-08, NFR-07 | KPI-12, 100% target | No baseline; cannot be simulated |
| One accountable owner per process step | BR-06, DEC-07 | Owner and deputy named per step | Named role-played; check after go-live |
| Weekly indicators from one source | BR-07 | KPI-09 reporting time | No baseline in the data (Phase 02) |
| Store process consistency | BR-10 | KPI-13 | No checklist yet, no baseline |
| Adoption | BR-10, US-40 | KPI-10 | New measure; see `D12.03` |

## 5. When the real numbers can exist

| Step | Earliest date | What is measured | Owner |
|---|---|---|---|
| Pilot read (stock, release, returns at 3 sites) | Fri 9 Apr 2027 (end of pilot weeks) | KPI-01, 03, 05, 11 at pilot sites vs their own FY2026 baseline | Product Owner |
| End of hypercare | Fri 28 May 2027 | All sites live; adoption KPI-10; first monthly KPI pack | Product Owner, Lead BA |
| First benefit review (G7) | Fri 4 Jun 2027 | Only leading indicators: too early for money | Sponsor |
| Post-implementation review 2 | Mon 9 Aug 2027 (12 weeks after Wave 3, proposed) | Full KPI set; first leakage lines re-measured | Benefit owners |
| Annual review | Mid 2028 | Cash recovered per line against `D05.07` | CFO delegate |

## 6. Limits

- The recovery triangle (10%, 25%, 40%) and the 70% chance for ASM-03 are the business case's assumptions, set by role-played judgement (`D05.10` Delphi). They were not tested by any pilot.
- The leakage pool is a Phase 02 hypothesis from synthetic data, not a ledger figure.
- No cost of training, support or maintenance beyond the AUD 15,000 a year in `D05.07` is modelled; licences are unpriced (ISS-17), so the true run cost may be higher (RSK-50).
- Customer-side and inventory-release benefits (cash released from stock) were excluded on purpose in Phase 05.


---
> **Fictional case study.** Retail360 is an invented retailer. All figures are synthetic. Every result after go-live is a simulated result from stated assumptions, not a business outcome; meetings, reviews and sign-offs are simulated, role-played or not yet held. AI use: see README, “How AI was used”.
