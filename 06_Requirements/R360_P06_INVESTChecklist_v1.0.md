# D06.11 — INVEST Checklist

`R360_P06_INVESTChecklist_v1.0`
**Date:** 16 September 2026 · **Evidence type:** Simulated · **Owner:** Lead BA

> `[Applied knowledge: Ch 19 INVEST · Story quality · Splitting]`

## Criteria and how each was checked
| Letter | Question | Check applied |
|---|---|---|
| I Independent | Can it be built and released without another story? | Pass: 0 or 1 dependency; Partial: 2 to 3; Fail: more (script) |
| N Negotiable | Does it state need, not design? | Fail if it names a technology or screen element (script on a word list) |
| V Valuable | Does it say who benefits and why, and link to a requirement? | Script: "so that" present and a linked requirement exists |
| E Estimable | Can the team size it? | Fail at 13 points or more (too uncertain) |
| S Small | Fits one sprint with room to spare? | Fail above 8 points |
| T Testable | Are there enough scenarios to confirm it? | Pass: 2 or more; Partial: 1; Fail: none |

> The checks are mechanical and catch form, not truth. Passing INVEST does not show the story is right (validation, D06.17).

## Result by story
| Story | Pts | I | N | V | E | S | T | Action |
|---|---|---|---|---|---|---|---|---|
| US-01 | 5 | Pass | Pass | Pass | Pass | Pass | Pass | — |
| US-02 | 5 | Pass | Pass | Pass | Pass | Pass | Pass | — |
| US-03 | 5 | Pass | Pass | Pass | Pass | Pass | Pass | — |
| US-04 | 3 | Pass | Pass | Pass | Pass | Pass | Pass | — |
| US-05 | 3 | Pass | Pass | Pass | Pass | Pass | Pass | — |
| US-06 | 5 | Pass | Pass | Pass | Pass | Pass | Pass | — |
| US-07 | 8 | Pass | Pass | Pass | Pass | Pass | Pass | — |
| US-08 | 3 | Pass | Pass | Pass | Pass | Pass | Partial | Add a second scenario before sprint |
| US-09 | 3 | Pass | Pass | Pass | Pass | Pass | Pass | — |
| US-10 | 5 | Partial | Pass | Pass | Pass | Pass | Pass | Keep dependencies visible in backlog |
| US-11 | 3 | Pass | Pass | Pass | Pass | Pass | Pass | — |
| US-12 | 5 | Pass | Pass | Pass | Pass | Pass | Pass | — |
| US-13 | 3 | Pass | Pass | Pass | Pass | Pass | Partial | Add a second scenario before sprint |
| US-14 | 5 | Pass | Pass | Pass | Pass | Pass | Pass | — |
| US-15 | 3 | Pass | Pass | Pass | Pass | Pass | Pass | — |
| US-16 | 5 | Pass | Pass | Pass | Pass | Pass | Pass | — |
| US-17 | 5 | Pass | Pass | Pass | Pass | Pass | Pass | — |
| US-18 | 5 | Pass | Pass | Pass | Pass | Pass | Partial | Add a second scenario before sprint |
| US-19 | 5 | Pass | Pass | Pass | Pass | Pass | Pass | — |
| US-20 | 2 | Pass | Pass | Pass | Pass | Pass | Pass | — |
| US-21 | 3 | Pass | Pass | Pass | Pass | Pass | Partial | Add a second scenario before sprint |
| US-22 | 5 | Pass | Pass | Pass | Pass | Pass | Pass | — |
| US-23 | 5 | Pass | Pass | Pass | Pass | Pass | Pass | — |
| US-24 | 3 | Pass | Pass | Pass | Pass | Pass | Pass | — |
| US-25 | 5 | Pass | Pass | Pass | Pass | Pass | Pass | — |
| US-26 | 2 | Pass | Pass | Pass | Pass | Pass | Partial | Add a second scenario before sprint |
| US-27 | 3 | Pass | Pass | Pass | Pass | Pass | Pass | — |
| US-28 | 5 | Pass | Pass | Pass | Pass | Pass | Pass | — |
| US-29 | 3 | Pass | Pass | Pass | Pass | Pass | Pass | — |
| US-30 | 5 | Pass | Pass | Pass | Pass | Pass | Pass | — |
| US-31 | 3 | Pass | Pass | Pass | Pass | Pass | Partial | Add a second scenario before sprint |
| US-32 | 3 | Pass | Pass | Pass | Pass | Pass | Partial | Add a second scenario before sprint |
| US-33 | 5 | Partial | Pass | Pass | Pass | Pass | Pass | Keep dependencies visible in backlog |
| US-46 | 3 | Partial | Pass | Pass | Pass | Pass | Pass | Keep dependencies visible in backlog |
| US-34 | 3 | Pass | Pass | Pass | Pass | Pass | Partial | Add a second scenario before sprint |
| US-35 | 5 | Pass | Pass | Pass | Pass | Pass | Pass | — |
| US-36 | 5 | Pass | Pass | Pass | Pass | Pass | Pass | — |
| US-37 | 5 | Pass | Pass | Pass | Pass | Pass | Pass | — |
| US-38 | 3 | Pass | Pass | Pass | Pass | Pass | Pass | — |
| US-39 | 2 | Pass | Pass | Pass | Pass | Pass | Pass | — |
| US-40 | 5 | Pass | Pass | Pass | Pass | Pass | Pass | — |
| US-43 | 2 | Pass | Pass | Pass | Pass | Pass | Pass | — |
| US-44 | 2 | Pass | Pass | Pass | Pass | Pass | Pass | — |
| US-45 | 2 | Pass | Pass | Pass | Pass | Pass | Pass | — |
| US-41 | 13 | Pass | Pass | Pass | Fail | Fail | Fail | Deferred; split before promotion |
| US-42 | 13 | Pass | Pass | Pass | Fail | Fail | Fail | Deferred; split before promotion |

## Summary
Checks: 276 (46 stories × 6). Pass 259, Partial 11, Fail 6. All Fails belong to the two Won't stories (13 points each, no scenarios).

## What the check changed
1. **US-33 was too big (8 points) and depended on four stories.** It was split into US-33 (count accuracy and release delay, 5 points) and US-46 (the other three indicators, 3 points).
2. **Four Must stories had one scenario** (US-11, US-15, US-38, US-39). A second scenario was written for each.
3. **Eight Should or Could stories still have one scenario** (US-08, 13, 18, 21, 26, 31, 32, 34); they stay Partial and cannot enter a sprint until fixed (D06.12).
4. **Story US-10 keeps two dependencies** (US-01, US-09); it is Partial on Independence and accepted because release needs both.


---
> **Fictional case study.** Retail360 is an invented retailer. All figures are synthetic; interviews, workshops and sign-offs are simulated or role-played. AI use: see README, “How AI was used”.
