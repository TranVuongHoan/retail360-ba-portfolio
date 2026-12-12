# D12.12 — Solution Demo Video: script and notes

`R360_P12_SolutionDemoVideoScript_v1.0`
**Date:** 11 December 2026 · **Evidence type:** Simulated · **Owner:** Lead BA

> `[Applied knowledge: Ch 49 Integrated Power Platform solution demo · Storytelling for a non-technical audience · Evidence-labelled demonstration]`

---

> The video is `R360_P12_SolutionDemoVideo_v1.0.mp4` (112 seconds, 1280 by 720, no sound). It shows **real stills of the Phase 08 and 09 mock-ups, the replay and the Phase 12 dashboard**, with number cards drawn from the project registers. It is **not a recording of a live system**, because none exists, and every scene carries a banner saying so. The narration below is written for a voice-over (about 2.3 words a second); no audio was recorded in this session.

## 1. Scenes and narration

| Start | Scene | Seconds | Narration (for voice-over) | Words |
|---|---|---|---|---|
| 0:00 | Title | 9 | This is Retail360, an end-to-end business analyst case study for an invented Australian retailer. Everything you will see is synthetic, and results after go-live are simulated. | 26 |
| 0:08 | Problem | 10 | The project starts with measurement. On a year of order data, only eighty percent of counted stock lines match the system, an order takes almost thirty hours to release, a purchase approval takes nearly sixty, and satisfaction is fifty-six percent. | 40 |
| 0:17 | Chain | 10 | Every item is linked: ten business problems, six objectives, thirteen indicators, twelve business requirements, sixty-eight requirements, forty-six stories and one hundred and forty-six test cases. The final matrix shows where the chain is complete and where it breaks. | 38 |
| 0:26 | Canvas | 9 | Here is the store and warehouse app mock-up. A staff member searches a product and sees stock at every site, with their own site marked. | 25 |
| 0:34 | Model | 9 | In the operations app, a supervisor sees paid orders and how long each has waited, so the oldest are released first. | 21 |
| 0:43 | Automation | 10 | This replay runs the automation rules on real rows from the data: the stock check, the customer notice, the approval clock and the refund limit. It is a replay, not a live flow. | 33 |
| 0:52 | Report | 9 | The operations report mock-up computes the key indicators from the synthetic data with the same logic as the measure catalogue. | 20 |
| 1:00 | Testing | 10 | Testing was done on the mock-up and the files, because no tenant exists. Of one hundred and forty-six cases, eighty-one were run and seventeen defects were found, two of them high. Sixty cases still need a real build. | 38 |
| 1:09 | Deployment | 10 | The plan is a pilot on the fifteenth of March, then three waves. Today, two of thirty-eight readiness items are met and none of the five conditions for a go decision. A rehearsal of the data load already found six missing sources. | 42 |
| 1:18 | Benefits | 10 | Benefits are simulated from the business case. About two in three runs recover the investment in three years, and the staged route needs roughly nineteen percent of the leakage recovered to break even. No indicator reaches its target in the first year. | 42 |
| 1:28 | KPI | 9 | The dashboard turns that into a first-year yardstick: type the measured value after go-live and it says whether the result is on plan, ahead, behind or showing no improvement. | 29 |
| 1:36 | Limits | 11 | To be clear about the limits: this is a complete and traceable record, with measured baselines and a rehearsed data load. It is not a built system, it has no real approvals, and every result after go-live is simulated. | 39 |
| 1:46 | End | 6 | Retail360: twelve phases, one hundred and seventy-four deliverables. A fictional case study. | 12 |

## 2. Source of every scene

| Scene | Source |
|---|---|
| Problem | Phase 02 measured baselines (`D02.18`) |
| Chain | Final traceability matrix (`D12.08`) |
| Canvas, model-driven | `D08.09`, `D08.10` HTML mock-ups |
| Automation | `D09.17` replay |
| Report | `D09.10` HTML report |
| Testing | Phase 10 results (`D10.12`) |
| Deployment | `D11.02`, `D11.10`, `D11.04` |
| Benefits, KPI | `D12.01`, `D12.02` (simulated) |

## 3. Notes for recording the voice

- Read at an even pace; the narration was sized to the scene length with a margin of a second or two.
- Keep the words "simulated", "mock-up" and "replay": they are the honest part.
- Subtitles are already burned in as captions; a voice-over adds the story, not new facts.
- The video stays about two minutes so that a hiring manager can watch it before the portfolio page.


---
> **Fictional case study.** Retail360 is an invented retailer. All figures are synthetic. Every result after go-live is a simulated result from stated assumptions, not a business outcome; meetings, reviews and sign-offs are simulated, role-played or not yet held. AI use: see README, “How AI was used”.
