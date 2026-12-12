# D01.05 — SWOT ANALYSIS

`R360_P01_SWOT_v1.0`
**Date:** 14 July 2026 · **Evidence type:** Actual analysis (inputs from `D01.01`–`D01.04`) · **Owner:** Lead BA

> `[Applied knowledge: Ch 2 SWOT analysis · Ch 3 Problem identification]`

---

## 1. How to read this SWOT

Each item cites the evidence it rests on. Strengths and weaknesses are **internal** (Retail360 can change them); opportunities and threats are **external** (it can only respond). Items resting on management assertion are marked *(asserted)* and are tested in Phase 02.

---

## 2. The analysis

| | **Helpful** | **Harmful** |
|---|---|---|
| **Internal** | **Strengths** | **Weaknesses** |
| | S1. Revenue grew 20.6% in two years to AUD 24.0m (`D01.03` §2) | W1. Net profit before tax fell 55.4% while revenue rose; margin 4.7% to 1.8% (`D01.03` §2) |
| | S2. Gross margin of 41.0% is mid-range against peers, so pricing is not the problem (`D01.03` §7) | W2. No warehouse management system; stock lives in Excel and a nightly file (`D01.01` §5) |
| | S3. Sponsor and Product Owner are committed; the CEO supports (`D01.08`) | W3. Inventory days up 8.2 while stockouts reported at 15% (asserted) (`D01.03` §4) |
| | S4. Head office is aligned on the change (culture D1 4.1) (`D01.04`) | W4. Revenue per FTE flat for two years; head office headcount +46.2% (`D01.03` §3) |
| | S5. Staff already want better stock information (33 comments) and speak up safely (D5 3.36) (`D01.04`) | W5. Low change capacity (D7 2.30) and low trust in system data (D8 2.48); the 2022 upgrade is remembered (`D01.04`) |
| | S6. Fulfilment orders already generate 75% of revenue, so the processes being fixed are the ones that matter most (`D01.03` §3) | W6. Cash cover down to 20.3 days; the AUD 450,000 envelope is 34.4% of cash (`D01.03` §6) |
| | | W7. No role-based access or audit trail (`BP-07`) |
| **External** | **Opportunities** | **Threats** |
| | O1. Customers continue to shift to click and collect and home delivery; a reliable promise wins them | T1. Peak trading from 17 November to 31 January leaves a narrow window for any change |
| | O2. Peers show achievable benchmarks on error rate, delivery and inventory days (illustrative, `D01.03` §7) | T2. Online-only and national competitors offer faster, more reliable delivery (illustrative) |
| | O3. Commercial platforms (low-code, standard connectors) make a build within AUD 450,000 plausible | T3. Carrier and supplier cost increases erode margin further |
| | O4. A single customer record opens targeted marketing and better service | T4. Privacy and consumer-law exposure for a customer data estate that has no audit trail |
| | | T5. Bank covenant (debt to equity 0.60) limits further borrowing if the project overruns |

*T4 is a risk statement, not a legal opinion.*

---

## 3. TOWS: turning the grid into strategic options

| | **Opportunities** | **Threats** |
|---|---|---|
| **Strengths** | **SO — use strengths to take opportunities.** Build on the aligned head office and the staff appetite for stock visibility (S4, S5) to deliver a reliable stock promise across channels (O1) | **ST — use strengths to blunt threats.** Use sponsor commitment (S3) to hold a hard freeze on store-facing change in peak (T1) |
| **Weaknesses** | **WO — fix weaknesses to unlock opportunities.** Replace spreadsheet stock with a shared record (W2, W3) so the website can promise what stores can deliver (O1, O2) | **WT — minimise exposure.** Stage funding and releases (W6, T5); fix access control and audit trail early (W7, T4) |

---

## 4. What the SWOT tells the project

1. The case for action is **internal**: four of the seven weaknesses are about stock and process, not market conditions.
2. The biggest constraints are **change capacity and cash**, not technology.
3. Strengths exist where they matter most for a sponsor: leadership alignment and staff willingness to speak up.
4. The SWOT feeds `D01.06` (problem statement) and `D01.09` (charter risks and constraints).

> **Fictional case study.** All items are scenario-based; peer and market statements are illustrative.
