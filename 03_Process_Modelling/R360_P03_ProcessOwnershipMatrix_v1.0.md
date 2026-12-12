# D03.13 — PROCESS OWNERSHIP MATRIX

`R360_P03_ProcessOwnershipMatrix_v1.0` · workbook: `R360_P03_ProcessOwnership_v1.0.xlsx`
**Date:** 27 August 2026 · **Evidence type:** DESIGN-ONLY (proposal for sponsor decision) · **Owner:** Lead BA

> `[Applied knowledge: Ch 11 Process ownership · RASCI (Ch 8, from D02.15) · Decision rights · Single accountability]`

---

## 1. Purpose

Phase 02 found three steps in the order-to-resolution flow with none or two accountable owners (AS-02, AS-08, AS-09). This matrix names **one accountable owner for every process and every To-Be step**, and shows where decision rights sit. Names are **proposals** for the sponsor (ST-02); nobody has been appointed.

## 2. Process owners (proposed)

| Process | Owner (role) | Person | KPIs owned | Decision rights | Escalates to |
|---|---|---|---|---|---|
| PRC-01 Online order to delivery | Head of Omnichannel and Product Owner | Aisha Karim (ST-05) | KPI-03, 04, 05 | Release rules, exception handling, carrier choice with Warehouse Manager | COO |
| PRC-02 Store-assisted and click and collect | Head of Omnichannel (standard); store managers execute | Aisha Karim | KPI-13 | Standard store steps, local variation rule | COO |
| PRC-03 Purchase request and approval | Procurement Manager | Hamza Qureshi (ST-09) | KPI-06 | Tier rules, fast lane, supplier template | CFO |
| PRC-04 Returns and refunds | Customer Service Manager | Sophie Kowalski (ST-10) | KPI-11 | Returns standard, refund limits (with Finance) | COO |
| PRC-05 Customer enquiry and resolution | Customer Service Manager | Sophie Kowalski | KPI-07, 08 | Templates, chatbot hand-over | COO |
| PRC-06 Stock count and adjustment | Warehouse Manager | Craig Mulholland (ST-08) | KPI-01, 02 | Count schedule, adjustment limits | COO |
| PRC-07 Inter-site transfer | Warehouse Manager | Craig Mulholland | KPI-01 | Transfer priority | COO |
| PRC-08 Receiving and putaway | Warehouse Manager | Craig Mulholland | KPI-01 | Location standards | COO |
| PRC-09 Management reporting | CFO (delegated to finance lead) | Priya Raman (ST-03) | KPI-09 | KPI definitions | CEO |
| PRC-10 Access and customer data | IT Manager (Security consulted) | Vikram Desai (ST-12) | KPI-12 | Access rules, retention | COO |
| PRC-11 Training and onboarding | COO (delegated to a change lead) | Daniel Nguyen (ST-02) | KPI-10 | Training calendar, freeze exceptions | CEO |
| PRC-12 Carrier dispatch and tracking | Warehouse Manager | Craig Mulholland | KPI-04 (shared) | Carrier performance review | COO |

## 3. To-Be RASCI

Every step has exactly one accountable role and at least one responsible role; the workbook checks each step: **13 of 13 pass**. Steps TB-01 to TB-11 correspond to the As-Is steps AS-01 to AS-11; TB-12 and TB-13 are added because the To-Be makes transfers and counts explicit steps.

| Step | A | R | Change from As-Is |
|---|---|---|---|
| TB-02 Check and reserve stock | Warehouse Manager | Warehouse and store staff | **AS-02 had no owner** |
| TB-03 Release order | Warehouse Manager | Warehouse staff | Now event-based |
| TB-06 Track delivery and resolve exceptions | Omnichannel | Customer Service | Single owner of order status |
| TB-08 Accept a return | Customer Service | Store and warehouse staff | **AS-08 had two accountable parties** |
| TB-09 Decide a refund | Customer Service | Customer Service, Store Mgr | **AS-09 had no owner** and no written limit |
| TB-10 Purchase approval | Procurement | Procurement, Finance | Approval by tier |
| TB-12 Transfer | Warehouse Manager | Warehouse staff | Was unowned (email) |

## 4. Concentration risk

| Person | Processes owned |
|---|---|
| Craig Mulholland | 4 (PRC-06, 07, 08, 12) |
| Aisha Karim | 2 |
| Sophie Kowalski | 2 |
| Others | 1 each |

The Warehouse Manager would own four processes while also running two sites through the project and the peak. This is a capacity risk, not a design preference (RSK-01 change capacity). Options for the sponsor: appoint a stock-accuracy lead under the Warehouse Manager, or move PRC-12 to Omnichannel. No option is chosen here.

## 5. Decisions needed from the sponsor

| # | Decision | Why |
|---|---|---|
| 1 | Confirm or change each proposed owner | Ownership is a management decision, not a modelling one |
| 2 | Set written refund limits for PRC-04 | AS-09 has no written limit |
| 3 | Decide where Warehouse Manager workload is relieved | Concentration |
| 4 | Confirm PRC-09 is owned by the CFO, who is the sceptical stakeholder (ST-03) | Ownership may convert scepticism or entrench it |

## 6. Limits

Names are proposals made without interviewing the proposed owners; capacity to own is untested; PRC-02 execution sits with 12 store managers, so "one owner" there is the owner of the standard, not of every store.

> **Fictional case study.**
