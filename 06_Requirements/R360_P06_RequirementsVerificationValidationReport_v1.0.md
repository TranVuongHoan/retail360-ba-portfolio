# D06.17 — Requirements Verification and Validation Report

`R360_P06_RequirementsVerificationValidationReport_v1.0`
**Date:** 16 September 2026 · **Evidence type:** Simulated · **Owner:** Lead BA

> `[Applied knowledge: Requirements verification · Requirements validation · Conflicting requirements · Vague requirements]`

> **Evidence note.** Verification is scripted on the real requirement set (`model/r6checks.py`). Validation is a walk-through against simulated stakeholder statements and the real baseline numbers; no real stakeholder took part.

## 1. Summary
- 12 business, 46 functional, 6 transition and 16 non-functional requirements; 22 rules; 46 stories; 81 scenarios were checked.
- Eight classes of check ran. After fixes, **none fails** except one accepted gap (FR-38 has no story) and two deferred stories (US-41, US-42) that are too large to start.
- **5 vague-word hits** were found; one was rewritten and four stay because a number is attached.
- **Seven conflicts or tensions** were found; five were resolved or clarified and two stay open (ISS-04, ISS-09).
- Validation found **one real gap**: the adoption indicator required by DEC-08 was missing from FR-36. It is fixed (LOG-10).
- Must is 72% of effort, above the 60% guide: flagged as RSK-21, not resolved.

## 2. Verification (are we writing it right)
| # | Check | Method | Result |
|---|---|---|---|
| 1 | Every requirement has ID, statement, priority, source and verification method | Script | Pass. The first run flagged 21 items because an empty rule column is legal; the check was corrected, no requirement changed |
| 2 | Every business requirement is traced to a requirement or story | Script | Pass (12 of 12) |
| 3 | Every Must FR and TR has a story and a scenario | Script | Pass after adding US-43, 44, 45 (three TRs had no story: LOG-09) |
| 4 | No link points to an ID that does not exist | Script | Pass (0 dangling) |
| 5 | Story priority equals highest linked requirement priority | Script | Pass (0 mismatches) after LOG-02 and LOG-06 |
| 6 | Vague words without a measure | Script (word list) | See section 4 |
| 7 | Duplicates (word overlap above 60%) among FRs | Script | Pass (0 pairs) |
| 8 | Story form (INVEST) | Script and judgement | See D06.11: 276 checks; the only Fails are in the two deferred stories |
| 9 | RTM coverage | Formulas in D06.16 | Pass; 9 requirements have no earlier-phase source (section 6) |

## 3. Conflicting requirements
| ID | Conflict | Between | Resolution | Status |
|---|---|---|---|---|
| C1 | Weekend release against stale stock: an order can be released on a stock figure up to an hour old | FR-12 and FR-02, RULE-01 | Accepted. A short pick raises an exception (FR-19), which is the safety net; the count of short picks after release is added to the weekly review | Resolved by design |
| C2 | Exceptions cannot close until the customer is told, but some customers have no email or phone | FR-22 and FR-21 | FR-21 extended with a call task (LOG-04) | Resolved |
| C3 | Approval clock of 48 h at CFO tier against an interim target of 36 h mean | RULE-06 and BR-04 | Not a conflict: 36 h is a mean, 48 h a maximum. The note is kept so the owner does not read them as the same | Clarified |
| C4 | Draft use case priorities differ from this matrix | D04.13 and D06.07 | Five priorities changed through CR-03 | Resolved |
| C5 | Privacy asks for minimum customer data; audit asks for a long record | NFR-06 and NFR-07 | Audit entries hold IDs only (LOG-05) | Resolved |
| C6 | Count tolerance of 5% against the 98% long-term accuracy target | RULE-12 and KPI-01 | Tolerance decides recount, not the accuracy target; both stay. Confirmation needed | Open: ISS-04 |
| C7 | Paid-hours training for every user against a fixed AUD 120,000 build cost | TR-01 and D05.07 | No explicit training line is visible in the OPT-02 estimate | Open: ISS-09 |

## 4. Vague requirements
| Where | Word | Original wording or context | Action |
|---|---|---|---|
| RULE-02 | working period | Released "within the next working period" | Rewritten: 4 trading hours, 12 hours at weekends (LOG-03) |
| NFR-01 | quickly | A stock lookup returns quickly at peak | Kept: measure is 95% within 3 seconds at 50 users |
| NFR-08 | quick | Core tasks are quick to do on the floor | Kept: 3 actions or fewer; 2 hours of training |
| NFR-16 | promptly | Customers are told promptly | Kept: within 15 minutes |
| BR-02 | promptly | Release paid orders promptly | Kept: 60% within 4 h; weekend wait under 12 h |

The word list is only a start. It cannot catch a vague idea written in plain words, so the first reading by the Product Owner and developers is still needed.

## 5. Validation (are we writing the right thing)
### 5.1 Stakeholder statements against requirements (simulated)
| Statement (simulated, for this report) | Who | Maps to | Covered? |
|---|---|---|---|
| Weekend orders just sit until Monday, and nobody can tell what is on the shelf. | ST-08 | BR-01, BR-02; FR-06, FR-12 | Yes |
| Customers ring us because nobody tells them anything. | ST-10 | BR-03; FR-21, FR-22 | Yes |
| Anything over a small amount waits in someone's inbox. | ST-09 | BR-04; FR-25, FR-27 | Yes |
| We refund first and look at the item later. | ST-10 | BR-05; FR-32 | Yes |
| I can probably get an hourly export out of the old POS but I have not tried. | ST-12 | ASM-03; FR-02; ISS-10 | Yes, as a fallback |
| I need to know who changed a stock figure. | ST-16 | BR-08; FR-40 | Yes |
| Every store does returns its own way. | ST-07 | BR-06; TR-03; US-38 | Yes |
| Show me the numbers that tell me whether it is working. | ST-03 | BR-07; FR-36 | Yes after LOG-10 |

### 5.2 DEC-08 evidence-check conditions against requirements
| Condition (D05.13) | Requirements that produce the evidence | Result |
|---|---|---|
| IT proves the hourly export (ASM-03) | FR-02, NFR-03, US-07 | Covered |
| Count accuracy above 85% | FR-03, FR-04, FR-36; US-03, US-04, US-33 | Covered |
| Return check rate above 90% | FR-31, FR-32, FR-36; US-28, US-29, US-46 | Covered |
| Orders released within 4 h rising from 14.8% | FR-10 to FR-12, FR-36; US-09, US-10, US-33 | Covered |
| Owners named | US-39, RULE-14 | Covered |
| Adoption above 70% by week 12 of pilot (D05.09) | FR-36 (weekly active users), TR-01, TR-02 | **Gap found and fixed:** FR-36 did not include adoption (LOG-10) |

## 6. Items with no earlier-phase source
FR-29, FR-37, FR-41, FR-43, FR-44, FR-46, TR-03, NFR-02, NFR-04 trace to a business requirement only. FR-29, 37 and 41 are new in this phase; FR-43, 44 and 46 are deferred; TR-03 follows from BO-06; NFR-02 and NFR-04 are proposals. This is stated rather than hidden.

## 7. Open issues
| ID | Question | Affects | Owner | Status |
|---|---|---|---|---|
| ISS-03 | Who is the on-duty supervisor for weekend release at each of the 12 sites? A rota does not exist in the evidence. | US-10 | ST-08 | Open |
| ISS-04 | Count tolerance of 5% or 3 units (RULE-12) is a proposal; Warehouse Manager has not confirmed it. | US-03, US-05 | ST-08 | Open |
| ISS-05 | Agent refund limit of AUD 250 (RULE-10) is a proposal; Customer Service Manager has not confirmed it. | US-31 | ST-10 | Open |
| ISS-06 | Audit retention (7 years assumed, NFR-07) is not confirmed by Legal. | US-36 | ST-12 | Open |
| ISS-07 | Team velocity of 20 points per two-week sprint is an assumption; no delivery team exists yet. | Sprint plan | ST-04 | Open |
| ISS-08 | Approval clock limits (RULE-06: 8 h, 24 h, 48 h) are proposals; approvers have not confirmed them. | US-25 | ST-09 | Open |
| ISS-09 | Training in paid hours (TR-01) is not an explicit cost line in the AUD 120,000 OPT-02 estimate (D05.07). | US-40 | ST-03 | Open |
| ISS-10 | The hourly stock export is unproven (ASM-03). FR-02 falls back to twice daily; the evidence check around 9 Nov decides. | US-07 | ST-12 | Open |

## 8. Risks and limits
- **RSK-21 (new): Must scope may exceed capacity.** Must is 72% of 173 points; at the assumed 20 points per sprint, Must finishes in sprint 8, around early February 2027, so pilot go-live is about **April 2027**. Probability 4, impact 3, score 12. Response: measure velocity after sprint 2; Product Owner decides demotion (D06.07).
- **Funding gate.** DEC-08 releases AUD 20,000 now and AUD 120,000 only after the evidence check (about 9 Nov 2026). Build sprint 1 therefore starts about 16 Nov at the earliest. If the conditions fail, nothing is built and the requirements stay as a recorded baseline. An earlier version of this plan started sprints on 5 Oct; that conflicted with DEC-08 and was corrected during this check. Whether any of the AUD 20,000 may pay for early build work is not stated in D05.13 and needs the CFO.
- No estimate exists of what this scope costs. Phase 08 designs and estimates; it may show OPT-02 cannot buy all Must items.
- Verification by script finds form errors, not wrong ideas. Validation here is simulated and cannot replace stakeholders.

## 9. Conclusion
The baseline is fit to sign (role-played) with eight open issues and one flagged risk. Nothing in it contradicts DEC-08.


---
> **Fictional case study.** Retail360 is an invented retailer. All figures are synthetic; interviews, workshops and sign-offs are simulated or role-played. AI use: see README, “How AI was used”.
