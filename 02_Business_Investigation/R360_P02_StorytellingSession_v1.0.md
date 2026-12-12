# D02.09 — STORYTELLING SESSION REPORT: ONE ORDER THAT FAILED

`R360_P02_StorytellingSession_v1.0`
**Date:** 6 August 2026 · **Evidence type:** SIMULATED narration of a real row of the synthetic dataset · **Owner:** Lead BA

> `[Applied knowledge: Ch 4–9 Storytelling session · Story mapping · Active listening]`

> **Read this first.** The order is a real row in the synthetic dataset (`SO-070913`), so every timestamp is the dataset's. The people, their words and the customer are invented. One failed order cannot show how typical the failure is: the statistics do that (`D02.04`).

---

## 1. Why one story

Averages show that something is wrong; a story shows how a person experiences it and how many hand-offs they travel through. The session asks the people who touched an order to reconstruct it together, in order, without blame.

## 2. Participants (role-played)

Customer Service Manager, a Customer Service agent, the WH-02 supervisor, a Marion store staff member (who sees returns), the Omnichannel product owner. Facilitated by the Lead BA with a wall timeline. 90 minutes. Rule: describe what happened and what you knew then, not who was at fault.

## 3. The order

| Field | Value |
|---|---|
| Order | SO-070913, online home delivery, Victoria |
| Basket | 3 lines, Home and Lifestyle, AUD 165.04 |
| Period | Promotion week, inside the freeze window |
| Fulfilled from | WH-02 (Truganina) |

## 4. The timeline

| When | What happened | Who touched it |
|---|---|---|
| Tue 25 Nov 2025, 11:41 | Customer places the order; the site shows all three items in stock | Website |
| 11:43 | Payment confirmed | Payment gateway |
| 14:07 | Released to pick in the afternoon batch (2.4 hours after payment, better than the 29.6-hour average) | Warehouse supervisor |
| Tue to Thu | One item is not on the shelf at WH-02 although the sheet shows stock. A stock transfer from WH-01 is arranged by email; nobody tells the customer | Picker, supervisor, WH-01 |
| Thu 27 Nov, 10:12 | Dispatched, about **44 hours after release** | WH-02 |
| Mon 1 Dec | Promised delivery date passes | |
| Wed 3 Dec, 12:22 | Delivered **two days late**; one of the three items is missing | Carrier |
| Fri 5 Dec, 09:29 | Customer emails Customer Service; first response after **14.1 hours** | Customer Service |
| Fri 5 Dec | Agent rings WH-02, who ring WH-01; answer next day; resolved after 27.6 hours | Customer Service, warehouses |
| Fri 12 Dec, 23:35 | Customer requests a return of the incorrect item | Customer Service |
| Tue 16 Dec, 02:23 | Refund decided after 74.8 hours; the standard check was followed | Customer Service |

**Elapsed:** about 8 days from order to delivery of an incomplete order; about 21 days from order to a refund decision.

## 5. The story as told

> "I ordered three things for my sister's flat. The website said they were all there. I got a text to say it was on its way, then nothing. When it came, one piece was missing and I had been told nothing." — customer (invented)
>
> "I could see the transfer email, but not that it had held up an order. The system said we had four." — WH-02 supervisor (invented)
>
> "She emailed on Friday and I couldn't see where the order was. I had to ring Truganina." — agent (invented)

## 6. What the story map shows

| Observation | Count |
|---|---|
| People or systems that handled the order | 9 (website, gateway, release supervisor, picker, WH-01, carrier, agent, warehouse by phone, returns) |
| Hand-offs by email or phone | 5 |
| Moments the customer was told something | 2 (payment, dispatch text) |
| Moments the customer was **not** told, though the business knew | 2 (stock shortfall, transfer) |
| Records that disagreed | 1 (site and warehouse sheet said stock; shelf said none) |

### Where time went

Hands-on work on this order is probably well under an hour. Almost everything else is waiting: for the batch, for a transfer, for a carrier, for an answer. That is the pattern activity sampling found at a population level.

### Causal links drawn on the wall

```mermaid
flowchart LR
    A["Site shows stock<br/>(nightly file)"] --> B["Item not on shelf<br/>at pick"]
    B --> C["Transfer by email<br/>no status"]
    C --> D["Dispatch 44 h<br/>after release"]
    D --> E["Late delivery"]
    B --> F["Wrong or missing item"]
    E --> G["Customer contact"]
    F --> G
    G --> H["Agent chases by phone"]
    H --> I["Return and refund<br/>74.8 h"]
```

## 7. Findings

| ID | Finding | Connects to |
|---|---|---|
| STO-01 | The root of this failure is the stock record, not the people involved | R1; data (stock issue OR 1.60) |
| STO-02 | The customer was not told what the business knew | New requirement area for notifications |
| STO-03 | Customer Service cannot see order status and must chase | Activity sampling; BP-08 |
| STO-04 | The failure crossed four reporting lines with no single owner | `D01.02` §4; RASCI AS-02, AS-08, AS-09 |

## 8. Limits

One case; chosen because it failed, so it overstates the typical journey (the median order is not late); invented voices.

> **Fictional case study.**
