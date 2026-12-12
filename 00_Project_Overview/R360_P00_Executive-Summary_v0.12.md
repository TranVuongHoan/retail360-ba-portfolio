# EXECUTIVE SUMMARY (DRAFT, UPDATED AT EACH GATE)

`R360_P00_Executive-Summary_v0.12` · **Status:** Final draft after Phase 12 · **Date:** 11 December 2026

> Fictional case study. Figures are invented.

## Where we are

All 12 phases are complete (174 of 174 deliverables), and the project is documented and designed, not delivered. Phase 01 showed a profitable but thinning retailer; Phase 02 investigated it on a **synthetic** 12-month dataset and simulated fieldwork; Phase 03 modelled how work is done and how it could be done; Phase 04 modelled the data and system behind it; Phase 05 built the business case; Phase 06 turned the staged route into requirements and a backlog; Phase 07 planned the delivery; Phase 08 designed the solution; Phase 09 tested the rules and the reporting design on data; Phase 10 tested what exists; Phase 11 planned the go-live; Phase 12 evaluated the benefits on simulation and closed the documentation. Everything below is from that fictional evidence.

## What the investigation found

1. The stock record is a nightly snapshot, wrong in about one line in five at count, and distrusted by staff. It is the main root cause of late, wrong and cancelled orders.
2. Orders are released by hand twice a day on weekdays; weekend-paid orders wait 56 hours against 18.
3. Three steps in the order-to-resolution flow have no accountable owner.
4. Four asserted baselines changed: processing time (29.6 h vs 24 h), purchase approval (58.8 h vs 48 h) and satisfaction (56.3% vs 68%) are worse; first response (10.5 h vs 12 h) is better.
5. Fixing the internal drivers lifts on-time delivery to about 84.5%, not the 95% target. A staged target is proposed for decision (DEC-06).

## What Phase 03 added

1. Four activities that no stakeholder described: keeping the stock record accurate, handling exceptions, tracking an order end to end, and maintaining the rules. Each now has a proposed owner.
2. Eight improvements need no new system and can start before the November freeze; they also measure what policy alone achieves.
3. **On the assumptions used, light automation or policy-only beat the scoped platform on net value, and the platform is negative on the leakage graded High or Medium.** This is a question for the business case, not a verdict: the tree excludes cash released from stock and avoided lost sales.
4. Four KPI targets (processing time, on-time delivery, approval time, satisfaction) are far beyond what the evidence supports.

## What Phase 04 added

1. A 22-table data model (152 attributes, 28 relationships) generated from one definition, so the ERD, SQL and dictionary agree. It loaded all 180,000 synthetic orders and related tables with no structural error.
2. Data rules run as SQL surfaced the same problems the investigation found: 5,128 refunds (about 31%) issued without the standard check, 331 expedited freight requests with no reason, and 546 orders with no category.
3. Six entities (customer, order line, stock movement, exception, notification, audit log) have no source today; the dataset supplied has no customers or order lines, so these are new design, not extracts.
4. The state diagrams make the leakage paths impossible by design (no refund before the check; no closed exception before the customer is told).

## What Phase 05 added

1. **The scoped platform does not pay on the evidence.** On a cashable leakage pool of AUD 518,377 a year, its 3-year net present value is about −AUD 247,000 (−AUD 97,000 over 5 years); it would need to recover about two thirds of the pool, above its own best case. A packaged system is worse. The same sign holds in all five sensitivities.
2. **Cheap, staged steps do pay.** Policy and standards (AUD 20,000) is positive in every trial; light automation (AUD 120,000) is positive in 65% of simulated trials over 3 years and 89% over 5. The staged route costs AUD 140,000 with a 3-year NPV of about AUD 54,000, assumption-based.
3. **Most gaps are not technology.** Seven of nine organisational gaps need owners, habits, capacity or decisions; congruence is 2.5 of 5 and capacity for change 2.30.
4. **Risk:** six High risks before treatment, none after; the main watch items are adoption, benefit evidence and the unproven hourly stock export.

## What Phase 06 added

1. **A requirements baseline for the staged route only:** 12 business, 46 functional, 6 transition and 16 non-functional requirements and 22 business rules; customer record, chatbot and integration are recorded and deferred.
2. **A backlog of 46 stories, 81 scenarios and 9 sprints** (173 points excluding deferred items). Must is 72% of effort, above the usual 60% guide; this is flagged as a risk (RSK-21), with three demotion candidates.
3. **Checks found real problems:** one story too large, three transition requirements with no story, seven conflicts (two still open), and a gap where the adoption indicator needed for the evidence check was missing.
4. **Timing:** DEC-08 releases the AUD 120,000 only after the evidence check (about 9 Nov), so build starts about 16 Nov and pilot go-live is about April 2027. Gate G3 moved to 2 Oct (role-played).
5. **Eight values are proposals no owner has confirmed** (for example the AUD 250 refund limit and the count tolerance).

## What Phase 07 added

1. **A delivery plan that follows the funding decision.** Build starts 16 Nov 2026, after the evidence check (9 Nov). Ten sprints carry all 173 points; Must is planned to finish in sprint 7. Gates are re-baselined: G4 9 Nov, G5 26 Feb 2027, G6 12 Mar, G7 4 Jun (CR-05 to CR-07, role-played).
2. **Schedule risk is high.** On an assumed velocity of 12 to 24 points a sprint, Must is done by 26 Feb in about 45% of simulated trials and by 12 Mar in about 88%. G5 is a target; G6 is the date to defend.
3. **A hybrid approach** (staged governance with Scrum sprints and Kanban for routine work) scored first on all three weight sets.
4. **31 risks** in the register (5 High before treatment, none after); 13 assumptions, 14 issues, 10 dependencies in the RAID log.
5. **Unresolved:** the cost of extending the window by about nine weeks (ISS-11), which budget line pays for October work before 9 Nov (ISS-12), and the chatbot deliverables in Phase 09 that conflict with the deferral (ISS-13). Ceremonies and estimates are simulated; no sprint has run.

## What Phase 08 added

1. **A design for the staged route, not a built system.** Twenty-one Dataverse tables (141 columns), 13 security roles, 12 connectors, 17 flows, three environments, a canvas app for the floor and a model-driven app for operations. Customer personal data stays out of Dataverse (RULE-18).
2. **Prototypes are HTML mock-ups, not Power Apps.** No Power Platform tenant was used. A browser test as each role found two real design defects (store associates could release orders; the executive viewer could open six screens); both were fixed.
3. **Walkthrough feedback is simulated** (10 items, role-played). The return check takes 7 actions against the target set in the design.
4. **Licence and capacity are not settled.** A list-price estimate gives about AUD 31,000 a year against the AUD 70,000 line, but the three-year Dataverse need (about 5.7 GB) is above the 2 GB entitlement quoted on one page, and pages disagree (ISS-17, RSK-32). Five new risks (RSK-32 to 36) and four issues (ISS-15 to 18) are logged.
5. **G4 (9 Nov) cannot pass on design alone:** the security review (ST-16), licence and capacity confirmation, the notification provider, the hourly export proof and the measured evidence-check indicators are still open.

## What Phase 09 added

1. **Rules tested on a year of data.** Replaying the designed rules on the FY2026 synthetic records shows that 31% of refunds (5,128 of 16,413) had no standard check, and that 89% of purchase requests took longer than the proposed approval limits when counted in elapsed hours. The second result is a question for Steering: the limits may be unrealistic, or they may describe the change wanted (ISS-20).
2. **A Power BI design that reconciles.** A star schema (13 tables, about 485,000 fact rows) and 30 measures agree with the Phase 02 baselines. Row-level security would have shown every purchase request to store managers; the design now blocks it.
3. **The chatbot is design only.** It was deferred (CR-02), so topics, flows, a rule-based prototype and sizing scenarios exist for Stage 2, but nothing is to be built before that is funded (DEC-14, proposed). Order status by order number alone has no way to check who is asking (ISS-19).
4. **Still not built in Power Platform.** No tenant, no Power BI Desktop and no Copilot Studio were used; no .pbix exists; DAX, Power Query and flow expressions were not run. No time or dollar saving is claimed.

## What Phase 10 added

1. **The tests are designed; the product is not tested.** 146 test cases, 24 user-acceptance scripts and a master plan exist. 81 cases were run, on an HTML mock-up, the rule functions, sample files and the synthetic data: 63 passed and 18 failed. 60 could not be run and 5 were blocked, because no system has been built. UAT has not been held and nobody has signed it.
2. **17 defects, two of them High.** There is no role to approve purchase requests of AUD 8,000 to 25,000 (414 of 1,250 FY2026 requests), and pickers and stores have wider write access to orders than the release rule allows. Seven prototype faults were fixed in a copy and retested with no regression. The rest are decisions or work for the build (ISS-23 to ISS-25).
3. **Exit criteria are not met.** Only 4 of 30 Must stories have every case run and passed on the mock-up. This is a result for the mock-up, not for the product. It is a reason to plan SIT in February and to name a tester now (RSK-45).
4. **Data would not pass the new rules unchanged.** 546 orders have no category and 1,141 have no delivery time; a migration decision is needed (ISS-25).

## What Phase 11 added

1. **A way to go live, not a go-live.** Phased deployment (a pilot at WH-01, Marion and Modbury on 15 March 2027, then waves on 12 April, 3 May and 17 May) beat big bang, parallel and ramped approaches on seven criteria in all 5,000 random re-weightings; the scores are judgement. Plans exist for cutover (five checkpoints), rollback (four levels), support, training (about 500 hours, proposed), manuals and hypercare.
2. **A migration rehearsal found real gaps.** Run on the FY2026 files, the load agreed in every control total, but six required Dataverse columns have no source (product name, four order-line fields, urgent flag), and none of the 62 open returns points to an open order: history orders must be loaded too (ISS-26, DEC-15 proposed).
3. **Readiness today: 2 of 38 items met, 0 of 5 G6 conditions met.** The go/no-go record shows where the evidence stands; the meeting, the decision and the go-live sign-off are blank and unsigned.
4. **New risks:** training overlaps UAT in the Test environment (RSK-46), the weekend count (RSK-47), no order lines in the feed (RSK-48) and no support roster (RSK-49).

## What Phase 12 added

1. **A simulated benefits result, not a business outcome.** With the leakage pool and recovery range from the business case, the staged route has a mean NPV of AUD 35,732 and a 64.4% chance of a positive NPV over three years; break-even needs about 19% of the leakage to be recovered. No KPI reaches its target in the simulated first year (about a quarter of each gap closes), so evaluation uses bands.
2. **The pilot cannot judge satisfaction.** About 280 survey replies in four weeks against about 1,520 per group needed to see +5 points; satisfaction is judged at the second post-implementation review (9 Aug 2027, proposed).
3. **Final traceability:** 68 requirements traced; 62 link to a business problem, 65 to a KPI; BP-04 is deliberately out of scope; FR-45, FR-46 and TR-05 have no business problem.
4. **Run and maintain:** maintenance plan, 11 service levels and a 39-item improvement backlog; the maintenance budget and a named analyst are still missing (ISS-28, RSK-50, RSK-51).
5. **Lessons, closure report, demo video, portfolio case study.** Closure is conditional and not signed; no handover has been accepted.

## What is at stake

Value leakage re-tested at **AUD 636,398** a year (was 712,746); 61.5% rests on medium or high evidence, 38.5% is still low. It is a set of graded hypotheses, not a business case.

## What we ask

Stage 1 funds of AUD 60,000 are used. This gate releases AUD 20,000 now and AUD 120,000 after an evidence check (about 9 November), and holds AUD 90,000 of Stage 2. Decisions DEC-06 to DEC-10 (staged targets, owners, staged route, benefit owners, 10% hurdle rate) are recorded as role-played at Gate G2 on 11 September.

## What could go wrong

Staff adoption (the largest swing in the scenarios), the unproven hourly stock export (RSK-16), the 95% target (RSK-15) and the peak freeze (DEC-03).

## Next

Gate G4 (9 November) still decides whether build starts on 16 November; the open items above decide whether it can pass. Nothing remains to document. Closure needs a build, user acceptance, a go/no-go and a named maintenance owner (see the closure report); Gate G7 (4 June 2027) has not been held. Real testing needs ENV-02 and a named tester (DEP-15, RSK-45); the 1 to 12 March UAT window has no spare day.
