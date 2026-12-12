# D09.14 — Conversation Flow Diagrams

`R360_P09_ConversationFlowDiagrams_v1.0`
**Date:** 13 November 2026 · **Evidence type:** Design-only (deferred scope: OPT-03) · **Owner:** Lead BA

> `[Applied knowledge: Ch 48 Ask a question · Call an action · Show a message · Go to another topic · End the conversation · Conditional branching · Transfer to agent · Entities and variables]`

---

> Three diagrams cover every path in the prototype (D09.15). Each box uses a Copilot Studio node type, named in the box. Drawn in Mermaid, not in the product.

## 1. Where is my order (T1)

![T1](R360_P09_ConvFlow_WhereIsMyOrder_v1.0.svg)

The only topic that can end without a person. Two failed attempts at the order number go to an agent, so nobody is stuck in a loop. The reply states the order status from the lookup and nothing else.

## 2. Return, wrong item and stock problem (T2, T3, T4)

![T2 T3 T4](R360_P09_ConvFlow_ReturnAndWrongItem_v1.0.svg)

These topics collect details and **always hand over**: refunds and replacements are decisions for a person (RULE-08 and RULE-10 apply behind the agent). A *Go to another topic* node is used from T2 to T1 if the customer first asks for status.

## 3. Fallback and escalation (system topics)

![Fallback](R360_P09_ConvFlow_FallbackAndEscalation_v1.0.svg)

## 4. Node types used

| Node | Where |
|---|---|
| Ask a question | order number, reason, description, "did that answer?" |
| Show a message | every status and error message |
| Call an action | order status lookup (a flow; not in the staged route) |
| Condition (branching) | valid order, status, topic, misses so far |
| Go to another topic | T2 to T1; Greeting to menu |
| Transfer to agent | all paths except resolved |
| End the conversation | resolved, goodbye, escalated |

## 5. Limits

- Diagrams are design; the Copilot Studio canvas was not used.
- Transfer depends on a service tool queue that is not chosen (ISS-19).


---
> **Fictional case study.** Retail360 is an invented retailer. All figures are synthetic; meetings, walkthroughs and sign-offs are simulated or role-played. AI use: see README, “How AI was used”.
