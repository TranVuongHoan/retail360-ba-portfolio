# D09.16 — Chatbot Analytics Report

`R360_P09_ChatbotAnalyticsReport_v1.0`
**Date:** 13 November 2026 · **Evidence type:** Simulated (test-run telemetry) and assumption-based sizing; no customer conversations exist · **Owner:** Lead BA

> `[Applied knowledge: Ch 48 Chatbot analytics · billed sessions · resolution, escalation and abandonment · usage sizing]`

---

> **There are no real chatbot conversations, so there is no real analytics.** This report does two honest things: it shows the report a live bot would need (definitions, layout), filled with the telemetry of the 24 scripted test sessions, and it sizes the opportunity from the real contact volumes with stated assumptions. Test-session numbers say nothing about customer behaviour.

## 1. Measures defined

| Measure | Definition | Why |
|---|---|---|
| Sessions | One conversation from first message to end or timeout | Volume; relates to billing |
| Resolved | Ended by the customer after an answer, no transfer | Containment; only T1 can resolve |
| Escalated | Transferred to an agent | Hand-over quality |
| Abandoned | Customer left with no answer or transfer | Friction |
| Fallback rate | Messages not matched / all messages | Phrase coverage |
| Topic mix | Sessions by topic | What customers ask |
| Satisfaction | Rating after the session (not in the prototype) | KPI-07 link |
| Turns per session | Customer messages | Effort |

## 2. Telemetry from the scripted test sessions (NOT customers)

| Measure | Value |
|---|---|
| Sessions | 24 |
| Resolved | 8 (33%) |
| Escalated | 14 (58%) |
| Abandoned | 2 (8%) |
| Mean customer messages per session | 2.5 |

| Topic at end of session | Resolved | Escalated | Abandoned |
|---|---|---|---|
| goodbye | 1 | 0 | 0 |
| none | 0 | 4 | 0 |
| return | 0 | 2 | 1 |
| stockout | 0 | 2 | 0 |
| wismo | 7 | 4 | 1 |
| wrongitem | 0 | 2 | 0 |

The script was written with a target mix, so these shares are a product of the script. They check that the telemetry fields and the report logic work.

## 3. Sizing from the real contact volumes (FY2026, synthetic)

Only T1 (where is my order, 9,833 contacts, 34% of all) is designed to resolve without a person. T2 to T4 always hand over: they collect details first, so an agent starts with them, but they do not avoid a contact. The share of "where is my order" contacts a bot would resolve is **unknown**; three assumptions:

| Case | Assumed containment of T1 | Contacts avoided a year | Share of all 28,612 contacts |
|---|---|---|---|
| Low | 20% | 1,966 | 6.9% |
| Middle | 35% | 3,441 | 12.0% |
| High | 50% | 4,916 | 17.2% |

These are scenarios, not forecasts. Customers who would have emailed may not use a chat bot; some contacts will rise because the bot makes asking easy. **No saving in hours or dollars is claimed**: handling time per contact was not measured in the dataset (resolved time is elapsed time, not effort).

## 4. Billing (list price, unverified for this company)

- Microsoft's Australian pages list Copilot Studio as tenant-wide Copilot Credit packs of 25,000 for AU$299.30 per pack per month, with a pay-as-you-go meter as the alternative. Microsoft's licensing guide gives a classic answer as 1 message and a generative answer as 2; billing units are named messages on some pages and credits on others, so the unit is **not settled**.
- **Illustration:** if all 18,589 contacts in the four bot topics became bot sessions of about 8 messages (an assumption), that is about 148,712 a year, about 12,393 a month, inside one pack: **AU$299.30 a month, about AU$3,592 a year at list price**. Pack price, usage rules and any agent-flow or autonomous-action charges were not checked against a quote.
- Messages in the embedded test chat do not count.

Sources: Microsoft Copilot Studio pricing pages (microsoft.com/en-au), read on 11 December 2026 (the real-world date, later than the case-study date of this document); Microsoft licensing guidance for Copilot Studio; Microsoft Learn, "Copilot Studio messages and billed sessions".

## 5. What the live report would add

Weekly sessions by topic, resolved and escalated rates, fallback rate and the top ten unmatched phrases (the main source of new trigger phrases), CSAT after resolved sessions, and a link to the contact count in the service tool so the effect on "where is my order" contacts (KPI-08 context) can be tested against a pre-launch baseline. The Power BI model (D09.07) has `FactContacts` ready for it.

## 6. Limits

- No customer data of any kind; every number in §2 is from a script.
- Sizing assumptions are unevidenced (35% middle case is a guess).
- Prices are list prices from public pages, not a quote.


---
> **Fictional case study.** Retail360 is an invented retailer. All figures are synthetic; meetings, walkthroughs and sign-offs are simulated or role-played. AI use: see README, “How AI was used”.
