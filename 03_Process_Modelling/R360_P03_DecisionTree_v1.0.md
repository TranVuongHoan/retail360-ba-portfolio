# D03.10 — DECISION TREE: HOW MUCH TO AUTOMATE

`R360_P03_DecisionTree_v1.0` · workbook: `R360_P03_DecisionTree_v1.0.xlsx`
**Date:** 25 August 2026 · **Evidence type:** Actual calculation on **assumed** inputs (Design-only inputs) · **Owner:** Lead BA

> `[Applied knowledge: Ch 12 Decision tree · Expected value · Chance and decision nodes · Sensitivity]`

> **Read this first.** Costs, recovery shares and probabilities are the author's assumptions, not evidence. The leakage pool is the Phase 02 re-test of AUD 636,398, of which 38.5% is graded Low. This tree is a structured question for the Phase 05 business case, not an answer.

---

## 1. The decision

Which level of automation should the project pursue to recover value from the leakage pool, given a cash constraint (cover 20.3 days), a staged-funding rule (DEC-02), a peak freeze (DEC-03) and an unproven hourly export (ASM-03)?

## 2. Options

| ID | Option | Cost (AUD, assumed) | Before freeze? |
|---|---|---|---|
| OPT-01 | Policy and standards only (IMP-01 to IMP-08) | 20,000 | Yes |
| OPT-02 | Light automation on existing systems (flows, shared stock sheet) | 120,000 | Yes |
| OPT-03 | Integrated modules M-01 to M-08 as scoped | 450,000 | No (go-live after the freeze) |
| OPT-04 | Buy a packaged order and warehouse system | 900,000 | No |

OPT-03 is the Charter scope and uses the full AUD 450,000. OPT-04 is included so the tree shows what a bigger spend would need to deliver.

## 3. The tree

```mermaid
flowchart LR
    D{{"Decision: level of automation"}}
    D --> O1["OPT-01 Policy only<br/>cost 20k"]
    D --> O2["OPT-02 Light automation<br/>cost 120k"]
    D --> O3["OPT-03 Integrated modules<br/>cost 450k"]
    D --> O4["OPT-04 Packaged system<br/>cost 900k"]
    O1 --> S1(("Scenario<br/>worst .25 / likely .50 / best .25"))
    O2 --> A2(("ASM-03<br/>holds .70"))
    O3 --> A3(("ASM-03<br/>holds .70"))
    O4 --> A4(("ASM-03<br/>holds .70"))
    A2 --> S2(("Scenario"))
    A3 --> S3(("Scenario"))
    A4 --> S4(("Scenario"))
    S1 --> R1["Recovery share<br/>5% / 12% / 20%"]
    S2 --> R2["10% / 25% / 40%<br/>x 0.6 if ASM-03 fails"]
    S3 --> R3["15% / 40% / 65%<br/>x 0.6 if ASM-03 fails"]
    S4 --> R4["20% / 50% / 75%<br/>x 0.6 if ASM-03 fails"]
    R1 --> V1["Net 175k"]
    R2 --> V2["Net 230k"]
    R3 --> V3["Net 110k"]
    R4 --> V4["Net -217k"]
```

## 4. Results (full leakage pool, 2.5 effective years)

| Option | Expected recovery share | Expected annual recovery | Net after cost | Rank |
|---|---|---|---|---|
| OPT-01 | 12.3% | AUD 77,959 | AUD 174,897 | 2 |
| OPT-02 | 25.0% (× 0.88 for ASM-03) | AUD 140,008 | **AUD 230,019** | **1** |
| OPT-03 | 40.0% (× 0.88) | AUD 224,012 | AUD 110,030 | 3 |
| OPT-04 | 48.8% (× 0.88) | AUD 273,015 | AUD −217,463 | 4 |

## 5. Sensitivity

| Case | OPT-01 | OPT-02 | OPT-03 | OPT-04 |
|---|---|---|---|---|
| Full pool | 174,897 | 230,019 | 110,030 | −217,463 |
| **Only High or Medium graded leakage** | 99,862 | 95,262 | **−105,581** | −480,240 |
| ASM-03 certain to hold | 174,897 | 277,749 | 186,398 | −124,390 |
| ASM-03 certain to fail | 174,897 | 118,649 | −68,161 | −434,634 |

To match OPT-02 on the full pool, OPT-03 would need an **expected recovery share of about 48.6%** instead of 40.0%.

## 6. What the tree says, and what it does not

1. **On these assumptions the cheapest levels win.** OPT-01 and OPT-02 return more net value than the scoped platform, mainly because they cost far less and the platform recovers only about 1.6× as much as light automation.
2. **The platform's case rests on the Low-graded part of the pool.** On High and Medium leakage alone, OPT-03 does not repay its cost over the horizon.
3. **OPT-01 is a no-regret first step**: it is cheap, it finishes before the freeze, it is independent of ASM-03, and it **measures what policy alone achieves**, which sharpens every later estimate.
4. **The tree does not value** cash released from lower stock (H-01, about AUD 318,000), avoided lost sales from stockouts, scalability, audit and access control (M-07), or reduced risk. These may favour OPT-03 but are not yet measured.
5. **It does not choose.** Phase 05 must replace each assumption with a sourced estimate and decide.

## 7. Implications for the project

| Implication | Where it goes |
|---|---|
| The Charter scope (OPT-03) is **not yet shown to be the best option** | Phase 05 business case; Gate G2 28 Aug |
| Run OPT-01 first; decide on OPT-02 or OPT-03 from measured results | `D03.11` quick wins |
| Re-test low-graded leakage lines L3, L5, L8 before any benefit is claimed | Action A-02 |
| ASM-03 proof is on the critical path for OPT-02 and OPT-03 | RSK-16 |
| Consider a staged OPT-02 → OPT-03 path funded by DEC-02's three stages | Phase 05 option set |

## 8. Limits

Every input is an assumption; the three-scenario recovery shares are the same set used in `D02.12` scaled by option, not measured per option; costs exclude run costs and change management; the horizon is three years and undiscounted (Phase 05 applies discounting).

> **Fictional case study.**
