# D05.03 — McKINSEY 7S ASSESSMENT

`R360_P05_McKinsey7SAssessment_v1.0`
**Date:** 4 September 2026 · **Evidence type:** Actual (framework applied to case evidence); ratings are the author's judgement · **Owner:** Lead BA

> `[Applied knowledge: Ch 15–16 McKinsey 7S · Hard and soft elements · Alignment · Shared values at the centre]`

---

## 1. Assessment

Alignment rating: 1 = misaligned with the strategy, 5 = well aligned.

| S | Type | Current state (evidence) | Needed for the strategy | Align | Gap action |
|---|---|---|---|---|---|
| **Strategy** | Hard | Grow omnichannel and restore margin; revenue AUD 24.0 m, gross margin 41.0% (down from 42.5%), profit before tax AUD 420,000 | A strategy that names fulfilment reliability as the margin lever | 4 | Make BO-01 to BO-06 the operating priorities; stage targets |
| **Structure** | Hard | 12 stores, 2 warehouses, Customer Service, head office; no process owners; Warehouse Manager would hold four processes | Process ownership across units | 2 | Named owners and deputies (D03.13; DEC-07) |
| **Systems** | Hard | Excel stock sheets, POS file overnight, carrier portal, email approvals, slips | One stock record, workflow, audit trail | 1 | Phased: policy, then light automation, then integration |
| **Shared values** | Soft | Service pride is strong in stores; appetite for one standard way 2.57; trust in data 2.48 | "One way, one number" | 2 | Visible early wins; co-design; show the data was fixed |
| **Skills** | Soft | Digital confidence 3.14 self-reported (unverified); strong tacit knowledge of workarounds | Skills for new tools and for counting discipline | 3 | Paid-hours training; observed check of ASM-07 |
| **Staff** | Soft | 180 people, 121 FTE; payroll up 27.2% in two years while orders grew 28.6%; Customer Service overtime 520 h | Capacity to change without service loss | 2 | Relief cover; protect Customer Service (capacity 1.80) |
| **Style** | Soft | Head office leadership alignment 4.1, stores 3.3, Customer Service 3.2; a sponsor who is also COO | Leaders who show the standard and listen to stores | 3 | Steering visits to stores; store champions |

Average alignment: (4+2+1+2+3+2+3)/7 = **2.4**.

## 2. Reading the model

```mermaid
flowchart TB
    VAL((Shared values<br/>align 2))
    STR[Strategy<br/>4] --- VAL
    STC[Structure<br/>2] --- VAL
    SYS[Systems<br/>1] --- VAL
    SKL[Skills<br/>3] --- VAL
    STF[Staff<br/>2] --- VAL
    STY[Style<br/>3] --- VAL
    STR --- STC --- SYS
    SKL --- STF --- STY
    classDef bad fill:#f8cbad,stroke:#c00
    classDef mid fill:#ffe699,stroke:#a60
    classDef ok fill:#c6e0b4,stroke:#4a7
    class SYS,STC,STF,VAL bad
    class SKL,STY mid
    class STR ok
```

## 3. Findings

1. **The strategy is the best-aligned element (4); the systems that carry it are the worst (1).** The shortfall is in execution, not direction.
2. **Hard elements can be changed on paper; soft elements take longer.** Structure and systems have plans (D03.13, D04.x). Shared values and staff capacity have only a mitigation (RSK-01, RSK-10).
3. **Changing Systems alone moves one S from 1 to perhaps 4 and leaves Shared values at 2.** That is the pattern of the 2022 upgrade. The assessment supports changing Structure and Shared values (owners, standards, visible results) *before or with* Systems.

## 4. Implications for the options

| Option | Systems | Structure | Shared values | Staff |
|---|---|---|---|---|
| OPT-01 | unchanged | improves (owners) | improves (one standard) | small load |
| OPT-02 | improves moderately | improves | improves if co-designed | moderate load |
| OPT-03 | improves strongly | improves | **at risk** | **heavy load** at capacity 2.30 |
| OPT-04 | improves strongly | may conflict with store ways | at risk | heavy load |

## 5. Limits

Ratings are judgement. Several soft-S facts come from a simulated pulse survey (`D01.04`). The 7S model says what must fit; it does not say how much each misfit costs, which is why it feeds the risk analysis (`D05.09`) and not the financial model.

> **Fictional case study.**
