# D04.09 — DATA DICTIONARY (METADATA AND ACTIVE VS PASSIVE)

`R360_P04_DataDictionary_v1.0` (this note) + `R360_P04_DataDictionary_v1.0.xlsx` (the dictionary itself)
**Date:** 2 September 2026 · **Evidence type:** DESIGN-ONLY (new attributes) / Actual where the column exists in the Phase 02 dataset · **Owner:** Lead BA

> `[Applied knowledge: Ch 13 Data dictionary · Metadata · Active vs passive dictionary]`

---

## 1. What the workbook contains

| Sheet | Content |
|---|---|
| Entities | 22 entities: ID, table, definition, attribute count, data owner |
| Attributes | 152 columns: logical and physical type, nullable, key, definition, source, personal information flag, linked validation rule |
| Relationships | 28 relationships with parent, child, cardinality and foreign key |

It is **generated from the same model script** as the ERD and the SQL, so the three agree.

## 2. Metadata recorded per attribute

| Metadata | Example |
|---|---|
| Name and definition | `standard_check_done`: Standard check completed |
| Type and length | bool |
| Nullability and key | NOT NULL; not a key |
| Source | returns (Phase 02 dataset) or *new* |
| Sensitivity | personal information flag (6 attributes: names, email, phone, address) |
| Rule | VR-14 |
| Owner | stakeholder who is accountable for the entity (ST-xx) |

## 3. Active versus passive dictionary

| | Passive dictionary | Active dictionary |
|---|---|---|
| What it is | Documentation kept beside the database | Metadata the DBMS itself reads |
| Updated | By people; can drift | Automatically with the schema |
| Risk | Out of date | Locked to one product |
| In this project | The workbook and this document | The schema's constraints and the catalog in the chosen platform (Phase 08) |

**Design choice.** The workbook is passive, but is **generated from code**, which removes most drift. When the platform is chosen, the physical dictionary should become active (platform-native), with this workbook kept as the business-readable copy. Governance rule (D08.06 later): a schema change is not done until the dictionary is regenerated.

## 4. Limits

Definitions of new attributes are design proposals; owner names come from the register in D01.08 and still need acceptance by the named stakeholders (to be confirmed at a later gate).

> **Fictional case study.**
