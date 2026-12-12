# D02.17 — FISHBONE AND FIVE WHYS

`R360_P02_FishboneFiveWhys_v1.0`
**Date:** 12 August 2026 · **Evidence type:** Actual (analysis); workshop contributions Simulated · **Owner:** Lead BA

> `[Applied knowledge: Ch 4–9 Ishikawa (fishbone) diagram · Five Whys · Root-cause analysis]`

---

## 1. Problem statement

**Late, wrong or cancelled orders: 24.8% late, 7.8% error, 2.2% cancelled; 60.9% of customer contacts concern them.**

## 2. Fishbone (cause and effect)

Categories follow the common six: People, Process, Technology, Data, Policy, Environment.

```mermaid
flowchart LR
    subgraph P["People"]
      P1["WH-02 smaller team"]
      P2["Chasing instead of doing"]
    end
    subgraph R["Process"]
      R1["Manual twice-daily release"]
      R2["Weekend orders wait"]
      R3["Transfers by email"]
    end
    subgraph T["Technology"]
      T1["Nightly stock file"]
      T2["Systems not integrated"]
    end
    subgraph D["Data"]
      D1["Stock record wrong"]
      D2["Putaway not at location level"]
    end
    subgraph L["Policy"]
      L1["Approvals by value only"]
      L2["Returns rules differ by unit"]
    end
    subgraph E["Environment"]
      E1["Peak demand"]
      E2["Carrier and distance"]
    end
    P1 --> X
    P2 --> X
    R1 --> X
    R2 --> X
    R3 --> X
    T1 --> X
    T2 --> X
    D1 --> X
    D2 --> X
    L1 --> X
    L2 --> X
    E1 --> X
    E2 --> X
    X["Late, wrong or cancelled orders"]
```

## 3. Five Whys on the three largest effects

### 3.1 Orders are late (24.8%)

| Why | Answer | Evidence |
|---|---|---|
| 1. Why late? | Time from payment to dispatch is long (mean processing 29.6 h) | KPI-03 |
| 2. Why long? | Orders wait for release and then for pick | Release delay OR 1.009 per hour |
| 3. Why wait for release? | Release is manual, twice a day, weekdays only | INT-01, PA-1 |
| 4. Why manual? | The platform cannot send orders to the warehouse | PA-1 step 1; D01.01 |
| 5. Why not integrated? | No integration was funded or owned; nobody is accountable for the flow from payment to resolution | RASCI AS-02, AS-09 |
| **Root cause** | **RC-02** manual release; **RC-03** no end-to-end owner | |

### 3.2 Stock not found at pick (8.1% of orders)

| Why | Answer | Evidence |
|---|---|---|
| 1. Why not found? | The system quantity is higher than the shelf | System overstates 12.6% of lines |
| 2. Why? | Sales, returns and transfers are not recorded promptly | PA-1 step 6 |
| 3. Why not? | POS sends a nightly file; returns are not scanned back; putaway is not at location level | INT-05, FG-05 |
| 4. Why nightly? | Hourly export was never run in trading hours; vendor nervous | INT-07 |
| 5. Why never tried? | No owner for stock accuracy end to end; risk-averse after 2022 | RASCI, culture |
| **Root cause** | **RC-01** stock record is a nightly snapshot and not trusted (partly behaviour, partly technology) | |

### 3.3 Returns take 87.6 hours and leak

| Why | Answer | Evidence |
|---|---|---|
| 1. Why slow? | Decision waits for the item or a check | Handler gap H7 |
| 2. Why different by unit? | Three units apply three rules | INT-04 |
| 3. Why three rules? | Policy was set per unit; no central standard | `D01.02` |
| 4. Why leakage? | Checks are optional and from memory | PA-2 step 6; H6 6.55% vs 1.39% |
| 5. Why optional? | No system step enforces them | |
| **Root cause** | **RC-05** returns rules differ and are not embedded | |

## 4. Root-cause register

| ID | Root cause | Rank (vote) | Evidence strength | Links |
|---|---|---|---|---|
| RC-01 | Stock record is a nightly snapshot and not trusted | 1 | Strong: data, counts, 4 methods | R1, L1, L2, L8 |
| RC-02 | Orders released by hand in two daily batches | 2 | Strong | R2, H2 |
| RC-03 | No single owner of the order-to-resolution flow | 3 | Medium: RASCI, interviews | R2, BP-08 |
| RC-04 | Approval limits by value, no fast lane | 4 | Medium: H5 association only | L4 |
| RC-05 | Returns rules differ and are not embedded | 5 | Strong: H6, H7 | L6 |
| RC-06 | WH-02 under-resourced against volume | 6 | Medium: H1 effect small | L5 |

**Limit.** Fishbone and Five Whys structure the thinking; they do not prove cause. Each root cause has been tied to measured data where possible, and RC-04 stays an association until process mapping separates information-wait from approver-wait.

> **Fictional case study.**
