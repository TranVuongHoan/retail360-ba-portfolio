# D11.01 — Deployment Strategy Assessment

`R360_P11_DeploymentStrategyAssessment_v1.0`
**Date:** 11 December 2026 · **Evidence type:** Design-only (scores are judgement) · **Owner:** Lead BA

> `[Applied knowledge: Ch 29 Deployment strategies · Big bang · Phased · Parallel · Ramped · Rollout risk]`

---

> Which way should Retail360 go live? Four approaches are compared on seven weighted criteria. The release plan already chose a pilot followed by waves (D07.10); this document tests that choice and says what would change it. The scores are the author's judgement from the evidence in earlier phases; the weights are tested by changing them at random.

## 1. The options
| Option | What it means here |
|---|---|
| Big bang | All 12 stores and 2 warehouses switch to the shared stock record and the new routines on one date |
| Phased | A pilot at WH-01, Marion and Modbury, then three waves by warehouse group (planned, D07.10) |
| Parallel | The old routines and the new system both run at every site for a period and are compared |
| Ramped | Every site starts with a few functions (for example stock lookup) and more are added over weeks |

## 2. Why the choice is not obvious
- The problem being solved is that stock, order and customer information sit in several tools that disagree. A parallel run keeps two records that will disagree by design, so it tests the new system but recreates the old problem for the length of the run.
- The window is tight (to 4 June 2027, CR-07), a freeze blocks change until 31 January, and Easter (26–29 March) falls inside the pilot.
- The two warehouses are not equal: WH-02 is worse today (FND-04), and WH-01 supplies the six South Australian stores, so a site cannot be moved without its supplier or its customers.
- Capacity for change is low (2.30, RSK-01) and the first release is the first time staff meet the system; a failure at all 14 sites at once would be hard to support (5 IT staff).

## 3. Criteria and weights
| Criterion | Weight |
|---|---|
| Risk to trading (peak, orders, refunds) | 25 |
| Ability to go back (rollback) | 20 |
| One stock record, no split data | 15 |
| Load on training and support | 15 |
| Time to first benefit | 10 |
| Cost and effort | 10 |
| Fit with constraints (freeze, window to 4 Jun, two warehouses) | 5 |

Weights add to 100. Scores run from 1 (poor) to 5 (good).

## 4. Scores
| Option | Risk to trading (peak, orders, refunds) | Ability to go back (rollback) | One stock record, no split data | Load on training and support | Time to first benefit | Cost and effort | Fit with constraints (freeze, window to 4 Jun, two warehouses) | Weighted score (out of 5) |
|---|---|---|---|---|---|---|---|---|
| Big bang (all 14 sites on one date) | 1 | 1 | 4 | 1 | 5 | 4 | 1 | 2.15 |
| Phased: pilot, then three waves, manual routines kept 5 working days (planned) | 4 | 4 | 4 | 4 | 3 | 3 | 5 | 3.85 |
| Parallel (old and new side by side at every site) | 5 | 5 | 1 | 2 | 2 | 1 | 3 | 3.15 |
| Ramped (a few functions or users at every site, growing) | 3 | 3 | 2 | 3 | 3 | 3 | 3 | 2.85 |


**Reading it.** The planned approach scores highest (3.85); big bang and parallel each win on one or two criteria (speed, rollback) but lose on the rest.

## 5. How firm is that?
The weights were changed at random 5,000 times, each weight by up to 50% either way, and the winner was counted:

| Option | Times first | Share |
|---|---|---|
| Big bang (all 14 sites on one date) | 0 | 0% |
| Phased: pilot, then three waves, manual routines kept 5 working days (planned) | 5000 | 100% |
| Parallel (old and new side by side at every site) | 0 | 0% |
| Ramped (a few functions or users at every site, growing) | 0 | 0% |


The phased option is first in 100% of the draws, so the ranking does not depend on exact weights within that range. The weak point is the **scores**, not the weights: they are judgement, and a different author could score parallel running or ramping higher on rollback. The ranking would change only if speed to benefit were weighted far above risk and rollback; the evidence in this project (low change capacity, five IT staff, a freeze, two unequal warehouses) does not support that.

## 6. Recommendation and what is kept from the other options
1. **Phased with a pilot** (as in D07.10): pilot 15 March; Wave 1 on 12 April; Wave 2 on 3 May; Wave 3 on 17 May.
2. **A short parallel period inside each wave:** the OPT-01 manual routines stay available for 5 working days after go-live (D07.10 section 6). This takes the rollback benefit of parallel running without keeping two records for long.
3. **A ramp inside the release:** I1 (stock, release, exceptions, approvals, return check) goes first; I2 (transfers, life-cycle guard, refund limits, exports) follows from 12 April, so users learn in two steps.
4. **Waves follow the supply chain:** WH-01 with its stores first, WH-02 with its stores next, NSW last (served from WH-02).

## 7. What would change the recommendation
| Trigger | Change |
|---|---|
| Pilot shows a Severity 1 defect still open after 2 days | Roll back (D11.06); do not start Wave 1 |
| Support cannot be rostered for two waves at once | Space waves by 3 weeks instead of 2 (cost: the window to 4 June gets tighter) |
| Pilot results are clean and G6 conditions are met early | Wave 1 and Wave 2 could be brought closer; not proposed now because the 5-day stability rule and Easter fix the order |
| Licences or capacity not confirmed (ISS-17) | Pilot only; no wave starts until confirmed |

## 8. Limits
Scores are judgement, not measurements. No site has run the new routines in production, and OPT-01 ran as a role-played release (R0), so the readiness of stores for a wave is unproven. Nothing in this document was tested on a system.


---
> **Fictional case study.** Retail360 is an invented retailer. All figures are synthetic; meetings, rehearsals, go/no-go decisions and sign-offs are simulated, role-played or not yet held. AI use: see README, “How AI was used”.
