# D01.02 — ORGANISATIONAL STRUCTURE

`R360_P01_OrganisationalStructure_v1.0`
**Date:** 8 July 2026 · **Evidence type:** Actual (authored diagram of a fictional structure) · **Owner:** Lead BA

> `[Applied knowledge: Ch 2 Organisational analysis · Ch 35 Microsoft Visio (source note in §5)]`

---

## 1. Purpose

To show who reports to whom, how many people sit in each unit, and, most usefully for a business analyst, **where a single business process crosses a reporting line**. Those crossings are where hand-offs, delays and disputes tend to live.

---

## 2. Reporting structure

```mermaid
flowchart TB
    CEO["CEO<br/>Rebecca Holloway<br/>ST-01"]
    COO["COO — Project Sponsor<br/>Daniel Nguyen<br/>ST-02"]
    CFO["CFO<br/>Priya Raman<br/>ST-03"]
    MKT["Marketing Manager<br/>Jordan Ellis<br/>ST-11 · 6 people"]
    CEO --> COO
    CEO --> CFO
    CEO --> MKT

    COO --> AM["2 Area Managers<br/>SA · VIC and NSW"]
    AM --> STORES["12 Store Managers ST-07<br/>102 people in stores"]
    COO --> WHM["Warehouse Manager<br/>Craig Mulholland ST-08<br/>26 people · WH-01 16 · WH-02 10"]
    COO --> CSM["Customer Service Manager<br/>Sophie Kowalski ST-10<br/>14 people"]
    COO --> PROC["Procurement Manager<br/>Hamza Qureshi ST-09<br/>6 people"]
    COO --> ECOM["Head of Omnichannel — Product Owner<br/>Aisha Karim ST-05<br/>6 people incl. Project Manager ST-04"]

    CFO --> FIN["Finance team<br/>7 people incl. Security and<br/>Compliance Officer ST-16<br/>Marcus Oyelaran"]
    CFO --> IT["IT Manager<br/>Vikram Desai ST-12<br/>5 people"]
    CFO --> HR["People and Culture<br/>3 people"]
```

Partner roles (Solution Architect, developers, testers) join the project later and do not appear in the Retail360 structure.

---

## 3. Headcount by unit (FY2026)

| Unit | Reports to | People | Share | Note |
|---|---|---|---|---|
| Stores | COO through two Area Managers | 102 | 56.7% | 12 managers, 90 staff; 44 casual |
| Warehouses | COO | 26 | 14.4% | WH-01 16, WH-02 10 |
| Customer Service | COO | 14 | 7.8% | Overtime and agency cover in FY2026 |
| Procurement | COO | 6 | 3.3% | |
| E-commerce and Omnichannel | COO | 6 | 3.3% | Includes Product Owner and Project Manager |
| Finance | CFO | 7 | 3.9% | Includes risk and compliance |
| IT | CFO | 5 | 2.8% | |
| Marketing | CEO | 6 | 3.3% | |
| People and Culture | CFO | 3 | 1.7% | |
| Executive and area leadership | CEO | 5 | 2.8% | CEO, COO, CFO, two Area Managers |
| **Total** | | **180** | **100%** | Head office functions total 38 (21.1%) |

Check: 102 + 26 + 14 + 6 + 6 + 7 + 5 + 6 + 3 + 5 = 180.

---

## 4. Where processes cross reporting lines

This table is the reason the structure matters to the project. Each row is a process that one person cannot complete alone, and the number of reporting lines it crosses.

| Business process | Units involved | Reporting lines crossed | Where the break is likely to be |
|---|---|---|---|
| Order to fulfilment | Omnichannel → Warehouses → Customer Service → carrier | 3 | Hand-off from the website to the warehouse is by file and email |
| Inventory replenishment | Stores, Warehouses → Procurement → Finance | 3 | Nobody owns the stock figure end to end |
| Purchase request and approval | Warehouse or store → Procurement → COO or CFO | 2 | Approval waits in an inbox |
| Stock transfer between sites | Store or warehouse → Warehouse Manager → Area Manager | 2 | Arranged over email, no status |
| Customer return and refund | Store or Customer Service → Warehouse → Finance | 3 | Each unit applies its own rule |
| Management reporting | Stores, Warehouses → Finance → COO and CEO | 3 | Rebuilt by hand each week |

**BA observation.** Processes that cross three reporting lines have no single owner today. Naming a process owner for each is a design question for Phase 03.

---

## 5. Source format note

The plan asks for this deliverable as a Microsoft Visio diagram. This version is authored in Mermaid so that it renders directly on GitHub and can be diffed and reviewed. A `.vsdx` redraw is planned once Visio access is confirmed (checked before Phase 08) and is recorded as an open item in the Deliverable Register.

> **Fictional case study.** All names, roles and counts are invented.
