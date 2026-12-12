# D06.13 — Change Request Form

`R360_P06_ChangeRequestForm_v1.0`
**Date:** 16 September 2026 · **Evidence type:** Simulated · **Owner:** Lead BA

> `[Applied knowledge: Change management · Change request · Impact analysis · Approval]`

## 1. Blank form
| Field | Content |
|---|---|
| CR ID | CR-nn, next free number |
| Title | One line |
| Type | Schedule, Scope, Priority, Technical, Rule value, Emergency |
| Raised by / date | Name and ST- ID; date |
| Reason | What problem the change solves, with evidence |
| Items affected | IDs of requirements, stories, rules, deliverables |
| Impact | Time, cost (compare AUD 140,000 envelope), quality, risk, benefits (D05.09) |
| Freeze check | Does it touch live operations between 17 Nov 2026 and 31 Jan 2027? (RULE-19) |
| Options | Do nothing, as proposed, alternative |
| Recommendation | Lead BA |
| Decision body | Per D06.01 section 8 |
| Decision / date / conditions | Approved, rejected, deferred; date; conditions |
| Baseline effect | New versions and log entries (D06.15) |

## 2. Completed forms
> Forms are filled from this phase's own work. Approvals are role-played.

### CR-01 — Move Gate G3 from 18 Sep to 2 Oct 2026
| Field | Content |
|---|---|
| Type | Schedule |
| Raised by / date | Tom Whitfield (ST-04), 14 Sep 2026 |
| Reason | Phases 06 and 07 hold 35 deliverables; G2 itself moved from 28 Aug to 11 Sep. Eighteen days are not enough for both phases with checks. |
| Items affected and impact | Roadmap P06, P07, G3. No cost change. Build sprints are not affected: they wait for the evidence check (about 9 Nov) anyway. |
| Risk | Low. A shorter window would force thinner checks. |
| Freeze check | No live change. Build work is not live (RULE-19 respected). |
| Decision | Approved (role-played Steering, 18 Sep 2026) |
| Recorded in | D06.14, Master Roadmap v1.0 |

### CR-02 — Defer customer record, chatbot, integration and analytics to OPT-03
| Field | Content |
|---|---|
| Type | Scope |
| Raised by / date | Daniel Nguyen (ST-02), 14 Sep 2026 |
| Reason | DEC-08 commits OPT-01 and OPT-02 only; M-05, the rest of M-06 and INT-10 are OPT-03 scope. |
| Items affected and impact | BR-12; FR-43 to FR-46; EP-09, EP-10; US-41, US-42 (26 points). Recorded, not built. |
| Risk | Low. Benefits of those modules are not in the staged NPV. |
| Freeze check | No live change. Build work is not live (RULE-19 respected). |
| Decision | Approved (role-played, follows DEC-08) |
| Recorded in | D06.06, D06.08 |

### CR-03 — Raise four use case priorities and one more
| Field | Content |
|---|---|
| Type | Priority |
| Raised by / date | Aisha Karim (ST-05), 15 Sep 2026 |
| Reason | D04.13 drafts classed UC-07, 09, 12, 14 as Should and UC-15 as Could; DEC-08 conditions and the approval clock need them. |
| Items affected and impact | FR-03, FR-30, FR-24, FR-36 to Must; FR-41 to Should. About 21 more points in Must (US-03, 22, 27, 33, 46). |
| Risk | Medium. Raises Must share (RSK-21). |
| Freeze check | No live change. Build work is not live (RULE-19 respected). |
| Decision | Approved (role-played, Product Owner) |
| Recorded in | D06.07 section 4 |

### CR-04 — Fall back to twice-daily stock refresh if the hourly export is not proven
| Field | Content |
|---|---|
| Type | Technical |
| Raised by / date | Vikram Desai (ST-12), 15 Sep 2026 |
| Reason | ASM-03 is unproven; the FR-02 hourly refresh depends on it. |
| Items affected and impact | FR-02, NFR-03, US-07; the 4 h release measure is less precise with twice-daily data. |
| Risk | Medium. Stock lag raises short picks. |
| Freeze check | No live change until the pilot; go-live about April 2027. |
| Decision | Raised; decision at the evidence check, about 9 Nov 2026 |
| Recorded in | D06.14 |

### CR-05 — Re-plan sprints on the working calendar (added in Phase 07)
| Field | Content |
|---|---|
| Type | Schedule |
| Raised by / date | Lead BA, 1 Oct 2026 |
| Reason | D06.10 assumed flat 20 points and a 5 Oct start; DEC-08 releases build funds only after the evidence check, and holidays reduce capacity. |
| Items affected and impact | D06.10 sprint assignments superseded by D07.11. Requirements, points and priorities unchanged. Must finishes in sprint 7 (26 Feb 2027). |
| Risk | Low |
| Freeze check | No live change; build is non-production until the pilot (RULE-19 respected). |
| Decision | Approved (role-played, G3 2 Oct 2026) |
| Recorded in | D07.02, D07.08 (RAID Log), D06.14 |

### CR-06 — Re-baseline gates G4 to G7 (added in Phase 07)
| Field | Content |
|---|---|
| Type | Schedule |
| Raised by / date | Tom Whitfield (ST-04), 1 Oct 2026 |
| Reason | Gate dates in the charter (9 Oct, 13 Nov, 29 Jan, 2 Apr) assumed build from 12 Oct. DEC-08 moves build after the 9 Nov evidence check. |
| Items affected and impact | G4 9 Nov (was 9 Oct); G5 26 Feb (was 13 Nov); G6 12 Mar (was 29 Jan); G7 4 Jun (was 2 Apr). Pilot 15 Mar (was 1 Feb). |
| Risk | Medium. Later benefits; one more cost period |
| Freeze check | No live change; build is non-production until the pilot (RULE-19 respected). |
| Decision | Approved (role-played Steering, 2 Oct 2026) |
| Recorded in | D07.02, D07.08 (RAID Log), D06.14 |

### CR-07 — Extend the delivery window from 2 Apr to 4 Jun 2027 (added in Phase 07)
| Field | Content |
|---|---|
| Type | Schedule and cost |
| Raised by / date | Daniel Nguyen (ST-02), 1 Oct 2026 |
| Reason | CON-02 ends 2 Apr 2027; rollout to 14 sites cannot finish by then on the new plan. |
| Items affected and impact | CON-02; project team cost for about 9 more weeks is not estimated (ISS-11); a pro-rata of the charter team line is about AUD 14,000 (assumption). |
| Risk | Medium. Above the 15-working-day Sponsor limit, so Steering decides |
| Freeze check | No live change; build is non-production until the pilot (RULE-19 respected). |
| Decision | Approved (role-played Steering, 2 Oct 2026), cost to be confirmed by CFO |
| Recorded in | D07.02, D07.08 (RAID Log), D06.14 |

---
> **Fictional case study.** Retail360 is an invented retailer. All figures are synthetic; interviews, workshops and sign-offs are simulated or role-played. AI use: see README, “How AI was used”.
