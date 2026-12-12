# D05.09 — BUSINESS RISK ANALYSIS

`R360_P05_BusinessRiskAnalysis_v1.0` · workbook: `R360_P05_RiskSimulation_v1.0.xlsx`
**Date:** 9 September 2026 · **Evidence type:** Actual for the matrix and SWIFT/bowtie (authored analysis); the Delphi panel is SIMULATED; Monte Carlo is calculation on assumed inputs · **Owner:** Lead BA

> `[Applied knowledge: Ch 15–16 Risk analysis matrix · SWIFT · Bowtie · Delphi technique · Monte Carlo (in D05.10)]`

---

## 1. Scope and method

Risks to **the decision** (which option, how much to release) and to **delivery and benefits** of the recommended staged route. The register carries the 17 risks already open (RSK-01 to RSK-17) and adds three from this phase (RSK-18 to RSK-20). Each risk has a likelihood (1 to 5) and impact (1 to 5); score = product; **High is 15 or more, Medium 9 to 14, Low 8 or less**. Four techniques are used because they find different things:

| Technique | Finds | Where |
|---|---|---|
| Risk analysis matrix | Ranking and residual risk | Section 2 and workbook |
| SWIFT (structured what-if) | Failures nobody listed | Section 3 |
| Bowtie | Causes, controls and consequences for the top risk | Section 4 |
| Delphi | A rough consensus on uncertain probabilities (simulated) | Section 5 |
| Monte Carlo | How uncertainty combines in the money | Section 6 and D05.10 |

## 2. Risk matrix result

| | Inherent | After treatment |
|---|---|---|
| High risks | **6**: RSK-01 (20), RSK-02 (16), RSK-18 (16), RSK-03 (15), RSK-04 (15), RSK-15 (15) | **0** |
| Mean score | 12.4 | 7.7 |
| Medium risks after treatment | | RSK-01 (12), RSK-02, RSK-05, RSK-06, RSK-10, RSK-11, RSK-14, RSK-18, RSK-20 (9 to 12) |

New risks:

| ID | Risk | L | I | Score | Treatment | Owner |
|---|---|---|---|---|---|---|
| RSK-18 | Business case rests on Low-graded and labour-time leakage (38.5% of the pool is Low) | 4 | 4 | 16 | Cashable adjustment (done); gate on measured recovery; no funding on L-graded lines alone | ST-03 |
| RSK-19 | No agreed owner or method for measuring benefits | 3 | 4 | 12 | Name owner per leakage line; monthly measure from the KPI dataset | ST-05 |
| RSK-20 | Policy-only changes (OPT-01) lapse without system enforcement | 4 | 3 | 12 | Weekly check by site; process owner named (D03.13) | ST-08 |

Residual scores are the author's estimate of the effect of the stated treatments, not a measurement. Residual Medium risks (RSK-01 at 12) remain the main watch items.

## 3. SWIFT: structured what-if

| # | What if... | Cause | Consequence | Existing control | Further action |
|---|---|---|---|---|---|
| S1 | The POS cannot export hourly | ASM-03 false; legacy POS | OPT-02 benefit falls to about break-even (NPV AUD 722) | IT spike planned | Prove before build; fallback of twice-daily export and a smaller scope |
| S2 | Staff keep their private sheets | Distrust of record (2.48) | Shared record never becomes the truth | Co-design | Retire private sheets by site; count variance report |
| S3 | A site skips counts in peak | Capacity for change 2.30 | Accuracy gain not realised | None | Counts scheduled outside peak; owner check |
| S4 | A refund is paid without the check "just this once" | Time pressure | Leak 6.55% vs 1.39% returns | Policy | System block in OPT-02; weekly exception report |
| S5 | The approver is away | Single approver at COO or CFO tier | Approval delay continues; freight expedited | None | Named delegate and clock (IMP) |
| S6 | Benefit owners disagree with the numbers | Baselines were asserted before Phase 02 | Benefits not accepted | Phase 02 re-measure | Owner sign-off per line (RSK-19) |
| S7 | The pilot slips into the freeze | Delay in build | No pilot until Feb | Gate rule | Pilot date fixed after 1 Feb; OPT-01 does not depend on build |
| S8 | A key person leaves (Warehouse Manager or IT Manager) | Concentration (RSK-11, RSK-17) | Knowledge and ownership lost | Deputies | Document routines; cross-train |
| S9 | Customer data leaks through a shared sheet | Personal data in spreadsheets | Privacy breach | Access rules to be defined | Keep customer data out of the shared stock sheet; role-based access in a platform |
| S10 | The scoped platform is bought anyway on strategic grounds | Vendor push or momentum | NPV about −AUD 247,000 over 3 years; cash cover falls | This analysis | Gate G2 decision record; require measured recovery first |

## 4. Bowtie: failure to adopt the new way of working (RSK-01)

```mermaid
flowchart LR
    C1[Cause: 2022 upgrade memory] --> P1{{Preventive: co-design and champions}}
    C2[Cause: capacity for change 2.30] --> P2{{Preventive: paid-hours training and relief cover}}
    C3[Cause: distrust of stock data] --> P3{{Preventive: fix and count the record first}}
    P1 --> TOP((TOP EVENT: staff do not adopt))
    P2 --> TOP
    P3 --> TOP
    TOP --> M1{{Mitigating: adoption measured weekly KPI-10}}
    TOP --> M2{{Mitigating: owner escalation and Steering review}}
    TOP --> M3{{Mitigating: stage gate stops further spend}}
    M1 --> K1[Consequence: leakage not recovered]
    M2 --> K2[Consequence: double running of old and new ways]
    M3 --> K3[Consequence: money spent without benefit]
```

**Reading the bowtie.** Three preventive controls and three mitigating ones; the weakest is the third preventive (data trust), because no one yet owns the clean-up. The stage gate is the final backstop: it limits the loss to the stage already released.

## 5. Delphi (simulated panel)

A role-played panel of six (IT Manager, Solution Architect, Warehouse Manager, Procurement Manager, Customer Service Manager, CFO delegate) gave two rounds of estimates. Numbers are authored for the case study and are **not evidence**.

| Question | Round 1 median (spread) | Round 2 median (spread) | Model assumption |
|---|---|---|---|
| Probability the hourly stock export works | 0.675 (0.125) | 0.675 (0.050) | 0.70 |
| OPT-02 likely recovery share | 0.225 (0.125) | 0.225 (0.050) | 0.25 |

The panel converged (spread cut from 0.125 to 0.050) and sits slightly below the assumptions. Using the panel medians in the model, OPT-02 3-year NPV falls from AUD 74,467 to AUD 60,377: lower, still positive. Treated as a sensitivity only.

## 6. Monte Carlo summary

10,000 trials, seed 360, six uncertain inputs (D05.10). Probability that 3-year NPV is positive: **OPT-01 100%, OPT-02 65%, OPT-03 0.2%, OPT-04 0%**; over 5 years OPT-02 rises to 89% and OPT-03 to 14.5%. Probability that OPT-02 loses more than AUD 50,000 over 3 years: 13.8%. Strongest drivers for OPT-02: recovery share and whether the stock export works; for OPT-03: cost overrun.

## 7. Risk appetite and early-warning indicators

| Position | Proposed rule |
|---|---|
| Appetite | Low for cash risk (20.3 days cover): no commitment above AUD 140,000 until measured recovery is shown |
| Indicator 1 | Count accuracy at pilot sites above 85% within 8 weeks (baseline 80.3%) |
| Indicator 2 | Weekly return-check rate above 90% (baseline 68.8%) |
| Indicator 3 | Share of orders released within 4 h rising from 14.8% |
| Indicator 4 | Hourly export proven by IT before any OPT-02 build spend |
| Indicator 5 | Adoption (KPI-10) above 70% of in-scope users by week 12 of pilot |

Thresholds are proposals for Steering to accept.

## 8. Limits

Likelihood and impact scores are judgement; residual scores assume the treatments work. The Delphi panel is role-played. Monte Carlo inherits all the assumptions in D05.07.

> **Fictional case study.**
