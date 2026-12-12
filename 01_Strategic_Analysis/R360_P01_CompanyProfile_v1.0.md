# D01.01 — COMPANY PROFILE

`R360_P01_CompanyProfile_v1.0`
**Date:** 7 July 2026 · **Evidence type:** Simulated (scenario construction) · **Owner:** Lead BA

> `[Applied knowledge: Ch 1 The nature and scope of BA work · Ch 2 Why organisational analysis precedes solution analysis · Ch 20 Five project management phases (Initiation)]`

---

## 1. Why this document exists

A business analyst cannot judge a proposed change without first knowing what the organisation sells, to whom, through which channels, using which systems, and how it makes money. This profile is the shared fact base that every later deliverable refers back to. It contains no opinions about solutions.

---

## 2. Retail360 at a glance

| Attribute | Fact (fictional) |
|---|---|
| Legal name | Retail360 Australia Pty Ltd |
| Industry | Retail and e-commerce: consumer electronics, home and lifestyle, accessories |
| Headquarters | Adelaide, South Australia |
| Founded | 2009, as a single electronics store |
| Business model | Omnichannel retail: stores, website, click and collect, store-assisted orders |
| Stores | 12 (South Australia 6, Victoria 4, New South Wales 2) |
| Warehouses | 2 (WH-01 Edinburgh Parks SA, WH-02 Truganina VIC) |
| Employees | 180 people (about 121 full-time equivalents) |
| FY2026 revenue | AUD 24.0 million (year to 30 June 2026, unaudited management accounts) |
| Fulfilment orders | 180,000 in FY2026, an average of 15,000 a month |
| Active SKUs | 5,000 |
| Project Sponsor | Chief Operating Officer |
| Project budget envelope | AUD 450,000 (indicative, see `D01.09`) |
| Planned delivery duration | 9 months (6 July 2026 to 2 April 2027) |

> **Definition used throughout this pack.** A *fulfilment order* is an order that must be picked and then delivered or collected. Walk-in sales rung through a store till are not fulfilment orders. This distinction matters because the 15,000 a month is the volume that passes through the order process, not the number of customer transactions.

---

## 3. What Retail360 sells and how it earns

### 3.1 Revenue and margin by category (FY2026)

| Category | Share of revenue | Revenue (AUD) | Gross margin | Contribution to gross profit |
|---|---|---|---|---|
| Electronics | 45% | 10,800,000 | 27% | 2,916,000 |
| Home and Lifestyle | 32% | 7,680,000 | 47% | 3,609,600 |
| Accessories | 23% | 5,520,000 | 60% | 3,312,000 |
| **Total** | **100%** | **24,000,000** | **41.0%** | **9,837,600** |

*Category margins are management estimates and are rounded; the ledger gross profit is AUD 9,840,000 (see `D01.03`). Electronics brings the customers, Accessories brings the margin. That is why a customer who finds an electronics item out of stock is also a lost accessories sale.*

### 3.2 Fulfilment orders by channel (FY2026)

| Channel | Share | Orders | How it is fulfilled |
|---|---|---|---|
| Online home delivery | 52% | 93,600 | Picked at a warehouse, sent by carrier |
| Click and collect | 23% | 41,400 | Picked at a store or warehouse, collected by the customer |
| Store-assisted order | 25% | 45,000 | Ordered at a store for an item not on the shelf; delivered or held |
| **Total** | **100%** | **180,000** | |

Fulfilment orders produced AUD 18.0 million at an average order value of AUD 100. Walk-in sales produced the remaining AUD 6.0 million, down from AUD 6.46 million two years earlier.

---

## 4. Operating footprint

| Unit | Locations | People | Main work |
|---|---|---|---|
| Stores | SA: Adelaide CBD, Marion, Modbury, Mile End, Elizabeth, Noarlunga · VIC: Melbourne CBD, Dandenong, Box Hill, Footscray · NSW: Parramatta, Penrith | 102 (12 managers, 90 staff of whom 44 are casual) | Selling, store stock, click and collect, returns |
| Warehouses | WH-01 Edinburgh Parks (16 people) · WH-02 Truganina (10 people) | 26 | Receiving, storage, picking, dispatch, transfers |
| Customer Service | Adelaide head office | 14 | Order enquiries, complaints, returns decisions |
| Head office functions | Adelaide | 38 | Procurement 6 · Finance 7 · IT 5 · Marketing 6 · People and Culture 3 · E-commerce and Omnichannel 6 · Executive and area leadership 5 |
| **Total** | | **180** | |

WH-01 supplies the six South Australian stores and online orders nationally. WH-02 supplies the Victorian and New South Wales stores and east-coast online orders. Stock moves between sites by scheduled truck runs and by ad hoc transfers arranged over email.

---

## 5. The systems landscape today (As-Is)

| System | Used for | Owner | How it connects | Known limitation |
|---|---|---|---|---|
| Legacy point-of-sale (installed 2016, upgraded 2022) | Store sales, store stock on hand, returns at the till | Store Managers; IT Manager | Each store database sends a file to head office overnight | Stock is only as current as last night's file; no view of other stores |
| E-commerce website | Online orders, customer accounts, payment through an external gateway | E-commerce and Omnichannel | Stock quantities loaded each night from a consolidated spreadsheet | Shows stock that may already have been sold in a store |
| Microsoft Excel | Warehouse stock sheets, store stock sheets, purchase tracking, all management reports | Everyone | Files on shared drives and email | No access control, no audit trail, many versions |
| Email and shared mailboxes | Purchase approvals, transfer requests, customer enquiries, returns decisions | Everyone | Manual forwarding | No timer, no status, no history |
| Accounting package | General ledger, payables, receivables | Finance | Manual import of sales summaries | Out of project scope |
| Payroll system | Pay and rosters | People and Culture | Standalone | Out of project scope |
| Carrier portals | Delivery tracking | Warehouses | Manual look-up | Delivery status is not linked to the order |

**There is no warehouse management system.** Stock locations and quantities for both warehouses live in Excel. This single fact explains much of what follows: the website cannot see stock that is not in the nightly spreadsheet, and the spreadsheet cannot see sales made since the file was built.

### How stock information moves today

```mermaid
flowchart LR
    subgraph STORES["12 stores"]
        POS["Legacy POS<br/>store stock on hand"]
    end
    subgraph WH["2 warehouses"]
        WX["Warehouse Excel sheets<br/>stock and locations"]
    end
    POS -- "overnight file" --> HO["Operations analyst<br/>consolidates by hand"]
    WX -- "email / shared drive" --> HO
    HO --> XL["Consolidated stock spreadsheet"]
    XL -- "nightly upload" --> WEB["E-commerce website<br/>shows available stock"]
    WEB -- "orders by CSV and email" --> WX
    WEB -- "orders for store pick" --> POS
```

Every arrow is a manual or batch step. Nothing in this diagram updates when a sale happens.

---

## 6. Short history

| Year | Event |
|---|---|
| 2009 | First store opens in Adelaide |
| 2013 | Website launched |
| 2016 | Point-of-sale system installed in all stores |
| 2019 | WH-01 opens at Edinburgh Parks |
| 2021 | WH-02 opens to serve Victoria and New South Wales |
| 2022 | Point-of-sale upgrade; two weeks of sales data lost in four stores (a memory staff still raise) |
| FY2025 | Eleventh store opens (Footscray) |
| FY2026 | Twelfth store opens (Penrith, September 2025); fulfilment orders reach 180,000 |

---

## 7. What this profile cannot tell us

| Limit | Consequence |
|---|---|
| Category margins and channel splits are management figures, not ledger lines | Treated as context only; no benefit is calculated from them |
| Order and stock volumes have not been extracted from the systems | Phase 02 builds the dataset that tests them |
| Staff, process and system descriptions come from the scenario, not from observation | Each is re-checked by observation and interview in Phase 02 |

> **Fictional case study.** Retail360 Australia Pty Ltd, its people, places, systems and figures are invented for portfolio purposes. Drafting was assisted by AI; the scoping, direction and review were mine.
