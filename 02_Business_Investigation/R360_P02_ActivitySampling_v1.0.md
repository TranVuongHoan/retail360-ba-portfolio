# D02.05 — ACTIVITY SAMPLING REPORT

`R360_P02_ActivitySampling_v1.0` · data: `data/activity_sampling_observations.csv`
**Date:** 31 July 2026 · **Evidence type:** SIMULATED (780 invented observations) · **Owner:** Lead BA

> `[Applied knowledge: Ch 4–9 Activity sampling (work sampling), confidence intervals for proportions]`

> **Read this first.** No one was observed. The observations were generated from stated probabilities to demonstrate design, analysis and reporting. Treat every share below as an example of method.

---

## 1. Why sample instead of ask

Interviews tell us what people think they do. Activity sampling records what a person is doing at randomly chosen moments, so the share of observations in a category estimates the share of working time. It is the tool for finding hidden, avoidable work that nobody mentions because it feels normal.

## 2. Design

| Item | Warehouse | Customer Service |
|---|---|---|
| People | 26 (WH-01 16, WH-02 10); 22 FTE assumed | 14; 12 FTE assumed |
| Observations | 420 | 360 |
| Period | 10 working days, 20 to 31 July 2026 | Same |
| Sampling | Random moments, stratified by day, shift slot and site | Random moments, stratified by day and slot |
| Recording | Observer notes the activity at the instant of the visit, never "what were you just doing" | Same |

**Sample size.** To estimate a share of about 10% within ±3 points at 95% confidence needs n ≈ 1.96² × 0.10 × 0.90 ÷ 0.03² = 384. 420 and 360 observations give ±2.8 and ±3.1 points for a 10% share.

**Categories** were fixed before observing and tested on five pilot visits so every moment fits exactly one. Each is classed as value-adding, necessary non-value-adding, avoidable, or break.

## 3. Results

### 3.1 Warehouse (n = 420)

| Activity | Observations | Share | 95% CI | Class |
|---|---|---|---|---|
| Picking and packing | 146 | 34.8% | 30.4–39.4 | Value-adding |
| Receiving and putaway | 49 | 11.7% | 8.9–15.1 | Value-adding |
| Dispatch labelling and loading | 42 | 10.0% | 7.5–13.2 | Value-adding |
| Re-keying or reconciling orders in Excel | 34 | 8.1% | 5.9–11.1 | Avoidable |
| Waiting (release, transfer, approval) | 34 | 8.1% | 5.9–11.1 | Avoidable |
| Moving between locations | 33 | 7.9% | 5.6–10.8 | Necessary |
| Searching for stock or locations | 33 | 7.9% | 5.6–10.8 | Avoidable |
| Break or idle | 30 | 7.1% | 5.0–10.0 | Break |
| Chasing stock or release by phone or email | 19 | 4.5% | 2.9–7.0 | Avoidable |

| Class | Share | 95% CI |
|---|---|---|
| Value-adding | 56.4% | 51.6–61.1 |
| **Avoidable** | **28.6%** | 24.5–33.1 |
| Necessary non-value-adding | 7.9% | 5.6–10.8 |
| Break | 7.1% | 5.0–10.0 |

**Site difference.** Waiting plus chasing is 7.4% of observations at WH-01 and 17.4% at WH-02 (chi-square p = 0.003). The smaller team has to chase more and waits longer. This agrees in direction with the late-delivery difference between sites in `D02.04` (H1).

### 3.2 Customer Service (n = 360)

| Activity | Observations | Share | 95% CI | Class |
|---|---|---|---|---|
| Answering customers | 110 | 30.6% | 26.0–35.5 | Value-adding |
| Looking up order status across systems | 55 | 15.3% | 11.9–19.4 | Avoidable |
| Processing returns and refunds | 48 | 13.3% | 10.2–17.2 | Value-adding |
| Chasing warehouse or store for an answer | 45 | 12.5% | 9.5–16.3 | Avoidable |
| Re-keying or copying between systems | 37 | 10.3% | 7.5–13.8 | Avoidable |
| Reporting and admin | 29 | 8.1% | 5.7–11.3 | Necessary |
| Break or idle | 24 | 6.7% | 4.5–9.7 | Break |
| Waiting for reply or approval | 12 | 3.3% | 1.9–5.7 | Avoidable |

| Class | Share | 95% CI |
|---|---|---|
| Value-adding | 43.9% | 38.9–49.1 |
| **Avoidable** | **41.4%** | 36.4–46.5 |
| Necessary non-value-adding | 8.1% | 5.7–11.3 |
| Break | 6.7% | 4.5–9.7 |

Almost as much Customer Service time goes on avoidable work (41.4%) as on value-adding work (43.9%). The avoidable categories are all forms of **compensating for a missing shared record**: looking up, copying, chasing.

## 4. Converting shares into hours (testing leakage line L3)

| Step | Value |
|---|---|
| Re-keying share, warehouse | 8.1% of 22 FTE |
| Re-keying share, Customer Service | 10.3% of 12 FTE |
| Order-status lookups, Customer Service (half assumed removable with one record) | 15.3% × 50% of 12 FTE |
| Paid hours per FTE per year (assumption) | 1,700 |
| **Annual hours** | **6,691** (= 2.23 minutes per order) |
| Share judged recoverable (assumption) | 60% |
| Loaded rate | AUD 38 an hour |
| **L3 revised** | **AUD 152,555** (Phase 01: 171,000) |

The Phase 01 estimate of 1.5 minutes an order is replaced by 2.23, but the recoverable share and FTE hours are assumptions, and the observations are simulated. L3 therefore stays graded **L**.

## 5. Limits

| Limit | Effect |
|---|---|
| Simulated | Method only |
| Small teams | A few staff dominate; individual patterns cannot be separated |
| Observer effect | Staff behave differently when watched; mitigated by random visits and advance notice |
| Categories were fixed in advance | New activity types may be missed; "other" was available |
| Hours conversion rests on assumed FTE and hours | Sensitivity: ±10 FTE-hours shifts L3 by about ±AUD 15,000 |

## 6. Hand-off

| To | What |
|---|---|
| `D02.18` | Avoidable time: warehouse 28.6%, Customer Service 41.4%; L3 revised |
| `D03` | The four avoidable activities to model in As-Is |
| `D05` | Time released is **time, not cash**: it is redeployed unless the business case says otherwise |

> **Fictional case study.**
