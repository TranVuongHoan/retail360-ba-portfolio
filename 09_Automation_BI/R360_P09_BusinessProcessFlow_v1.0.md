# D09.06 — Business Process Flow

`R360_P09_BusinessProcessFlow_v1.0`
**Date:** 13 November 2026 · **Evidence type:** Design-only; stage timings are Actual on synthetic data · **Owner:** Lead BA

> `[Applied knowledge: Ch 44 Business Process Flow · BPF designer · stages and steps · conditions and branching · validate, save, activate · BPF security]`

---

> The order process flow shows people which stage an order is in and what must be true to move on. It is a guide on the order form in the model-driven app (D08.10), not a second set of rules: the rules stay in the tables (RULE-22) and in flows F-04, F-05 and F-06. Diagram: `R360_P09_BusinessProcessFlow_v1.0.svg`.

![Order status moves](R360_P09_BusinessProcessFlow_v1.0.svg)

## 1. Stages, steps and conditions

| Stage | Required steps (cannot move on until set) | Moves to | Condition |
|---|---|---|---|
| 1 Paid | Payment time; known category (RULE-16) | Release | Payment confirmed |
| 2 Release | Available stock for every line (RULE-01); released by the supervisor team (BR-DV-11) | Pick | Release time written; a weekend order is released by the on-duty supervisor within 12 hours (RULE-02) |
| 3 Pick | All lines picked or an exception raised (RULE-03) | Hand over | If a line is short: branch to Exception |
| 3a Exception | Reason; customer notified once (RULE-04); resolution chosen | Release or Cancelled | Close is blocked until a notification row exists (F-06) |
| 4 Hand over | Channel decides: **home or store-assisted** dispatch time and carrier; **click and collect** ready time | Close | Branch on channel |
| 5 Close | Delivery time for home delivery (RULE-17) or collection | Delivered | Delivered needs a time |

**Branching:** the stage after Pick depends on the channel (a condition on `channel`); the Exception stage is a side branch that returns to Release or ends in Cancelled. A BPF cannot loop forever: after three returns to Release the form asks the supervisor to review.

## 2. Stage clocks as measured (FY2026, synthetic)

| Stage gap | Mean hours | Orders | Comment |
|---|---|---|---|
| Paid to release | 29.6 | 180,000 | Target 4 hours (KPI-03); pulled up by weekends |
| Release to dispatch | 19.8 | 175,738 | All channels with both times recorded |
| Dispatch to delivered (home and store-assisted) | 79.1 | 134,168 | 4,370 home or store-assisted orders have no delivery time in the data |
| Release to ready (click and collect) | 19.6 | 41,462 | Stage 4 for collect orders |

The clocks let the BPF show an amber banner when a stage runs past its target. Targets other than the 4-hour release are not agreed; the amber thresholds are left empty in the design until Operations sets them. The cleaned data has 0 orders with dispatch before release (D02.03 set those dispatch times to missing); the BPF would refuse that move (RULE-22).

## 3. Security

- The BPF respects table privileges (D08.07): a user who cannot write the order cannot advance the stage; the executive viewer sees no BPF.
- The Release stage action is shown only to SR-04; others see it read-only.
- A BPF instance row is a normal table row; it holds no customer data.

## 4. Build notes

Validate (each stage has one step with a required field, no stage unreachable), save, then activate in DEV; export in the managed solution with the order form. Conditions are written in the designer (no code). A BPF adds one row per order, so it adds to capacity (ISS-17); the BPF is the first thing to drop if capacity is short, because the status column already shows the stage.

## 5. Limits

- Not built in a BPF designer; Phase 08's order form is an HTML mock-up.
- Weekend and holiday logic is in the flows, not the BPF.
- Stage timings are of synthetic data and describe the old way of working.


---
> **Fictional case study.** Retail360 is an invented retailer. All figures are synthetic; meetings, walkthroughs and sign-offs are simulated or role-played. AI use: see README, “How AI was used”.
