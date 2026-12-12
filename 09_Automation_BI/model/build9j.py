import sys,json,subprocess,collections;sys.path.insert(0,'.')
from p9data import *
import chat9
R=json.load(open('results9.json'));CT=json.load(open('chat_test.json'));ORD=json.load(open('chat_orders.json'))
s=load('service_contacts')
cnt=s.reason.value_counts().to_dict();tot=len(s)
def acc(rows):return sum(r[3] for r in rows),len(rows)
r1=acc(CT['routing']);r2s1=acc(CT['routing_v2_on_set1']);r1s2=acc(CT['routing_v1_set2']);r2s2=acc(CT['routing_v2_set2'])
inscope2=[r for r in CT['routing_v2_set2'] if r[1]!='fallback'];oos2=[r for r in CT['routing_v2_set2'] if r[1]=='fallback']
wrong2=[r for r in inscope2 if r[2]!=r[1] and r[2]!='fallback']
ins1=[r for r in CT['routing'] if r[1]!='fallback'];oos1=[r for r in CT['routing'] if r[1]=='fallback']
# ============ D09.13 topic map
md=head('ChatbotTopicMap','Chatbot Topic Map','D09.13','Ch 48 Power Virtual Agents / Copilot Studio · topics and trigger phrases · natural language understanding · entities and variables','Design-only (deferred scope: OPT-03); volumes Actual on synthetic data')
md+=f"""> **Scope status.** The chatbot is not in the staged route: CR-02 deferred it (EP-09, US-41, US-42; BR-12) and Phase 07 flagged the conflict with this phase's plan (ISS-13). This and the other three chatbot documents are therefore a **design for OPT-03 (Stage 2)**, produced so the learning and the decision are documented. **DEC-14 (proposed, for Steering): treat D09.13 to D09.16 as design only; build nothing before Stage 2 is funded.**

## 1. What customers contact us about (FY2026, synthetic)

"""+tbl(['Contact reason','Contacts','Share','Linked to an order','Bot topic'],[
('Where is my order',f"{cnt['Where is my order']:,}",f"{cnt['Where is my order']/tot*100:.0f}%",'100%','T1 Where is my order (can resolve)'),
('General enquiry',f"{cnt['General enquiry']:,}",f"{cnt['General enquiry']/tot*100:.0f}%",'10%','Out of scope (hand over)'),
('Wrong or missing item',f"{cnt['Wrong or missing item']:,}",f"{cnt['Wrong or missing item']/tot*100:.0f}%",'100%','T4 Collect and hand over'),
('Stock unavailable after payment',f"{cnt['Stock unavailable after payment']:,}",f"{cnt['Stock unavailable after payment']/tot*100:.0f}%",'100%','T2 Status and hand over'),
('Return or refund',f"{cnt['Return or refund']:,}",f"{cnt['Return or refund']/tot*100:.0f}%",'100%','T3 Collect and hand over')])+f"""
Total {tot:,} contacts a year; email {12694:,}, phone {10147:,}, web chat {5771:,}. Mean first response is 18.3 h on email and 2.7 h on phone (KPI-08 baseline 10.5 h).

## 2. Topics

"""+tbl(['ID','Topic','Trigger phrases (v2, 4 to 9 per topic)','Entities','What it does'],[(f'T{i}' if k not in('greeting','goodbye') else 'sys',v['name'],'; '.join(v['phrases']),', '.join(v['entities']) or '-',v['action']) for i,(k,v) in enumerate(chat9.TOPICS.items(),1)])+"""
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
"""
w('R360_P09_ChatbotTopicMap_v1.0.md',md)
# ============ D09.14 flows
FL={'WhereIsMyOrder':'''flowchart TD
 A([Trigger phrase matched: Where is my order]) --> B[Ask a question: order number<br/>entity OrderNumber]
 B --> C{Valid and found?}
 C -- no, first try --> B2[Show a message: could not read it]
 B2 --> B
 C -- no, second try --> X[Transfer to agent]
 C -- yes --> D[Call an action: order status lookup]
 D --> E{Status}
 E -- DELIVERED --> M1[Message: delivered]
 E -- DISPATCHED --> M2[Message: on its way, promised date]
 E -- READY --> M3[Message: ready to collect]
 E -- RELEASED or PAID --> M4[Message: being prepared]
 E -- CANCELLED --> M5[Message: cancelled]
 M1 --> Q[Ask: did that answer your question?]
 M2 --> Q
 M3 --> Q
 M4 --> Q
 M5 --> Q
 Q -- yes --> Z([End the conversation: resolved])
 Q -- no --> X
''','ReturnAndWrongItem':'''flowchart TD
 A([Trigger: return, wrong item or stock problem]) --> B[Ask: order number]
 B --> C{Found?}
 C -- no twice --> X[Transfer to agent]
 C -- yes --> T{Topic}
 T -- stock unavailable --> S[Call an action: status lookup]
 S --> X
 T -- return --> R[Ask: reason, closed list]
 R --> X
 T -- wrong or missing item --> W[Ask: describe the problem, free text]
 W --> X
 X --> H([Agent receives topic, order number, answers])
''','FallbackAndEscalation':'''flowchart TD
 A([Message not matched]) --> B{Misses so far}
 B -- first --> M[Show a message: I can help with orders, stock problems, returns]
 M --> A2([Wait for next message])
 B -- second --> X[Transfer to agent: not understood twice]
 U([Customer asks for a person]) --> X
 X --> H{Agent available?}
 H -- yes --> L([Live chat with context])
 H -- no --> V[Message: no one available, leave a ticket or call back]
 V --> E([End the conversation: escalated])
'''}
for n,m in FL.items():
    open(f'{n}.mmd','w').write(m);rc=subprocess.run(['/tmp/mm/node_modules/.bin/mmdc','-p','/tmp/mm/pp.json','-i',f'{n}.mmd','-o',f'{ROOT9}/R360_P09_ConvFlow_{n}_v1.0.svg'],capture_output=True).returncode;print(n,rc)
md=head('ConversationFlowDiagrams','Conversation Flow Diagrams','D09.14','Ch 48 Ask a question · Call an action · Show a message · Go to another topic · End the conversation · Conditional branching · Transfer to agent · Entities and variables','Design-only (deferred scope: OPT-03)')
md+="""> Three diagrams cover every path in the prototype (D09.15). Each box uses a Copilot Studio node type, named in the box. Drawn in Mermaid, not in the product.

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
"""
w('R360_P09_ConversationFlowDiagrams_v1.0.md',md)
# ============ D09.15 prototype
sess=CT['sessions']
md=head('ChatbotPrototype','Chatbot Prototype','D09.15','Ch 48 Test bot pane · Track between topics · Channels and authentication · Publish chatbot · natural language understanding (rules)','Simulated (HTML mock-up) with Actual test results')
md+=f"""> `R360_P09_ChatbotPrototype_v1.0.html` is a small rule-based chat window that follows the flows in D09.14 against 12 order records drawn from the synthetic dataset. It matches the customer's words to topics by word overlap with trigger phrases. **It is not Copilot Studio, uses no language model, and was never shown to a customer.** Wording is placeholder.

## 1. How routing works

Words are lowercased, common words dropped, plural and past endings trimmed. An utterance goes to the topic whose trigger phrase has at least 60% of its words in the utterance; otherwise it is a miss (Fallback). This is much simpler than the Copilot Studio language model, so the results below understate what the product would do on routing and say nothing about its behaviour.

## 2. Routing tests (28 and 56 utterances written by the BA)

"""+tbl(['Version','Test set','Correct','Share','Note'],[
('v1 phrases','Set 1 (56, written first)',f'{r1[0]} of {r1[1]}',f'{r1[0]/r1[1]*100:.0f}%',f'All {r1[1]-r1[0]} errors were false misses (sent to Fallback); none went to a wrong topic; {sum(1 for r in oos1 if r[3])} of {len(oos1)} out-of-scope utterances correctly missed'),
('v2 phrases','Set 1 again',f'{r2s1[0]} of {r2s1[1]}',f'{r2s1[0]/r2s1[1]*100:.0f}%','**Not a valid result**: phrases were added from Set 1 errors'),
('v1 phrases','Set 2 (28, written after v2)',f'{r1s2[0]} of {r1s2[1]}',f'{r1s2[0]/r1s2[1]*100:.0f}%','Same method, fresh utterances'),
('v2 phrases','Set 2',f'{r2s2[0]} of {r2s2[1]}',f'{r2s2[0]/r2s2[1]*100:.0f}%',f'In scope: {sum(1 for r in inscope2 if r[3])} of {len(inscope2)} ({sum(1 for r in inscope2 if r[3])/len(inscope2)*100:.0f}%); wrong-topic routes {len(wrong2)}; out of scope correctly missed {sum(1 for r in oos2 if r[3])} of {len(oos2)}')])+f"""
**Reading.** The fair estimate for v2 is the Set 2 result, about {r2s2[0]/r2s2[1]*100:.0f}%. The pattern is the useful part: the prototype **fails safe** (it misses rather than misroutes: {len(wrong2)} wrong-topic routes in Set 2), and a miss leads to a second try and then a person. Recall is the weakness: {len(inscope2)-sum(1 for r in inscope2 if r[3])} of {len(inscope2)} in-scope utterances were missed. Both sets were written by the same person who wrote the phrases, so real customers will do worse; real conversation logs are needed.

Misses in Set 2 (v2): {'; '.join('"'+r[0]+'"' for r in CT['routing_v2_set2'] if not r[3])}.

## 3. Scripted sessions

{len(sess)} multi-turn dialogs were run through the page: status checks that resolve, bad order numbers, bad order numbers twice, stock and return and wrong-item topics, asking for a person, out-of-scope messages, and abandoned sessions. **{sum(1 for r in sess if r[1]==r[2])} of {len(sess)} ended as intended** (resolved, escalated or abandoned). This tests the flow logic, not understanding: the script uses phrases the bot already knows.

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
"""
w('R360_P09_ChatbotPrototype_v1.0.md',md)
# ============ D09.16 analytics
L=CT['log'];n=len(L);oc=collections.Counter(x['outcome'] for x in L);tc=collections.defaultdict(collections.Counter)
for x in L:tc[x['topic']][x['outcome']]+=1
turns=sum(x['turns'] for x in L)/n
wis=cnt['Where is my order'];addr=wis+cnt['Stock unavailable after payment']+cnt['Wrong or missing item']+cnt['Return or refund']
sc=[]
for lab,c in [('Low',.20),('Middle',.35),('High',.50)]:
    av=int(wis*c);sc.append((lab,f'{c*100:.0f}%',f'{av:,}',f'{av/tot*100:.1f}%'))
credits=addr*8;mo=credits/12
md=head('ChatbotAnalyticsReport','Chatbot Analytics Report','D09.16','Ch 48 Chatbot analytics · billed sessions · resolution, escalation and abandonment · usage sizing','Simulated (test-run telemetry) and assumption-based sizing; no customer conversations exist')
md+=f"""> **There are no real chatbot conversations, so there is no real analytics.** This report does two honest things: it shows the report a live bot would need (definitions, layout), filled with the telemetry of the {n} scripted test sessions, and it sizes the opportunity from the real contact volumes with stated assumptions. Test-session numbers say nothing about customer behaviour.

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

"""+tbl(['Measure','Value'],[('Sessions',n),('Resolved',f"{oc['resolved']} ({oc['resolved']/n*100:.0f}%)"),('Escalated',f"{oc['escalated']} ({oc['escalated']/n*100:.0f}%)"),('Abandoned',f"{oc['abandoned']} ({oc['abandoned']/n*100:.0f}%)"),('Mean customer messages per session',f'{turns:.1f}')])+"""
"""+tbl(['Topic at end of session','Resolved','Escalated','Abandoned'],[(k,v['resolved'],v['escalated'],v['abandoned']) for k,v in sorted(tc.items())])+f"""
The script was written with a target mix, so these shares are a product of the script. They check that the telemetry fields and the report logic work.

## 3. Sizing from the real contact volumes (FY2026, synthetic)

Only T1 (where is my order, {wis:,} contacts, {wis/tot*100:.0f}% of all) is designed to resolve without a person. T2 to T4 always hand over: they collect details first, so an agent starts with them, but they do not avoid a contact. The share of "where is my order" contacts a bot would resolve is **unknown**; three assumptions:

"""+tbl(['Case','Assumed containment of T1','Contacts avoided a year','Share of all {:,} contacts'.format(tot)],sc)+f"""
These are scenarios, not forecasts. Customers who would have emailed may not use a chat bot; some contacts will rise because the bot makes asking easy. **No saving in hours or dollars is claimed**: handling time per contact was not measured in the dataset (resolved time is elapsed time, not effort).

## 4. Billing (list price, unverified for this company)

- Microsoft's Australian pages list Copilot Studio as tenant-wide Copilot Credit packs of 25,000 for AU$299.30 per pack per month, with a pay-as-you-go meter as the alternative. Microsoft's licensing guide gives a classic answer as 1 message and a generative answer as 2; billing units are named messages on some pages and credits on others, so the unit is **not settled**.
- **Illustration:** if all {addr:,} contacts in the four bot topics became bot sessions of about 8 messages (an assumption), that is about {credits:,} a year, about {mo:,.0f} a month, inside one pack: **AU$299.30 a month, about AU${299.30*12:,.0f} a year at list price**. Pack price, usage rules and any agent-flow or autonomous-action charges were not checked against a quote.
- Messages in the embedded test chat do not count.

Sources: Microsoft Copilot Studio pricing pages (microsoft.com/en-au), read on 11 December 2026 (the real-world date, later than the case-study date of this document); Microsoft licensing guidance for Copilot Studio; Microsoft Learn, "Copilot Studio messages and billed sessions".

## 5. What the live report would add

Weekly sessions by topic, resolved and escalated rates, fallback rate and the top ten unmatched phrases (the main source of new trigger phrases), CSAT after resolved sessions, and a link to the contact count in the service tool so the effect on "where is my order" contacts (KPI-08 context) can be tested against a pre-launch baseline. The Power BI model (D09.07) has `FactContacts` ready for it.

## 6. Limits

- No customer data of any kind; every number in §2 is from a script.
- Sizing assumptions are unevidenced (35% middle case is a guess).
- Prices are list prices from public pages, not a quote.
"""
w('R360_P09_ChatbotAnalyticsReport_v1.0.md',md)
json.dump(dict(r1=r1,r2s1=r2s1,r1s2=r1s2,r2s2=r2s2,n=n,oc=dict(oc),wis=wis,addr=addr,credits=credits),open('d9j.json','w'))
