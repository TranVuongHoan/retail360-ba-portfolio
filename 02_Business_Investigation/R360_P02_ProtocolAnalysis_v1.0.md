# D02.11 — PROTOCOL ANALYSIS REPORT (WHAT – WHY – HOW)

`R360_P02_ProtocolAnalysis_v1.0`
**Date:** 31 July 2026 · **Evidence type:** SIMULATED (think-aloud sessions role-played; all utterances invented) · **Owner:** Lead BA

> `[Applied knowledge: Ch 4–9 Protocol analysis (think-aloud) · Task analysis · Process observation]`

> **Read this first.** The two think-aloud sessions are fictional. The method and the structure of the analysis are the deliverable.

---

## 1. Method

Protocol analysis asks a person to **do a real task while saying aloud what they are doing and thinking**, and the analyst records both. It exposes decisions and workarounds that people cannot describe afterwards because they have become habit. Each step is coded on three questions: **WHAT** is done, **WHY** (the reason or rule), **HOW** (tool, source, effort).

| Rule | Reason |
|---|---|
| The person performs a normal task, not a demonstration | Avoids a tidy version |
| Analyst does not help, correct or ask "why" mid-task | Questions change behaviour |
| Prompt only with "keep talking" | Keeps verbal flow without steering |
| Debrief afterwards on the gaps | Where the real "why" is asked |

## 2. Sessions

| Session | Participant (role-played) | Task | Duration |
|---|---|---|---|
| PA-1 | Warehouse supervisor, WH-02 | Release the afternoon batch and build a pick pack for a mixed order | 38 min |
| PA-2 | Customer Service agent | Resolve a "where is my order" email and a return request | 34 min |

## 3. PA-1 Warehouse: release and pick-pack

| # | WHAT | WHY (stated or inferred) | HOW | Time |
|---|---|---|---|---|
| 1 | Export new paid orders from the web platform to a CSV | System cannot push to the warehouse | Manual export, twice daily | 4 min |
| 2 | Open CSV, sort by promised date | No priority rule in system | Excel sort | 3 min |
| 3 | Check each line against the stock sheet | Does not trust the platform quantity | Second spreadsheet, last updated that morning | 11 min |
| 4 | Mark short lines and email WH-01 for transfer | Stock sheet shows zero | Email; no reply tracking | 6 min |
| 5 | Re-key the release into the picking sheet | Pickers use a different layout | Copy and paste, manual | 5 min |
| 6 | Walk to the shelf; item absent | Shelf location not updated after putaway | Looks in neighbouring bays | 5 min |
| 7 | Pick substitute location "it's usually here" | Local knowledge | Memory | 2 min |
| 8 | Label and pack; handwrite a note when part is missing | No way to flag a partial order in the system | Handwritten slip | 2 min |

**Reading.** Of 38 minutes, about 20 are checking, re-keying and chasing (steps 2, 3, 4, 5), consistent with the 28.6% avoidable time found by sampling (`D02.05`). Step 6 and 7 show why the stock record fails: putaway is not recorded at location level.

## 4. PA-2 Customer Service: status and return

| # | WHAT | WHY | HOW | Time |
|---|---|---|---|---|
| 1 | Read the customer's email | | Shared mailbox | 2 min |
| 2 | Look up the order in the web platform | Needs payment and dispatch | Platform admin | 3 min |
| 3 | Open the warehouse sheet to find the pick status | Platform shows "processing" only | Shared drive | 4 min |
| 4 | Ring WH-02; no answer; email instead | Phone not always answered | Phone, email | 5 min |
| 5 | Reply to customer with a holding message | Cannot promise a date | Template, edited by hand | 3 min |
| 6 | Return request: check original order and whether the item was opened | Policy requires a check, but not always applied | Checklist in memory | 4 min |
| 7 | Decide on refund | Within agent's AUD limit | Judgement | 3 min |
| 8 | Key refund in payment portal and note in a spreadsheet | No link between systems | Double entry | 6 min |

**Reading.** About 22 of 34 minutes are lookups across three systems, waiting, and double entry (steps 2–5, 8). Step 6 shows the returns check depends on memory, which is consistent with returns leaking 6.55% of the time when the check is skipped against 1.39% when done (`D02.04` H6).

## 5. Patterns across both sessions

| Pattern | Evidence | Linked requirement area |
|---|---|---|
| Three or more systems consulted for one answer | PA-1 3, PA-2 3 | Single order and stock view |
| Information re-keyed between layouts | PA-1 step 5, PA-2 step 8 | Integration |
| Local knowledge substitutes for data | PA-1 steps 6–7, PA-2 step 6 | Data quality at location level; embedded checks |
| Waiting on a person | PA-1 step 4, PA-2 step 4 | Status visibility and notification |
| No way to flag exceptions | PA-1 step 8 | Exception handling |

## 6. Limits

Role-played sessions; think-aloud slows tasks and may reduce errors; two sessions cannot cover a range of tasks; interpretation of "why" at steps with no stated reason is **inferred** and marked as such.

> **Fictional case study.**
