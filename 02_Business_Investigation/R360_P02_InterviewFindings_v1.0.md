# D02.07 — INTERVIEW TRANSCRIPTS AND FINDINGS

`R360_P02_InterviewFindings_v1.0`
**Date:** 28–30 July 2026 · **Evidence type:** SIMULATED (role-played interviews; all quotations invented) · **Owner:** Lead BA

> `[Applied knowledge: Ch 4–9 One-on-one interview · Active listening · Body language · Coding of qualitative data]`

> **Read this first.** These are fictional interviews written to demonstrate the technique. The quotations and the people are invented. They were written to be consistent with the dataset so the case reads coherently; that consistency is a design choice, not independent corroboration.

---

## 1. Interview summaries (excerpts, edited for length)

### 1.1 Craig Mulholland, Warehouse Manager (ST-08), 28 July, 45 min, video call

> **Interviewer:** Take me through what happens when an online order is paid.
> **Craig:** It lands in the export. Dale releases a batch at nine and another at two, weekdays. Whatever comes in after that sits.
> **Interviewer:** What happens to an order paid on a Saturday?
> **Craig:** *(pause, shifts in chair)* Monday morning, nine o'clock. We have asked for weekend release before. It was never a priority.
> **Interviewer:** How do you know how much of an item you have?
> **Craig:** The sheet says one thing, the shelf says another. I'd say one in five lines is wrong. So the team pads the orders: if the system says two, we pull two and look for a third before we say yes.

*Observation (to check):* slowed speech and a long pause on the weekend question; consistently returns to WH-02: "Truganina has ten people for the same volume."

**Main points:** twice-daily manual release; weekend wait accepted; stock record distrusted; WH-02 under-resourced; scanners "ordered, not delivered".

### 1.2 Hamza Qureshi, Procurement Manager (ST-09), 28 July

> **Hamza:** An approval is an email. Under eight thousand I sign. Above that it goes to Daniel. Above twenty-five it's Priya.
> **Interviewer:** What do you do while you wait?
> **Hamza:** Ring the supplier and ask them to hold the price. If they won't, I book express freight and absorb it.
> **Interviewer:** How often?
> **Hamza:** Maybe one in four of the urgent ones. I don't have a count.

*Observation:* guarded when asked about limits, relaxed on the supplier relationship.

**Main points:** approval thresholds by value; waiting is bridged by express freight; no log of why freight was expedited (so the true cost of L4 is not recorded anywhere).

### 1.3 Sophie Kowalski, Customer Service Manager (ST-10), 29 July

> **Sophie:** Mostly it's "where is my order", then "this isn't what I ordered".
> **Interviewer:** Which of those could you have prevented?
> **Sophie:** *(sighs)* Most of them. I just can't see why an order is stuck. I ring the warehouse, they ring a store, someone emails me back tomorrow.
> **Interviewer:** And returns?
> **Sophie:** Depends who you ask. Stores give the money back at the counter. We check the order. The warehouse wants the item first.
> **Interviewer:** The chatbot?
> **Sophie:** *(quietly)* My team asks if it replaces them. I haven't had a good answer.

*Observation:* fatigue, lowest energy of the six, but animated about customers.

**Main points:** avoidable contact volume; three different returns rules; staff worry about chatbot; no time for workshops in peak.

### 1.4 Aisha Karim, Head of Omnichannel and Product Owner (ST-05), 29 July

> **Aisha:** The site shows what the nightly file says. If a store sells the last unit at ten in the morning, the site still shows it until the next load.
> **Interviewer:** What does the business ask you for?
> **Aisha:** Quick wins. I'd like a stock banner on the product page next week. I know that isn't how this works.

*Observation:* strong ownership, caution about over-promising.

**Main points:** site stock is up to 24 hours stale; pressure for visible wins; she accepts a staged approach.

### 1.5 Lena Papadopoulos, Store Manager, Marion (ST-07), 30 July

> **Lena:** In 2022 we lost two weeks of sales in four stores. Nobody from head office stayed to help. I'm not against change; I'm against change in November.
> **Interviewer:** What does your store do that others don't?
> **Lena:** We hold a local stock list in a notebook for the items we can't trust. Every store does something like it.
> **Interviewer:** What would make this different?
> **Lena:** Let us write the returns steps. And pay my staff to train.

*Observation:* direct, firm; softened when "paid training" was reflected back.

**Main points:** 2022 is the shared memory; local workarounds exist in every store; co-design and paid training are the asks; no go-live in peak.

### 1.6 Vikram Desai, IT Manager (ST-12), 30 July

> **Vikram:** The point-of-sale writes a nightly file. It can write hourly; we've never run it in trading hours. The vendor is nervous about load.
> **Interviewer:** What worries you most?
> **Vikram:** Spreadsheets with customer details on shared drives. Nobody knows who has a copy.

*Observation:* precise, less guarded than expected.

**Main points:** `ASM-03` (hourly export) is plausible but **unproven**; data sprawl in spreadsheets (BP-07); vendor risk.

---

## 2. Coding and findings

Interview notes were coded by theme. Counts show how many of the six interviews raised the theme.

| Theme | Interviews | Code | Notes |
|---|---|---|---|
| Stock record not trusted; padding and local lists | 5 of 6 | T-01 | Craig, Sophie, Aisha, Lena, Vikram |
| Manual, batch release; weekend wait | 3 of 6 | T-02 | Craig, Aisha, Sophie |
| Waiting for decisions and answers | 4 of 6 | T-03 | Hamza, Sophie, Craig, Lena |
| Inconsistent returns rules | 3 of 6 | T-04 | Sophie, Lena, Craig |
| Fear of repeating 2022 | 3 of 6 | T-05 | Lena, Sophie, Craig |
| No owner for a step | 3 of 6 | T-06 | Craig, Sophie, Hamza |
| Spreadsheet data sprawl | 2 of 6 | T-07 | Vikram, Aisha |

### Findings from interviews

| ID | Finding | Triangulates with |
|---|---|---|
| INT-01 | Orders are released by hand in two batches on weekdays only | Data H2 (weekend wait 56.2 h vs 18.4 h) |
| INT-02 | Staff pad pick quantities and keep local stock lists because the record is not trusted | Counts: system overstates stock in 12.6% of lines; survey S1 (9.7% agree) |
| INT-03 | Expedited freight is used to bridge approval waits, and nobody records why | Data H5 |
| INT-04 | Three units apply three returns rules | Data H6; survey S7 |
| INT-05 | The website's stock is up to a day old | `D01.01` systems landscape |
| INT-06 | Store resistance is about timing and past experience, not about the idea | Culture D2, D7; focus groups |
| INT-07 | Hourly export from the POS is unproven in trading hours | `ASM-03` stays open; `RSK-06` raised |

## 3. Limits

All interviewees are role-played; managers describe their own areas and may understate their own contribution; body-language observations are hypotheses to check, never evidence by themselves; six interviews cannot represent 12 stores.

> **Fictional case study.**
