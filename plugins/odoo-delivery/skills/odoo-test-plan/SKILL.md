---
name: odoo-test-plan
description: >-
  Builds the test plan of an Odoo 16.0 to 20.0 project or release: end-to-end scenarios per
  business flow derived from requirements and specs, with expected documents, stock moves and
  accounting entries, role and multi-company cases, test data, defect log, regression pack and
  UAT exit criteria. Use for "UAT", "test scenarios", "test plan", "recette", "cahier de
  recette", "scénarios de test", "regression tests for the upgrade", "plan de tests". Not for the
  cutover and go/no-go checklist (odoo-go-live).
---

# Odoo test plan

Testing screen by screen finds typos; testing flows end to end finds the defects that block a
go-live: the delivery that does not create the right invoice, the invoice that posts on the
wrong account, the user of company B who sees company A's prices. Every scenario here follows a
flow to its last effect, including accounting.

## 0. Context

Read `ODOO_PROJECT.md` (version, edition, companies, apps, deliverable language); ask for what is
missing. Inputs: requirements with acceptance criteria (`odoo-functional:odoo-requirements`),
specifications (`odoo-functional:odoo-functional-spec`), the fit-gap, and for an upgrade or a
release the list of what changed.

## 1. Levels

| Level | Who | On what | Goal |
|---|---|---|---|
| Automated tests | Developers | Custom addons (`odoo-dev:odoo-develop`) | Each business rule of custom code, run on every change |
| Integration (SIT) | Project team | Configuration + custom code + migrated data on a copy | Flows work end to end before the client sees them |
| Acceptance (UAT) | Client key users | Same, with their real cases | Client confirms the system fits; signs off |
| Regression | Project team | Each release and each version upgrade | What worked still works |

## 2. Scenarios

One scenario per flow variant, built from the acceptance criteria:

| Field | Content |
|---|---|
| ID, flow, variant | `UAT-O2C-03`, order to cash, partial delivery with backorder |
| Requirements and rules covered | `O2C-012`, `BR-3` |
| Role and company | The user role (not the administrator) and company it runs as |
| Preconditions | Data that must exist (named records from the test data set) |
| Steps | User actions, one per line |
| Expected result per step | Document created and its state, amounts, stock move (from/to location, quantity), journal entry (accounts, debit, credit, taxes), email or activity, report printed |
| Result | Passed / failed (defect ID) / blocked, tester, date |

Cover, for each flow: the nominal case, each business rule's refusal case, partial and
cancelled cases (partial delivery, return, credit note, cancelled order), currencies and
rounding when used, each role that takes part (and one that must be refused), and each company
when multi-company. Expected accounting entries are checked with the accountant before UAT.

## 3. Test data and environment

A named, reusable test data set (customers, products, prices, stock) loaded on a neutralized copy
of the project database (`odoo-bin neutralize` stops emails, crons and external connectors).
Never test on production. Reset the copy between test cycles.

## 4. Defects

Log each failure: ID, scenario, severity (blocking, major, minor, cosmetic), steps to reproduce,
expected versus actual, screenshot, and a classification: configuration, custom code, data,
access rights, Odoo standard, training, or change request. A change request is not a defect: it
goes back to the requirements. Classification follows `odoo-support-triage`.

## 5. Regression pack

The subset of scenarios that covers each flow's nominal case and every custom development. It is
run before each release, and on each test cycle of a version upgrade, together with a comparison
of key figures (trial balance, stock valuation, open receivables and payables) before and after.

## 6. Exit criteria

Agreed before UAT starts: every Must scenario passed, no open blocking or major defect, minor
defects accepted with a date, key figures reconciled, sign-off by the client's named owner per
flow.

## Deliverable

The test plan (scope, levels, environments, schedule, exit criteria), the scenario workbook, the
test data description, the defect log template, and the UAT sign-off sheet. If a spreadsheet skill
is available and the team works in spreadsheets, produce the workbook as `.xlsx`.
