from p6lib import *
from collections import Counter
WON="Won't"
mu=Counter(f[3] for f in FR);pts=Counter()
for _u in US: pts[_u[7]]+=_u[6];live=sum(pts.values())-pts[WON]
mp=pts['Must']
t=head('RequirementsVerificationValidationReport','Requirements Verification and Validation Report','D06.17','Requirements verification · Requirements validation · Conflicting requirements · Vague requirements',ev='Simulated')
t+=f"""> **Evidence note.** Verification is scripted on the real requirement set (`model/r6checks.py`). Validation is a walk-through against simulated stakeholder statements and the real baseline numbers; no real stakeholder took part.

## 1. Summary
- {len(BR)} business, {len(FR)} functional, {len(TR)} transition and {len(NFR)} non-functional requirements; {len(RULES)} rules; {len(US)} stories; {len(AC)} scenarios were checked.
- Eight classes of check ran. After fixes, **none fails** except one accepted gap (FR-38 has no story) and two deferred stories (US-41, US-42) that are too large to start.
- **5 vague-word hits** were found; one was rewritten and four stay because a number is attached.
- **Seven conflicts or tensions** were found; five were resolved or clarified and two stay open (ISS-04, ISS-09).
- Validation found **one real gap**: the adoption indicator required by DEC-08 was missing from FR-36. It is fixed (LOG-10).
- Must is {mp*100//live}% of effort, above the 60% guide: flagged as RSK-21, not resolved.

## 2. Verification (are we writing it right)
"""
t+=tbl(['#','Check','Method','Result'],[(1,'Every requirement has ID, statement, priority, source and verification method','Script','Pass. The first run flagged 21 items because an empty rule column is legal; the check was corrected, no requirement changed'),(2,'Every business requirement is traced to a requirement or story','Script','Pass (12 of 12)'),(3,'Every Must FR and TR has a story and a scenario','Script','Pass after adding US-43, 44, 45 (three TRs had no story: LOG-09)'),(4,'No link points to an ID that does not exist','Script','Pass (0 dangling)'),(5,'Story priority equals highest linked requirement priority','Script','Pass (0 mismatches) after LOG-02 and LOG-06'),(6,'Vague words without a measure','Script (word list)','See section 4'),(7,'Duplicates (word overlap above 60%) among FRs','Script','Pass (0 pairs)'),(8,'Story form (INVEST)','Script and judgement','See D06.11: 276 checks; the only Fails are in the two deferred stories'),(9,'RTM coverage','Formulas in D06.16','Pass; 9 requirements have no earlier-phase source (section 6)')])
t+="\n## 3. Conflicting requirements\n"
t+=tbl(['ID','Conflict','Between','Resolution','Status'],[('C1','Weekend release against stale stock: an order can be released on a stock figure up to an hour old','FR-12 and FR-02, RULE-01','Accepted. A short pick raises an exception (FR-19), which is the safety net; the count of short picks after release is added to the weekly review','Resolved by design'),('C2','Exceptions cannot close until the customer is told, but some customers have no email or phone','FR-22 and FR-21','FR-21 extended with a call task (LOG-04)','Resolved'),('C3','Approval clock of 48 h at CFO tier against an interim target of 36 h mean','RULE-06 and BR-04','Not a conflict: 36 h is a mean, 48 h a maximum. The note is kept so the owner does not read them as the same','Clarified'),('C4','Draft use case priorities differ from this matrix','D04.13 and D06.07','Five priorities changed through CR-03','Resolved'),('C5','Privacy asks for minimum customer data; audit asks for a long record','NFR-06 and NFR-07','Audit entries hold IDs only (LOG-05)','Resolved'),('C6','Count tolerance of 5% against the 98% long-term accuracy target','RULE-12 and KPI-01','Tolerance decides recount, not the accuracy target; both stay. Confirmation needed','Open: ISS-04'),('C7','Paid-hours training for every user against a fixed AUD 120,000 build cost','TR-01 and D05.07','No explicit training line is visible in the OPT-02 estimate','Open: ISS-09')])
t+="\n## 4. Vague requirements\n"
t+=tbl(['Where','Word','Original wording or context','Action'],[('RULE-02','working period','Released "within the next working period"','Rewritten: 4 trading hours, 12 hours at weekends (LOG-03)'),('NFR-01','quickly','A stock lookup returns quickly at peak','Kept: measure is 95% within 3 seconds at 50 users'),('NFR-08','quick','Core tasks are quick to do on the floor','Kept: 3 actions or fewer; 2 hours of training'),('NFR-16','promptly','Customers are told promptly','Kept: within 15 minutes'),('BR-02','promptly','Release paid orders promptly','Kept: 60% within 4 h; weekend wait under 12 h')])
t+="\nThe word list is only a start. It cannot catch a vague idea written in plain words, so the first reading by the Product Owner and developers is still needed.\n"
t+="\n## 5. Validation (are we writing the right thing)\n### 5.1 Stakeholder statements against requirements (simulated)\n"
t+=tbl(['Statement (simulated, for this report)','Who','Maps to','Covered?'],[('Weekend orders just sit until Monday, and nobody can tell what is on the shelf.','ST-08','BR-01, BR-02; FR-06, FR-12','Yes'),('Customers ring us because nobody tells them anything.','ST-10','BR-03; FR-21, FR-22','Yes'),('Anything over a small amount waits in someone\'s inbox.','ST-09','BR-04; FR-25, FR-27','Yes'),('We refund first and look at the item later.','ST-10','BR-05; FR-32','Yes'),('I can probably get an hourly export out of the old POS but I have not tried.','ST-12','ASM-03; FR-02; ISS-10','Yes, as a fallback'),('I need to know who changed a stock figure.','ST-16','BR-08; FR-40','Yes'),('Every store does returns its own way.','ST-07','BR-06; TR-03; US-38','Yes'),('Show me the numbers that tell me whether it is working.','ST-03','BR-07; FR-36','Yes after LOG-10')])
t+="\n### 5.2 DEC-08 evidence-check conditions against requirements\n"
t+=tbl(['Condition (D05.13)','Requirements that produce the evidence','Result'],[('IT proves the hourly export (ASM-03)','FR-02, NFR-03, US-07','Covered'),('Count accuracy above 85%','FR-03, FR-04, FR-36; US-03, US-04, US-33','Covered'),('Return check rate above 90%','FR-31, FR-32, FR-36; US-28, US-29, US-46','Covered'),('Orders released within 4 h rising from 14.8%','FR-10 to FR-12, FR-36; US-09, US-10, US-33','Covered'),('Owners named','US-39, RULE-14','Covered'),('Adoption above 70% by week 12 of pilot (D05.09)','FR-36 (weekly active users), TR-01, TR-02','**Gap found and fixed:** FR-36 did not include adoption (LOG-10)')])
t+="\n## 6. Items with no earlier-phase source\nFR-29, FR-37, FR-41, FR-43, FR-44, FR-46, TR-03, NFR-02, NFR-04 trace to a business requirement only. FR-29, 37 and 41 are new in this phase; FR-43, 44 and 46 are deferred; TR-03 follows from BO-06; NFR-02 and NFR-04 are proposals. This is stated rather than hidden.\n\n## 7. Open issues\n"
t+=tbl(['ID','Question','Affects','Owner','Status'],ISS)
t+=f"""
## 8. Risks and limits
- **RSK-21 (new): Must scope may exceed capacity.** Must is {mp*100//live}% of {live} points; at the assumed {VELOCITY} points per sprint, Must finishes in sprint 8, around early February 2027, so pilot go-live is about **April 2027**. Probability 4, impact 3, score 12. Response: measure velocity after sprint 2; Product Owner decides demotion (D06.07).
- **Funding gate.** DEC-08 releases AUD 20,000 now and AUD 120,000 only after the evidence check (about 9 Nov 2026). Build sprint 1 therefore starts about 16 Nov at the earliest. If the conditions fail, nothing is built and the requirements stay as a recorded baseline. An earlier version of this plan started sprints on 5 Oct; that conflicted with DEC-08 and was corrected during this check. Whether any of the AUD 20,000 may pay for early build work is not stated in D05.13 and needs the CFO.
- No estimate exists of what this scope costs. Phase 08 designs and estimates; it may show OPT-02 cannot buy all Must items.
- Verification by script finds form errors, not wrong ideas. Validation here is simulated and cannot replace stakeholders.

## 9. Conclusion
The baseline is fit to sign (role-played) with eight open issues and one flagged risk. Nothing in it contradicts DEC-08.
"""
w('R360_P06_RequirementsVerificationValidationReport_v1.0.md',t)

# ---------- D06.18
t=head('RequirementsSignOffRecord','Requirements Sign-off Record','D06.18','Requirements sign-off · Baseline · Approval conditions',date='18 September 2026',ev='Simulated',extra=' · **Decision:** DEC-11')
t+=f"""> **Role-play notice.** No real person signed. The record shows what a sign-off would say, so the case study can continue. A real sign-off may add conditions or refuse items, which would change Phase 07 onward.

## 1. What is being signed
Requirements baseline **v1.0** (18 Sep 2026): {len(BR)} business, {len(FR)} functional ({mu['Must']} Must), {len(TR)} transition and {len(NFR)} non-functional requirements; {len(RULES)} business rules; {len(US)} stories ({sum(u[6] for u in US)} points) with {len(AC)} scenarios; change set CR-01 to CR-04; the sprint plan in D06.10.

## 2. What signing means
Signers agree the requirements say what they need for the staged route (DEC-08). They do **not** agree a budget, a design or a go-live date, and they do not confirm the proposed values listed in section 4.

## 3. Sign-off
"""
t+=tbl(['Role','Person','Scope signed','Decision','Condition'],[('Sponsor','Daniel Nguyen (ST-02)','Whole baseline, CR-01 to CR-03','Approved',''),('CFO','Priya Raman (ST-03)','BR-11, benefits, scope against funding','Approved with condition','ISS-09 (training cost) confirmed; AUD 120,000 release follows the evidence check'),('Project Manager','Tom Whitfield (ST-04)','Plan, schedule, change set','Approved',''),('Product Owner','Aisha Karim (ST-05)','Priority, backlog, CR-03','Approved','Reviews demotion candidates after sprint 2'),('Warehouse Manager','Craig Mulholland (ST-08)','EP-01, EP-02','Approved with condition','ISS-03 and ISS-04 closed before sprint 2 and 3'),('Procurement Manager','Hamza Qureshi (ST-09)','EP-04','Approved with condition','ISS-08 confirmed before sprint 4'),('Customer Service Manager','Sophie Kowalski (ST-10)','EP-03, EP-05','Approved with condition','ISS-05 confirmed before sprint 8; relief cover (TR-05) agreed'),('IT Manager','Vikram Desai (ST-12)','NFR, FR-02, interfaces','Approved with condition','ISS-06 and ISS-10; CR-04 decided at the evidence check'),('Security','Marcus Oyelaran (ST-16)','FR-39, FR-40, NFR-05 to NFR-07','Approved',''),('Solution Architect','Ingrid Larsen (ST-13)','Feasibility','Reviewed, not estimated','Estimate comes in Phase 08')])
t+="\n## 4. Proposed values not confirmed\nRULE-02 (4 h, 12 h), RULE-06 (8, 24, 48 h), RULE-10 (AUD 250), RULE-12 (5% or 3 units), RULE-14 (three processes), NFR-01 to NFR-04 and NFR-12 figures, velocity of 20 points. See D06.17 section 7.\n\n## 5. Decision DEC-11\nRequirements baseline v1.0 is the scope for design and prototype work in Phase 07 and 08. Later change goes through the change request process (D06.13). Recorded as role-played approved on 18 Sep 2026.\n\n## 6. Next\nGate G3 on 2 Oct 2026 (CR-01). Build starts only after the evidence check (about 9 Nov). Phase 07 and the design phases follow on request.\n"
w('R360_P06_RequirementsSignOffRecord_v1.0.md',t)
