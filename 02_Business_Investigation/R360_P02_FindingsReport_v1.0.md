# D02.18 — FINDINGS REPORT

`R360_P02_FindingsReport_v1.0`
**Version:** 1.0 · **Date:** 14 August 2026 (Gate G1) · **Owner:** Lead BA · **Evidence type:** Actual (synthesis); inputs are Actual-on-synthetic and Simulated, labelled per finding

> `[Applied knowledge: Ch 4–9 Reporting findings · Triangulation · Evidence grading · Baseline management]`

> **Read this first.** Every number here comes from a **synthetic** dataset and **simulated** qualitative work, in a **fictional** case. "High confidence" means the finding is supported by three independent lines *inside the case*; it does not claim anything about real retailers.

---

## 1. Summary for the sponsor

1. **The central problem is the stock record.** It is a nightly snapshot, wrong in about one line in five at count, distrusted by staff, and the root of late, wrong and cancelled orders (FND-01).
2. **Manual release is the second.** Weekend-paid orders wait 56.2 h against 18.4 h (FND-02).
3. **Nobody owns the flow.** Three steps in the order-to-resolution process have no clear single accountable owner (FND-09).
4. **The 95% on-time target cannot be reached by fixing internal drivers alone.** The best case from our own steps is about 84.5% (FND-05). A staged target is proposed.
5. **The leakage estimate has fallen from AUD 712,746 to AUD 636,398**, and 38.5% of it is still low-confidence. It is a set of hypotheses, not a business case (FND-07).
6. **Four of the KPI baselines changed.** Three are worse than asserted (processing time, approval time, satisfaction), one is better (first response).
7. **The people are not against the change.** They are against change in peak and without co-design (FND-10).

## 2. Findings register

Confidence grading: **H** three or more independent lines including one measured on the dataset; **M** two lines; **L** one line or an assertion.

| ID | Finding | Evidence (lines) | Conf. | Links |
|---|---|---|---|---|
| FND-01 | The stock record is unreliable and drives failures: count accuracy 80.3%, system overstates 12.6% of lines; stock not found at pick raises the odds of lateness 1.60× | Dataset, counts, interviews INT-02, survey S1 (9.7% agree), focus groups, storytelling | **H** | RC-01, BP-03, R1 |
| FND-02 | Release is manual and batch-timed; weekend-paid orders wait 56.2 h vs 18.4 h (d = 2.3) | Dataset H2, INT-01, protocol PA-1 | **H** | RC-02, BP-04 |
| FND-03 | Processing takes 29.6 h on average (median 17.5 h), not the asserted 24 h; only 14.8% of orders are released and processed within 4 h | Dataset KPI-03 | **M** | KPI-03 |
| FND-04 | Out-of-region delivery is the strongest lateness factor (OR 2.58); WH-02 is worse than WH-01 (26.9% vs 22.4% late) | Dataset only | **L** | R1, H1 |
| FND-05 | Even with release, stock, WH-02 and pick time all corrected, the model predicts 84.5% on-time; the 95% target needs carrier and promise changes | Regression (AUC 0.61), scenarios | **L** | KPI-04 target |
| FND-06 | Customer contacts are mostly avoidable: 60.9% concern late, wrong, missing or unavailable orders; 34.4% are "where is my order"; late/wrong orders contact 30.4% vs 3.7% | Dataset H8, interviews, activity sampling, survey | **H** | BP-08, R3 |
| FND-07 | Revenue leakage is AUD 636,398 a year on re-test, with 61.5% graded H/M | See §4 | **M** | `D01.03` |
| FND-08 | Approvals average 58.8 h (median 47.2 h); only 2.7% are within the 8 h target; expedited freight is more likely when approvals are slow (median 76.6 h vs 39.1 h) | Dataset KPI-06, H5, INT-03 | **M** | RC-04, L4 |
| FND-09 | Three steps have no single accountable owner: none for AS-02 (stock check) and AS-09 (refund decision), two for AS-08 (accepting a return) | RASCI, interviews, storytelling | **M** | RC-03 |
| FND-10 | Staff accept the aim (70.9% welcome one stock screen) but fear 2022, monitoring and lack of training time (6.8% have time to learn on shift) | Survey, FG, interviews | **M** | R4, BO-06 |
| FND-11 | Returns are handled three ways; skipped checks leak 6.55% vs 1.39%; return cycle 87.6 h | Dataset H6–H7, INT-04, FG-02, survey S7 | **H** | RC-05, L6 |
| FND-12 | 28.6% of warehouse and 41.4% of Customer Service time is avoidable work caused by missing shared information | Activity sampling, protocol, survey | **L** | L3 |

Note: FND-12 is Low because activity sampling is simulated, although it agrees with other lines.

## 3. KPI baselines: asserted versus measured

| KPI | Asserted | Measured | Verdict | Working baseline |
|---|---|---|---|---|
| KPI-01 Inventory accuracy | 82% | 80.3% | Consistent | 80.3% |
| KPI-02 Stockout rate | 15% | 14.4% | Consistent | 14.4% |
| KPI-03 Order processing (mean) | 24 h | 29.6 h | **Differs** | 29.6 h |
| KPI-04 On-time delivery | 76% | 75.2% | Consistent | 75.2% |
| KPI-05 Order error rate | 8% | 7.8% | Consistent | 7.8% |
| KPI-06 Purchase approval (mean) | 48 h | 58.8 h | **Differs** | 58.8 h |
| KPI-07 Customer satisfaction | 68% | 56.3% | **Differs** | 56.3% (respondents only) |
| KPI-08 First response (mean) | 12 h | 10.5 h | **Differs** (better) | 10.5 h (email 18.3, phone 2.7) |
| KPI-09, 10, 12, 13 | asserted | not measurable here | Stay asserted | unchanged |
| KPI-11 Return cycle (new) | none | 87.6 h | New | 87.6 h; proposed target 72 h |

These measured values become the **working baselines**. They remain "from synthetic data".

### Proposed KPI-04 target (for sponsor decision, not decided here)

| Step | On-time target |
|---|---|
| Baseline | 75.2% |
| Staged target at end of the project | 85% |
| Stretch, needing carrier and promise changes | 90% |
| Original ambition | 95% (not supported by evidence) |

## 4. Leakage re-test

| Line | Phase 01 | Re-tested | Grade | Basis |
|---|---|---|---|---|
| L1 Cancelled orders | 137,760 | 142,243 | M | Cancel rate measured 2.17%; unit costs assumed |
| L2 Order errors | 138,240 | 134,698 | M | Error rate 7.80%; AUD 9.60 unit cost assumed |
| L3 Manual re-keying | 171,000 | 152,555 | L | Simulated sampling; recoverable share assumed |
| L4 Expedited freight | 67,500 | 48,495 | M | Excess over fast approvals only |
| L5 Manual management packs | 47,856 | 47,856 | L | Not yet tested (label corrected to match D01.03) |
| L6 Returns leakage | 59,850 | 20,011 | M | Leak with and without check |
| L7 Agency staffing | 46,000 | 46,000 | H | Ledger and invoices |
| L8 Carrying cost of excess safety stock | 44,540 | 44,540 | L | Needs inventory value by SKU (label corrected to match D01.03) |
| **Total** | **712,746** | **636,398** | | **61.5% H/M, 38.5% L** |

L3, L5 and L8 are re-tested in Phase 05 before any business case relies on them.

## 5. Hypothesis disposition

| ID | Hypothesis | Disposition |
|---|---|---|
| H-01 (Phase 01) | Leakage is about AUD 713k | **Revised** to 636k; graded |
| H1 | WH-01 and WH-02 differ in lateness | Supported; small effect |
| H2 | Weekend orders wait longer | Supported; very large effect |
| H3 | Peak raises error rate | Supported; small |
| H4 | Stores less accurate than warehouses | Supported; small to moderate |
| H5 | Slow approval linked to expedited freight | Supported; moderate to large (association) |
| H6 | Returns without check leak more | Supported; moderate |
| H7 | Decision time differs by handler | Supported (63.1 / 90.6 / 136.7 h) |
| H8 | Failures drive contacts | Supported; large |
| H-09 | Some stock errors come from behaviour (unscanned returns) | **New**, to test in Phase 03 |

## 6. Assumptions tested

| ID | Assumption | Status |
|---|---|---|
| ASM-03 | Hourly POS export is feasible | **Open**: plausible, unproven (INT-07); action A-04 |
| ASM-07 | Self-reported digital confidence reflects capability | **Open**: survey cannot test it |
| ASM-08 | No store time in count week | **Held**; workshop used store management by video only |

## 7. RAID updates

| Type | Item | Update |
|---|---|---|
| Risk | RSK-12 Findings read as real-world evidence | Controlled by labels |
| Risk | RSK-13 Findings only reflect data construction | Controlled by D02.02 disclosure |
| Risk | RSK-14 Customer Service cannot spare time | Open |
| Risk | **RSK-15 (new)** 95% on-time target unreachable | Open; sponsor decision DEC-06 proposed |
| Risk | **RSK-16 (new)** Hourly stock export unproven | Open; owner IT Manager |
| Issue | ISS-01 (new) No accountable owner for three process steps | Open; to Phase 03 |
| Decision needed | DEC-06 Re-set KPI-04 target | Proposed |
| Dependency | Phase 03 to use FND-01, 02, 09, 11 | Open |

## 8. Impact on earlier documents

| Document | Impact |
|---|---|
| Charter (`D01.09`) | KPI-04 target and leakage figure to be amended after DEC-06 |
| Business case (`D01.03`) | Becomes a hypothesis set; leakage 636,398 with grades |
| Scope | No change; "behaviour" element of stock accuracy added to Phase 03 |
| Roadmap | No change in dates |

## 9. Hand-off

| To | What |
|---|---|
| Phase 03 (Process) | FND-01, 02, 09, 11, H-09; As-Is mapping of release, transfer, returns |
| Phase 04 (Requirements) | Role analysis, stock view, notification, returns rules |
| Phase 05 (Business case) | Leakage re-test, scenario recovery shares, L3/L5/L8 re-test |
| Phase 06 (Solution) | ASM-03 proof; integration feasibility |

## 10. What this investigation cannot say

- It cannot say any of this is true of a real retailer.
- Counterfactuals are associations; the regression explains little (pseudo R² 0.029).
- Carrier data, customer's own view and casual-staff voice are missing.
- Confidence "High" is in-case triangulation only.

> **Fictional case study.** Created with AI assistance for portfolio purposes.
