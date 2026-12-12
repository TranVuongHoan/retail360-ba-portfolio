# D05.07 — COST-BENEFIT AND ROI ANALYSIS

`R360_P05_CostBenefitROI_v1.0` · workbook: `R360_P05_CostBenefit_v1.0.xlsx`
**Date:** 8 September 2026 · **Evidence type:** Actual calculation on ASSUMED inputs; leakage values are the Phase 02 re-test of synthetic data · **Owner:** Lead BA

> `[Applied knowledge: Ch 15–16 Cost-benefit analysis · NPV, IRR, ROI, payback · Break-even · Sensitivity]`

> **Read this first.** The benefits are recovered leakage. The leakage pool is a set of graded hypotheses (38.5% graded Low), and recovery shares, costs and run costs are the author's assumptions. The numbers show how options compare under stated assumptions. They do not forecast what a real firm would gain.

---

## 1. Method

1. Start with the Phase 02 leakage re-test: **AUD 636,398 a year**.
2. **Cashable adjustment (new in Phase 05).** Lines that are labour time (L3 re-keying, L5 management packs) and the cost-of-capital part of L8 are not cash unless overtime, agency hours or borrowing fall. They are multiplied by an assumed cashable factor (L3 0.5, L5 0.5, L8 0.6). The **cashable pool is AUD 518,377** a year; the part graded High or Medium is AUD 391,447.
3. Each option recovers an **expected share** of the pool (probability-weighted worst, likely and best, as in D03.10), multiplied by an **ASM-03 factor** of 0.88 for options that need the hourly stock export (0.7 chance it works, 0.6 benefit if it fails).
4. Benefits ramp: 50% in year 1, then 100%. Run costs per year are charged. Cash flows are discounted at **10%** (assumed; the CFO is asked to confirm, DEC-08).
5. Horizon: 3 years (headline) and 5 years (sensitivity).
6. **Not counted:** cash released from excess stock and sales no longer lost (both unmeasured; section 7).

## 2. Leakage pool after the re-test

| ID | Line | Phase 02 (AUD) | Grade | Cashable factor | Cashable (AUD) |
|---|---|---|---|---|---|
| L1 | Cancelled orders (overselling) | 142,243 | M | 1.0 | 142,243 |
| L2 | Order errors | 134,698 | M | 1.0 | 134,698 |
| L3 | Manual re-keying | 152,555 | L | 0.5 | 76,278 |
| L4 | Expedited freight | 48,495 | M | 1.0 | 48,495 |
| L5 | Management packs | 47,856 | L | 0.5 | 23,928 |
| L6 | Returns leakage | 20,011 | M | 1.0 | 20,011 |
| L7 | CS overtime and agency | 46,000 | H | 1.0 | 46,000 |
| L8 | Carrying cost of excess stock | 44,540 | L | 0.6 | 26,724 |
| | **Total** | **636,398** | | | **518,377** |

**Re-test of L3, L5 and L8 (promised in D02.18).**
- **L3** (AUD 152,555): the original formula (1.5 minutes per order across 180,000 orders) is about 4,500 hours a year, roughly 2% of the hours of 121 FTE. That is small beside the 28.6% (warehouse) and 41.4% (Customer Service) avoidable time seen in simulated sampling. The L3 value is therefore not inflated by the hours; the weakness is that time saved is not cash unless it removes overtime or agency use. Hence the 0.5 factor.
- **L5** (AUD 47,856): no new evidence is available; it stays Low-graded and is cut to labour time at 0.5.
- **L8** (AUD 44,540): inventory days rose from 78.2 (FY2024) to 86.4 (FY2026), an excess of about AUD 318,000 against COGS growth. Using SKU growth instead gives a similar excess (about AUD 360,000), so the size is plausible. **How much is due to untrusted records, not a wider range, is unproven**; kept at Low grade with factor 0.6.

## 3. Options and costs (all assumptions except where noted)

| Option | Build (AUD) | Run per year (AUD) | Expected share | ASM-03 factor | Expected full-year recovery (AUD) |
|---|---|---|---|---|---|
| OPT-01 Policy and standards | 20,000 | 0 | 12.25% | 1.00 | 63,501 |
| OPT-02 Light automation | 120,000 | 15,000 | 25.00% | 0.88 | 114,043 |
| OPT-03 Integrated modules | 450,000 | 67,500 | 40.00% | 0.88 | 182,469 |
| OPT-04 Packaged system | 900,000 | 135,000 | 48.75% | 0.88 | 222,380 |

**Staged route.** OPT-02 is modelled with its own AUD 120,000 build cost and a recovery share that includes the OPT-01 policy effect, so delivering OPT-02 properly means paying for OPT-01 too (AUD 20,000). The combined route costs AUD 140,000; its 3-year NPV is **AUD 54,467** (74,467 less 20,000), 5-year NPV AUD 183,613, undiscounted 3-year net gain AUD 100,107 (ROI 72%), cumulative cash turning positive in year 2. This is the figure used in D05.11 and D05.13.

Build cost of OPT-03 follows the charter envelope (partner AUD 190,000; licences AUD 70,000; backfill and training AUD 90,000; team AUD 60,000; contingency AUD 40,000). Run cost of OPT-03 and OPT-04 is set at 15% of build; the charter excluded run cost, so this is a new, assumed line.

## 4. Results (cashable pool, base case)

| Option | NPV 3 years (AUD) | NPV 5 years (AUD) | Net gain 3 years, undiscounted | ROI 3 years | IRR 3 years | Payback | Break-even share |
|---|---|---|---|---|---|---|---|
| OPT-00 Do nothing | 0 | 0 | 0 | n/a | n/a | n/a | n/a |
| OPT-01 | **109,054** | 191,855 | 138,753 | 694% | 200% | Year 1 | 1.9% |
| OPT-02 | **74,467** | 203,613 | 120,107 | 100% | 38% | Year 2 | 17.0% |
| OPT-03 | **−247,031** | −97,119 | −196,329 | −44% | −21% | Year 5 | 66.6% |
| OPT-04 | **−783,774** | −669,831 | −749,041 | −83% | n/a | after year 5 | 133% |

ROI = net undiscounted gain over 3 years ÷ build cost. Break-even share is the expected recovery share at which 3-year NPV is zero.

**What the break-even says.** OPT-03 would need to recover about two thirds of the cashable pool to pay back in three years, which is above its own *best* scenario (65%). On the full Phase 02 pool the break-even is about 54%, reachable only in the best case. OPT-04 cannot break even in three years at any share.

## 5. Sensitivity (3-year NPV, AUD)

| Option | Full Phase 02 pool | Cashable pool (base) | Cashable, High or Medium only | ASM-03 certain to fail | Costs +40% |
|---|---|---|---|---|---|
| OPT-01 | 138,436 | 109,054 | 77,454 | 109,054 | 101,054 |
| OPT-02 | 127,235 | 74,467 | 17,716 | 722 | 11,546 |
| OPT-03 | −162,601 | −247,031 | −337,832 | −365,023 | −494,176 |
| OPT-04 | −680,875 | −783,774 | −894,438 | −927,576 | −1,278,064 |

1. **The sign of every option is the same across all five views**: OPT-01 and OPT-02 positive, OPT-03 and OPT-04 negative.
2. **OPT-02 is fragile**: on High- and Medium-graded lines only it nets AUD 17,716; if the stock export fails it is roughly break-even (AUD 722). It is a staged bet, not a certainty.
3. **OPT-01 is robust**: positive in every case, because its cost is small.
4. **A Delphi panel (simulated, D05.10)** put the likely OPT-02 share at 22.5% and ASM-03 at 67.5%. Using those, OPT-02 3-year NPV is AUD 60,377: lower, still positive.

## 6. Simulation (10,000 trials, seed 360)

| Option | Mean NPV | 5th to 95th percentile | P(NPV > 0), 3 years | P(NPV > 0), 5 years |
|---|---|---|---|---|
| OPT-01 | 93,162 | 44,855 to 145,205 | 100% | 100% |
| OPT-02 | 32,923 | −80,289 to 157,028 | 65% | 89% |
| OPT-03 | −348,764 | −565,508 to −123,908 | 0.2% | 14.5% |
| OPT-04 | −958,089 | −1,280,170 to −656,318 | 0% | 0% |

Simulated means sit below the deterministic base because the simulation lets Low-graded lines fall below their Phase 02 value, skews cost overruns upward and allows a 25% chance of delay. Main drivers for OPT-02 are the recovery share (rank correlation 0.69), ASM-03 (0.63) and cost overrun (−0.21); for OPT-03, cost overrun (−0.47) matters most. Full detail in `R360_P05_RiskSimulation_v1.0.xlsx` and `D05.09`.

## 7. Value not counted

| Item | Size indicator | Why excluded |
|---|---|---|
| Cash released from excess stock | Up to about AUD 16,000 (OPT-01), 48,000 (OPT-02), 80,000 (OPT-03) at assumed release shares of 5%, 15% and 25% of the AUD 318,000 excess, before the ASM-03 factor | One-off working capital, not a recurring benefit; link to records is unproven. It is a useful cash effect given 20.3 days of cover |
| Sales no longer lost to stockouts (stockout rate 14.4%) | Not measured | No data on lost demand |
| Customer satisfaction and retention | Not measured | Satisfaction 56.3% has no measured link to revenue |
| Risk reduction (access, audit) | Not valued | Qualitative; see D05.09 |

Counting these would improve all options; it would not turn OPT-03 positive on the numbers above unless lost sales were large.

## 8. Cash impact and funding

| Option | Build as % of FY2026 cash (AUD 1.31 m) | Charter stage |
|---|---|---|
| OPT-01 | 1.5% | Within Stage 1 and 2 funds |
| OPT-02 | 9.2% | Stage 2 |
| OPT-03 | 34.4% | Stages 1 to 3 plus contingency |
| OPT-04 | 68.7% | Exceeds envelope and facility headroom (AUD 0.78 m) |

## 9. Differences from the Phase 03 decision tree (D03.10)

| Item | D03.10 | D05.07 | Effect |
|---|---|---|---|
| Pool | AUD 636,398 | Cashable AUD 518,377 | Lowers all options |
| Run costs | none | OPT-02 15,000; OPT-03 67,500; OPT-04 135,000 | Lowers OPT-02 to OPT-04 |
| Discounting | none | 10% | Lowers all |
| Result | OPT-02 first (net 230,019), OPT-01 second | OPT-01 first (NPV 109,054), OPT-02 second | Order swapped; OPT-03 and OPT-04 conclusion unchanged |

D03.10 stays as authored; this analysis supersedes it for decision purposes, and the change is recorded in the completion check.

## 10. Limits

All shares, costs, run costs, factors and probabilities are assumptions. The discount rate is not confirmed. The leakage lines are graded hypotheses. A real business case needs vendor quotes, an agreed benefit owner for each line and a measured baseline for stock-related lines. Nothing here is investment advice; the CFO owns the hurdle rate and the decision.

> **Fictional case study.**
