# D03.09 — SERVICE BLUEPRINT: BUYING AND RETURNING

`R360_P03_ServiceBlueprint_v1.0`
**Date:** 25 August 2026 · **Evidence type:** Actual (analysis); customer actions inferred, not interviewed (ST-18 not interviewed) · **Owner:** Lead BA

> `[Applied knowledge: Ch 11 Service blueprint · Frontstage and backstage · Line of visibility · Moments of truth]`

> **Read this first.** No customers were interviewed, so customer actions and feelings are **inferred** from contacts, the satisfaction score (KPI-07 56.3% among respondents) and the storytelling case. The staff-side rows rest on Phase 02 evidence.

---

## 1. How a service blueprint is read

| Layer | Meaning |
|---|---|
| Customer actions | What the customer does |
| Frontstage | What the customer sees or hears from staff and channels |
| *Line of visibility* | Below it the customer cannot see the work |
| Backstage | Staff work the customer does not see |
| Support processes and systems | Systems and rules behind it |
| Evidence and pain points | What the customer is shown; where it fails |

## 2. Journey A: online purchase (home delivery)

| Stage | Customer action | Frontstage | Backstage | Support | Pain point (Phase 02) | To-Be |
|---|---|---|---|---|---|---|
| 1 Browse | Looks for an item | Website shows "in stock" | None | Nightly stock file | Stock up to 24 h stale; stock not found at pick for 8.1% of orders | Stock reserved at payment |
| 2 Pay | Pays | Confirmation | Order exported at next batch | CSV export | Orders after the batch wait; weekends 56.2 h | Event release, 7 days |
| 3 Wait | Waits for dispatch | Nothing (no status) | Pick; search; email transfer | Excel sheets | Customer not told of shortfall (STO-02) | Shortfall notice with date |
| 4 Receive | Receives parcel | Courier delivery | Dispatch and carrier handover | Carrier portal | 24.8% late; 7.8% error | Tracking visible; exception raised |
| 5 Get help | Contacts Customer Service | Agent replies after 10.5 h on average (email 18.3 h) | Agent checks three systems and rings warehouse | Web platform, warehouse sheet | 34.4% of contacts are "where is my order" | One order view; status page |

## 3. Journey B: return and refund

| Stage | Customer action | Frontstage | Backstage | Support | Pain point | To-Be |
|---|---|---|---|---|---|---|
| 1 Decide | Decides to return | Policy page (differs from store practice) | None | None | Three rules; S7 only 13.6% agree returns are consistent | One standard policy |
| 2 Request | Contacts store or Customer Service | Different answer by channel | Agent verifies order | Payment portal | Check optional; from memory | Single form with embedded check |
| 3 Send back | Returns item | Label or counter | Warehouse waits for item then checks | Spreadsheet note | Warehouse handler 136.7 h | Rule-based decision before item arrives where safe |
| 4 Refund | Waits for refund | Refund notice | Refund keyed twice | Portal plus spreadsheet | Cycle 87.6 h; leak 6.55% when check skipped | 72 h target; refund on rule |
| 5 Close | Done or complains | | Stock adjusted late or never | Stock record | Unscanned returns (H-09) | Stock adjusts at close |

## 4. Moments of truth

| Moment | Why it decides the relationship | Today |
|---|---|---|
| "The site said it was in stock" | Broken promise at purchase | 8.1% of orders hit a stock issue |
| "Where is my order?" | First contact is usually already a failure | 34.4% of contacts |
| "I received the wrong item" | Direct cost and loss of trust | 19.3% of contacts; 7.8% error |
| "How long for my refund?" | Money owed | 87.6 h mean |

## 5. Fail points ranked by customer impact (inferred)

| Rank | Fail point | Basis |
|---|---|---|
| 1 | Customer not told of a shortfall or delay | STO-02; contact volume |
| 2 | Stale stock promise | Cancellations 2.17%; stock issue 8.1% |
| 3 | Inconsistent returns | Survey S7; H7 |
| 4 | Slow first response by email | 18.3 h vs phone 2.7 h |

## 6. Design implications

- Notification is a requirement area of its own (feeds Phase 06).
- The chatbot handles status questions only, with an agent handover (M-05).
- A status page is cheaper than a chatbot and addresses 34.4% of contacts; whether it is enough is tested in Phase 05.

> **Fictional case study.**
