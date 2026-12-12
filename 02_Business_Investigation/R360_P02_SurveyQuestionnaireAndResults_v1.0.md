# D02.10 — SURVEY QUESTIONNAIRE AND RESULTS

`R360_P02_SurveyQuestionnaireAndResults_v1.0` · data: `data/survey_responses.csv`, `data/results_survey.json`
**Date:** 29 July (pilot) and 3–6 August 2026 · **Evidence type:** SIMULATED (invented responses) · **Owner:** Lead BA

> `[Applied knowledge: Ch 4–9 Survey design · Pilot testing · Likert scales · Reliability (Cronbach's alpha) · Non-parametric tests]`

> **Read this first.** The 103 responses were generated for this case study. The questionnaire design, pilot and analysis are the deliverable.

---

## 1. Purpose and population

An operations experience survey for people who work in stores, warehouses and Customer Service (142 people). It complements the culture pulse (`D01.04`), which asked about change readiness; this survey asks about **how work goes now**. Head office is excluded: its working experience was covered by interviews.

## 2. Instrument

Twelve statements on a 5-point agreement scale (1 strongly disagree to 5 strongly agree) and two open questions. Positively worded (agree is good) and negatively worded (agree is bad) items are mixed, so results are read per item, not as one score.

| ID | Statement | Direction |
|---|---|---|
| S1 | I can trust the stock quantity shown on my screen | Agree = good |
| S2 | Customers are told an item is available and then it is not | Agree = bad |
| S3 | I re-enter the same information in more than one place | Agree = bad |
| S4 | Getting an approval or decision takes longer than it should | Agree = bad |
| S5 | I know who owns the problem when an order goes wrong | Agree = good |
| S6 | I get the information I need to do my job when I need it | Agree = good |
| S7 | Returns are handled the same way whoever is on shift | Agree = good |
| S8 | My team follows the same process as other teams | Agree = good |
| S9 | Training for past system changes was adequate | Agree = good |
| S10 | I have time to learn a new way of working during my shift | Agree = good |
| S11 | I would welcome one screen showing stock across all stores and warehouses | Agree = good |
| S12 | I worry a new system would be used to monitor my performance | Agree = bad |
| O1 | What one thing wastes most of your time? | Open |
| O2 | What must not change? | Open |

## 3. Pilot (29 July, 8 volunteers across the three units)

| Finding | Change made |
|---|---|
| S2 originally read "Customers are **often** told…": "often" meant different things to different people | "often" removed |
| S6 originally combined "information **and tools**": two ideas in one | Split; tools dropped to keep the survey short |
| S9 was read by two respondents as "training now" | "for past system changes" added |
| Completion took 6 minutes; no one skipped an item | Kept at 12 items |

## 4. Administration

Open 3 to 5 August on shared tablets in each unit and by link, anonymous, completed in paid time.

| Unit | Population | Responses | Response rate |
|---|---|---|---|
| Stores | 102 | 66 | 64.7% |
| Warehouses | 26 | 24 | 92.3% |
| Customer Service | 14 | 13 | 92.9% |
| **Total** | **142** | **103** | **72.5%** |

Store response is lower and, as in the culture survey, casual staff are likely under-represented.

## 5. Results

| Item | Mean | Agree (4–5) | 95% CI | Stores | Warehouses | Cust. Service | Kruskal-Wallis p |
|---|---|---|---|---|---|---|---|
| S1 Trust stock on screen | 2.48 | **9.7%** | 5.4–17.0 | 2.41 | 2.83 | 2.15 | 0.041 |
| S2 Told available, then not | 3.88 | **68.0%** | 58.4–76.2 | 3.85 | 3.92 | 4.00 | 0.834 |
| S3 Re-enter the same data | 3.83 | **63.1%** | 53.5–71.8 | 3.59 | 4.29 | 4.23 | 0.001 |
| S4 Approvals too slow | 3.74 | **61.2%** | 51.5–70.0 | 3.71 | 3.92 | 3.54 | 0.425 |
| S5 Know who owns a problem | 2.78 | 26.2% | 18.7–35.5 | 2.52 | 3.42 | 2.92 | 0.013 |
| S6 Get the information I need | 2.69 | 17.5% | 11.3–25.9 | 2.62 | 2.88 | 2.69 | 0.488 |
| S7 Returns handled the same | 2.28 | **13.6%** | 8.3–21.5 | 2.06 | 2.62 | 2.77 | 0.014 |
| S8 My team follows same process | 2.32 | **12.6%** | 7.5–20.4 | 1.95 | 3.08 | 2.77 | <0.001 |
| S9 Past training adequate | 2.42 | 13.6% | 8.3–21.5 | 2.29 | 2.71 | 2.54 | 0.219 |
| S10 Time to learn on shift | 2.15 | **6.8%** | 3.3–13.4 | 2.05 | 2.54 | 1.92 | 0.068 |
| S11 Would welcome one stock screen | 4.03 | **70.9%** | 61.5–78.8 | 3.97 | 4.17 | 4.08 | 0.487 |
| S12 Worry about monitoring | 3.68 | 56.3% | 46.7–65.5 | 3.73 | 3.50 | 3.77 | 0.413 |

**Reliability.** The seven "agree = good" items S1, S5 to S10 (an operational-effectiveness subscale) give Cronbach's alpha 0.73: acceptable for a short scale, so a subscale mean is defensible, but items are reported separately.

## 6. Reading the results

1. **Nobody trusts the stock figure** (9.7% agree), and **two-thirds say customers are told stock is there when it is not**. These agree with the cycle counts and the interviews.
2. **Re-keying is felt most in warehouses and Customer Service** (means 4.29 and 4.23) and less in stores (3.59), matching activity sampling.
3. **Stores see the least consistency**: only 12.6% say their team follows the same process as others (stores 1.95 versus warehouses 3.08, p < 0.001). This is the survey form of BP-09.
4. **People want the central idea**: 70.9% would welcome one stock screen. Resistance is not to the aim.
5. **Capacity is the binding constraint**: 6.8% have time to learn on shift. This repeats the culture survey's lowest dimension.
6. **Monitoring worry is common** (56.3%) across all units: it needs a clear message and design response (what is logged and why).

### Open questions (authored illustration: the response file holds scores only, so these shares are not computed from `survey_responses.csv`)

| O1 theme | Share of 78 comments |
|---|---|
| Looking for stock and calling other sites | 31% |
| Entering the same details twice | 24% |
| Waiting for approvals or answers | 19% |
| Returns confusion | 14% |
| Other | 12% |

| O2 theme ("what must not change") | Share |
|---|---|
| Local knowledge and customer relationships | 38% |
| Flexibility to make a customer happy | 29% |
| Team spirit | 21% |
| Nothing | 12% |

## 7. Limits

Invented responses; non-response (stores 64.7%); item wording tested only on eight people; multiple items tested without correction (the pattern, not any single p-value, is the evidence); the survey measures perception, not behaviour; ASM-07 (self-reported digital confidence reflects real capability) is **not** testable with this instrument and stays open for observation.

> **Fictional case study.**
