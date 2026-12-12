# D02.01 — BUSINESS INVESTIGATION PLAN

`R360_P02_InvestigationPlan_v1.0`
**Date:** 20 July 2026 · **Evidence type:** Actual (authored plan) · **Owner:** Lead BA

> `[Applied knowledge: Ch 2 Organisational analysis · Ch 4–9 Investigation techniques (data analysis, activity sampling, interviews, focus groups, storytelling, surveys, protocol analysis, scenario analysis, workshops) · Ch 30–34 Excel for analysis]`

---

## 1. Why this phase exists

Phase 01 produced a story: stock, orders and customer information live in disconnected tools, and that costs money. It also produced **assertions**: nine KPI baselines that managers stated but nobody verified, and a value-leakage hypothesis of AUD 712,746 that is 45.3% estimate. Phase 02 turns assertions into evidence, or removes them. Nothing from this phase may be called a finding until its confidence is graded (§6).

---

## 2. Investigation questions

| ID | Question | Problems | Tests | Primary techniques |
|---|---|---|---|---|
| IQ-01 | Are the Phase 01 KPI baselines right? | BP-01 to BP-08 | KPI-01 to KPI-09 re-measured | Data analysis |
| IQ-02 | How reliable is the stock record, and does it overstate or understate? | BP-01 | H-01, KPI-01, KPI-02 | Data analysis, interviews, survey |
| IQ-03 | What drives slow release and late delivery? | BP-02 | KPI-03, KPI-04 | Data analysis, regression, protocol analysis |
| IQ-04 | How much staff time goes on re-keying, searching, chasing and waiting? | BP-02, BP-04, BP-08 | L3 | Activity sampling |
| IQ-05 | Does slow purchase approval cause expedited freight? | BP-03 | KPI-06, L4 | Data analysis, interviews |
| IQ-06 | Is returns handling consistent, and does inconsistency leak money? | BP-05 | KPI-11, L6 | Data analysis, focus groups |
| IQ-07 | Is Customer Service demand driven by avoidable order failures? | BP-08 | KPI-07, KPI-08, L7 | Data analysis, storytelling |
| IQ-08 | How do stores differ in how they work, and why? | BP-09 | KPI-13 | Focus groups, survey, interviews |
| IQ-09 | What do frontline staff want and fear about change? | BP-10 | KPI-10, ASM-07 | Survey, focus groups |
| IQ-10 | Who owns each step of order-to-fulfilment today? | BP-02, BP-03, BP-05 | Ownership gaps | RASCI, interviews, protocol analysis |
| IQ-11 | What are the root causes and how do they connect? | All | R1 to R5 | Workshop, fishbone, five whys |
| IQ-12 | What happens under best, likely and worst conditions? | All | Target feasibility | Scenario analysis |

---

## 3. Technique plan and what each can and cannot prove

| Deliverable | Technique | Source | Evidence type | What it can prove | What it cannot |
|---|---|---|---|---|---|
| D02.02–D02.04 | Data analysis, statistics, regression | Seeded synthetic dataset, FY2026 | **Actual analysis of synthetic data** | Method; internal consistency; sizes of association | Anything about a real retailer; causation |
| D02.05 | Activity sampling | 780 simulated observations | **Simulated** | Method; share of time with confidence intervals | Real time use |
| D02.06–D02.07 | Interviews | Six role-played managers | **Simulated** | Interview practice; plausible tacit knowledge | Real opinions |
| D02.08 | Focus groups | Two role-played groups, managers absent | **Simulated** | Facilitation practice | Real attitudes |
| D02.09 | Storytelling | One real row of the dataset, narrated | **Simulated** | End-to-end failure walk-through | Typicality |
| D02.10 | Survey | 103 simulated responses, pilot first | **Simulated** | Instrument design and analysis method | Real prevalence |
| D02.11 | Protocol analysis | Role-played think-aloud | **Simulated** | WHAT-WHY-HOW capture of tacit rules | Real tacit rules |
| D02.12 | Scenario analysis | Model fitted to the dataset | **Actual** (on synthetic data) | Range of outcomes under stated assumptions | Forecast |
| D02.13 | Workshop | Role-played, 10 participants | **Simulated** | Facilitation and consensus method | Real agreement |
| D02.14–D02.17 | User roles, RASCI, mind map, root cause | Synthesis of the above | **Actual** (authored) | Structure, traceability | Evidence beyond its inputs |

**Standing rule.** Where a result comes from synthetic or simulated material, the document says so in its first lines and in its limitations. A reader must never be able to mistake it for an observation of a real business.

---

## 4. Six-step analysis process (used for every quantitative question)

| Step | What it means here |
|---|---|
| 1 Define the question | IQ-01 to IQ-12 above |
| 2 Collect the data | Seven seeded tables (D02.02) |
| 3 Clean and validate | Twelve rules, reconciliation to ledger (D02.03) |
| 4 Explore | Descriptive statistics and EDA (D02.04) |
| 5 Analyse | Hypothesis tests, logistic regression, KPI re-measurement (D02.04) |
| 6 Interpret and report | Findings graded by confidence (D02.18) |

The step names are this engagement's own wording; the syllabus labels were not available and should be mapped when they are.

---

## 5. Bias controls and ethics

| Risk | Control |
|---|---|
| Managers' views drowning out the floor | Focus groups with no managers; casual staff in a separate session |
| Leading questions | Question bank reviewed against a neutral-wording checklist (D02.06); survey pilot (D02.10) |
| Observer effect in activity sampling | Random moments; observer introduced in advance; no individual results reported |
| Confirmation bias | Hypotheses written down before testing (H1 to H8); disconfirming results reported |
| Over-reading large samples | Effect sizes reported beside p-values; with 180,000 orders everything is "significant" |
| Anonymity | No individual is identified in any output; small groups merged |
| Real-world ethics | In a real engagement: consent, voluntary participation, right to withdraw, storage under CON-04. Here all participants are invented |

---

## 6. Evidence and confidence grading

| Confidence | Rule |
|---|---|
| **High** | Three or more independent lines of evidence agree, including one measured on the dataset |
| **Medium** | Two lines agree, or one measured line with a plausible mechanism |
| **Low** | One line, or assertion only |

Because the underlying material is synthetic, "High" means **well triangulated within this case**, not "true of the world". Every finding in D02.18 carries its grade and its lines of evidence.

---

## 7. Schedule (inside Gate G1, 14 August 2026)

| Week | Dates | Work |
|---|---|---|
| 1 | 20–24 Jul | Plan; dataset; cleaning; statistics |
| 2 | 27–31 Jul | Activity sampling; interviews; protocol analysis; survey pilot |
| 3 | 3–7 Aug | Focus groups; survey; storytelling; scenario analysis |
| 4 | 10–14 Aug | User roles and RASCI; workshop (12 Aug); root cause; findings; Gate G1 |

Constraint: no store time is requested in the week of 10 August (stock count week), recorded as an assumption `ASM-08`.

---

## 8. Risks to the investigation

| ID | Risk | Response |
|---|---|---|
| RSK-12 | Findings are read as real-world evidence | Evidence labels on every document; limits sections |
| RSK-13 | Dataset findings merely reflect how the data were built | Generator and embedded relationships disclosed in D02.02 §5 |
| RSK-14 | Customer Service cannot spare time (RSK-10) | Sessions of 45 minutes; cover arranged |

---

## 9. Deliverables and hand-off

D02.01 to D02.18 are listed in the Phase 02 completion check. Outputs feed Phase 03 (As-Is processes), Phase 04 (data and system models) and Phase 05 (business case).

> **Fictional case study.** All data, people and results are invented. Drafting was AI-assisted; scoping and review are mine.
