# D08.03 — Power Platform Environment Design

`R360_P08_PowerPlatformEnvironmentDesign_v1.0`
**Date:** 6 November 2026 · **Evidence type:** Design-only · **Owner:** Lead BA

> `[Applied knowledge: Ch 39 Power Platform · Environments · Admin centre · Solutions and ALM · Release control]`

> A design for three environments with a solution-based release path. It respects the peak freeze (RULE-19, NFR-14): nothing reaches production before the pilot on 15 March 2027, and Test is where the UAT of 1 to 12 March is run (D07.04).

## 1. Environments
| ID | Name | Type | Purpose | Data | Who works here | Ready by |
|---|---|---|---|---|---|---|
| ENV-01 | R360-DEV | Developer or sandbox | Build and unit test | Synthetic only | Partner developers (makers), Lead BA | Sprint 1, 16 Nov 2026 (T10) |
| ENV-02 | R360-TEST | Sandbox | Integration test, sprint reviews, UAT | Synthetic or anonymised copy; no customer data | Tester, champions, head-office users (read and test) | Sprint 3 (reviews), UAT 1 Mar 2027 |
| ENV-03 | R360-PROD | Production (managed environment) | Live use from the pilot | Real operational data | All staff by role | Before G6, 12 Mar 2027 |

The tenant default environment is **not used**: its connectors are restricted by DLP (D08.05) and makers are not given access. All three environments are in the Australia region (data residency, privacy). Developer and Test cost no extra licence for makers only if they hold a Developer plan; end users who test in Test need the same licence as production (to confirm with the licensing partner, ISS-17).

## 2. Solution strategy
- One solution, **Retail360Core**, publisher `Retail360` with prefix `r360`. Contents: tables, security roles, canvas app, model-driven app, flows, environment variables, connection references, choices.
- Development in ENV-01 as an **unmanaged** solution; ENV-02 and ENV-03 receive a **managed** solution only. No change is made directly in Test or Production.
- **Environment variables** hold site list, mailbox address, SFTP path and the notification endpoint; **connection references** hold the service account connections, so the same solution deploys without edits.
- Version number follows the sprint: 1.n.0 per sprint, 1.n.x for fixes.

## 3. Release path (ALM)
| Step | From | To | Gate | Evidence kept |
|---|---|---|---|---|
| 1 Commit | Dev solution export | Source control (zip and unpacked) | Developer; peer review | Commit record |
| 2 Deploy to Test | Export from Dev | ENV-02 (managed import) | Sprint review; tester smoke test | Test Register entry (D07.17) |
| 3 Accept | ENV-02 | — | Product Owner accepts stories (Definition of Done) | Sprint review record |
| 4 Deploy to Prod | Same managed package | ENV-03 | Gate G6, then wave go/no-go; freeze check (NFR-14) | Change request or release record |
| 5 Roll back | Previous managed version | ENV-03 | Severity 1 open after 2 days (D07.10) | Rollback record |

Power Platform pipelines can automate steps 2 and 4; the design starts with a manual checklist and adds pipelines if the partner team has them set up (not verified).

## 4. Admin centre settings (design)
| Setting | Value | Reason |
|---|---|---|
| Managed Environments | On for ENV-03, off for DEV | Usage insights, sharing limits, solution checker enforcement |
| Environment security group | One Entra group per environment | Only named people can enter |
| Sharing limits | Canvas app cannot be shared with everyone; max share to security groups | Least privilege (NFR-05) |
| Solution checker | On export and before Production import | Quality gate |
| Backups | Production system backups; manual backup before each production release | NFR-04: restore point at most 24 hours old, service back within 4 hours. Platform backup retention was not verified; the requirement is not yet shown to be met |
| Tenant analytics and capacity alerts | On; alert at 80% of Dataverse capacity | RSK-32 |
| Environment admin | IT administrator (SR-10), two people | Cover for leave |
| Maker access | Partner developers in ENV-01 only; none in Prod | Release control |

## 5. Capacity and licence link
Volumes and licences are estimated in D08.04. Each environment draws on the tenant capacity pool; Dataverse capacity in the three environments together must fit the entitlement. The estimate is above the quoted entitlement for three years, so an archive rule for audit entries older than 24 months or extra capacity must be decided before G6 (ISS-17).

## 6. Freeze and dates
| Date | Event |
|---|---|
| 9 to 13 Nov 2026 | Environments created and checked (T10; RSK-28) |
| 17 Nov 2026 to 31 Jan 2027 | Freeze: build only in ENV-01 and ENV-02; no ENV-03 change |
| 1 to 12 Mar 2027 | UAT in ENV-02 |
| 12 Mar 2027 | G6; ENV-03 receives the first managed release |

## 7. Risks and open items
RSK-28 (environments and licences not ready), RSK-32 (capacity and licence facts unverified). Tenant name, region choice and who owns the Microsoft tenant admin role are not known; they are assumed to sit with IT (ST-12).


---
> **Fictional case study.** Retail360 is an invented retailer. All figures are synthetic; meetings, walkthroughs and sign-offs are simulated or role-played. No Microsoft tenant, Power Apps Studio or Dataverse environment was used: designs and prototypes are specifications and HTML mock-ups. AI use: see README, “How AI was used”.