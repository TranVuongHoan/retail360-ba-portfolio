# D01.10 — PRELIMINARY PROJECT SCOPE

`R360_P01_PreliminaryScope_v1.0`
**Date:** 15 July 2026 · **Evidence type:** Actual (authored) · **Owner:** Lead BA

> `[Applied knowledge: Ch 22 Scope definition · Ch 8 Business requirements context · Ch 3–5 Objectives]`

**Status:** *Preliminary.* Scope is refined by the investigation (Phase 02) and fixed by the business case (Phase 05) and baselined requirements (Phase 06). Until then this is the boundary against which change is judged.

---

## 1. Context: what is inside the boundary

```mermaid
flowchart LR
    subgraph IN["In scope"]
        STK["Stock record"]
        ORD["Order workflow"]
        PUR["Purchase approval"]
        RET["Returns workflow"]
        CUS["Customer record and chatbot"]
        REP["Management reporting"]
        SEC["Access control and audit trail"]
    end
    POS["Legacy POS"] <--> STK
    WEB["Website"] <--> STK
    WEB --> ORD
    CAR["Carrier portals"] --> ORD
    SUP["Suppliers"] <--> PUR
    IN --> ACC["Accounting package<br/>export only"]
    classDef out fill:#eee,stroke:#999,color:#555
    class ACC out
```

The accounting package is touched only through an export. The website is changed only where it must read stock and send orders.

---

## 2. In-scope modules

| ID | Module | Solves | Objective | Sites |
|---|---|---|---|---|
| M-01 | Shared stock record and synchronisation | BP-01 | BO-01 | 12 stores, 2 warehouses, website |
| M-02 | Order release and fulfilment workflow | BP-02 | BO-02 | Warehouses, stores for click and collect |
| M-03 | Purchase request and approval workflow | BP-03 | BO-03 | Procurement, warehouses, stores |
| M-04 | Returns and refunds workflow | BP-05 | BO-04 | Stores, Customer Service, warehouses |
| M-05 | Single customer record and service chatbot | BP-04, BP-08 | BO-04 | Customer Service, website |
| M-06 | Management reporting dashboard | BP-06 | BO-05 | Head office, store and warehouse managers |
| M-07 | Role-based access and audit trail | BP-07 | BO-05 | All modules |
| M-08 | Standard store process, training and adoption support | BP-09, BP-10 | BO-06 | All stores |

Coverage: all ten business problems are addressed by at least one module. BP-08 is addressed partly by M-05 and mainly as a side effect of M-01 and M-02 (fewer "where is my order" contacts), a hypothesis tested in Phase 02.

---

## 3. Out of scope

| Excluded | Why | Where it goes |
|---|---|---|
| Replacing accounting or payroll | Not linked to a business problem; large cost | Future initiative |
| Website redesign or new storefront | Not a problem named in the plan | Omnichannel backlog |
| New POS hardware or store refits | Cost; not needed to meet the objectives | Review after Phase 08 |
| Carrier and supplier contract changes | Commercial negotiation, not a system change | Procurement |
| Marketing campaigns and loyalty | No problem statement | Marketing |
| New warehouses; range changes | Not a process problem | Executive |
| Data from before FY2024 | Not needed to establish baselines | None |

---

## 4. Sites, users and volumes

| Item | Scope |
|---|---|
| Stores | 12 (SA 6, VIC 4, NSW 2) |
| Warehouses | 2 (WH-01 Edinburgh Parks, WH-02 Truganina) |
| Users in scope | About 150 frontline users plus head office users |
| Volume | 180,000 fulfilment orders a year; 5,000 active SKUs |
| Pilot sites | WH-01, Marion, Modbury |

---

## 5. Assumptions and constraints affecting scope

Constraints `CON-01` to `CON-05` and assumptions `ASM-01` to `ASM-07` are defined in `D01.09` §9. Most relevant here: the freeze (`CON-03`) means store-facing configuration cannot be introduced to live stores between 17 November 2026 and 31 January 2027, and the legacy POS interface (`ASM-03`) decides how real-time M-01 can be.

---

## 6. Acceptance of scope

Scope is accepted when:

1. Every in-scope module traces to a business problem and an objective (see §2).
2. Every business problem is either addressed or explicitly excluded.
3. The Steering Committee has approved the baseline at Gate G3 (18 Sep 2026).

---

## 7. Change rule

Any request that adds, removes or changes a module, site or user group is logged as a change request (`CR-nn`), assessed by the BA for impact on objectives, cost and the freeze, and decided under the rights in `D01.09` §8. Nothing is added to the build without a traced business problem.

> **Fictional case study.** Scope is scenario-based and will be refined by evidence in later phases.
