# D09.15 — Chatbot Prototype

`R360_P09_ChatbotPrototype_v1.0`
**Date:** 13 November 2026 · **Evidence type:** Simulated (HTML mock-up) with Actual test results · **Owner:** Lead BA

> `[Applied knowledge: Ch 48 Test bot pane · Track between topics · Channels and authentication · Publish chatbot · natural language understanding (rules)]`

---

> `R360_P09_ChatbotPrototype_v1.0.html` is a small rule-based chat window that follows the flows in D09.14 against 12 order records drawn from the synthetic dataset. It matches the customer's words to topics by word overlap with trigger phrases. **It is not Copilot Studio, uses no language model, and was never shown to a customer.** Wording is placeholder.

## 1. How routing works

Words are lowercased, common words dropped, plural and past endings trimmed. An utterance goes to the topic whose trigger phrase has at least 60% of its words in the utterance; otherwise it is a miss (Fallback). This is much simpler than the Copilot Studio language model, so the results below understate what the product would do on routing and say nothing about its behaviour.

## 2. Routing tests (28 and 56 utterances written by the BA)

| Version | Test set | Correct | Share | Note |
|---|---|---|---|---|
| v1 phrases | Set 1 (56, written first) | 40 of 56 | 71% | All 16 errors were false misses (sent to Fallback); none went to a wrong topic; 8 of 8 out-of-scope utterances correctly missed |
| v2 phrases | Set 1 again | 56 of 56 | 100% | **Not a valid result**: phrases were added from Set 1 errors |
| v1 phrases | Set 2 (28, written after v2) | 19 of 28 | 68% | Same method, fresh utterances |
| v2 phrases | Set 2 | 22 of 28 | 79% | In scope: 16 of 22 (73%); wrong-topic routes 0; out of scope correctly missed 6 of 6 |

**Reading.** The fair estimate for v2 is the Set 2 result, about 79%. The pattern is the useful part: the prototype **fails safe** (it misses rather than misroutes: 0 wrong-topic routes in Set 2), and a miss leads to a second try and then a person. Recall is the weakness: 6 of 22 in-scope utterances were missed. Both sets were written by the same person who wrote the phrases, so real customers will do worse; real conversation logs are needed.

Misses in Set 2 (v2): "track delivery"; "is my order on the way"; "when will it be delivered"; "i would like a refund please"; "return a product"; "good evening".

## 3. Scripted sessions

24 multi-turn dialogs were run through the page: status checks that resolve, bad order numbers, bad order numbers twice, stock and return and wrong-item topics, asking for a person, out-of-scope messages, and abandoned sessions. **24 of 24 ended as intended** (resolved, escalated or abandoned). This tests the flow logic, not understanding: the script uses phrases the bot already knows.

## 4. Channels, authentication, publishing (design)

| Item | Design |
|---|---|
| Channel | Web chat on the retail site first; the in-store kiosk and messaging apps are later |
| Authentication | None in the prototype. Production needs a second factor (ISS-19, §5 of D09.13); "authenticate with Microsoft" is for staff bots, not customers |
| Test | Test chat pane and *track between topics* during build; test chat messages are not billed |
| Publish | Only after Steering funds Stage 2; publish to DEV, TEST, then PROD through the solution (D08.03) |
| Hand-over | Needs a live-chat queue in the service tool (not chosen) |

## 5. Limits

- Rule-based stand-in; the 71% to 79% routing results do not predict Copilot Studio.
- Twelve sample orders, none in the PAID or RELEASED state because the historical data has only closed orders (so those branches were not exercised by data).
- No accessibility, load or security testing.


---
> **Fictional case study.** Retail360 is an invented retailer. All figures are synthetic; meetings, walkthroughs and sign-offs are simulated or role-played. AI use: see README, “How AI was used”.
