# D10.17 — UAT Sign-off Record

`R360_P10_UATSignOffRecord_v1.0`
**Date:** 11 December 2026 · **Evidence type:** Design-only (form; not signed) · **Owner:** Lead BA

> `[Applied knowledge: Ch 28 UAT sign-off · acceptance decision · conditional acceptance · deferred defects]`

---

> **This record is not signed and cannot be.** UAT has not been held (D10.16). The form is ready, with the criteria and the evidence they need. Earlier phases role-played stakeholder sign-offs; for UAT that would add no information, because the evidence that a sign-off rests on does not exist yet. Nobody fills in the decision or the signature on behalf of the people named.

## 1. Release being accepted
| Item | Value |
|---|---|
| Release | R1 Pilot, increment I1 (34 stories) |
| Sites | WH-01, Marion, Modbury |
| Environment and build | ENV-02 R360-TEST, build ______ |
| UAT window | 1 to 12 March 2027 |
| Evidence | D10.15 results, D10.16 report, D10.08 register at the date of sign-off |

## 2. Acceptance criteria and where the evidence stands
| Criterion (D07.14) | Evidence needed | Status today (11 Dec 2026) | At sign-off |
|---|---|---|---|
| Every Must script passes | D10.15 results column | 0 run by users; 12 dry runs passed on the mock-up | |
| No Severity 1 or 2 open | D10.08 | 2 High open (DEF-06, DEF-12) | |
| Severity 3 fixed or accepted with workaround | D10.08 | 4 Medium open | |
| Security sign-off (ST-16) | Security review of roles and data | Role matrix defects open | |
| Training records for pilot users | US-40 records | Not started | |
| Rollback ready | Rollback record | Release plan only | |

## 3. Decision
Tick one: ☐ Accept   ☐ Accept with conditions   ☐ Reject

## 4. Conditions (if accepted with conditions)
| No | Condition | Owner | Due date | Checked by |
|---|---|---|---|---|
| | | | | |

## 5. Defects accepted into the pilot (not fixed)
| Defect | Severity | Workaround | Fix date | Accepted by |
|---|---|---|---|---|
| | | | | |

Open defects at the date of this version (for reference, not accepted): DEF-06, DEF-09, DEF-10, DEF-11, DEF-12, DEF-13, DEF-14, DEF-15, DEF-16, DEF-17.

## 6. Signatures
| Role | Name | Decision | Signature | Date |
|---|---|---|---|---|
| Product Owner (ST-05) | Aisha Karim | | | |
| Sponsor, acknowledges (ST-02) | Daniel Nguyen | | | |
| IT Manager, technical readiness (ST-12) | Vikram Desai | | | |
| Security and compliance (ST-16) | Marcus Oyelaran | | | |
| Pilot site champions | to be named | | | |
| Prepared by | Lead BA (ST-06) | | | |

## 7. Rules for this record
1. The Product Owner decides; others confirm readiness in their area.
2. A signature is given only after the evidence in section 2 has been read.
3. Accept with conditions needs every condition to have an owner and a date before G6.
4. A Severity 1 or 2 defect cannot be accepted into the pilot; it must be fixed or the pilot waits.
5. The signed record is attached to the G6 gate pack.


---
> **Fictional case study.** Retail360 is an invented retailer. All figures are synthetic; meetings, walkthroughs, UAT sessions and sign-offs are simulated or role-played. AI use: see README, “How AI was used”.
