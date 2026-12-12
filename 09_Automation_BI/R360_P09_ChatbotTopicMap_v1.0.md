# D09.13 — Chatbot Topic Map

`R360_P09_ChatbotTopicMap_v1.0`
**Date:** 13 November 2026 · **Evidence type:** Design-only (deferred scope: OPT-03); volumes Actual on synthetic data · **Owner:** Lead BA

> `[Applied knowledge: Ch 48 Power Virtual Agents / Copilot Studio · topics and trigger phrases · natural language understanding · entities and variables]`

---

> **Scope status.** The chatbot is not in the staged route: CR-02 deferred it (EP-09, US-41, US-42; BR-12) and Phase 07 flagged the conflict with this phase's plan (ISS-13). This and the other three chatbot documents are therefore a **design for OPT-03 (Stage 2)**, produced so the learning and the decision are documented. **DEC-14 (proposed, for Steering): treat D09.13 to D09.16 as design only; build nothing before Stage 2 is funded.**

## 1. What customers contact us about (FY2026, synthetic)

| Contact reason | Contacts | Share | Linked to an order | Bot topic |
|---|---|---|---|---|
| Where is my order | 9,833 | 34% | 100% | T1 Where is my order (can resolve) |
| General enquiry | 10,023 | 35% | 10% | Out of scope (hand over) |
| Wrong or missing item | 5,517 | 19% | 100% | T4 Collect and hand over |
| Stock unavailable after payment | 2,085 | 7% | 100% | T2 Status and hand over |
| Return or refund | 1,154 | 4% | 100% | T3 Collect and hand over |

Total 28,612 contacts a year; email 12,694, phone 10,147, web chat 5,771. Mean first response is 18.3 h on email and 2.7 h on phone (KPI-08 baseline 10.5 h).

## 2. Topics

| ID | Topic | Trigger phrases (v2, 4 to 9 per topic) | Entities | What it does |
|---|---|---|---|---|
| T1 | Where is my order | where is my order; track my order; order status; has my order shipped; when will my parcel arrive; my delivery is late; check my delivery; where is my parcel; when does my delivery arrive; parcel tracking | OrderNumber | Order status lookup (web platform feed, INT-08) |
| T2 | Stock unavailable after payment | my order was cancelled because no stock; item out of stock after i paid; you cancelled my order; stock unavailable after payment; order cancelled no stock; refund for out of stock item; the product was not available; item was unavailable; stock was not available; refund because it was unavailable | OrderNumber | Order status lookup; then hand over |
| T3 | Return or refund | i want to return an item; how do i return; start a return; send it back for a refund; i need a refund; return my order; i would like to return something; i want my money back; start a refund; make a return; refund request | OrderNumber, ReturnReason | Collect details; hand over (return flow F-10 sits behind the agent) |
| T4 | Wrong or missing item | i got the wrong item; item missing from my order; wrong product delivered; my parcel arrived damaged; part of my order is missing; received something different; something is missing from my parcel; item arrived broken; one of my items is missing; delivered damaged; arrived broken | OrderNumber | Collect details; hand over |
| T5 | Talk to a person | talk to a person; speak to an agent; human please; i want to speak to someone; connect me to customer service; real person; agent; operator | - | Transfer to agent with context (system topic Escalate) |
| sys | Greeting | hi; hello; hey there; good morning; good afternoon; hey | - | Show the menu |
| sys | Goodbye | bye; goodbye; thanks that is all; no thanks; that is all | - | End the conversation |

System topics also in use: **Fallback** (after two misses go to an agent), **Escalate**, **Conversation start**, **On error**, **Multiple topics matched** (ask the customer to choose).

## 3. Entities and variables

| Name | Type | Rule |
|---|---|---|
| OrderNumber | Pattern entity | `SO-` followed by six digits; matched case-insensitively |
| ReturnReason | Closed list | faulty, wrong item, changed mind, late delivery, other (from the D02 reason list) |
| Var.OrderStatus | Text (from the order lookup) | One of PAID, RELEASED, PICKED, DISPATCHED, READY, DELIVERED, CANCELLED |
| Var.Tries | Number | Counts failed order-number attempts; 2 means hand over |

## 4. Rules for every topic

- Answer only from the order lookup; never invent a date or promise a refund time (wording is [placeholder] until the owner approves it).
- After two misses or any request for a person: transfer to an agent with the topic, order number and what the customer said.
- No personal data is asked for or stored by the bot. This is the main open question (§5).

## 5. Blockers that stop this being built now

1. **Who is asking?** Order status by order number alone lets anyone who has a number read the order's state and promised date. A second factor (email or postcode) needs the customer record, which CR-02 deferred (US-41) and RULE-18 keeps out of Dataverse. Until that is settled, the bot would show only generic status words. (New: ISS-19.)
2. **Order lookup source.** The web platform feed (INT-08, ISS-10) is not confirmed to allow a lookup by order number.
3. **Hand-over target.** The service tool and its chat queue are not specified; transfer needs one.
4. **Wording and policy** (refund timing, return rules) belong to the Customer Service Manager (ST-10); every message here is a placeholder.

## 6. Limits

- Phrases are written by the BA, not taken from customer messages; real wording is wider.
- Counts are from synthetic data; the share of contacts a bot could actually take over is an assumption (D09.16).


---
> **Fictional case study.** Retail360 is an invented retailer. All figures are synthetic; meetings, walkthroughs and sign-offs are simulated or role-played. AI use: see README, “How AI was used”.
